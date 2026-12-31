// BẢNG XEM TÀI SẢN: ?loai=vk|qu|nv|dc|...&ds=1,2,3 hoặc trang=0, mỗi trang 5×4 ô. Mỗi món tự co vừa ô.
import * as THREE from 'three';
import { createStudio } from './engine/studio.js';
import { bo, PI, V } from './kho/nen.js';
import { lay } from './kho/danhmuc.js';
const q = new URLSearchParams(location.search), S = await createStudio({ style: 'cel', kit: './', quality: q.get('q') || 'final' }), T = bo(S);
if (q.get('phim')) { await (await import('./thu/' + q.get('phim') + '.js')).phim(S); /* ?phim=demo */ } else if (q.get('mh')) { await (await import('./manhinh-xem.js')).xemMH(S, q); await S.ready(); window.render(0); window.READY = true; } else if (q.get('canh')) { // XEM CẢNH: ?canh=tp:qt,tp:cho,... — mỗi giây một cảnh, Thu Hà đứng giữa để so cỡ
  const { anh } = await import('./kho/anhsang.js'), { thuHa } = await import('./kho/nguoi.js'), ds = q.get('canh').split(','), K = {}, D = new Map(); for (const l of new Set(ds.map(x => x.split(':')[0]))) K[l] = await lay(S, l);
  const ha = q.get('ha') === '0' ? null : thuHa(S, q.get('bo') || 'chinh').root; if (ha) { S.scene.add(ha); ha.position.set(-.5, 0, .9); ha.rotation.y = .3; } window.DUR = ds.length;
  window.render = t => { const i = Math.min(ds.length - 1, Math.floor(t)), [l, k] = ds[i].split(':'); D.forEach((g, j) => { if (j !== i) { S.scene.remove(g); D.delete(j); } }); if (!D.has(i)) { const g = K[l][k].dung(); S.scene.add(g); D.set(i, g); } const g = D.get(i), m = g.may ?? { pos: [0, 1.5, 7.2], target: [0, 1.35, 0], fov: 44 }; g.dong?.(t); if (ha) { ha.visible = k !== 'nen'; ha.dong?.(t); } anh(S, g.gio, k === 'nen' ? { tam: [0, 0, 0], R: 18 } : {}); S.cam({ ...m, focus: 7, aper: 0 }); S.frame(); };
  await S.ready(); window.render(0); window.READY = true; } else {
const L = { sunDir: V(.5, .8, .75), sunColor: '#fff2dc', sunI: .92, hemiSky: '#dce8ff', hemiGround: '#b0a0b0', hemiI: .85, fillDir: V(-.6, .3, .9), fillColor: '#ffe0cc', fillI: .75, rimDir: V(-.5, .5, -1), rimColor: '#c8f4ff', rimI: 1.2, fog: { color: '#eaf2ff', near: 200, far: 900 }, zenith: '#cfe4ff', horizon: '#f4f8ff', glow: .1, exposure: 1 };
const loai = q.get('loai') || 'vk', C = +(q.get('cot') || 5), H = +(q.get('hang') || 4), tr = +(q.get('trang') || 0), kho = await lay(S, loai);
let ds = q.get('ds') ? q.get('ds').split(',') : Object.keys(kho).slice(tr * C * H, (tr + 1) * C * H); const O = 2.2, goc = q.get('goc') ? +q.get('goc') : -.42, A = [];
ds.forEach((k, i) => { const x = (i % C - (C - 1) / 2) * O, y = ((H - 1) / 2 - (i / C | 0)) * O; let m; try { m = kho[k].dung(); } catch (e) { console.error(k, e.stack); return; } const g = new THREE.Group(); g.add(m); g.rotation.set(+(q.get('ngang') || .16), kho[k].goc ?? goc, 0); S.scene.add(g); g.updateMatrixWorld(true); const b = new THREE.Box3(), t = new THREE.Box3(); (m.hop ?? m).traverseVisible(o => { if (o.isMesh && !o.userData.isOutline) { if (o.isInstancedMesh) o.computeBoundingBox(), t.copy(o.boundingBox).applyMatrix4(o.matrixWorld); else { o.geometry.boundingBox || o.geometry.computeBoundingBox(); t.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld); } b.union(t); } }); const c = b.getCenter(V()), s = b.getSize(V()), f = (O * .84) / Math.max(s.x, s.y * 1.06, .01); g.scale.setScalar(f); g.position.set(x - c.x * f, y - c.y * f + .08, -c.z * f); A.push([m, kho[k]]);
  const e = document.createElement('div'); e.className = 'nh'; e.textContent = kho[k].ten; const W = innerWidth, w = W / C; Object.assign(e.style, { left: (i % C) * w + 'px', width: w + 'px', top: ((i / C | 0) + 1) * innerHeight / H - 22 - (kho[k].ten.length > 26 ? 14 : 0) + 'px' }); document.body.append(e); });
S.scene.background = new THREE.Color(q.get('nen') || '#dfeaf8'); if (S.sky?.dome) S.sky.dome.visible = false;
window.DUR = 4; window.render = t => { S.light({ ...L, shadow: { center: V(0, 0, 0), radius: 7 } }); if (S.sky?.dome) S.sky.dome.visible = false; for (const [m, k] of A) m.ky ? m.dong(m.ky * +(q.get('pha') || .4)) : k.dong?.(m, t); const d = 13; S.cam({ pos: [0, 0, d], target: [0, 0, 0], fov: 2 * Math.atan(H * O / 2 / d) * 180 / PI, focus: d, aper: 0 }); S.frame(); };
await S.ready(); window.render(0); window.READY = true;

}
