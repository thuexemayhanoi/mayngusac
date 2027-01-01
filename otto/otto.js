// OTTO: thợ sửa vặt. Mọi kiểu dựng từ một bộ khung, khác nhau ở bảng số K.
import * as THREE from 'three';
import {V,PI,cl,sm,mix,rnd,M,nh,dat,cau,nang,tru,vong,goi,ong,luoi,xu,tam,chu,doi} from './khoi.js';
const s=Math.sin,c=Math.cos;
export const MAU={cam:'#ff7a26',cam2:'#ff9d52',camdam:'#e0581a',mu:'#1d8f97',mudam:'#12636b',len:'#f6ead2',ung:'#f7bf3a',de:'#4a3226',gang:'#d9a566',gangdam:'#b9803f',nau:'#6b4226',da:'#ffc39c',toc:'#9a4416',ao:'#fff1d8'};
export const K={
 A:{dau:{y:1.58,rx:.335,ry:.415,rz:.335,ma:.13,tran:.06,cam:.02},than:[[.0,.50],[.17,.52],[.285,.60],[.325,.72],[.30,.86],[.25,.99],[.19,1.08],[.13,1.13]],co:[.085,1.05,1.2],hong:.135,chan:[.155,.15],vai:[.215,1.00],tay:[.098,.112],mat:{r:.108,x:.116,y:.000,dai:1.20},mui:[.074,-.135,1],canh:{goc:.12,dai:.40,rong:1},bot:1,toc:'vuot',vanh:[.245,.62],kinhY:.66,kinhR:.082},
 B:{dau:{y:2.02,rx:.255,ry:.395,rz:.28,ma:.10,tran:.02,cam:-.02},than:[[.0,.84],[.13,.86],[.20,.93],[.215,1.03],[.20,1.17],[.185,1.31],[.15,1.41],[.10,1.46]],co:[.060,1.38,1.72],hong:.10,chan:[.108,.118],vai:[.165,1.345],tay:[.070,.088],mat:{r:.098,x:.096,y:.030,dai:1.16},mui:[.060,-.105,1.9],canh:{goc:-1.12,dai:.44,rong:.86},bot:1.02,toc:'xu',vanh:[.235,.62],kinhR:.074,kinhY:.66},
 D:{lon:1,sx:1.12,dau:{y:1.985,rx:.270,ry:.300,rz:.270,ma:.07,tran:-.02,cam:.00,ham:.13},than:[[.0,.84],[.12,.855],[.185,.92],[.190,1.01],[.172,1.12],[.182,1.26],[.198,1.38],[.180,1.475],[.118,1.545],[.085,1.565]],co:[.058,1.50,1.76],hong:.098,chan:[.108,.108],vai:[.215,1.435],tay:[.074,.074],mat:{r:.086,x:.103,y:-.022,dai:1.14},mui:[.036,-.108,1],canh:{goc:-.55,dai:.40,rong:.95,quay:.42},bot:.94,toc:'roi',vanh:[.215,.60],kinhY:.70,kinhR:.086,kinhX:.90,kinhN:.62,kinhO:.128,taySo:.80,xan:.42,tenS:.20,tuiS:.19},
 C:{dau:{y:1.03,rx:.445,ry:.435,rz:.42,ma:.13,tran:.04,cam:.06},than:[[.0,.26],[.15,.27],[.235,.33],[.262,.42],[.245,.52],[.20,.61],[.15,.66],[.10,.69]],co:[.09,.60,.72],hong:.115,chan:[.128,.125],vai:[.20,.57],tay:[.080,.092],mat:{r:.118,x:.158,y:-.055,dai:1.16},mui:[.050,-.155,1],canh:{goc:.30,dai:.36,rong:.84},bot:.92,toc:'nhum',vanh:[.27,.62],kinhY:.62,kinhR:.094,tenT:.60,tenS:.42,tui:0},
};
let _mong={};export const mong=m=>_mong[m]??=(()=>{const W=1024,H=256,q=document.createElement('canvas');q.width=W;q.height=H;const x=q.getContext('2d'),g=rnd(9),A=new THREE.Color(m),hx=(c,k)=>'#'+c.clone().lerp(new THREE.Color(k>0?'#eafff6':'#04181c'),Math.abs(k)).getHexString();
 for(let i=0;i<W;i+=2){const a=i/W*2*PI,day=.5+.5*s(a),L=x.createLinearGradient(0,0,0,H),n=g(-.10,.10);L.addColorStop(0,'#0d0a10');L.addColorStop(.545,'#0d0a10');L.addColorStop(.575,hx(A,-.55));L.addColorStop(.70,hx(A,-.15+day*.45+n));L.addColorStop(.86,hx(A,-.05+day*.35+n));L.addColorStop(.93,hx(A,-.60));L.addColorStop(1,'#072a2e');x.fillStyle=L;x.fillRect(i,0,2,H);}
 const t=new THREE.CanvasTexture(q);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=1000;t.anisotropy=8;return new THREE.MeshPhysicalMaterial({map:t,roughness:.10,clearcoat:1,clearcoatRoughness:.03,envMapIntensity:.5,emissive:new THREE.Color('#fff'),emissiveMap:t,emissiveIntensity:.22});})();
export function otto(k0,D={}){const k={...k0,...(D.k||{})},R=nh(null),H=k.dau,C={...MAU,...(D.mau||{})},g=rnd(11);const J={};
 const vai=M('vai',C.cam),vai2=M('vai',C.cam2),vaid=M('vai',C.camdam),da=M('thuoc',C.nau);
 // ---- thân ----
 const than=J.than=nh(R),pf=new THREE.CatmullRomCurve3(k.than.map(([r,y])=>V(r,y,0)),false,'centripetal');const y0=k.than[0][1],y1=k.than.at(-1)[1],hh=y1-y0;
 const rt=(t,a)=>{const q=pf.getPoint(t),f=.030*s(q.y*46+2.2*s(a*2+.6))*sm(0,.25,t)*sm(1,.6,t)+.014*s(a*7+q.y*14)*sm(.35,.1,t);return[q.x*(1+f),q.y];};
 luoi(than,(i,j)=>{const a=j*PI*2,[r,y]=rt(i,a);return V(s(a)*r*(k.sx??1),y,c(a)*r*.88+(i<.6?.012*s(i*PI/.6):0));},90,96,vai,{kin:1,dao:1});
 const mz=(t,a,o=.006)=>{const[r,y]=rt(t,a);return V(s(a)*(r+o)*(k.sx??1),y,c(a)*(r+o)*.88+(t<.6?.012*s(t*PI/.6):0));};
 // khóa kéo, cổ áo, bảng tên, túi
 const kk=[];for(let i=0;i<=14;i++)kk.push(mz(mix(.44,k.lon?.76:.985,i/14),0,.004));ong(than,kk,.011,M('kim','#c9ced6'),{k:10});ong(than,kk.map(p=>p.clone().add(V(-.02,0,-.004))),.012,vaid,{k:10});ong(than,kk.map(p=>p.clone().add(V(.02,0,-.004))),.012,vaid,{k:10});
 {const q=mz(k.lon?.755:.80,0,.02);vong(than,.017,.005,M('kim','#dfe3ea'),q.x,q.y-.02,q.z,{n:24});goi(than,.014,.035,.008,M('kim','#dfe3ea'),q.x,q.y-.055,q.z+.002);}
 const coR=k.than.at(-1)[0];if(k.lon){const vv=t=>.62*Math.pow(cl((t-.745)/.255),.75);luoi(than,(i,j)=>{const t=mix(.745,1,i);return mz(t,(j*2-1)*vv(t)*1.25,.006);},24,24,doi(M('vai',C.ao)),{});for(const e of[-1,1]){const P=[];for(let i=0;i<=16;i++){const t=mix(.75,.995,i/16);P.push(mz(t,e*(vv(t)+.05),.016));}const R0=P.at(-1),B=[];for(let i=0;i<=8;i++){const a=mix(vv(1)+.05,PI,i/8);B.push(mz(.998,e*a,.018).add(V(0,.022*s(i/8*PI/2),-.004)));}ong(than,[...P,...B.slice(1)],t=>mix(.014,.030,sm(0,.45,t)),vai2,{n:90,k:16});}vong(than,coR*1.0,.014,M('vai',C.ao),0,y1+.002,0,{r:[PI/2-.1,0,0],s:[k.sx,.9,1]});}else for(const[o,h,t,m]of[[1.12,0,.036,vai],[1.16,.038,.032,vai2]])vong(than,coR*o+.012,t,m,0,y1-.012+h,0,{r:[PI/2-.1,0,0],s:[1,.92,1]});
 {const a=k.tenT?.0:k.lon?.60:.50,t=k.tenT??.70,p=mz(t,a,k.tenT?.026:.024),e=nh(than,p.x,p.y,p.z,[-.12,a*1.05,0]),w=hh*(k.tenS??.30);goi(e,w,w*.46,.02,M('vai','#fff6e2'),0,0,0,{e:.22});const q=dat(e,new THREE.PlaneGeometry(w*.9,w*.36),new THREE.MeshStandardMaterial({map:chu('OTTO',320,128,{mau:'#1d5f66',font:'800 104px "ComicRelief","Comic Relief","Archivo Black",sans-serif'}),transparent:true,roughness:.9}),0,0,.0115,{bong:false});}
 if(k.tui!==0){const a=-.66,t=k.lon?.66:.68,p=mz(t,a,.022),e=nh(than,p.x,p.y,p.z,[-.12,a*1.05,0]),w=hh*(k.tuiS??.27);goi(e,w,w*.92,.028,vai2,0,-.01,0,{e:.25});goi(e,w*1.04,w*.26,.036,vaid,0,w*.36,.002,{e:.3});tru(e,.011,.011,w*.8,M('caosu','#2f6fd0'),-.02,w*.55,.0,{n:16});tru(e,.008,.008,w*.9,M('caosu','#e8433a'),.022,w*.58,.002,{n:16,r:[0,0,-.1]});}
 // thắt lưng đồ nghề
 {const t=.40,L=[];for(let i=0;i<=60;i++)L.push(mz(t,i/60*PI*2,.012));luoi(than,(i,j)=>{const p=mz(t,j*PI*2,.014+.012*s(i*PI));p.y+=(i-.5)*.062;return p;},6,80,da,{kin:1,dao:1});const p=mz(t,0,.035);goi(than,.085,.07,.03,M('kim','#f0c04a'),p.x,p.y,p.z,{e:.3});goi(than,.05,.036,.034,da,p.x,p.y,p.z+.002,{e:.3});
  for(const a of[-1.05,1.0]){const q=mz(t,a,.045),e=nh(than,q.x,q.y-.055,q.z,[0,a,0]);goi(e,.13,.13,.07,M('thuoc','#8a5a34'),0,0,0,{e:.3});goi(e,.138,.05,.08,da,0,.05,.002,{e:.35});cau(e,.011,M('kim','#f0c04a'),0,.032,.045,{n:16,n2:12});}}
 // ---- chân ----
 const pc=D.chan||[[0,0,.0],[0,0,0]];J.chan=[];
 [-1,1].forEach((d,i)=>{const[rA,rB]=k.chan,hp=V(d*k.hong,y0+.10,0),P=pc[i],bo=k.bot,ba=V(d*(k.hong+.03)+P[0],P[1]+.20*bo,P[2]),gi=hp.clone().lerp(ba,.5).add(V(d*.02,0,.035+(P[3]||0)));
  const x=ong(R,[hp.clone().add(V(-d*.02,.05,0)),hp,gi,ba.clone().add(V(0,.06,0)),ba],(t,a)=>mix(rA,rB,t)*(1+.10*s(t*32+1.8*s(a+i*2))*sm(.40,1,t)+.04*s(t*16+2*s(a*2+1))*sm(.1,.4,t)+.05*sm(.72,.95,t)),vai,{n:90,k:44});
  vong(R,rB*1.05,.034,vai2,ba.x,ba.y+.018,ba.z,{r:[PI/2,0,0]});vong(R,rB*1.06,.024,vai2,ba.x,ba.y+.055,ba.z,{r:[PI/2,0,0]});
  {const m=gi.clone().add(V(0,0,mix(rA,rB,.5)*.98));const e=nh(R,m.x,m.y,m.z,[.02,d*.05,0]);goi(e,rA*1.0,rA*.95,.03,vaid,0,0,0,{e:.3});for(const[a,b]of[[-1,-1],[1,-1],[-1,1],[1,1]])cau(e,.006,M('vai','#ffe2b8'),a*rA*.38,b*rA*.35,.016,{n:10,n2:8});}
  // ủng
  const f=nh(R,ba.x,P[1],ba.z,[P[4]||0,(P[5]??d*.22),0]);f.scale.setScalar(bo);const u=M('caosu',C.ung),de=M('caosu',C.de);tru(f,.112,.125,.2,u,0,.15,0);
  const giay=(sx,sy,sz,y,m,dy)=>{const g=new THREE.SphereGeometry(1,48,32),a=g.attributes.position;for(let q=0;q<a.count;q++){let X=a.getX(q),Y=a.getY(q),Z=a.getZ(q);if(Y<dy)Y=dy;const w=1+.14*Z;a.setXYZ(q,X*sx*w,Y*sy,Z*sz);}g.computeVertexNormals();return dat(f,g,m,0,y,.065);};
  giay(.132,.135,.215,.055,u,-.28);giay(.143,.07,.228,.03,de,-.42);J.chan.push(f);});
 // ---- tay ----
 const pt=D.tay||[{kh:[-.16,-.22,.06],co:[-.2,-.44,.14]},{kh:[.16,-.22,.06],co:[.2,-.44,.14]}];J.tay=[];
 [-1,1].forEach((d,i)=>{const q=pt[i],v=V(d*k.vai[0],k.vai[1],0),kh=v.clone().add(V(...q.kh)),co=v.clone().add(V(...q.co)),[rA,rB]=k.tay;
  const hetAo=k.xan?kh.clone().lerp(co,k.xan):co;if(k.xan)ong(R,[kh,kh.clone().lerp(co,.5),co],t=>mix(.052,.043,t),M('da',C.da),{n:30,k:28});
  ong(R,[v.clone().add(V(-d*.07,-.015,0)),v,v.clone().lerp(kh,.55).add(V(0,.008,0)),kh,kh.clone().lerp(hetAo,.6),hetAo],(t,a)=>mix(rA*1.08,rB,t)*(1+.10*s(t*36+1.8*s(a+i))*sm(.28,.6,t)+.035*s(t*20+a)+.05*sm(.78,.97,t)),vai,{n:90,k:40});
  const hu=co.clone().sub(kh).normalize(),Q=new THREE.Quaternion().setFromUnitVectors(V(0,-1,0),hu),h=nh(R,co.x,co.y,co.z);h.quaternion.copy(Q);const cu=nh(R,hetAo.x,hetAo.y,hetAo.z);cu.quaternion.copy(Q);vong(cu,rB*1.02,.028,vai2,0,-.004,0,{r:[PI/2,0,0]});vong(cu,rB*1.03,.020,vai2,0,.03,0,{r:[PI/2,0,0]});
  const t=nh(h,0,-.02,0);t.rotation.y=q.xoay??0;t.rotation.order='YXZ';t.rotation.x=q.gap??0;t.rotation.z=q.nghieng??0;const kt=(q.to??1)*(k.taySo??1);t.scale.set(q.lat?-kt:kt,kt,kt);
  const gm=M('thuoc',C.gang),gd=M('thuoc',C.gangdam);tru(t,k.lon?.055:.062,k.lon?.070:.088,.07,gd,0,-.005,0);vong(t,k.lon?.066:.083,.014,gd,0,.028,0,{r:[PI/2,0,0]});goi(t,.155,.15,.095,gm,0,-.10,0,{e:.72});
  const ng=q.ngon??[.35,.35,.35],xo=q.xoe??.14;[-1,0,1].forEach((e,n)=>{const f=nh(t,e*.048,-.155,0,[-(ng[n]),0,e*xo]);if(k.lon){const b=ng[n]*1.15,L1=.064,L2=.062;ong(f,[[0,.03,0],[0,-.01,0],[0,-L1*.75,0],[0,-L1-L2*.35*c(b*.6),L2*.35*s(b*.6)],[0,-L1-L2*c(b),L2*s(b)]],t=>.030*(t>.86?Math.sqrt(Math.max(.03,1-((t-.86)/.14)**2)):1),gm,{n:36,k:20});}else{nang(f,.029,.045,gm,0,-.03,0);const f2=nh(f,0,-.062,0,[-ng[n]*1.15,0,0]);nang(f2,.0275,.036,gm,0,-.028,0);}});
  const cai=nh(t,-d*.066,-.07,.012,[-(q.cai?.[1]??.3),0,-d*(q.cai?.[0]??.75)]);nang(cai,.030,.05,gm,0,-.035,0);const c2=nh(cai,0,-.072,0,[0,0,d*(q.cai?.[2]??.35)]);nang(c2,.027,.03,gm,0,-.018,0);h.tay=t;J.tay.push(h);});
 // ---- cổ + đầu ----
 ong(R,[[0,k.co[1],0],[0,(k.co[1]+k.co[2])/2,.0],[0,k.co[2],0]],k.co[0],M('da',C.da),{n:12});
 const dau=J.dau=nh(R,0,H.y,.02);if(D.dau)dau.rotation.set(...D.dau);
 const hp=d=>{const y=d.y;let w=1+H.ma*Math.exp(-(((y+.38)/.36)**2))-H.tran*Math.max(0,y)**2,hm=y<-.15?1-(H.ham??0)*Math.pow((-y-.15)/.85,1.6):1,z=1+.05*Math.exp(-(((y+.5)/.4)**2))*(d.z>0?1:0);return V(d.x*H.rx*w*hm,y*H.ry*(y<0?1+H.cam:1),d.z*H.rz*z);};
 const hd=(x,y)=>{let d=V(x/H.rx,y/H.ry,1).normalize();for(let i=0;i<14;i++){const p=hp(d);const X=d.x+(x-p.x)/H.rx*.8,Y=d.y+(y-p.y)/H.ry*.8,q=1-X*X-Y*Y;d=V(X,Y,Math.sqrt(Math.max(.0005,q))).normalize();}return d;};
 const z=(x,y)=>hp(hd(x,y)).z,phap=(x,y)=>{const e=.004;return V(-(z(x+e,y)-z(x-e,y))/(2*e),-(z(x,y+e)-z(x,y-e))/(2*e),1).normalize();};
 const da0=new THREE.Color(C.da),do0=new THREE.Color('#ee7a5c');const mm=k.mat;
 const mdM=M('da','#ffffff',{vertexColors:true});
 luoi(dau,(i,j)=>{const a=i*PI,b=j*PI*2;return hp(V(s(a)*s(b),c(a),s(a)*c(b)));},110,128,mdM,{kin:1,mau:p=>{const f=(x,y,r)=>p.z>0?Math.exp(-((p.x-x)**2+(p.y-y)**2)/(r*r)):0,L=H.rx*.64,y=mm.y-mm.r*1.55;return da0.clone().lerp(do0,cl(.62*(f(L,y,H.rx*.25)+f(-L,y,H.rx*.25))+.35*f(0,k.mui[1],H.rx*.25)+.12*f(0,-H.ry*.9,.14)));}});
 const N=D.net||{};
 // mắt
 J.mat=[-1,1].map((d,i)=>{const x=d*mm.x,y=mm.y,r=mm.r,e=nh(dau,x,y,z(x,y)-r*.50,[0,d*.13,0]);e.scale.set(1,mm.dai,.86);cau(e,r,M('bong','#fffdf7'),0,0,0);
  const n=nh(e,0,0,0,[-(N.nhin?.[1]??0)*.42,(N.nhin?.[0]??0)*.5-d*.05,0]);const vo=(rr,g,m)=>{const q=new THREE.SphereGeometry(rr,40,16,0,PI*2,0,g);q.rotateX(PI/2);return dat(n,q,m,0,0,0,{bong:false});};if(k.lon)vo(r*1.008,.80,mong(C.mat||'#22b3a6'));else{vo(r*1.006,.74,M('bong','#0f3a40'));vo(r*1.010,.67,M('bong',C.mat||'#2bb0a4'));vo(r*1.014,.46,M('bong','#120c10'));}
  const thap=(N.mi?.[i]??.62)<.45;cau(n,r*(thap?.12:.16),M('sang','#ffffff'),-r*.24,thap?r*.06:r*.32,thap?r*.975:r*.935,{n:16,n2:12,bong:false,nhan:false});cau(n,r*.075,M('sang','#ffffff'),r*.24,-r*.26,r*.955,{n:12,n2:8,bong:false,nhan:false});
  const mi=N.mi?.[i]??N.mi??.62,md=N.mid?.[i]??N.mid??.86,dm=doi(M('da',new THREE.Color(C.da).lerp(new THREE.Color('#e88a62'),.22).getStyle()));const nap=(rx,rz,f)=>{const q=new THREE.SphereGeometry(r*1.055,40,20,0,PI*2,0,PI/2);if(f)q.rotateX(PI);const a=dat(e,q,dm,0,0,0);a.rotation.set(rx,0,rz);return a;};nap(-mi,-d*(N.xeo?.[i]??N.xeo??0),0);nap(md,0,1);{const L=[];for(let u=0;u<=18;u++){const a=mix(-1.35,1.35,u/18);L.push(V(s(a)*r*1.065,0,c(a)*r*1.065).applyEuler(new THREE.Euler(-mi,0,-d*(N.xeo?.[i]??N.xeo??0))));}ong(e,L,t=>r*.055*Math.pow(s(PI*mix(.06,.94,t)),.5),M('nhat','#4a2214'),{n:40,k:10});}
  // lông mày
  const B=N.may?.[i]??N.may??[.0,.0],yb=y+r*mm.dai*1.22+B[0]*r,L=r*1.05,pp=[-1,-.35,.35,1].map(u=>{const X=x+u*L,Y=yb+(1-u*u)*r*.28+d*u*-B[1]*r;return V(X,Y,z(X,Y)+.016);});ong(dau,pp,t=>r*.25*Math.pow(s(PI*mix(.10,.90,t)),.55),M('toc',C.toc),{n:40,k:18});return e;});
 // mũi
 {const[r,y,l]=k.mui,zz=z(0,y);const m=M('da',new THREE.Color(C.da).lerp(new THREE.Color('#ee6f52'),k.lon?.22:.42).getStyle());if(l>1.2){ong(dau,[[0,y+r*.9,zz-.02],[0,y+r*.3,zz+r*.9],[0,y-r*.15,zz+r*l*1.0],[0,y-r*.35,zz+r*l*1.12]],t=>r*mix(.55,1.0,sm(0,.8,t))*(t>.93?Math.sqrt(Math.max(.02,1-((t-.93)/.07)**2)):1),m,{n:60,k:30});}else if(k.lon){ong(dau,[[0,y+r*2.6,z(0,y+r*2.6)-r*.55],[0,y+r*1.2,zz-r*.05],[0,y+r*.15,zz+r*.50]],t=>r*mix(.42,.80,t),m,{n:24,k:22});cau(dau,r,m,0,y,zz+r*.52,{s:[1.10,.92,1]});for(const e of[-1,1])cau(dau,r*.62,m,e*r*.92,y-r*.16,zz+r*.10,{s:[1,.82,1]});}else cau(dau,r,m,0,y,zz+r*.35,{s:[1.12,.95,1]});}
 // tàn nhang
 if(D.tannhang!==0)for(const d of[-1,1])for(const[a,b]of[[-.16,0],[0,.045],[.15,.005],[.02,-.055]]){const x=d*H.rx*.62+a*H.rx*.7,y=mm.y-mm.r*1.5+b;const q=phap(x,y),e=cau(dau,k.lon?.0058:.0095,M('da',k.lon?'#cf7c50':'#c4683c'),x,y,z(x,y),{n:12,n2:8,bong:false,s:[1,1,.35]});e.quaternion.setFromUnitVectors(V(0,0,1),q);}
 // miệng
 {const q={y:-.60,w:.44,k:.05,sau:.17,rang:1,...(D.mieng||{})},w=q.w*H.rx,yy=q.y*H.ry,dx=(q.lech??0)*H.rx;const U=u=>yy+q.k*(u*u)+(q.nghieng??0)*u,Lw=u=>yy+q.k+(q.nghieng??0)*u-q.sau*Math.pow(Math.max(0,1-Math.abs(u)**2.2),.62)-q.k*.0;const at=(x,y,o)=>{const n=phap(x,y);return V(x,y,z(x,y)).addScaledVector(n,o);};
  if(q.sau>.02){const moc=(f0,f1,o,m)=>luoi(dau,(i,j)=>{const u=j*2-1,x=dx+u*w;return at(x,mix(f0(u),f1(u),i),o);},14,44,m,{dao:0,bong:false});moc(U,Lw,.002,doi(M('nhat','#5c1420')));moc(u=>mix(U(u),Lw(u),.56+.30*u*u),u=>mix(U(u),Lw(u),.985),.0045,doi(M('bong','#f0646c')));
   if(q.rang===1)moc(u=>U(u)-.001,u=>mix(U(u),Lw(u),.27),.008,doi(M('bong','#fffaf0')));if(q.rang===2){for(const d of[-1,1]){const x=dx+d*.031*H.rx/.36,y=U(.1)-.032;const p=at(x,y,.012);goi(dau,.058*H.rx/.36,.078,.026,M('bong','#fffaf0'),p.x,p.y,p.z,{e:.45,r:[.06,0,d*-.03]});}}if(q.rang===3){const p=at(dx,U(0)-.03,.012);goi(dau,.085,.082,.03,M('bong','#fffaf0'),p.x,p.y,p.z,{e:.45});}
   const vien=[];for(let i=0;i<=24;i++){const u=i/12-1;vien.push(at(dx+u*w,U(u),.003));}for(let i=23;i>0;i--){const u=i/12-1;vien.push(at(dx+u*w,Lw(u),.003));}vien.push(vien[0].clone());ong(dau,vien,k.lon?.0062:.0105,M('da',k.lon?'#dd8560':'#c96a4c'),{n:130,k:12});}
  else{const L=[];for(let i=0;i<=16;i++){const u=i/8-1;L.push(at(dx+u*w,U(u),.001));}ong(dau,L,t=>(k.lon?.0078:.0125)*Math.pow(s(PI*mix(.12,.88,t)),.5),M('nhat',k.lon?'#9c4a34':'#8a3528'),{n:50,k:12});}
  for(const d of[-1,1]){const x=dx+d*w*1.05,y=U(d);ong(dau,[at(x-d*.004,y+.034,.001),at(x+d*.014,y+.004,.003),at(x+d*.002,y-.026,.001)],t=>(k.lon?.0050:.0085)*s(PI*mix(.1,.9,t)),M('da',k.lon?'#e89a74':'#d98560'),{n:20,k:10});}}
 // ---- mũ phi công ----
 const mu=J.mu=nh(dau),ML=M('thuoc',C.mu),MD=M('thuoc',C.mudam),LN=M('long',C.len);const th=b=>{const q=(1-c(b))/2;return PI*mix(k.vanh?.[0]??.315,k.vanh?.[1]??.62,Math.pow(q,.8));};const md=(i,b,o)=>{const a=i*th(b),p=hp(V(s(a)*s(b),c(a),s(a)*c(b)));return p.multiplyScalar(1+o/.36).add(V(0,.01,0));};
 luoi(mu,(i,j)=>md(i,j*PI*2,.030+.006*s(i*PI)),60,110,ML,{kin:1});
 for(const b of[0,PI/3,-PI/3]){const L=[];for(let i=0;i<=20;i++)L.push(md(1-i/20,b,.033));for(let i=1;i<=20;i++)L.push(md(i/20,b+PI,.033));ong(mu,L,.0085,MD,{n:110,k:8});}
 cau(mu,.022,MD,0,md(0,0,.04).y,0,{n:20,n2:12,s:[1,.6,1]});
 {const L=[];ong(mu,Array.from({length:49},(_,i)=>md(1,i/48*PI*2,.040)),.034,LN,{n:140,k:16});for(let i=0;i<1700;i++){const b=g(PI*2),o=g(-1,1),p=md(1,b,.036);const n=V(p.x,0,p.z).normalize(),h=Math.sqrt(1-o*o*.9);L.push([p.x+n.x*(h*.034-.004),p.y+o*.036,p.z+n.z*(h*.034-.004),g(.008,.0145)]);}xu(mu,L,LN);}
 // cánh tai
 J.canh=[-1,1].map((d,i)=>{const a=md(.92,d*PI/2,.02),L=k.canh.dai*H.rx/.36*.92,W=k.canh.rong*H.rx/.36*.92,e=nh(mu,a.x,a.y,a.z+.0,[0,0,0]),f=nh(e);f.rotation.set(0,-d*(k.canh.quay??.28),d*(k.canh.goc+(D.canh?.[i]??0)));const P=[[-.05,.10],[L*.35,.155*W],[L*.8,.14*W],[L*1.02,.02],[L*.82,-.13*W],[L*.35,-.15*W],[-.05,-.10]].map(([x,y])=>[d*x,y]);tam(f,d>0?P:[...P].reverse(),.035,ML,0,0,0,{cong:1,vat:.022});tam(f,(d>0?P:[...P].reverse()).map(([x,y])=>[x*.93+d*.004,y*.86]),.03,LN,0,0,.018,{cong:1,vat:.02});const Q=[];for(let n=0;n<1300;n++){const u=g(-.03,L*.93),v=g(-1,1),w=.135*W*Math.pow(cl(1-Math.pow(Math.abs(u-L*.45)/(L*.56),3)),.5);if(w<.02)continue;Q.push([d*u,v*w*.95,.044+g(.012)*(1-v*v),g(.008,.015)]);}xu(f,Q,LN);
  // quai
  if(i===0||D.quai2){const t=nh(f,d*L*.86,-.08*W,.0);const gx=-(f.rotation.z);t.rotation.z=gx;ong(t,[[0,0,0],[d*.02,-.07,.01],[d*.005,-.16,.015]],.012,M('thuoc',C.nau),{n:20,k:10});vong(t,.02,.006,M('kim','#f0c04a'),d*.004,-.18,.015,{n:20});}return f;});
 // kính phi công trên trán
 {const b=.36*.36/H.rx*(k.kinhX??1),tt=k.kinhY??.60,KM=M('kim','#e0a63c'),rr=(k.kinhR??.088);for(const d of[-1,1]){const p=md(tt,d*b,k.kinhO??.045),q=md(tt,d*b,(k.kinhO??.045)+.075),n=q.sub(p).normalize(),e=nh(mu,p.x,p.y,p.z);e.quaternion.setFromUnitVectors(V(0,0,1),n.lerp(V(0,0,1),k.kinhN??.25).normalize());tru(e,rr*1.02,rr*1.16,.05,M('thuoc',C.nau),0,0,-.008,{r:[PI/2,0,0]});vong(e,rr,.017,KM,0,0,.02);cau(e,rr*.98,M('bong',C.kinh||'#8fe0e6'),0,0,.004,{s:[1,1,.40]});const x=dat(e,new THREE.TorusGeometry(rr*.62,.008,8,24,.9),M('sang','#ffffff'),0,0,.030,{r:[0,0,1.9],bong:false});}
  const p=md(tt,0,(k.kinhO??.045)+.005);goi(mu,.05,.03,.03,KM,p.x,p.y,p.z+.006);const L=[];for(let i=0;i<=40;i++){const a=mix(b*1.75,PI*2-b*1.75,i/40);L.push(md(mix(tt,.70,s(i/40*PI)),a,mix(k.kinhO??.045,.045,sm(0,.22,Math.min(i,40-i)/40))));}ong(mu,L,.016,M('thuoc',C.nau),{n:110,k:10});}
 // tóc
 {const T=M('toc',C.toc),f=(pts,r,r2=.004)=>ong(dau,pts,t=>mix(r,r2,Math.pow(t,1.5))*(t<.06?.7+5*t:1),T,{n:36,k:14}),yb=md(1,0,0).y,zb=md(1,0,0).z,Z=(x,y)=>z(x,y);
  if(k.toc==='vuot')for(const[x,x2,l,r]of[[-.04,-.17,.075,.050],[.0,-.085,.100,.056],[.05,.02,.095,.054],[.09,.12,.065,.044]])f([[x,yb+.03,zb-.02],[x+(x2-x)*.3,yb-.01,zb+.035],[x2,yb-l*.55,Z(x2,yb-l*.55)+.030],[x2-.018,yb-l,Z(x2-.018,yb-l)+.022]],r);
  if(k.toc==='xu')for(let i=0;i<9;i++){const u=i/8*2-1,x=u*H.rx*.62,l=.05+.03*((i*7)%3);f([[x*.8,yb+.03,zb-.02],[x,yb-.005,zb+.04-Math.abs(u)*.05],[x*1.25,yb-l*.4,zb+.055-Math.abs(u)*.07],[x*1.5+(i%2?.02:-.02),yb-l+.02,zb+.06-Math.abs(u)*.08]],.036);}
  if(k.toc==='roi'){const lo=(p,r,e)=>ong(dau,p.map(q=>V(...q)),(t,a)=>r*Math.pow(s(PI*mix(.20,1,Math.pow(t,.85))),.75)*(1+.05*c(a*3))*(t>.97?.6:1)+.001,T,{n:46,k:20});
   const zf=zb,yf=yb;
   // mái chẻ lệch: vồng qua viền mũ rồi đổ xuống trán
   for(const[x,u,h,r]of[[-.085,-.205,.120,.044],[-.060,-.140,.140,.046],[-.045,-.070,.120,.040],[.085,.215,.130,.046],[.060,.165,.150,.050],[.025,.110,.135,.050],[-.010,.045,.105,.046]]){const y=yf-h;lo([[x*.8,yf+.045,zf-.05],[x+(u-x)*.10,yf+.070,zf+.020],[x+(u-x)*.45,yf+.030,zf+.072-Math.abs(u)*.12],[x+(u-x)*.85,yf-h*.55,Z(u*.92,yf-h*.55)+.034],[u,y,Z(u,y)+.010]],r);}
   // vài lọn vểnh
   for(const[x,u,up,r]of[[-.075,-.165,.085,.030],[-.02,.03,.100,.032],[.05,.14,.085,.031]])lo([[x*.8,yf+.03,zf-.04],[x,yf+.055,zf+.015],[x+(u-x)*.5,yf+up,zf+.035],[u,yf+up*1.02,zf+.055]],r);
   for(const e of[-1,1]){const x=H.rx;lo([[e*x*.93,.085,.070],[e*(x+.022),.030,.085],[e*(x+.016),-.040,.100],[e*(x-.012),-.105,.125]],.036);lo([[e*x*.93,.060,.035],[e*(x+.026),.0,.045],[e*(x+.022),-.070,.060],[e*(x-.002),-.120,.080]],.034);}}
  if(k.toc==='nhum')for(const[x,r]of[[-.055,.046],[0,.054],[.055,.046]])f([[x*.6,yb+.02,zb-.01],[x,yb+.0,zb+.04],[x*1.9,yb+.03,zb+.085],[x*2.6,yb+.085,zb+.10]],r);
  if(k.toc!=='roi')for(const d of[-1,1])for(let i=0;i<2;i++){const y=H.ry*(-.02-i*.13),x=H.rx*.93;f([[d*x,y+.08,.10-i*.02],[d*(x+.018),y+.02,.125],[d*(x-.004),y-.045,.15]],.034);}}
 R.J=J;R.K=k;return R;}
// ---- cờ lê khổng lồ (dọc trục Y, dài l) ----
export function cole(l=1.1,m='#b9c3cf'){const g=nh(null),K=M('kim',m),W=l*.055;const P=[],r=l*.125;for(let i=0;i<=28;i++){const a=PI/2+.62+i/28*(2*PI-1.24);P.push([c(a)*r,s(a)*r]);}P.push([.28*r*1.6,.42*r],[.0,.05*r],[-.28*r*1.6,.42*r]);const D=tam(g,P,l*.05,K,0,l*.5,0,{vat:l*.012,r:[0,0,-.3]});tam(g,[[-W/2,-l*.42],[W/2,-l*.42],[W*.62,l*.42],[-W*.62,l*.42]],l*.03,K,0,0,0,{vat:l*.010});vong(g,l*.075,l*.032,K,0,-l*.47,0,{n:48});goi(g,W*1.5,l*.40,l*.085,M('caosu','#e8433a'),0,-.03*l,0,{e:.3});for(const y of[.19,-.25])vong(g,W*.8,l*.012,M('kim','#f0c04a'),0,y*l,0,{r:[PI/2,0,0],s:[1,.62,1],n:40});return g;}
// ---- ngỗng ----
export function ngong(o={}){const g=nh(null),W=M('long','#fbf8f0'),W2=M('long','#e9e3d4'),O=M('caosu','#ff8a1e');const th=nh(g,0,.36,0,[o.nga??-.12,0,0]);
 luoi(th,(i,j)=>{const a=i*PI,b=j*PI*2,zz=-c(a),q=s(a),duoi=sm(.1,1,-zz);return V(q*s(b)*.185*(1-.35*duoi),q*c(b)*.175*(1-.3*duoi)+.10*duoi*duoi+.02*zz,zz*.29);},60,60,W,{kin:1});
 for(const d of[-1,1]){const w=nh(th,d*.155,.045,-.01,[.18,d*.12,d*.14]);for(const[y,zz,l,r]of[[0,0,.21,.10],[-.035,-.07,.19,.075],[-.06,-.13,.16,.055]])cau(w,1,y?W2:W,0,y,zz,{s:[.038,r,l],r:[-.18,0,0]});}
 const nk=o.co??[[0,.07,.20],[0,.20,.30],[0,.36,.27],[0,.50,.30]];ong(th,nk,t=>mix(.088,.056,sm(0,.6,t)),W,{n:50,k:28});const e=nk.at(-1),h=nh(th,e[0],e[1]+.02,e[2]+.02,o.dau??[.12,0,0]);cau(h,.088,W,0,.01,.01,{s:[.92,.95,1.12]});
 const mo=o.mo??.05;cau(h,1,O,0,-.008,.125,{s:[.045,.026,.085],r:[.10,0,0]});cau(h,1,M('caosu','#e87412'),0,-.026-mo*.5,.112,{s:[.038,.014,.07],r:[.16+mo*3,0,0]});cau(h,.040,O,0,.012,.082,{s:[1.05,.85,.7]});
 for(const d of[-1,1]){cau(h,.021,M('bong','#15101a'),d*.062,.035,.055,{n:20,n2:14});cau(h,.006,M('sang','#fff'),d*.072,.045,.07,{n:10,n2:8,bong:false});ong(h,[[d*.035,.060,.092],[d*.064,.066,.070],[d*.088,.056,.035]],t=>.011*s(PI*mix(.12,.88,t)),M('long','#3a2a24'),{n:16,k:10});const q=nh(g,d*.085,0,.03,[0,d*.25,0]);ong(q,[[0,.24,0],[0,.12,.005],[0,.02,0]],.019,O,{n:16,k:12});tam(q,[[0,-.045],[-.085,.10],[-.03,.085],[0,.13],[.03,.085],[.085,.10]].map(([x,y])=>[x,-y]),.014,O,0,.012,0,{r:[-PI/2,0,0],vat:.008});}
 // khăn cổ
 if(o.khan!==0){const p=nk[1];vong(th,.088,.024,M('vai','#1f9a94'),0,p[1]-.035,p[2]-.005,{r:[PI/2+.35,0,0]});goi(th,.06,.05,.05,M('vai','#1f9a94'),.03,p[1]-.05,p[2]+.085);tam(th,[[0,0],[.05,-.09],[-.0,-.11]],.012,M('vai','#26b3ab'),.03,p[1]-.06,p[2]+.10,{vat:.006});}
 if(o.cam!==0){const t=nh(h,0,-.022,.185,[0,0,PI/2+(o.camx??.12)]);tru(t,.022,.026,.13,M('caosu','#e8433a'),0,.10,0,{n:20});cau(t,.026,M('caosu','#e8433a'),0,.165,0,{n:20,n2:12,s:[1,.5,1]});tru(t,.0075,.0075,.19,M('kim','#d5dbe4'),0,-.06,0,{n:14});goi(t,.022,.03,.006,M('kim','#d5dbe4'),0,-.155,0,{e:.4});}
 g.dau=h;return g;}
