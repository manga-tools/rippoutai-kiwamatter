// 立方体極マッターの採点シミュレーション。index.html の CORE 部分だけを読み込んで回す。
// 使い方：node sim/simulate.js
const fs=require("fs"),vm=require("vm"),path=require("path");
const html=fs.readFileSync(path.join(__dirname,"..","index.html"),"utf8");
const core=html.slice(html.indexOf("// ===== CORE START"),html.indexOf("// ===== CORE END"));
const X=vm.runInNewContext(core+";({buildCube,fitLine,edgeErr,scoreCube,assignStroke,precFromErr,SC})",{Math});
const {buildCube,scoreCube,assignStroke,SC}=X;
function g(){return Math.sqrt(-2*Math.log(Math.random()+1e-12))*Math.cos(2*Math.PI*Math.random());}
const W=640,H=427;
// 統計：生成の成功率、辺長さ
let Ls=[],fail=0,ns=[];
for(let i=0;i<2000;i++){const c=buildCube(W,H,'corner');if(!c){fail++;continue;}Ls.push(c.Lref);ns.push(c.edges.length);}
Ls.sort((a,b)=>a-b);console.log('fail',fail,'edges',new Set(ns),'Lref p10/50/90',Ls[200]|0,Ls[1000]|0,Ls[1800]|0);
// 頂点ごとのずれσ(px)＋はみ出し(0〜over px)で描いたときの精度
function play(sig,over,mode,clue){
  const c=buildCube(W,H,clue);
  const off=c.v2d.map(()=>({x:g()*sig,y:g()*sig}));
  for(const e of c.edges){ if(e.clue)continue;
    const a={x:e.a.x+off[e.va].x,y:e.a.y+off[e.va].y}, b={x:e.b.x+off[e.vb].x,y:e.b.y+off[e.vb].y};
    const L=Math.hypot(b.x-a.x,b.y-a.y),ux=(b.x-a.x)/L,uy=(b.y-a.y)/L;
    const oa=Math.random()*over, ob=Math.random()*over;
    const s={a:{x:a.x-ux*oa,y:a.y-uy*oa},b:{x:b.x+ux*ob,y:b.y+uy*ob},rms:mode==='hand'?1.2+Math.random()*1.5:0};
    e.stroke={seg:s,len:L};
  }
  return scoreCube(c,mode).prec;
}
for(const clue of ['corner','face'])for(const over of [0,8])for(const sig of [2,4,6,9,13,18,25]){
  const r=[];for(let i=0;i<300;i++)r.push(play(sig,over,"tool",clue));
  r.sort((a,b)=>a-b);const m=r.reduce((a,b)=>a+b)/r.length;
  console.log(clue,'over',over,'σ',sig,'avg',m.toFixed(1),'p10',r[30],"p90",r[270]);
}
// 割り当てテスト：正解どおりに描いた線が正しい辺に割り当たるか
let ok=0,tot=0;
for(let i=0;i<500;i++){const c=buildCube(W,H,'corner');for(const e of c.edges){const off=()=>g()*8;
 const s={a:{x:e.a.x+off(),y:e.a.y+off()},b:{x:e.b.x+off(),y:e.b.y+off()},rms:0};const r=assignStroke(s,c);tot++;if(r&&r.edge===e)ok++;}}
console.log('assign ok',ok,'/',tot);
