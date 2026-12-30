// node plain.mjs in.glb out.glb: the same model with its numbers written out in full again, for tools that can't read them squeezed
import fs from 'fs'; import { MeshoptDecoder as D } from '../game/lib/meshopt.js';
const [src, out] = process.argv.slice(2), b = fs.readFileSync(src), n = b.readUInt32LE(12), J = JSON.parse(b.subarray(20, 20 + n)), bin = b.subarray(28 + n), parts = []; let at = 0;
for (const v of J.bufferViews) {
  const e = v.extensions?.EXT_meshopt_compression, o = (e || v).byteOffset || 0, from = new Uint8Array(bin.subarray(o, o + (e || v).byteLength)); let d = from;
  if (e) { d = new Uint8Array(e.count * e.byteStride); D.decodeGltfBuffer(d, e.count, e.byteStride, from, e.mode, e.filter); delete v.extensions; }
  v.buffer = 0; v.byteOffset = at; v.byteLength = d.length; const pad = Buffer.alloc((d.length + 3) & ~3); pad.set(d); parts.push(pad); at += pad.length;
}
J.buffers = [{ byteLength: at }]; for (const k of ['extensionsUsed', 'extensionsRequired']) if (J[k]) J[k] = J[k].filter(x => x !== 'EXT_meshopt_compression');
let j = Buffer.from(JSON.stringify(J)); j = Buffer.concat([j, Buffer.alloc((4 - j.length % 4) % 4, 32)]); const head = Buffer.alloc(20), mid = Buffer.alloc(8);
head.write('glTF', 0); head.writeUInt32LE(2, 4); head.writeUInt32LE(28 + j.length + at, 8); head.writeUInt32LE(j.length, 12); head.write('JSON', 16); mid.writeUInt32LE(at, 0); mid.write('BIN\0', 4); fs.writeFileSync(out, Buffer.concat([head, j, mid, ...parts]));
