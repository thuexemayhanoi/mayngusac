// ÁNH SÁNG THEO GIỜ: anh(S, gio, {tam:[x,y,z], R}) gọi trong mỗi khung. gio lấy từ canh.gio.
import { V } from './nen.js';
const C = {
  sang: { d: [.55, .85, .7], s: '#fff0d4', i: .95, h: '#dcecff', g: '#c0b0a0', hi: .85, f: '#cfe4f8', n: 26, x: 95 },
  trua: { d: [.3, 1, .6], s: '#fffaf0', i: 1.02, h: '#e4f2ff', g: '#b8b4a8', hi: .9, f: '#d8ecfa', n: 30, x: 110 },
  chieu: { d: [-.45, .62, .85], s: '#ffc08a', i: 1.0, h: '#e8c0d8', g: '#a07a90', hi: .8, f: '#f0a890', n: 22, x: 85 },
  dem: { d: [.4, .8, .7], s: '#fff0e0', i: .95, h: '#b0b4ec', g: '#9080b0', hi: .85, f: '#34408c', n: 16, x: 70 },
  bao: { d: [.3, .9, .6], s: '#dce4f4', i: .7, h: '#a0acc4', g: '#707488', hi: .75, f: '#7a869c', n: 14, x: 60 },
  bang: { d: [.4, .9, .6], s: '#ffffff', i: .9, h: '#dcf0ff', g: '#b8d0e8', hi: .85, f: '#dcf0fc', n: 20, x: 80 },
  lua: { d: [.3, .5, .8], s: '#ffb070', i: .95, h: '#e88a6a', g: '#a03a2a', hi: .8, f: '#a8402a', n: 16, x: 70 },
  vutru: { d: [.7, .6, .6], s: '#f0f0ff', i: 1.0, h: '#8a8ae0', g: '#6a50a8', hi: .7, f: '#1f1a58', n: 60, x: 300 },
  xam: { d: [.4, .9, .7], s: '#ffffff', i: .8, h: '#d8d8e0', g: '#a0a0a8', hi: .85, f: '#c0c0c8', n: 22, x: 80 },
  mo: { d: [.5, .8, .7], s: '#fff0e0', i: .92, h: '#f0d8ff', g: '#d8b0c8', hi: .9, f: '#f4c8ec', n: 22, x: 85 },
  hang: { d: [.4, .9, .6], s: '#ffe8c0', i: .7, h: '#a090e0', g: '#5a4888', hi: .75, f: '#4a4078', n: 12, x: 40 },
  nuoc: { d: [.1, 1, .5], s: '#d8f4ff', i: .85, h: '#8ad0f4', g: '#508ab0', hi: .85, f: '#2f8ac4', n: 8, x: 34 },
  nha: { d: [.45, .8, .9], s: '#fff0d8', i: .9, h: '#fff0e0', g: '#c8a890', hi: .85, f: '#f8e8d8', n: 40, x: 160 },
};
export const GIO = Object.keys(C);
export function anh(S, gio = 'sang', o = {}) { const k = C[gio] || C.sang; S.light({ sunDir: V(...k.d), sunColor: k.s, sunI: k.i, hemiSky: k.h, hemiGround: k.g, hemiI: k.hi, fillDir: V(-.6, .3, .9), fillColor: k.g, fillI: .55, rimDir: V(-.5, .6, -1), rimColor: k.h, rimI: 1.1, fog: { color: k.f, near: k.n, far: k.x }, zenith: k.h, horizon: k.f, glow: .1, exposure: 1, shadow: { center: V(...(o.tam ?? [0, 0, -1])), radius: o.R ?? 9 } }); if (S.sky?.dome) S.sky.dome.visible = false; }
