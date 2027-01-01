// KHỐI CƠ BẢN cho Otto: vải phồng, da, len xù, ống đổi bán kính
import * as THREE from 'three';
export const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),PI=Math.PI,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x);},mix=(a,b,t)=>a+(b-a)*t;
export const rnd=s=>{let r=(s*7919+17)%2147483646+1;for(let i=0;i<5;i++)r=r*16807%2147483647;return(a=1,b)=>{r=r*16807%2147483647;const k=r/2147483647;return b==null?k*a:a+(b-a)*k;};};
function veVai(kieu,k=256){const c=document.createElement('canvas');c.width=c.height=k;const x=c.getContext('2d'),R=rnd(kieu.length*31+5);x.fillStyle='#808080';x.fillRect(0,0,k,k);
  if(kieu==='vai'){for(let i=0;i<k;i+=4)for(let j=0;j<k;j+=4){const d=((i+j)/4)%3;x.fillStyle=`rgb(${[150,110,125][d]+R(18)|0},0,0)`.replace(/rgb\((\d+),0,0\)/,(_,a)=>`rgb(${a},${a},${a})`);x.fillRect(i,j,3,3);}}
  else for(let i=0;i<2600;i++){const a=95+R(70)|0;x.fillStyle=`rgba(${a},${a},${a},.5)`;x.beginPath();x.arc(R(k),R(k),R(1,5),0,7);x.fill();}
  const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=1000;return t;}
export const Q={v:1};const sg=(n,m=6)=>Math.max(m,Math.round(n*Q.v));const GG=new Map(),geo=(k,f)=>{k+='|'+Q.v;let g=GG.get(k);if(!g)GG.set(k,g=f());return g;};
const Tx={},tx=(k,a,b)=>{const q=k+a+b;if(!Tx[q]){Tx[q]=veVai(k);Tx[q].repeat.set(a,b);}return Tx[q];};
const MT={};
export const M=(l,c,o={})=>{const k=l+c+JSON.stringify(o);if(MT[k])return MT[k];const col=new THREE.Color(c),e={color:col,envMapIntensity:.35,...o};
  const m={vai:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.9,sheen:.6,sheenRoughness:.6,sheenColor:col.clone().lerp(new THREE.Color('#fff'),.35),bumpMap:tx('min',2,2),bumpScale:.8}),
    da:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.52,sheen:.35,sheenRoughness:.5,sheenColor:new THREE.Color('#ff8a6a'),clearcoat:.08,clearcoatRoughness:.5,emissive:new THREE.Color('#7a1e0c'),emissiveIntensity:.10}),
    thuoc:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.55,bumpMap:tx('thuoc',5,5),bumpScale:.7,clearcoat:.15,clearcoatRoughness:.45}),
    caosu:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.32,clearcoat:.55,clearcoatRoughness:.22,envMapIntensity:.6}),
    bong:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.12,clearcoat:1,clearcoatRoughness:.04,envMapIntensity:.9}),
    kim:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.30,metalness:.72,envMapIntensity:2.2}),
    toc:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.5,sheen:.3,sheenRoughness:.4,sheenColor:col.clone().lerp(new THREE.Color('#ffb070'),.5),clearcoat:.12,clearcoatRoughness:.5}),
    long:()=>new THREE.MeshPhysicalMaterial({...e,roughness:1,sheen:.8,sheenRoughness:.9,sheenColor:new THREE.Color('#fff')}),
    nhat:()=>new THREE.MeshStandardMaterial({...e,roughness:.8}),
    la:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.62,sheen:.4,sheenRoughness:.5,sheenColor:new THREE.Color('#e8ff9a')}),
    gom:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.6,clearcoat:.25,clearcoatRoughness:.35}),
    go:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.68,bumpMap:tx('thuoc',1,6),bumpScale:.9,clearcoat:.12,clearcoatRoughness:.5}),
    kinh:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.06,clearcoat:1,clearcoatRoughness:.03,envMapIntensity:1.4,transparent:true,opacity:.30,depthWrite:false}),
    nuoc:()=>new THREE.MeshPhysicalMaterial({...e,roughness:.08,clearcoat:1,clearcoatRoughness:.05,envMapIntensity:1.1,transparent:true,opacity:.86}),
    sang:()=>new THREE.MeshBasicMaterial({color:col})}[l]();return MT[k]=m;};
export const nh=(p,x=0,y=0,z=0,r)=>{const g=new THREE.Group();g.position.set(x,y,z);if(r)g.rotation.set(...r);p&&p.add(g);return g;};
export const dat=(p,g,m,x=0,y=0,z=0,o={})=>{const q=new THREE.Mesh(g,m);q.position.set(x,y,z);if(o.r)q.rotation.set(...o.r);if(o.s)Array.isArray(o.s)?q.scale.set(...o.s):q.scale.setScalar(o.s);q.castShadow=o.bong??true;q.receiveShadow=o.nhan??true;p&&p.add(q);return q;};
export const cau=(p,r,m,x,y,z,o={})=>dat(p,geo('c'+r+','+(o.n??(r>.25?40:r>.06?26:14))+','+(o.nua??PI),()=>{const n=o.n??(r>.25?40:r>.06?26:14);return new THREE.SphereGeometry(r,sg(n,8),sg(o.n2??n*.7,6),0,PI*2,0,o.nua??PI);}),m,x,y,z,o);
export const nang=(p,r,l,m,x,y,z,o={})=>dat(p,geo('n'+r+','+l,()=>new THREE.CapsuleGeometry(r,l,sg(8,4),sg(20,8))),m,x,y,z,o);
export const tru=(p,a,b,h,m,x,y,z,o={})=>dat(p,geo('t'+[a,b,h,o.n,!!o.ho],()=>new THREE.CylinderGeometry(a,b,h,o.canh??sg(o.n??(Math.max(a,b)>.12?36:18),8),1,!!o.ho)),m,x,y,z,o);
export const vong=(p,R,t,m,x,y,z,o={})=>dat(p,geo('v'+[R,t,o.n,o.cung],()=>new THREE.TorusGeometry(R,t,sg(t>.03?14:9,5),sg(o.n??(R>.2?52:R>.06?34:20),8),o.cung??PI*2)),m,x,y,z,o);
// hộp bo tròn mềm (siêu elip)
export const goi=(p,w,h,d,m,x,y,z,o={})=>{const e=o.e??.35,g=geo('g'+[w,h,d,e],()=>{const q=Math.max(w,h,d),g=new THREE.SphereGeometry(1,sg(q>.5?44:q>.12?32:20,10),sg(q>.5?28:q>.12?20:12,8)),a=g.attributes.position;for(let i=0;i<a.count;i++){const f=v=>Math.sign(v)*Math.pow(Math.abs(v),e);let X=a.getX(i),Y=a.getY(i),Z=a.getZ(i);const c=Math.hypot(X,Z)||1e-6,cy=Math.pow(c,e);a.setXYZ(i,cy*f(X/c)*w/2,f(Y)*h/2,cy*f(Z/c)*d/2);}g.computeVertexNormals();return g;});return dat(p,g,m,x,y,z,o);};
// ống theo đường cong, bán kính r(t,goc)
export const ong=(p,pts,r,m,o={})=>{const C=new THREE.CatmullRomCurve3(pts.map(q=>q.isVector3?q:V(...q)),false,'centripetal'),n=sg(o.n??Math.min(70,pts.length*9),4),k=sg(o.k??16,5),F=C.computeFrenetFrames(n,false),P=[],U=[],I=[];const f=typeof r==='function'?r:()=>r;
  for(let i=0;i<=n;i++){const t=i/n,c=C.getPointAt(t),N=F.normals[i],B=F.binormals[i];for(let j=0;j<=k;j++){const a=j/k*PI*2,R=f(t,a),s=Math.sin(a),q=Math.cos(a);P.push(c.x+R*(q*N.x+s*B.x),c.y+R*(q*N.y+s*B.y),c.z+R*(q*N.z+s*B.z));U.push(j/k*(o.u??1),t*(o.v??1));}}
  for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;I.push(a,a+1,b,b,a+1,b+1);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();noi(g,n,k);const q=dat(p,g,o.hai?doi(m):m);q.C=C;return q;};
const noi=(g,n,k)=>{const N=g.attributes.normal;for(let i=0;i<=n;i++){const a=i*(k+1),b=a+k,v=V(N.getX(a)+N.getX(b),N.getY(a)+N.getY(b),N.getZ(a)+N.getZ(b)).normalize();N.setXYZ(a,v.x,v.y,v.z);N.setXYZ(b,v.x,v.y,v.z);}};
export const doi=m=>{const k='_2'+m.uuid;return MT[k]??=Object.assign(m.clone(),{side:2});};
// mặt phủ lưới (u,v)->V
export const luoi=(p,f,n,k,m,o={})=>{n=sg(n,2);k=sg(k,2);const P=[],U=[],I=[],C=[];for(let i=0;i<=n;i++)for(let j=0;j<=k;j++){const q=f(i/n,j/k);P.push(q.x,q.y,q.z);U.push(j/k*(o.u??1),i/n*(o.v??1));if(o.mau){const c=o.mau(q,i/n,j/k);C.push(c.r,c.g,c.b);}}
  for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;I.push(a,b,a+1,b,b+1,a+1);}if(o.dao)for(let i=0;i<I.length;i+=3)[I[i],I[i+1]]=[I[i+1],I[i]];
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));if(C.length)g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));g.setIndex(I);g.computeVertexNormals();if(o.kin)noi(g,n,k);return dat(p,g,o.hai?doi(m):m,0,0,0,o);};
// len xù: nhiều cục nhỏ rải theo L=[[x,y,z,r]]
export const xu=(p,L,m)=>{const g=geo('ico',()=>new THREE.IcosahedronGeometry(1,Q.v>.8?2:1)),q=new THREE.InstancedMesh(g,m,L.length),D=new THREE.Object3D();L.forEach(([x,y,z,r],i)=>{D.position.set(x,y,z);D.scale.setScalar(r);D.rotation.set(i,i*2,i*3);D.updateMatrix();q.setMatrixAt(i,D.matrix);});q.castShadow=q.receiveShadow=true;q.frustumCulled=false;p.add(q);return q;};
export const tam=(p,pts,d,m,x,y,z,o={})=>{const s=new THREE.Shape();if(o.cong){const P=pts.map(q=>new THREE.Vector2(...q));s.moveTo((P.at(-1).x+P[0].x)/2,(P.at(-1).y+P[0].y)/2);P.forEach((q,i)=>{const n=P[(i+1)%P.length];s.quadraticCurveTo(q.x,q.y,(q.x+n.x)/2,(q.y+n.y)/2);});}else s.setFromPoints(pts.map(q=>new THREE.Vector2(...q)));const v=o.vat??.02,g=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:v,bevelThickness:v,bevelSegments:o.bac??3,curveSegments:sg(14,5)});g.translate(0,0,-d/2);return dat(p,g,m,x,y,z,o);};
export const chu=(t,w,h,o={})=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');if(o.nen){x.fillStyle=o.nen;x.fillRect(0,0,w,h);}o.ve?.(x,w,h);x.fillStyle=o.mau??'#fff';x.font=o.font??`800 ${h*.6}px sans-serif`;x.textAlign='center';x.textBaseline='middle';[].concat(t).forEach((s,i,A)=>x.fillText(s,w/2,h*(A.length>1?(i+.75)/(A.length+.5):.54)));const q=new THREE.CanvasTexture(c);q.colorSpace=THREE.SRGBColorSpace;q.anisotropy=8;return q;};
