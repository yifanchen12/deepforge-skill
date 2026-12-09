"""Sample visible changes in a fixed viewport rectangle. See motionprobe.md."""
import argparse, asyncio, html, io, json, time
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright

clock = time.perf_counter


async def resolve(page, spec):
    kind, sep, value = spec.partition(":")
    if not sep and kind == "wait":
        return lambda: asyncio.sleep(0)
    if kind == "wait":
        return lambda: asyncio.sleep(float(value) / 1000)
    if kind == "scroll":
        return lambda: page.mouse.wheel(0, float(value))
    if kind not in ("click", "hover"):
        raise ValueError(spec)
    if value.startswith("@"):
        x, y = map(float, value[1:].split(","))
    else:
        loc = page.locator(value)
        await loc.scroll_into_view_if_needed(timeout=6000)
        b = await loc.bounding_box()
        x, y = b["x"] + b["width"]/2, b["y"] + b["height"]/2
        if not await loc.evaluate("(e,[x,y])=>e.contains(document.elementFromPoint(x,y))", [x,y]):
            raise ValueError("Target center obscured or outside viewport: " + value)
    if kind == "click":
        await page.mouse.move(x, y)
        return lambda: page.mouse.click(x, y)
    return lambda: page.mouse.move(x, y)


async def rect(page, value):
    if value.startswith("@"):
        x,y,w,h = map(int,value[1:].split(","))
    else:
        b = await page.locator(value).bounding_box(timeout=6000)
        x,y,w,h = (round(b[k]) for k in ("x","y","width","height"))
    v = page.viewport_size
    if min(x,y)<0 or min(w,h)<1 or x+w>v["width"] or y+h>v["height"]:
        raise ValueError("ROI must fit inside viewport")
    return x,y,x+w,y+h


async def sample(browser, a, mode):
    ctx = await browser.new_context(viewport=dict(zip(("width","height"),a.size)),
                                    reduced_motion=mode, device_scale_factor=1)
    page = await ctx.new_page()
    if a.system_fonts:
        await page.route("https://fonts.**/*",lambda route:route.abort())
    await page.goto(a.url,wait_until="load")
    for op in a.pre:
        await (await resolve(page,op))()
    action = await resolve(page,a.action)
    await page.evaluate("document.fonts.ready.then(()=>true)")
    await asyncio.sleep(a.settle/1000)
    box = await rect(page,a.roi)
    cdp = await ctx.new_cdp_session(page)
    frames = []
    async def snap():
        import base64
        start = clock()
        raw = await cdp.send("Page.captureScreenshot", {"format":"png","fromSurface":True})
        frames.append((start,clock(),base64.b64decode(raw["data"])))
    end = clock()+a.ms/1000
    while clock()<end or len(frames)<2:
        await snap()
    n = len(frames)
    epoch = time.time()
    zero = clock()
    task = asyncio.create_task(action())
    while clock()<zero+a.ms/1000 or len(frames)<n+2:
        await snap()
    await task
    await ctx.close()
    folder = a.out/mode
    folder.mkdir()
    imgs, rows = [], []
    for i,(start,stop,raw) in enumerate(frames):
        im = Image.open(io.BytesIO(raw)).convert("RGB").crop(box)
        name = f"{mode}/{i:04}.png"
        im.save(a.out/name)
        imgs.append(np.asarray(im))
        rows.append(dict(file=name,ms=round(((start+stop)/2-zero)*1000,2),
                         capture_ms=round((stop-start)*1000,2)))
    def diff(i,j):
        return round(float((np.max(abs(imgs[i].astype(np.int16)-imgs[j]),axis=2)>=16).mean()*100),4)
    for i,r in enumerate(rows):
        r.update(step_pct=diff(i,max(0,i-1)),before_pct=diff(i,n-1),end_pct=diff(i,-1))
    noise = max(max(r["step_pct"],r["before_pct"]) for r in rows[:n])
    threshold = max(a.floor,noise*2)
    changes = []
    ref = n-1
    for i in range(n,len(rows)):
        rows[i]["since_change_pct"] = diff(i,ref)
        if rows[i]["since_change_pct"]>threshold:
            changes.append(i)
            ref = i
    mids = [i for i in changes if min(rows[i]["before_pct"],rows[i]["end_pct"])>threshold]
    stable = all(r["end_pct"]<=threshold for r in rows if r["ms"]>=rows[-1]["ms"]-120)
    if n<4 or len(rows)-n<5:
        verdict = "采样不足"
    elif a.action.startswith("scroll:"):
        verdict = "滚动含视口位移，需人工核对"
    elif noise>=a.floor:
        verdict = "静置区有变化，需人工核对"
    elif not stable:
        verdict = "末段仍变化，需延长采样"
    elif len(changes)>=3 and len(mids)>=2 and rows[changes[-1]]["ms"]-rows[changes[0]]["ms"]>=60:
        verdict = "观察到多帧变化，需核对内容及因果"
    elif len(changes)==1:
        verdict = "仅捕获一次跳变，无法证明过渡"
    else:
        verdict = "未取得充分的多帧变化证据"
    mid = mids[len(mids)//2] if mids else n+(len(rows)-n)//2
    return dict(mode=mode,roi_xyxy=box,dispatch_unix_s=epoch,baseline_frames=n,
                baseline_peak_pct=noise,threshold_pct=threshold,changes=changes,
                intermediates=mids,anchors=[n-1,mid,len(rows)-1],verdict=verdict,frames=rows)


async def main(a):
    a.out.mkdir(parents=True,exist_ok=True)
    if any((a.out/k).exists() for k in ("reduce","no-preference","report.json","index.html")):
        raise FileExistsError("Choose a fresh output directory")
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel=None if a.channel=="chromium" else a.channel,headless=not a.headed)
        runs = [await sample(browser,a,m) for m in ("no-preference","reduce")]
        await browser.close()
    report = dict(channel=a.channel,system_fonts=a.system_fonts,action=a.action,pre=a.pre,viewport=a.size,window_ms=a.ms,
                  settle_ms=a.settle,floor_pct=a.floor,runs=runs)
    (a.out/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf8")
    parts = ['<meta charset=utf-8><title>Motion probe</title><style>body{font:16px system-ui;margin:3vw}section{display:flex;flex-wrap:wrap;gap:10px}figure{margin:0;width:30%}img{width:100%}details figure{width:18%}</style>',
             '<h1>'+html.escape(a.action)+'</h1>时间相对输入派发，取截图请求往返中点。Δ 为相邻帧变化面积。中帧可能只是时间中点。']
    for r in runs:
        print(r["mode"],r["verdict"],len(r["changes"]),len(r["intermediates"]))
        parts.append(f'<h2>{r["mode"]} · {r["verdict"]}</h2>静置峰值 {r["baseline_peak_pct"]}% · 判别阈值 {r["threshold_pct"]}% · 中间状态 {len(r["intermediates"])} 帧')
        def gallery(indices):
            return '<section>'+''.join(f'<figure><a href="{s["file"]}"><img loading=lazy src="{s["file"]}"></a><figcaption>{s["ms"]:+.1f} ms · Δ {s["step_pct"]}%</figcaption></figure>' for s in (r["frames"][i] for i in indices))+'</section>'
        parts.extend([gallery(r["anchors"]),'<details><summary>展开静置及操作全过程</summary>',gallery(range(len(r["frames"]))),'</details>'])
    (a.out/"index.html").write_text("".join(parts),encoding="utf8")


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("url")
    p.add_argument("out",type=Path)
    p.add_argument("action",help="click:CSS | hover:@x,y | scroll:dy | wait")
    p.add_argument("--roi",required=True,help="CSS or @x,y,width,height")
    p.add_argument("--pre",action="append",default=[],help="repeatable action or wait:ms")
    p.add_argument("--size",type=int,nargs=2,default=[1280,800])
    p.add_argument("--ms",type=int,default=1200)
    p.add_argument("--settle",type=int,default=500)
    p.add_argument("--floor",type=float,default=.15)
    p.add_argument("--channel",choices=("chrome","msedge","chromium"),default="chrome")
    p.add_argument("--system-fonts",action="store_true",help="Block Google Fonts to test fallback separately")
    p.add_argument("--headed",action="store_true")
    a = p.parse_args()
    if a.ms<200 or a.settle<0 or not 0<a.floor<100:
        p.error("Require ms >= 200, settle >= 0, 0 < floor < 100")
    asyncio.run(main(a))
