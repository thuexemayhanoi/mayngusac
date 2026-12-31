// DANH MỤC: gọi lay(S, loại) → { mã: { ten, dung(), dong?(m,t) } }
import { bo } from './nen.js';
export async function lay(S, loai) { const T = bo(S), ten = await (await fetch('./kho/ten.json')).json(), O = {};
  if (loai === 'vk') { const { VK } = await import('./vukhi.js'); for (const n in VK) O[n] = { ten: n + ' ' + ten.vk[n], dung: () => VK[n](T), goc: { 5: .75, 42: -.3, 50: .7 }[n] }; }
  else if (loai === 'dt') { const K = await (await import('./dongtac.js')).mauDT(S); for (const n in K) O[n] = { ten: ten.dt[n] || n, dung: K[n], goc: .35, dong: (g, t) => g.dong?.(t) }; }
  else { const m = await import('./' + ({ qu: 'quai', nv: 'nguoi', dc: 'daocu', tp: 'thanhpho', cn: 'thanhpho', hu: 'hieuung' })[loai] + '.js'); const K = m[loai.toUpperCase()]; for (const n in K) O[n] = { ten: ten[loai]?.[n] || n, dung: () => K[n](T, S), dong: (g, t) => g.dong?.(t) }; }
  return O; }
