function orthogonalityView() {
  shell('diagrams', `<div class="diagram-grid">
    <section class="diagram-card wide"><h2>哪一點是垂足？</h2>
    <div class="vector-lab"><svg viewBox="0 0 460 340" role="img" aria-label="直線、給定點與垂直投影">
      <path d="M35 252 L445 115.333" stroke="#697f76" stroke-width="2"/>
      <path id="orth-vector" fill="none" stroke="#173849" stroke-width="3"/>
      <path id="orth-residual" fill="none" stroke="#147b6f" stroke-dasharray="5 4" stroke-width="3"/>
      <circle cx="100" cy="230.333" r="4" fill="#173849"/><text x="84" y="249">O</text>
      <circle id="orth-v" r="5" fill="#173849"/><circle id="orth-p" r="5" fill="#147b6f"/>
      <text id="orth-v-label">v</text><text id="orth-p-label">p</text>
      <text x="350" y="167" fill="#52685f">y = x/3</text></svg>
    <div><label for="orth-y">點 v 的縱座標</label>
      <input type="range" id="orth-y" min="-2" max="4" step="1" value="4">
      <div class="status-box" id="orth-result" aria-live="polite"></div>
      <p>實線連到給定點 v，虛線連到垂足 p。移動 v 時，虛線仍垂直於直線。</p></div></div>
      <p class="diagram-source"><a href="${BASE}/pages/16">原例與計算 · PDF p. 16</a></p></section>
    <section class="diagram-card wide"><h2>同一矩陣，兩組正交補</h2>
      <div class="decision-row"><b>輸入空間 ℝⁿ</b>A 的每一列與 x 做內積 → 各項為零 → x ∈ N(A)＝R(Aᵀ)⊥</div>
      <div class="decision-row"><b>輸出空間 ℝᵐ</b>A 的每一欄與 z 做內積 → 各項為零 → z ∈ N(Aᵀ)＝R(A)⊥</div>
      <p class="diagram-source"><a href="${BASE}/pages/30">證明 · PDF p. 30</a> · <a href="${BASE}/pages/32">二維算例 · PDF p. 32</a></p></section></div>`);
  const el = id => document.getElementById('orth-' + id);
  const slider = el('y');
  function update() {
    const y = Number(slider.value);
    const t = (3 + y) / 10;
    const origin = [100, 230 + 1 / 3];
    const point = [135, origin[1] - 35 * y];
    const foot = [100 + 105 * t, origin[1] - 35 * t];
    el('vector').setAttribute('d', 'M' + origin + 'L' + point);
    el('residual').setAttribute('d', 'M' + point + 'L' + foot);
    for (const [id, [x, cy], dy] of [['v', point, -10], ['p', foot, 18]]) {
      el(id).setAttribute('cx', x);
      el(id).setAttribute('cy', cy);
      el(id + '-label').setAttribute('x', x + 7);
      el(id + '-label').setAttribute('y', cy + dy);
    }
    el('result').textContent = `v＝(1, ${y})，方向 w＝(3, 1)。倍率為 (3＋(${y}))/10＝${t}，因此垂足 p＝(${(3*t).toFixed(1)}, ${t})。`;
  }
  slider.addEventListener('input', update);
  update();
}
