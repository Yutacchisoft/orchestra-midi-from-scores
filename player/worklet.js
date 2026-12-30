// 音を出す係。作り置き（約8秒分）を順に鳴らす
class Out extends AudioWorkletProcessor {
  constructor() {
    super(); this.q = []; this.i = 0; this.gen = -1; this.on = false; this.g = 0; this.asked = 0; this.tick = 0; this.wait = true; this.max = Math.ceil(8 * sampleRate / 2048); this.starved = 0;
    this.port.onmessage = e => {
      const m = e.data;
      if (m.port) { this.w = m.port; this.w.onmessage = x => this.got(x.data); }
      if (m.on !== undefined) this.on = m.on;
      if (m.flush !== undefined && m.flush != this.gen) { this.q = []; this.i = 0; this.gen = m.flush; this.asked = 0; this.ok = this.early == m.flush; this.wait = true; if (this.ok) this.ask(); }
    };
  }
  got(m) {
    if (m.go && m.gen > this.gen) { this.early = m.gen; return; } // 「準備できた」が「曲を替える」より先に届くことがある
    if (m.gen != this.gen) return; if (m.go) { this.early = m.gen; if (!this.ok) { this.ok = true; this.ask(); } return; } --this.asked; this.q.push(m); this.ended = m.end; this.ask(); }
  ask() { const n = this.max - this.q.length - this.asked; if (this.ok && n > 0) { this.asked += n; this.w.postMessage({ gen: this.gen, n }); } }
  process(_, o) {
    const L = o[0][0], R = o[0][1] || L;
    if (this.wait && (this.q.length >= Math.min(8, this.max) || (this.q.length && this.q[this.q.length - 1].end))) this.wait = false; // 少したまってから鳴らし始める
    for (let k = 0; k < L.length; ++k) {
      const c = this.wait ? null : this.q[0], want = this.on && c ? 1 : 0;
      this.g += Math.max(-0.004, Math.min(0.004, want - this.g)); // 止める・始めるときのプツッという音を防ぐ
      if (!c || this.g <= 0) { L[k] = R[k] = 0; if (!c) this.g = 0; continue; }
      L[k] = c.L[this.i] * this.g; R[k] = c.R[this.i] * this.g;
      if (++this.i == c.L.length) { this.i = 0; this.q.shift(); if (c.end) { this.port.postMessage({ gen: this.gen, end: true }); this.wait = true; } else if (!this.q.length) { ++this.starved; this.wait = true; } this.ask(); }
    }
    if (++this.tick % 40 == 0 && this.q[0]) this.port.postMessage({ gen: this.gen, t: this.q[0].t + this.i / sampleRate, starved: this.starved });
    return true;
  }
}
registerProcessor('out', Out);
