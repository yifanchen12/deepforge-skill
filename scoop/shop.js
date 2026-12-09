const flavors=[
['野生蓝莓','Wild Blueberry','蓝莓的酸甜先在舌尖散开，<br>细碎果皮裹着奶香，留下一点微酸。','#b799c9','#8865a9','#463464','#efd7eb','#f3b84f'],
['山间抹茶','Mountain Matcha','第一口是嫩叶的清香，<br>抹茶微苦，慢慢化成柔和的回甘。','#abc269','#789c48','#355633','#e6eeab','#f7ca74'],
['金桂蜂蜜','Osmanthus Honey','桂花的香气轻轻浮上来，<br>蜂蜜把花香和牛乳的甜连在一起。','#ffce60','#e99934','#97501b','#fff4b9','#ffdb91'],
['炭烤山栗','Roasted Chestnut','烤栗子的焦香里藏着细软栗蓉，<br>入口绵密，最后是一缕温暖的坚果香。','#d6a475','#ac734d','#643620','#fce0ab','#eca174']];
const heart='<svg class="heart" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21 3 12C-2 5 7 -1 12 6C17 -1 26 5 21 12Z"/></svg>';
let current=0,liked=[],local=true;
try{liked=JSON.parse(localStorage.getItem('wildscoop.likes')||'[]').filter(i=>Number.isInteger(i)&&flavors[i])}catch{local=false}
$('.icon').innerHTML=heart;
$('.choices').innerHTML=flavors.map((f,i)=>`<button class="pick" onclick="select(${i})"><svg viewBox="-205 -236 410 388" aria-hidden="true">${scoop(i,f,'mini'+i)}</svg><span>${f[0]}<small>${f[1]}</small></span></button>`).join('');
function select(i){current=i%4;let f=flavors[current];$('#art').innerHTML=cone(current,f);$('#num').textContent='山野风味　 /　 NO. 0'+(current+1);$('h1').textContent=f[0];$('.english').textContent=f[1];document.body.style.setProperty('--accent',f[5]);$('#desc').innerHTML=f[2];document.querySelectorAll('.pick').forEach((b,k)=>b.setAttribute('aria-pressed',k===current));refresh()}
function refresh(){let active=liked.includes(current);$('.save').innerHTML=heart+(active?'已收藏此口味':'收藏此口味');$('.save').setAttribute('aria-pressed',active);$('#count').textContent=liked.length}
function toggle(i){liked=liked.includes(i)?liked.filter(k=>k!==i):liked.concat(i);try{localStorage.setItem('wildscoop.likes',JSON.stringify(liked))}catch{local=false}refresh();if($('dialog').open)show('list')}
function show(type){$('article').innerHTML=type==='story'?'<h2>山间一球</h2><p>我们想把一次进山的记忆，装进一只甜筒。</p><p>林边一把酸甜的蓝莓，茶坡上的新绿，秋天飘过来的桂花香，还有下山时捧在手里的热栗子。四种味道，各有一段山路。</p><small>原创概念品牌 · 口味及插画仅作展示</small>':'<h2>我的收藏</h2>'+(liked.map(i=>`<div class="item"><button onclick="select(${i});this.closest('dialog').close()">${flavors[i][0]}</button><button aria-label="移除${flavors[i][0]}" onclick="toggle(${i})">移除</button></div>`).join('')||'<p>还没有收藏。选中喜欢的口味，点一下爱心就能保存在这里。</p>')+'<small>'+(local?'收藏保存在当前浏览器中。':'浏览器存储不可用，收藏仅在本次打开页面时有效。')+'</small>';if(!$('dialog').open)$('dialog').showModal()}
landscape();select(0);
