const $=s=>document.querySelector(s),stages=['主仓 / HALL','隧道 / TUNNEL','回声室 / ECHO'],colors=['#ff612f','#ab90ff','#b6df67']
const names=['VOID SIGNAL|Industrial Techno','MIRA K|UK Garage','雾层 WU|Ambient Live','KERN Ø|Acid Techno','SILT|Breakbeat','白噪 BAI|Dub Ambient','AXIS 404|Hard Techno','NOVA FM|Jungle','HUSH FIELD|Drone','FERRO|EBM','LOW END|Bass','潮汐 TIDE|Ambient','PHASE IX|Hypnotic Techno','KIRA N|Electro','ECHO UNIT|Dub Techno','RUST CTRL|Industrial','SUB ZERO|Drum & Bass','浮岛 ISLE|Downtempo']
const slots=[[0,20,22],[1,20.5,23],[2,21,23.5],[0,22,25],[1,23,25.5],[2,23.5,26],[0,25,28],[1,25.5,28],[2,26,28]]
const sets=names.map((n,id)=>{const [s,a,b]=slots[id%9],d=Math.floor(id/9),[name,genre]=n.split('|');return {id,s,a,b,d,name,genre}})
let chosen=new Set(),day=0,persist=true
const key='rift-demo-2027-v1'
try{chosen=new Set(JSON.parse(localStorage.getItem(key)||'[]').filter(i=>sets[i]))}catch{persist=false}
const selected=()=>sets.filter(x=>chosen.has(x.id)),clash=x=>selected().some(y=>x.id!==y.id&&x.d===y.d&&x.a<y.b&&y.a<x.b)
const fmt=h=>String(Math.floor(h)%24).padStart(2,'0')+(h%1?':30':':00')
function row(x){
 const on=chosen.has(x.id)
 return '<div class="row"><time>'+(x.a>=24?'次日 ':'')+fmt(x.a)+' – '+(x.a<24&&x.b>=24?'次日 ':'')+fmt(x.b)+'</time><div class="artist">'+x.name+(clash(x)?'<span class="warn">'+(on?'⚠ 日程撞场':'与已选演出重叠')+'</span>':'')+'</div><span class="genre">'+x.genre+'</span><span class="stage" style="--stage:'+colors[x.s]+'">'+stages[x.s]+'</span><button class="add" data-id="'+x.id+'" aria-label="'+(on?'移除 ':'加入 ')+x.name+'" aria-pressed="'+on+'">'+(on?'✓':'+')+'</button></div>'
}
function draw(){
 const items=selected(),s=+$('select').value
 document.querySelectorAll('[data-day]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.day===day))
 $('#all').innerHTML=sets.filter(x=>x.d===day&&(s===-1||x.s===s)).map(row).join('')
 $('.count').textContent=items.length
 $('#hint').textContent=(items.length?'已选 '+items.length+' 场。'+(items.some(clash)?'有演出撞场，点击 ✓ 可移除。':'时间没有重叠。'):'还没有安排，点击演出旁的 ＋ 选场。')+(persist?'日程保存在此浏览器。':'浏览器存储不可用，请及时导出。')
 $('#plan').innerHTML=[0,1].map(d=>items.some(x=>x.d===d)?'<h3>05.'+(14+d)+(d?' 周六':' 周五')+'</h3>'+items.filter(x=>x.d===d).map(row).join(''):'').join('')
 $('#export').disabled=!items.length
}
function openPlan(){draw();$('dialog').showModal()}
$('select').onchange=draw
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return
 if(b.hasAttribute('data-day')){day=+b.dataset.day;draw()}
 if(!b.hasAttribute('data-id'))return
 const i=+b.dataset.id,inPlan=!!b.closest('dialog')
 chosen.has(i)?chosen.delete(i):chosen.add(i)
 try{localStorage.setItem(key,JSON.stringify([...chosen]))}catch{persist=false}
 draw();($(inPlan?'dialog .add':'#all [data-id="'+i+'"]')||$('.close')).focus({preventScroll:true})
})
const stamp=d=>d.toISOString().replace(/[-:]/g,'').slice(0,15)+'Z'
const date=(x,h)=>stamp(new Date(Date.UTC(2027,4,14+x.d,Math.floor(h)-8,h%1*60)))
$('#export').onclick=()=>{
 const lines=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//RIFT//Demo//ZH',...selected().flatMap(x=>['BEGIN:VEVENT','UID:rift27-'+x.id+'@example.invalid','DTSTAMP:'+stamp(new Date()),'DTSTART:'+date(x,x.a),'DTEND:'+date(x,x.b),'SUMMARY:[演示] RIFT '+x.name,'LOCATION:上海 07 号仓库 '+stages[x.s],'END:VEVENT']),'END:VCALENDAR','']
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([lines.join('\r\n')],{type:'text/calendar;charset=utf-8'}));a.download='RIFT-2027-demo.ics';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),30000)
}
let ctx,timer,step=0,next
function pulse(){
 while(next<ctx.currentTime+.12){
 const kick=step%2===0,o=ctx.createOscillator(),g=ctx.createGain()
 o.type=kick?'sine':'triangle';o.frequency.setValueAtTime(kick?145:[55,82,65,49][Math.floor(step/4)%4],next)
 if(kick)o.frequency.exponentialRampToValueAtTime(40,next+.13)
 g.gain.setValueAtTime(.001,next);g.gain.exponentialRampToValueAtTime(kick?.36:.14,next+.005);g.gain.exponentialRampToValueAtTime(.001,next+.21)
 o.connect(g).connect(ctx.destination);o.start(next);o.stop(next+.22);step++;next+=.231
 }}
$('#sound').onclick=async function(){
 if(ctx){clearInterval(timer);ctx.close();ctx=null}else{ctx=new AudioContext();next=ctx.currentTime+.04;pulse();timer=setInterval(pulse,60)}
 this.setAttribute('aria-pressed',!!ctx);this.textContent=ctx?'Ⅱ　停止试听':'▶　试听节拍'
}
draw()
