const $=s=>document.querySelector(s), ink='#193e34', cream='#fff6d8';
let seed=43;
const r=()=> (seed=seed*16807%2147483647)/2147483647, many=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join(''),path=(d,c,a='')=>`<path d="${d}" fill="${c}" ${a}/>`,circle=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`,g=(t,b)=>`<g transform="${t}">${b}</g>`;
function pine(x,y,h,c){return g('translate('+x+' '+y+') scale('+h/100+')',path('M-2 0V-72L0-100 2-72V0',c)+many(15,i=>{let y=-88+i*5,w=(i+3)*(1+r()*.55);return path(`M0 ${y-12}L${-w} ${y+9}l${w*.42} -3 -3 5 13 -5 L${w} ${y+8}Z`,c)}))}
function landscape(){
seed=43;let out='';
const ridge=(ys,c,trees)=>{let d='M-10 670',p='';for(let x=0;x<=1440;x+=4){let v=x/1440*(ys.length-1),i=Math.floor(v),y=ys[i]+((ys[i+1]||ys[i])-ys[i])*(v-i)+r()*8+4*Math.sin(x/11);d+='L'+x+' '+y;if(trees&&r()<.55)p+=pine(x,y+8,trees*(.24+r()),c);if(!trees&&r()<.7)p+=path(`M${x} ${y+3}l-32 ${20+r()*46} 37 -49`,cream,'opacity=".44"')}out+=path(d+'L1450 670Z',c)+p};
ridge([423,480,508,489,452,379,432,313,360,230,325],'#afba9b',0);
ridge([473,514,541,516,476,466,491,420,428,365,330],'#819b80',0);
ridge([520,555,590,551,530,504,485,490,467,432,396],'#537963',30);
ridge([565,597,631,620,584,570,543,563,530,498,470],ink,56);
for(let i=0;i<14;i++){out+=pine(r()*180,660,60+r()*175,ink)+pine(1440-r()*200,675,90+r()*225,ink)}
out+=many(5,i=>g('translate('+(685+[0,54,100,520,563][i])+' '+[168,126,154,96,118][i]+') scale('+(i%2?.7:1)+')',path('M-20 -9Q-5 -7 0 1Q8 -10 23 -11Q8 -5 0 7Q-6 -3 -20 -9',ink)));
$('#land').innerHTML=out}
function leaf(t,c){return g(t,path('M0 0Q-42 -74 29 -119Q69 -53 0 0',ink)+path('M1 -10Q-30 -72 28 -110Q53 -56 1 -10',c)+path('M0 0L26 -102 16 -44 41 -72 14 -36 8 -17Z',ink)+many(8,i=>path(`M${i*2} ${-14-i*9}l-14 -21 16 16`,ink)))}
function berry(x,y,s,c,hi){return g(`translate(${x} ${y}) scale(${s})`,circle(0,0,36,ink)+circle(-1,-3,32,c)+circle(-9,-12,19,hi)+path('M-15 -10l7 -1 4 -8 4 7 9 1 -7 5 1 7 -8 -5 -8 4 3 -7Z',ink)+path('M-28 1Q-10 29 22 10Q6 40 -21 19Z',ink))}
function scoop(i,f,id){
seed=142+i;let [base,mid,dark,hi]=f.slice(3,7);
let edge='M-164 28 C-169 -61 -103 -143 -4 -145 C97 -149 166 -62 164 25 Q195 54 168 68 Q180 99 141 97 Q118 124 88 112 Q55 140 19 122 Q-11 142 -45 120 Q-90 135 -108 109 Q-153 116 -151 91 Q-198 81 -169 55 Q-184 42 -164 28Z';
let texture=path('M-190 40Q-117 110 -52 72Q84 65 124 -105L215 -45V160H-210',mid)+path('M-176 63Q-110 108 -12 95Q123 73 156 -24L191 92L0 158Z',dark)+path('M-141 -18Q-82 -157 46 -115Q-61 -105 -141 -18',hi);
texture+=many(245,()=>{let x=r()*360-180,y=r()*277-145,w=3+r()**3*48,h=w*(.12+r()*.33);return g(`translate(${x} ${y}) rotate(${-25+x*.18+r()*45})`,path(`M0 0q${w*.4} ${-h} ${w} 0l${-w*.6} ${h*.34} 4 1Z`,[hi,mid,base,dark][Math.floor(r()*4)],'opacity=".75"'))});
texture+=many(920,()=>{let x=r()*360-180,y=r()*280-150,w=.6+r()**4*5;return path(`M${x} ${y}l${w} -2 1 ${w} -${w} 1Z`,r()<.49?hi:dark)});
let top=leaf('translate(20 -107) rotate(-62) scale(.79)','#76934e')+leaf('translate(14 -110) rotate(24) scale(.9)','#95aa58');
if(i===0)top+=berry(-26,-133,.95,dark,mid)+berry(11,-156,1.04,dark,mid)+berry(38,-122,.91,dark,mid);
if(i===1)top+=leaf('translate(0 -110) rotate(-12)','#57804e');
if(i===2)top+=many(8,k=>g('translate('+(k*12-45)+' '+(-126-r()*25)+')',many(5,j=>circle(Math.sin(j*1.257)*9,Math.cos(j*1.257)*9,7,'#ffa81b'))+circle(0,0,5,dark)));
if(i===3)top+=many(3,k=>g('translate('+(k*34-38)+' '+(-130-k%2*24)+') rotate('+(k*30-34)+')',path('M-23 4Q-26 -17 0 -32Q32 -15 22 11Q5 36 -23 4',ink)+path('M-19 4Q-21 -13 0 -26Q26 -12 18 9Q4 24 -19 4','#a45124')+path('M-14 0L-2 -18 -8 2',cream)));
return `<defs><clipPath id="${id}">${path(edge,base)}</clipPath></defs>`+path(edge,base,'stroke="#19352d" stroke-width="9"')+`<g clip-path="url(#${id})">${texture}</g>`+top}
function cone(i,f){let d='M-139 64L0 480 139 64Z';return circle(350,274,245,f[7])+g('translate(350 261) rotate(10)',`<defs><clipPath id="wafer">${path(d,ink)}</clipPath></defs>`+path(d,'#e9aa51','stroke="#19352d" stroke-width="10" stroke-linejoin="round"')+'<g clip-path="url(#wafer)">'+path('M75 76L-2 480 156 80','#af5924')+many(2,k=>g('scale('+(k?-1:1)+' 1)',many(22,j=>path('M-170 '+(j*28-170)+'l340 305','none','stroke="#673d20" stroke-width="9"')+path('M-170 '+(j*28-166)+'l340 305','none','stroke="#ffda83" stroke-width="5"'))))+path('M-153 78L-116 151 119 129 143 61','#56361d')+'</g>'+scoop(i,f,'big'))}
