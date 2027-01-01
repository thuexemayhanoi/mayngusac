// CHỤP: cộng dồn N lượt, mỗi lượt lệch đèn và lệch máy quay một chút nên bóng mềm, kẽ tối thật, mép mịn
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {V,PI,rnd} from './khoi.js';import {canh} from './canh.js';
const q=new URLSearchParams(location.search),W=+q.get('w')||540,H=+q.get('h')||675,N=+q.get('N')||10;
const r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setSize(W,H);document.body.append(r.domElement);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.toneMapping=THREE.NoToneMapping;
await document.fonts.load('800 100px "Comic Relief"').catch(()=>0);
const S=new THREE.Scene(),pm=new THREE.PMREMGenerator(r);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.55;
const c=canh[q.get('canh')||'A'](S),L=c.den??{},cam=new THREE.PerspectiveCamera(c.goc??26,W/H,.1,60);
const mk=(col,I,sz)=>{const d=new THREE.DirectionalLight(col,I);d.castShadow=true;d.shadow.mapSize.set(sz,sz);const k=c.khung??1.9;Object.assign(d.shadow.camera,{left:-k,right:k,top:k,bottom:-k,near:.1,far:16});d.shadow.bias=-.0006;d.shadow.normalBias=.012;d.shadow.radius=1.5;S.add(d,d.target);d.target.position.copy(c.tam??V(0,1,0));return d;};
const A=mk(L.nang??'#fff0d8',L.nangI??3.1,1024),B=mk(L.troi??'#fff4ea',L.troiI??1.55,1024),hemi=new THREE.HemisphereLight(L.tren??'#e6efff',L.duoi??'#ffc4a0',L.hemi??.48);S.add(hemi);const vien=new THREE.DirectionalLight(L.vien??'#ffe2c0',L.vienI??2.2);vien.position.set(...(L.vienD??[-2.5,2.6,-3]));S.add(vien);const mat=new THREE.DirectionalLight(L.mat??'#ffe6d2',L.matI??.55);mat.position.set(-1.2,.6,4);S.add(mat);
const o={type:THREE.HalfFloatType,colorSpace:THREE.LinearSRGBColorSpace},R1=new THREE.WebGLRenderTarget(W,H,{...o}),R2=new THREE.WebGLRenderTarget(W,H,{...o,depthBuffer:false});
const fs=new THREE.OrthographicCamera(-1,1,1,-1,0,1),pl=new THREE.PlaneGeometry(2,2),vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const add=new THREE.Mesh(pl,new THREE.ShaderMaterial({uniforms:{t:{value:R1.texture},k:{value:1/N}},vertexShader:vs,fragmentShader:'uniform sampler2D t;uniform float k;varying vec2 u;void main(){gl_FragColor=vec4(min(texture2D(t,u).rgb,vec3(6.))*k,1.);}',blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,blendEquation:THREE.AddEquation,depthTest:false,depthWrite:false,transparent:true}));
const out=new THREE.Mesh(pl,new THREE.ShaderMaterial({uniforms:{t:{value:R2.texture},e:{value:L.phoi??1}},vertexShader:vs,fragmentShader:`uniform sampler2D t;uniform float e;varying vec2 u;vec3 f(vec3 x){x*=e;vec3 a=x*(x*.22+.03)+.002;return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 x=texture2D(t,u).rgb*e*.78;float m=max(max(x.r,x.g),x.b);vec3 s=x*((m<.62?m:.62+(1.-exp(-(m-.62)/.42))*.38)/max(m,1e-4));s=mix(s,vec3(1.),smoothstep(1.4,5.,m)*.6);float g=dot(s,vec3(.3,.59,.11));s=max(mix(vec3(g),s,1.14),0.);s=pow(s,vec3(1./2.2));s=mix(s,s*s*(3.-2.*s),.34);vec2 d=u-.5;s*=1.-dot(d,d)*.42;gl_FragColor=vec4(s,1.);}`,depthTest:false,depthWrite:false}));
const pos=V(...c.may),nhin=V(...c.nhin);window.chup=async()=>{const R=rnd(3),t0=performance.now();r.setRenderTarget(R2);r.setClearColor(0,1);r.clear();const kd=V(...(L.nangD??[2.2,4.2,3.4])).normalize(),T=A.target.position;
 for(let i=0;i<N;i++){const h=b=>{let f=1,v=0,n=i+1;while(n){f/=b;v+=f*(n%b);n=Math.floor(n/b);}return v;};const a=h(2)*2*PI,e=Math.sqrt(h(3))*(L.mem??.14),u=V(1,0,-kd.x/kd.z).normalize(),w=u.clone().cross(kd);A.position.copy(T).addScaledVector(kd.clone().addScaledVector(u,Math.cos(a)*e).addScaledVector(w,Math.sin(a)*e).normalize(),7);
  const b=h(5)*2*PI,z=Math.sqrt(1-h(3)*.94);const q1=Math.sqrt(1-z*z);B.position.copy(T).add(V(Math.cos(b)*q1,z,Math.sin(b)*q1).multiplyScalar(7));
  const mo=c.mo??0,ra=Math.sqrt(h(7))*mo,ga=h(2)*2*PI;cam.position.copy(pos).add(V(Math.cos(ga)*ra,Math.sin(ga)*ra,0));cam.lookAt(nhin);cam.setViewOffset(W,H,h(2)-.5,h(3)-.5,W,H);
  r.setRenderTarget(R1);r.setClearColor(0,1);r.clear();r.render(S,cam);r.setRenderTarget(R2);r.autoClear=false;r.render(add,fs);r.autoClear=true;}
 r.setRenderTarget(null);r.render(out,fs);return[r.domElement.toDataURL('image/png'),performance.now()-t0];};window.xong=1;
