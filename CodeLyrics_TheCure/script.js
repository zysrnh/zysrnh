const DEFAULT_LYRICS = [
  {
    t: 0.8,
    end: 5.8,
    text: "It's not enough",
    code: "async function theCure(you) {",
    words: [
      { w: "async ", t: 0.8, end: 1.3 },
      { w: "function ", t: 1.3, end: 2.0 },
      { w: "theCure(", t: 2.0, end: 3.4 },
      { w: "you", t: 3.4, end: 4.4 },
      { w: ") {", t: 4.4, end: 5.8 }
    ]
  },
  {
    t: 6.8,
    end: 11.2,
    text: "All because my head is full of poison",
    code: "  const head = fullOf(\"poison\");",
    words: [
      { w: "  const ", t: 6.8, end: 7.5 },
      { w: "head ", t: 7.5, end: 8.2 },
      { w: "= ", t: 8.2, end: 8.5 },
      { w: "fullOf(", t: 8.5, end: 9.4 },
      { w: "\"poison\"", t: 9.4, end: 10.7 },
      { w: ");", t: 10.7, end: 11.2 }
    ]
  },
  {
    t: 11.3,
    end: 14.3,
    text: "And my heart is full of doubt",
    code: "  let heart = fullOf(\"doubt\");",
    words: [
      { w: "  let ", t: 11.3, end: 11.8 },
      { w: "heart ", t: 11.8, end: 12.4 },
      { w: "= ", t: 12.4, end: 12.7 },
      { w: "fullOf(", t: 12.7, end: 13.4 },
      { w: "\"doubt\"", t: 13.4, end: 14.0 },
      { w: ");", t: 14.0, end: 14.3 }
    ]
  },
  {
    t: 14.4,
    end: 17.5,
    text: "I got toxins in my bloodstream",
    code: "  toxins.in(my.bloodstream);",
    words: [
      { w: "  toxins", t: 14.4, end: 15.2 },
      { w: ".in(", t: 15.2, end: 15.7 },
      { w: "my.", t: 15.7, end: 16.3 },
      { w: "bloodstream", t: 16.3, end: 17.2 },
      { w: ");", t: 17.2, end: 17.5 }
    ]
  },
  {
    t: 17.6,
    end: 20.8,
    text: "You tried so hard to suck out",
    code: "  await you.tryHard(\"suckOut\");",
    words: [
      { w: "  await ", t: 17.6, end: 18.2 },
      { w: "you.", t: 18.2, end: 18.8 },
      { w: "tryHard(", t: 18.8, end: 19.6 },
      { w: "\"suckOut\"", t: 19.6, end: 20.5 },
      { w: ");", t: 20.5, end: 20.8 }
    ]
  },
  {
    t: 20.9,
    end: 24.0,
    text: "And it feels like medication",
    code: "  // feels like medication",
    words: [
      { w: "  // ", t: 20.9, end: 21.4 },
      { w: "feels ", t: 21.4, end: 22.1 },
      { w: "like ", t: 22.1, end: 22.7 },
      { w: "medication", t: 22.7, end: 24.0 }
    ]
  },
  {
    t: 24.1,
    end: 27.3,
    text: "And it's good for me, I'm sure",
    code: "  if (goodFor(\"me\")) sure = true;",
    words: [
      { w: "  if ", t: 24.1, end: 24.6 },
      { w: "(goodFor(", t: 24.6, end: 25.4 },
      { w: "\"me\"", t: 25.4, end: 26.0 },
      { w: ")) ", t: 26.0, end: 26.3 },
      { w: "sure = true;", t: 26.3, end: 27.3 }
    ]
  },
  {
    t: 27.4,
    end: 31.8,
    text: "But it don't matter how your love feels anymore",
    code: "  // don't matter how love feels anymore",
    words: [
      { w: "  // ", t: 27.4, end: 27.9 },
      { w: "don't matter ", t: 27.9, end: 29.0 },
      { w: "how love ", t: 29.0, end: 30.2 },
      { w: "feels anymore", t: 30.2, end: 31.8 }
    ]
  },
  {
    t: 32.0,
    end: 34.8,
    text: "It'll never be the cure",
    code: "  return never(\"the cure\");",
    words: [
      { w: "  return ", t: 32.0, end: 32.7 },
      { w: "never(", t: 32.7, end: 33.4 },
      { w: "\"the cure\"", t: 33.4, end: 34.4 },
      { w: ");", t: 34.4, end: 34.8 }
    ]
  },
  {
    t: 34.9,
    end: 36.2,
    text: "",
    code: "}",
    words: [
      { w: "}", t: 34.9, end: 35.8 }
    ]
  }
];

let LYRICS = DEFAULT_LYRICS;

const media = document.getElementById('mediaPlayer');
const stage = document.getElementById('stage');
const cameraRig = document.getElementById('cameraRig');
const codeLinesEl = document.getElementById('codeLines');
const lyricCaptionEl = document.getElementById('lyricCaption');
const hudEl = document.getElementById('hud');
const btnPlay = document.getElementById('btnPlay');
const btnReset = document.getElementById('btnReset');
const btnOffsetMinus = document.getElementById('btnOffsetMinus');
const btnOffsetPlus = document.getElementById('btnOffsetPlus');
const offsetBadge = document.getElementById('offsetBadge');
const btnSyncMode = document.getElementById('btnSyncMode');
const btnDownloadJson = document.getElementById('btnDownloadJson');
const btnAspect = document.getElementById('btnAspect');
const btnHideHud = document.getElementById('btnHideHud');
const inputAudio = document.getElementById('inputAudio');
const inputJson = document.getElementById('inputJson');

let isPlaying = false;
let camX = 0;
let camY = 0;
let timingOffset = 0;
let syncMode = false;
let syncCursor = 0;
let audioCtx = null;
let analyser = null;
let dataArray = null;

function initAudioAnalyser() {
  if (audioCtx) return;
  try {
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    audioCtx = new AudioCtx();
    const src = audioCtx.createMediaElementSource(media);
    analyser = audioCtx.createAnalyser();
    analyser.fftSize = 64;
    src.connect(analyser);
    analyser.connect(audioCtx.destination);
    dataArray = new Uint8Array(analyser.frequencyBinCount);
  } catch {
    // Fallback gracefully on file:// if browser restricts MediaElementSource
    analyser = null;
  }
}

function escapeHtml(str) {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function highlightTs(snippet) {
  if (snippet.trimStart().startsWith('//')) {
    return `<span class="tok-cmt">${escapeHtml(snippet)}</span>`;
  }
  const tokenRe = /(\/\/.*$|"[^"]*"|'[^']*'|\b(?:async|function|const|let|await|if|return|true|false)\b|[A-Za-z_]\w*(?=\s*\()|\b(?:you|head|heart|toxins|my|bloodstream|sure)\b)/gm;
  let result = '';
  let lastIdx = 0;
  let match;
  while ((match = tokenRe.exec(snippet)) !== null) {
    if (match.index > lastIdx) {
      result += `<span class="tok-punc">${escapeHtml(snippet.slice(lastIdx, match.index))}</span>`;
    }
    const tok = match[0];
    let cls = 'tok-punc';
    if (tok.startsWith('//')) cls = 'tok-cmt';
    else if (tok.startsWith('"') || tok.startsWith("'")) cls = 'tok-str';
    else if (/^(async|function|const|let|await|if|return|true|false)$/.test(tok)) cls = 'tok-kw';
    else if (/^(you|head|heart|toxins|my|bloodstream|sure)$/.test(tok)) cls = 'tok-var';
    else cls = 'tok-fn';
    result += `<span class="${cls}">${escapeHtml(tok)}</span>`;
    lastIdx = tokenRe.lastIndex;
  }
  if (lastIdx < snippet.length) {
    result += `<span class="tok-punc">${escapeHtml(snippet.slice(lastIdx))}</span>`;
  }
  return result;
}

function getVisibleCodeAtTime(line, now) {
  if (now < line.t) return '';
  if (now >= line.end) return line.code || line.text || '';

  if (Array.isArray(line.words) && line.words.length > 0) {
    let out = '';
    for (const word of line.words) {
      if (now >= word.end) {
        out += word.w;
      } else if (now > word.t) {
        const ratio = Math.min(1, Math.max(0, (now - word.t) / Math.max(0.05, word.end - word.t)));
        const chars = Math.ceil(ratio * word.w.length);
        out += word.w.slice(0, chars);
        break;
      } else {
        break;
      }
    }
    return out;
  }

  const full = line.code || line.text || '';
  const ratio = Math.min(1, Math.max(0, (now - line.t) / Math.max(0.1, line.end - line.t)));
  return full.slice(0, Math.ceil(ratio * full.length));
}

function renderFrame() {
  const now = Math.max(0, (media.currentTime || 0) - timingOffset);

  let activeIdx = -1;
  for (let i = 0; i < LYRICS.length; i++) {
    if (now >= LYRICS[i].t) activeIdx = i;
  }

  let html = '';
  for (let i = 0; i < LYRICS.length; i++) {
    const line = LYRICS[i];
    const num = String(i + 1).padStart(2, '0');
    const typed = getVisibleCodeAtTime(line, now);
    const isActive = i === activeIdx;
    const isPast = i < activeIdx;
    const cls = isActive ? 'active' : isPast ? 'past' : '';
    let popupHtml = '';
    if (isActive && /fullOf\("$|tryHard\("$|never\("$/.test(typed)) {
      const hint = typed.includes('tryHard')
        ? '"suckOut"'
        : typed.includes('never')
        ? '"the cure"'
        : '"poison"';
      popupHtml = `<span class="ac-popup"><div class="ac-item selected">${hint}</div><div class="ac-item">"doubt"</div></span>`;
    }
    const cursorHtml = isActive ? `<span id="activeCursor" class="cursor">${popupHtml}</span>` : '';
    html += `<div class="code-line ${cls}"><span class="line-num">${num}</span><span class="line-content">${highlightTs(typed)}${cursorHtml}</span></div>`;
  }
  codeLinesEl.innerHTML = html;

  const activeLine = activeIdx >= 0 ? LYRICS[activeIdx] : null;
  lyricCaptionEl.textContent = activeLine ? activeLine.text || '' : '';

  // Smooth aggressive macro camera tracking following active cursor
  let targetX = 0;
  let targetY = 0;
  const cursorEl = document.getElementById('activeCursor');
  if (cursorEl) {
    const stageRect = stage.getBoundingClientRect();
    const curRect = cursorEl.getBoundingClientRect();
    const dx = stageRect.left + stageRect.width * 0.48 - (curRect.left + curRect.width / 2);
    const dy = stageRect.top + stageRect.height * 0.44 - (curRect.top + curRect.height / 2);
    targetX = Math.max(-280, Math.min(280, camX + dx * 0.24));
    targetY = Math.max(-200, Math.min(200, camY + dy * 0.24));
  }
  camX += (targetX - camX) * 0.1;
  camY += (targetY - camY) * 0.1;

  // Handheld sway + audio-reactive zoom pulse & cursor glow
  const tSec = performance.now() / 1000;
  const swayX = Math.sin(tSec * 1.3) * 4.5;
  const swayY = Math.cos(tSec * 1.05) * 3.5;

  let energy = 0.35;
  if (analyser && dataArray && isPlaying) {
    analyser.getByteFrequencyData(dataArray);
    let sum = 0;
    for (let j = 0; j < 8; j++) sum += dataArray[j];
    energy = sum / (8 * 255);
  }
  const glowPx = Math.round(18 + energy * 30);
  const pulseScale = (1.88 + energy * 0.08).toFixed(3);
  document.documentElement.style.setProperty('--cursor-glow', `${glowPx}px`);

  cameraRig.style.transform = `perspective(780px) translate3d(${(camX + swayX).toFixed(1)}px, ${(camY + swayY).toFixed(1)}px, 0) rotateX(11deg) rotateY(-16deg) rotateZ(-4.5deg) scale(${pulseScale})`;

  if (isPlaying && !media.paused && !media.ended) {
    requestAnimationFrame(renderFrame);
  } else if (media.ended) {
    isPlaying = false;
    btnPlay.textContent = 'Play (Space)';
  }
}

function togglePlay() {
  initAudioAnalyser();
  if (audioCtx && audioCtx.state === 'suspended') {
    void audioCtx.resume();
  }
  if (media.paused || media.ended) {
    if (media.ended) media.currentTime = 0;
    void media.play();
    isPlaying = true;
    btnPlay.textContent = 'Pause (Space)';
    requestAnimationFrame(renderFrame);
  } else {
    media.pause();
    isPlaying = false;
    btnPlay.textContent = 'Play (Space)';
  }
}

function resetAll() {
  media.pause();
  media.currentTime = 0;
  isPlaying = false;
  camX = 0;
  camY = 0;
  btnPlay.textContent = 'Play (Space)';
  renderFrame();
}

btnPlay.addEventListener('click', togglePlay);
btnReset.addEventListener('click', resetAll);

function updateOffset(delta) {
  timingOffset = Math.round((timingOffset + delta) * 10) / 10;
  offsetBadge.textContent = `${timingOffset >= 0 ? '+' : ''}${timingOffset.toFixed(1)}s`;
  renderFrame();
}

btnOffsetMinus.addEventListener('click', () => updateOffset(-0.2));
btnOffsetPlus.addEventListener('click', () => updateOffset(0.2));

function getFlatWords() {
  const list = [];
  LYRICS.forEach((line, lIdx) => {
    (line.words || []).forEach((word, wIdx) => {
      list.push({ line, word, lIdx, wIdx });
    });
  });
  return list;
}

btnSyncMode.addEventListener('click', () => {
  syncMode = !syncMode;
  syncCursor = 0;
  btnSyncMode.classList.toggle('primary', syncMode);
  btnSyncMode.textContent = syncMode ? 'Sync ON (Tap Enter)' : 'Sync (T)';
  btnDownloadJson.style.display = syncMode ? 'inline-block' : 'none';
});

btnDownloadJson.addEventListener('click', () => {
  const blob = new Blob([JSON.stringify(LYRICS, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'lyrics.json';
  a.click();
  URL.revokeObjectURL(a.href);
});

btnAspect.addEventListener('click', () => {
  stage.classList.toggle('portrait');
  btnAspect.textContent = stage.classList.contains('portrait') ? '9:16' : 'Full';
});
btnHideHud.addEventListener('click', () => {
  hudEl.classList.toggle('hidden');
});

inputAudio.addEventListener('change', (e) => {
  const file = e.target.files?.[0];
  if (!file) return;
  media.src = URL.createObjectURL(file);
  resetAll();
});

inputJson.addEventListener('change', (e) => {
  const file = e.target.files?.[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const parsed = JSON.parse(String(reader.result));
      if (Array.isArray(parsed)) {
        LYRICS = parsed;
        resetAll();
      }
    } catch {
      alert('Format JSON tidak valid.');
    }
  };
  reader.readAsText(file);
});

window.addEventListener('keydown', (e) => {
  if (e.code === 'Space') {
    e.preventDefault();
    togglePlay();
  } else if (e.key === 'r' || e.key === 'R') {
    resetAll();
  } else if (e.key === 'h' || e.key === 'H') {
    hudEl.classList.toggle('hidden');
  } else if (e.key === 't' || e.key === 'T') {
    btnSyncMode.click();
  } else if (e.key === 'Enter' && syncMode) {
    e.preventDefault();
    const flat = getFlatWords();
    if (syncCursor < flat.length) {
      const t = Math.round((media.currentTime || 0) * 100) / 100;
      const cur = flat[syncCursor];
      cur.word.t = t;
      cur.word.end = Math.round((t + 0.45) * 100) / 100;
      if (cur.wIdx === 0) cur.line.t = t;
      cur.line.end = cur.word.end;
      if (syncCursor > 0) {
        const prev = flat[syncCursor - 1];
        prev.word.end = Math.max(prev.word.t + 0.1, t - 0.02);
        if (prev.lIdx === cur.lIdx) {
          prev.line.end = cur.word.end;
        } else {
          prev.line.end = prev.word.end;
        }
      }
      syncCursor += 1;
      renderFrame();
    }
  }
});

// Initial render
renderFrame();
