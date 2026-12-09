import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="153 Covenant Engine", layout="wide")
st.markdown(
    "<style>.stApp{background:#050811;color:#f3e6c8}#MainMenu,footer,header{visibility:hidden}"
    ".block-container{padding-top:0.5rem;padding-bottom:0.5rem;max-width:940px}</style>",
    unsafe_allow_html=True,
)

PART_1 = """<!DOCTYPE html><html><head>
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<style>
*{box-sizing:border-box;user-select:none;-webkit-user-select:none}
body{margin:0;padding:8px 6px 16px;background:#050811;color:#f3e6c8;font-family:-apple-system,sans-serif;display:flex;flex-direction:column;align-items:center}
.t{font-family:Georgia,serif;font-size:18px;font-weight:700;letter-spacing:1.5px;color:#edd08c;text-transform:uppercase;text-align:center}
.sub{font-size:10px;letter-spacing:1.2px;color:#8c9bb8;text-transform:uppercase;margin:2px 0 8px;text-align:center}
.bar{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;width:100%;max-width:760px;margin-bottom:8px}
button{background:linear-gradient(180deg,#13203b,#0b1324);color:#ebd094;border:1px solid #6e562d;border-radius:6px;padding:6px 10px;font-size:11px;font-weight:600;cursor:pointer;touch-action:manipulation}
button.active{background:linear-gradient(180deg,#e0be72,#a8833c);color:#070c17;border-color:#f7df9e}
.tel{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:6px;width:100%;max-width:760px;margin-bottom:8px}
.pnl{background:linear-gradient(180deg,rgba(16,27,48,.92),rgba(9,16,30,.96));border:1px solid rgba(196,158,86,.38);border-radius:8px;padding:7px 9px;text-align:center}
.pk{font-size:9px;color:#9aa8c4;text-transform:uppercase;letter-spacing:1px}
.pv{font-family:Georgia,serif;font-size:13.5px;color:#fae09e;font-weight:700;margin-top:2px}
.ps{font-size:10px;color:#7dd3fc;margin-top:2px}
.stg{width:100%;max-width:720px;border-radius:14px;background:radial-gradient(circle at 50% 42%,#0e1930,#060b16 78%);border:1px solid rgba(196,158,86,.28);padding:5px}
canvas{width:100%;height:auto;aspect-ratio:920/1060;touch-action:none;cursor:grab;display:block}
.box{width:100%;max-width:720px;margin-top:9px;background:linear-gradient(180deg,rgba(14,24,44,.95),rgba(8,14,26,.98));border:1px solid rgba(212,175,97,.45);border-radius:10px;padding:11px 14px}
.sh{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(212,175,97,.22);padding-bottom:5px;margin-bottom:6px;gap:8px;flex-wrap:wrap}
.sp{font-family:Georgia,serif;font-size:13.5px;font-weight:700;color:#ffdf73}
.sr{font-size:10.5px;font-weight:600;color:#7dd3fc}
.sb{font-size:12.5px;line-height:1.45;color:#e8dcc4}
</style></head><body>
<div class="t">153 // Covenant &amp; Pattern Engine</div>
<div class="sub">Crank or Tap Any Tooth &bull; Old Covenant (1-40) &rarr; Mary (41) &rarr; Unbroken Net (153)</div>
<div class="bar">
  <button id="bDrag" class="active" onclick="setMode('drag')">Manual Crank</button>
  <button id="bDrive" onclick="setMode('drive')">Run Engine</button>
  <button onclick="smoothJump(14)">14: David</button>
  <button onclick="smoothJump(28)">28: Exile</button>
  <button onclick="smoothJump(40)">40: Stall</button>
  <button onclick="smoothJump(41)">41: Mary</button>
  <button onclick="smoothJump(42)">42 &rarr; 153</button>
</div>
<div class="tel">
  <div class="pnl"><div class="pk">Covenant Line (Matt 1:17)</div><div class="pv" id="outGen">41. MARY</div><div class="ps" id="outCycle">Stroke 3 &bull; Step 14</div></div>
  <div class="pnl"><div class="pk">Harvest Net (John 21:11)</div><div class="pv" id="outNet">149 / 153</div><div class="ps" id="outRow">Bridge Open</div></div>
  <div class="pnl"><div class="pk">Cubic Attractor Basin</div><div class="pv" id="outCube">42 -> 72 -> 351 -> 153</div><div class="ps" id="outScript">ex hes egennethe</div></div>
</div>
<div class="stg"><canvas id="engine"></canvas></div>
<div class="box">
  <div class="sh"><div class="sp" id="sPhase">VALVE OPEN (41): MARY</div><div class="sr" id="sRef">MATT 1:16</div></div>
  <div class="sb" id="sBody">Loading pattern...</div>
</div>"""

PART_2 = """<script>
const cv=document.getElementById('engine'),ctx=cv.getContext('2d'),W=920,H=1060,CX=460,CY=440;
function rsz(){const d=Math.min(window.devicePixelRatio||1,2.5);cv.width=W*d;cv.height=H*d;ctx.setTransform(d,0,0,d,0,0);
}
rsz();window.addEventListener('resize',rsz);
const N42=["1. Abraham","2. Isaac","3. Jacob","4. Judah","5. Perez","6. Hezron","7. Ram","8. Amminadab","9. Nahshon","10. Salmon","11. Boaz","12. Obed","13. Jesse","14. DAVID (14)","15. Solomon","16. Rehoboam","17. Abijah","18. Asa","19. Jehoshaphat","20. Joram","21. Uzziah","22. Jotham","23. Ahaz","24. Hezekiah","25. Manasseh","26. Amon","27. Josiah","28. EXILE / JECONIAH","29. Shealtiel","30. Zerubbabel","31. Abiud","32. Eliakim","33. Azor","34. Zadok","35. Achim","36. Eliud","37. Eleazar","38. Matthan","39. Jacob","40. Joseph (egennesen stops)","41. MARY (14th Bridge)","42. JESUS CHRIST (Fullness)"];
let mode='drag',prog=40.5/42,vel=0,tProg=null,drag=false,dPos=null,mDist=0,lAng=null,oRot=0;
const tri=n=>(n*(n+1))/2;
function cChain(n){let a=[n],s=new Set([n]);while(true){let x=0;for(let c of String(n))x+=Math.pow(+c,3);a.push(x);if(s.has(x))break;s.add(x);n=x;}return a.join(' -> ');}
function setMode(m){mode=m;tProg=null;if(m==='drag')vel=0;document.getElementById('bDrag').className=m==='drag'?'active':'';document.getElementById('bDrive').className=m==='drive'?'active':'';}
function smoothJump(g){setMode('drag');vel=0;tProg=Math.max(0.002,(g-0.5)/42);}
function cPt(e){const r=cv.getBoundingClientRect(),cx=e.touches?e.touches[0].clientX:e.clientX,cy=e.touches?e.touches[0].clientY:e.clientY;return{x:(cx-r.left)*(W/r.width),y:(cy-r.top)*(H/r.height)};}
function tapPick(p){const dx=p.x-CX,dy=p.y-CY,d=Math.hypot(dx,dy);if(d>=305&&d<=425){let rel=(Math.atan2(dy,dx)-oRot)%(Math.PI*2);if(rel<0)rel+=Math.PI*2;smoothJump(Math.max(1,Math.min(42,Math.floor((rel/(Math.PI*2))*42)+1)));}else if(d<220)smoothJump(42);}
function startD(e){setMode('drag');drag=true;vel=0;dPos=cPt(e);mDist=0;lAng=Math.atan2(dPos.y-CY,dPos.x-CX);}
function moveD(e){if(!drag)return;if(e.cancelable)e.preventDefault();const p=cPt(e);mDist+=Math.hypot(p.x-dPos.x,p.y-dPos.y);const a=Math.atan2(p.y-CY,p.x-CX);let d=a-lAng;if(d>Math.PI)d-=Math.PI*2;if(d<-Math.PI)d+=Math.PI*2;lAng=a;const st=d/(Math.PI*2);vel=st*0.65;prog=(prog+st)%1;if(prog<=0)prog+=1;}
function endD(){if(drag&&mDist<12&&dPos)tapPick(dPos);drag=false;}
cv.addEventListener('mousedown',startD);window.addEventListener('mousemove',moveD);window.addEventListener('mouseup',endD);
cv.addEventListener('touchstart',startD,{passive:false});window.addEventListener('touchmove',moveD,{passive:false});window.addEventListener('touchend',endD);
function story(g){
  const P=document.getElementById('sPhase'),R=document.getElementById('sRef'),B=document.getElementById('sBody');
  if(g<=14){P.innerText="STROKE I (1-14): PROMISE RISING TO KINGSHIP";R.innerText="MATT 1:2-6 // DAVID = 14";B.innerText="From Abraham to David, 14 generations build toward an earthly throne. Yet the outer net filaments remain unsealed (Luke 5:6): human kingship alone cannot hold the full harvest without tearing.";}
  else if(g<=28){P.innerText="STROKE II (15-28): FRACTURE & BABYLONIAN EXILE";R.innerText="MATT 1:7-11 // 28 = 2 x 14";B.innerText="Across the next 14 generations, the royal line fractures under earthly empire and collapses into Babylon. Like a waning moon, the outward crown disappears into exile.";}
  else if(g<=40){P.innerText="STROKE III (29-40): THE SILENT COUNT STALLS AT 13";R.innerText="MATT 1:12-16a // EGENNESEN x 39";B.innerText="After the exile, Matthew lists only 13 men ending at Joseph (#40). The active paternal chain ('A begat B') hits a hard wall one step short of 14. On its own, the old line cannot complete the third 14.";}
  else if(g===41){P.innerText="VALVE OPEN (41): MARY AS THE 14TH BRIDGE";R.innerText="MATT 1:16b // EX HES EGENNETHE";B.innerText="The active verb breaks at Joseph into the feminine singular passive: 'Mary, of whom was born Jesus.' Mary supplies the missing 14th link, firing the Vesica Piscis bridge between heaven and earth.";}
  else{P.innerText="FULL LOCK (42 -> 153): THE UNBROKEN NET";R.innerText="MATT 1:17 -> JOHN 21:11 (T17 = 153)";B.innerText="With 42 complete, the 17-row triangular net seals in solid gold at 153 nodes. Unlike Luke 5:6 where the first net tore, the risen Christ hauls all 153 ashore without a single tear.";}
}
function gear(gx,gy,rad,hole,teeth,td,rot,rim,c1,c2){
  ctx.save();ctx.beginPath();const st=(Math.PI*2)/teeth;
  for(let i=0;i<teeth;i++){const a0=rot+i*st,a1=a0+st*.22,a2=a0+st*.52,a3=a0+st*.74,ri=rad-td,ro=rad+td;
    if(i===0)ctx.moveTo(gx+ri*Math.cos(a0),gy+ri*Math.sin(a0));else ctx.lineTo(gx+ri*Math.cos(a0),gy+ri*Math.sin(a0));
    ctx.lineTo(gx+ro*Math.cos(a1),gy+ro*Math.sin(a1));ctx.lineTo(gx+ro*Math.cos(a2),gy+ro*Math.sin(a2));ctx.lineTo(gx+ri*Math.cos(a3),gy+ri*Math.sin(a3));}
  ctx.closePath();if(hole>0){ctx.moveTo(gx+hole,gy);ctx.arc(gx,gy,hole,0,Math.PI*2,true);}
  const gr=ctx.createRadialGradient(gx-rad*.25,gy-rad*.25,rad*.1,gx,gy,rad+td);gr.addColorStop(0,c2);gr.addColorStop(1,c1);
  ctx.fillStyle=gr;ctx.fill();ctx.strokeStyle=rim;ctx.lineWidth=1.8;ctx.stroke();ctx.restore();
}
function piston(bx,ttl,si,act,ph,mary){
  const ty=858,by=1012,tr=64,sn=act>si?1:(act<si?0:ph),py=by-22-sn*tr;
  ctx.beginPath();ctx.moveTo(bx,py);ctx.lineTo(CX+(si-2)*52,CY+292);ctx.strokeStyle=act===si?'#e6c27a':'#2e3c57';ctx.lineWidth=5;ctx.stroke();
  ctx.fillStyle='#0d172b';ctx.strokeStyle=act===si?'#e8c67d':'#3c4b69';ctx.lineWidth=act===si?2:1.3;
  ctx.beginPath();ctx.roundRect(bx-42,ty,84,by-ty,7);ctx.fill();ctx.stroke();
  const fh=sn*tr;ctx.fillStyle=mary?'rgba(255,223,115,.45)':'rgba(217,155,78,.32)';ctx.fillRect(bx-38,by-18-fh,76,fh);
  ctx.fillStyle=mary?'#ffe999':'#c9a45c';ctx.fillRect(bx-36,py-9,72,15);
  ctx.fillStyle=act===si?'#fae09e':'#9aa8c4';ctx.font='bold 10px sans-serif';ctx.textAlign='center';ctx.fillText(ttl,bx,ty-10);
  const sc=act>si?14:(act<si?0:Math.ceil(ph*14));ctx.fillStyle=mary?'#ffdf73':'#d4af61';ctx.fillText(mary?'13 + MARY = 14':sc+' / 14 STEPS',bx,by+17);
}
function render(){
  if(mode==='drive'){prog=(prog+0.0011)%1;}
  else if(tProg!==null){let df=tProg-prog;if(df>.5)df-=1;if(df<-.5)df+=1;if(Math.abs(df)<.0008){prog=tProg;tProg=null;}else{prog=(prog+df*.14)%1;if(prog<=0)prog+=1;}}
  else if(!drag&&Math.abs(vel)>.00005){prog=(prog+vel)%1;if(prog<=0)prog+=1;vel*=.92;}
  else if(!drag){const nr=(Math.round(prog*42-.5)+.5)/42;prog+=(nr-prog)*.08;}
  const gIdx=Math.max(1,Math.min(42,Math.ceil(prog*42))),nLit=Math.max(1,Math.min(153,Math.round(prog*153)));
  let aRow=17;for(let r=1;r<=17;r++)if(nLit<=tri(r)){aRow=r;break;}
  const cyc=Math.floor((gIdx-1)/14)+1,stp=((gIdx-1)%14)+1,ph=((prog*42)%14)/14||(stp===14?1:0),br=gIdx>=41,seal=gIdx===42&&nLit>=150;
  document.getElementById('outGen').innerText=N42[gIdx-1];
  document.getElementById('outCycle').innerText='Stroke '+cyc+' of 3 | Step '+stp+' of 14';
  document.getElementById('outNet').innerText=nLit+' / 153 Nodes';
  document.getElementById('outRow').innerText=seal?'SEALED: Net Not Torn (John 21:11)':(br?'Bridge Open (Gen 41-42)':'Unsealed (Luke 5:6 Tension)');
  document.getElementById('outCube').innerText=gIdx===42?'42 -> 72 -> 351 -> 153':cChain(gIdx*3);
  document.getElementById('outScript').innerText=gIdx===41?'Matt 1:16: ex hes egennethe':(gIdx===42?'Matt 1:17 -> John 21:11':'Old Covenant: active egennesen');
  story(gIdx);
  ctx.clearRect(0,0,W,H);
  oRot=-Math.PI/2-((prog*42-.5)/42)*Math.PI*2;const iRot=-Math.PI/2+prog*Math.PI*2*(42/17),gRot=prog*Math.PI*6;
  ctx.beginPath();ctx.arc(CX,CY,422,0,Math.PI*2);ctx.strokeStyle=seal?'rgba(255,223,115,.55)':'rgba(212,175,97,.25)';ctx.lineWidth=seal?2.5:1.5;ctx.stroke();
  for(let i=0;i<153;i++){const a=-Math.PI/2+(i/153)*Math.PI*2,r1=i%9===0?424:419;ctx.beginPath();ctx.moveTo(CX+414*Math.cos(a),CY+414*Math.sin(a));ctx.lineTo(CX+r1*Math.cos(a),CY+r1*Math.sin(a));ctx.strokeStyle=(i+1)<=nLit?(br?'#7dd3fc':'#e6c27a'):'rgba(110,130,166,.2)';ctx.lineWidth=i%9===0?1.8:1;ctx.stroke();}
  ctx.beginPath();ctx.moveTo(CX,16);ctx.lineTo(CX-12,36);ctx.lineTo(CX+12,36);ctx.closePath();ctx.fillStyle=br?'#7dd3fc':'#fae09e';ctx.fill();
  gear(CX,CY,392,308,42,8,oRot,'#d4af61','#0b1426','#1c2d4f');
  ['#b87d3e','#9e6234','#ffd97d'].forEach((col,c)=>{ctx.beginPath();ctx.arc(CX,CY,370,oRot+(c*14/42)*Math.PI*2+.015,oRot+((c+1)*14/42)*Math.PI*2-.015);ctx.strokeStyle=col;ctx.lineWidth=3.5;ctx.stroke();});
  let aPos=[CX,CY-345];
  for(let g=1;g<=42;g++){const a=oRot+((g-1)/42)*Math.PI*2,nx=CX+345*Math.cos(a),ny=CY+345*Math.sin(a);if(g===gIdx)aPos=[nx,ny];
    ctx.beginPath();ctx.moveTo(CX+312*Math.cos(a),CY+312*Math.sin(a));ctx.lineTo(CX+380*Math.cos(a),CY+380*Math.sin(a));ctx.strokeStyle=g===gIdx?'#ffd97d':'rgba(212,175,97,.16)';ctx.lineWidth=g===gIdx?2.5:1;ctx.stroke();
    ctx.beginPath();let rd=g===gIdx?10.5:(g===41?9.5:(g===42?9:(g%14===0?7.5:4.5))),cl=g===41?'#ffdf73':(g===42?'#7dd3fc':(g%14===0?'#e6a15c':(g<=gIdx?'#c98a4b':'#2c3b57')));
    ctx.arc(nx,ny,rd,0,Math.PI*2);ctx.fillStyle=cl;ctx.fill();
    if(g===gIdx||g===14||g===28||g===40||g===41||g===42){ctx.save();ctx.translate(CX+322*Math.cos(a),CY+322*Math.sin(a));ctx.rotate(a+Math.PI/2);ctx.fillStyle=g===41?'#ffdf73':(g===42?'#7dd3fc':'#f3e6c8');ctx.font='bold 10.5px Georgia';ctx.textAlign='center';ctx.fillText(g===41?'MARY':String(g),0,0);ctx.restore();}
  }
  gear(CX,CY,290,232,17,7.5,iRot,br?'#7dd3fc':'#c98a4b','#08101f','#132645');
  for(let r=1;r<=17;r++){const a=iRot+((r-1)/17)*Math.PI*2,rx=CX+262*Math.cos(a),ry=CY+262*Math.sin(a);ctx.beginPath();ctx.arc(rx,ry,r===aRow?9.5:6,0,Math.PI*2);ctx.fillStyle=r<=aRow?(br?'#38bdf8':'#d99b52'):'#1b2840';ctx.fill();ctx.fillStyle=r<=aRow?'#050811':'#7b8fb2';ctx.font='bold 9.5px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(String(r),rx,ry);}
  const vp=62+Math.sin(prog*Math.PI*2)*8;[-vp,vp].forEach(dx=>{ctx.beginPath();ctx.arc(CX+dx,CY,140,0,Math.PI*2);ctx.strokeStyle=br?'rgba(255,223,115,.65)':'rgba(217,155,82,.28)';ctx.lineWidth=br?2.2:1.5;ctx.stroke();});
  if(br){
    ctx.save();
    const isLock = gIdx === 42 && nLit >= 150;
    ctx.shadowColor = isLock ? '#ffffff' : '#7dd3fc';
    ctx.shadowBlur = isLock ? 24 : 14;
    const bg = ctx.createLinearGradient(aPos[0], aPos[1], CX, CY-180);
    bg.addColorStop(0, '#ffdf73'); bg.addColorStop(1, '#7dd3fc');
    ctx.strokeStyle = bg; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(aPos[0], aPos[1]); ctx.lineTo(CX, CY-180); ctx.stroke();

    if(isLock) {
      ctx.beginPath(); ctx.moveTo(CX, CY-200); ctx.lineTo(CX, CY-450);
      ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 4; ctx.stroke();

      const bl = ctx.createRadialGradient(CX, CY-410, 5, CX, CY-410, 110);
      bl.addColorStop(0, 'rgba(255,255,255,.9)');
      bl.addColorStop(0.3, 'rgba(255,223,115,.6)');
      bl.addColorStop(1, 'rgba(255,223,115,0)');
      ctx.fillStyle = bl; ctx.beginPath(); ctx.arc(CX, CY-410, 110, 0, Math.PI*2); ctx.fill();
    }
    ctx.restore();
  }
  const ay=CY-180,by=CY+150,th=by-ay,hb=th/Math.sqrt(3),rows=[];
  for(let r=0;r<17;r++){const f=r/16,y=ay+f*th,pts=[];for(let c=0;c<=r;c++)pts.push([r===0?CX:CX-f*hb+2*f*hb*(c/r),y]);rows.push(pts);}
  ctx.save();ctx.beginPath();ctx.moveTo(rows[0][0][0],rows[0][0][1]);ctx.lineTo(rows[16][0][0],rows[16][0][1]);ctx.lineTo(rows[16][16][0],rows[16][16][1]);ctx.closePath();
  if(seal){ctx.strokeStyle='#ffdf73';ctx.lineWidth=3.2;ctx.setLineDash([]);}else{ctx.strokeStyle=br?'rgba(125,211,252,.55)':'rgba(217,155,82,.35)';ctx.lineWidth=1.6;ctx.setLineDash([6,6]);}
  ctx.stroke();ctx.restore();
  for(let r=0;r<16;r++)for(let c=0;c<=r;c++){const [x0,y0]=rows[r][c],[xl,yl]=rows[r+1][c],[xr,yr]=rows[r+1][c+1],rs=tri(r)+1;ctx.strokeStyle=rs<=nLit?(seal?'rgba(255,223,115,.55)':'rgba(217,155,82,.38)'):'rgba(110,130,166,.12)';ctx.lineWidth=rs<=nLit?1.2:.7;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(xl,yl);ctx.moveTo(x0,y0);ctx.lineTo(xr,yr);ctx.moveTo(xl,yl);ctx.lineTo(xr,yr);ctx.stroke();}
  let cnt=1;for(let r=0;r<17;r++)for(let c=0;c<=r;c++){const [x,y]=rows[r][c],hd=cnt===nLit;ctx.beginPath();ctx.arc(x,y,hd?7:(cnt<nLit?4:2.5),0,Math.PI*2);ctx.fillStyle=hd?'#7dd3fc':(cnt<nLit?(br?'#fae09e':'#d99b52'):'#24324d');ctx.fill();cnt++;}
  ctx.fillStyle=seal?'#ffdf73':'#edd08c';ctx.font='bold 13px Georgia';ctx.textAlign='center';ctx.fillText(seal?'153 / 153 | UNBROKEN NET SEALED':'NET: '+nLit+' / 153 | GEN: '+gIdx+' / 42',CX,CY+188);
  piston(150,'STROKE I: ABRAHAM->DAVID',1,cyc,ph,false);piston(320,'STROKE II: DAVID->EXILE',2,cyc,ph,false);piston(490,'STROKE III: EXILE->CHRIST',3,cyc,ph,gIdx>=41);
  const gx=735,gy=935;ctx.beginPath();ctx.moveTo(CX+255,CY+292);ctx.lineTo(gx,gy);ctx.strokeStyle='#6e562d';ctx.lineWidth=4.5;ctx.stroke();
  gear(gx,gy,72,0,15,6.5,gRot,'#e8c67d','#0b1426','#1c2d4f');
  ctx.fillStyle='#9aa8c4';ctx.font='bold 10px sans-serif';ctx.textAlign='center';ctx.fillText('CUBIC GOVERNOR',gx,gy-90);
  ctx.fillStyle='#fae09e';ctx.font='bold 14px Georgia';ctx.fillText('42 -> 153',gx,gy-3);
  ctx.fillStyle='#7dd3fc';ctx.font='10px sans-serif';ctx.fillText('1^3 + 5^3 + 3^3',gx,gy+15);
  requestAnimationFrame(render);
}
requestAnimationFrame(render);
</script></body></html>"""

components.html(PART_1 + PART_2, height=1080, scrolling=False)
