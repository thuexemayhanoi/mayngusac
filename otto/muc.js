// DANH MỤC: loại -> {mã: hàm dựng}
import {DP,lam,qua} from './dan.js';
import {LC,gulp} from './linh.js';
import {NGOAI,TOANCANH} from './noi1.js';
import {VAT} from './vat.js';
import {CUU} from './cuu.js';
import {FX} from './hieu.js';
import {DT,GU,NM,dung} from './dien.js';
import {TRONG} from './noi2.js';
import * as THREE from 'three';
const M={linh:()=>LC,dan:()=>({...Object.fromEntries(Object.keys(DP).map(k=>[k,()=>lam(k)]))}),qua:()=>Object.fromEntries(Array.from({length:24},(_,i)=>['dan'+String(i+1).padStart(2,'0'),()=>qua(i)]))};
M.ngoai=()=>NGOAI;M.trong=()=>TRONG;M.vat=()=>VAT;M.cuu=()=>CUU;M.fx=()=>Object.fromEntries(Object.entries(FX).map(([k,f])=>[k,()=>f().cap(FXT[k]??.9)]));
const pha=t=>()=>Object.fromEntries(Object.entries(FX).map(([k,f])=>[k,()=>f().cap(t)]));M.fx1=pha(.35);M.fx2=pha(1.3);M.fx3=pha(2.05);
const FXT={};
const dt_=(L,mk,p)=>()=>Object.fromEntries(Object.keys(L).map(k=>[k,()=>{const A=dung(mk(),k);return A.cap(A.chu*p);}])),O_=()=>lam('otto'),G_=()=>gulp({});for(const p of[0,12,25,37,50,62,75,87])M['dt'+p]=dt_(DT,O_,p/100),M['gu'+p]=dt_(GU,G_,p/100);M.dt=()=>Object.fromEntries(Object.keys(DT).map(k=>[k,()=>{const A=dung(O_(),k);return A.cap(A.chu*(PD[k]??.25));}]));M.gu=()=>Object.fromEntries(Object.keys(GU).map(k=>[k,()=>{const A=dung(G_(),k);return A.cap(A.chu*(PD[k]??.5));}]));M.nm=()=>Object.fromEntries(Object.keys(NM).map(k=>[k,()=>{const R=lam('otto');R.net(...NM[k]);R.dang({});R.traverse(o=>o.userData.boqua=1);R.J.dau.traverse(o=>o.userData.boqua=0);return R;}]));const PD={dt05:.5,dt06:.8,dt02:.12,dt03:.05,dt08:.5,dt11:.25,dt19:.6,dt24:.5,dt27:.5,dt32:.58,dt34:.5,dt35:.7,dt36:.0,dt37:.5,dt38:.7,dt40:.4,dt42:.5,dt33:.08,dt17:.45,gu04:.52,gu05:.12};M.toan=()=>TOANCANH;M.noi=()=>({...NGOAI,...TRONG});
M.nv=()=>{const A=M.dan(),{zip,zap,...B}=A;return {otto:B.otto,gulp:LC.gulp,...B,...LC,...M.qua()};};
M.ct1=()=>Object.fromEntries(Object.keys(DT).slice(0,24).map(k=>[k,()=>dung(O_(),k)]));M.ct2=()=>Object.fromEntries(Object.keys(DT).slice(24).map(k=>[k,()=>dung(O_(),k)]));M.ct3=()=>({...Object.fromEntries(Object.keys(GU).map(k=>[k,()=>dung(G_(),k)])),...Object.fromEntries(Object.keys(NM).map(k=>[k,()=>{const R=M.nm()[k]();return{W:R,chu:3,cap:t=>{R.J.dau.rotation.set(0,.28*Math.sin(t*2.1),.05*Math.sin(t*4.2));return R;}};}]))});const fx_=(a,b)=>()=>Object.fromEntries(Object.keys(FX).sort().slice(a,b).map(k=>[k,()=>{const g=FX[k]();return{W:g,chu:2.4,cap:t=>g.cap(t+.4)};}]));M.ct4=fx_(0,28);M.ct5=fx_(28,52);
M.dien=()=>({...M.dt(),...M.gu(),...M.nm()});
export const them=(k,f)=>M[k]=f;export const muc=k=>M[k]();
