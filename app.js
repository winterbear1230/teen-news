/* 수능·논술 청소년 신문 — app.js
   정적 JSON(data/index.json → data/{날짜}.json)을 읽어 신문을 그리고,
   Web Speech API로 한국어/영어 기사 낭독, 영어 형광펜·해석 토글을 처리한다. */
(() => {
  'use strict';

  /* ───────── DOM ───────── */
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  const els = {
    content: $('#content'),
    status: $('#app-status'),
    tabs: $('#tabs'),
    issueSelect: $('#issue-select'),
    todayLabel: $('#today-label'),
    editionNo: $('#edition-no'),
    themeToggle: $('#theme-toggle'),
    playAll: $('#play-all'),
    stopAll: $('#stop-all'),
    rateBtns: $$('.rate__btn'),
    nowbar: $('#nowbar'),
    nowbarTitle: $('#nowbar-title'),
    nowbarState: $('#nowbar-state'),
    nowbarPause: $('#nowbar-pause'),
    nowbarStop: $('#nowbar-stop'),
    toast: $('#toast'),
    fallback: $('#speech-fallback'),
    footerUpdated: $('#footer-updated'),
  };

  const state = {
    index: null,
    issue: null,
    issueDate: null,
    tab: 'all',
    theme: 'light',
    articles: new Map(), // id → 발화용 기사 정보 + 카드 엘리먼트
    vocab: new Map(), // vocabId → 어휘 정보
    mainSentences: new Map(), // 기사·사설 id → 중심문장 문자열 배열
    toastTimer: null,
  };

  const TAB_LABELS = { all: '전체', news: '주요뉴스', editorial: '사설', english: '영자타임즈' };

  /* ───────── 작은 도우미 ───────── */
  function esc(value) {
    return String(value ?? '').replace(/[&<>"']/g, (c) => (
      { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]
    ));
  }
  function escapeRegExp(s) { return String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
  function parseDate(dateStr) {
    const [y, m, d] = String(dateStr).split('-').map(Number);
    return new Date(y, (m || 1) - 1, d || 1);
  }
  function formatDateKo(dateStr) {
    const dt = parseDate(dateStr);
    const wd = ['일', '월', '화', '수', '목', '금', '토'][dt.getDay()];
    return `${dt.getFullYear()}년 ${dt.getMonth() + 1}월 ${dt.getDate()}일 ${wd}요일`;
  }
  function formatDateDot(dateStr) {
    const dt = parseDate(dateStr);
    return `${dt.getFullYear()}.${String(dt.getMonth() + 1).padStart(2, '0')}.${String(dt.getDate()).padStart(2, '0')}.`;
  }
  function pad2(n) { return String(n).padStart(2, '0'); }

  function toast(message) {
    if (!els.toast) return;
    els.toast.textContent = message;
    els.toast.hidden = false;
    requestAnimationFrame(() => els.toast.classList.add('is-on'));
    clearTimeout(state.toastTimer);
    state.toastTimer = setTimeout(() => {
      els.toast.classList.remove('is-on');
      setTimeout(() => { els.toast.hidden = true; }, 220);
    }, 2400);
  }

  async function fetchJSON(url) {
    const res = await fetch(url, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status} for ${url}`);
    return res.json();
  }

  /* ───────── 테마 ───────── */
  function applyTheme(theme) {
    state.theme = theme === 'dark' ? 'dark' : 'light';
    document.documentElement.dataset.theme = state.theme;
    if (els.themeToggle) {
      const dark = state.theme === 'dark';
      els.themeToggle.textContent = dark ? '☀️ 밝게' : '🌙 어둡게';
      els.themeToggle.setAttribute('aria-label', dark ? '라이트 모드로 전환' : '다크 모드로 전환');
      els.themeToggle.setAttribute('aria-pressed', String(dark));
    }
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', state.theme === 'dark' ? '#171512' : '#f6f2e9');
  }

  /* ═════════════════════════ 음성 낭독 (Web Speech API) ═════════════════════════ */
  const synth = (typeof window !== 'undefined' && 'speechSynthesis' in window) ? window.speechSynthesis : null;
  const Speech = {
    supported: !!(synth && typeof window.SpeechSynthesisUtterance === 'function'),
    rate: 1.0,
    runId: 0,
    state: 'idle', // idle | speaking | paused
    queue: [],
    itemIndex: -1,
    chunkIndex: 0,
    timer: null,
    currentUtterance: null,
    voices: [],
  };

  function refreshVoices() {
    if (!synth) return;
    try { Speech.voices = synth.getVoices() || []; } catch (e) { Speech.voices = []; }
  }

  /* 이름에 들어 있는 품질 표시와 선호 음성으로 점수를 매겨 가장 자연스러운 음성을 고른다. */
  const VOICE_NAME_BONUS = [
    [/natural/i, 120], [/neural/i, 110], [/online/i, 60], [/premium|enhanced/i, 50],
    [/google/i, 80], [/siri/i, 40],
    [/sunhi|sun-hi/i, 90], [/yuna/i, 85], [/samantha/i, 90], [/daniel/i, 85],
    [/aria|jenny|guy|alex|ava|allison/i, 40],
    [/compact|espeak|festival|whisper/i, -70],
  ];
  function voiceScore(v, lang) {
    const name = String(v.name || '');
    const vl = String(v.lang || '').replace('_', '-').toLowerCase();
    const target = String(lang || '').replace('_', '-').toLowerCase();
    const base = target.split('-')[0];
    let score = 0;
    if (vl === target) score += 1000;
    else if (vl.startsWith(base + '-')) score += 300;
    else if (vl === base) score += 250;
    else score -= 2000;
    VOICE_NAME_BONUS.forEach(([re, bonus]) => { if (re.test(name)) score += bonus; });
    return score;
  }
  function pickVoice(lang) {
    refreshVoices();
    if (!Speech.voices.length) return null;
    let best = null;
    let bestScore = -Infinity;
    Speech.voices.forEach((v) => {
      const s = voiceScore(v, lang);
      if (s > bestScore) { bestScore = s; best = v; }
    });
    if (best && bestScore > 0) return best;
    const norm = (s) => String(s || '').replace('_', '-').toLowerCase();
    const base = String(lang || '').split('-')[0].toLowerCase();
    return Speech.voices.find((v) => norm(v.lang).startsWith(base)) || null;
  }

  /* 문장 분리: 소수점·약어 보호 후 문장 부호 + 공백에서 자른다 */
  function splitSentences(text) {
    let t = String(text || '').replace(/\s+/g, ' ').trim();
    if (!t) return [];
    t = t.replace(/(\d)\.(\d)/g, '$1\uE001$2');
    t = t.replace(/\b(U\.S|U\.K|Dr|Mr|Ms|Mrs|No|vs|etc)\./g, '$1\uE000');
    const parts = t.split(/(?<=[.!?。？！])(?=["'”’)\]]*\s)/);
    return parts
      .map((s) => s.replace(/\uE001/g, '.').replace(/\uE000/g, '.').replace(/\s+/g, ' ').trim())
      .filter(Boolean);
  }

  /* 문장 하나가 길이가 넘으면 쉼표·대시·띄어쓰기 지점에서 다시 나눈다. */
  const BREAK_MARKS = [', ', '; ', ': ', ' — ', ' – ', ' - ', ',', ';', ':'];
  function splitLongSentence(sentence, maxLen) {
    if (sentence.length <= maxLen) return [sentence];
    const parts = [];
    let rest = sentence;
    while (rest.length > maxLen) {
      let cut = -1;
      for (const mark of BREAK_MARKS) {
        const idx = rest.lastIndexOf(mark, maxLen);
        if (idx > maxLen * 0.35) { cut = idx + mark.length; break; }
      }
      if (cut < 0) cut = rest.lastIndexOf(' ', maxLen);
      if (cut < maxLen * 0.3) cut = maxLen;
      parts.push(rest.slice(0, cut).trim());
      rest = rest.slice(cut).trim();
    }
    if (rest) parts.push(rest);
    return parts.filter(Boolean);
  }

  /* 긴 문단도 문장 단위로 나누어 끊어 읽는다. (호흡·자연스러운 쉼을 위해 문장은 합치지 않는다) */
  function chunkText(text, maxLen) {
    const sentences = splitSentences(text);
    return sentences.flatMap((s) => splitLongSentence(s, maxLen)).filter(Boolean);
  }

  function buildSpeechItem(def) {
    const maxLen = def.lang === 'en-US' ? 220 : 120;
    const chunks = def.parts.flatMap((p) => chunkText(p, maxLen)).filter(Boolean);
    return { ...def, chunks };
  }

  function initSpeechSupportUI() {
    if (Speech.supported) {
      refreshVoices();
      try {
        if (typeof synth.addEventListener === 'function') synth.addEventListener('voiceschanged', refreshVoices);
        else synth.onvoiceschanged = refreshVoices;
      } catch (e) { /* ignore */ }
      return;
    }
    els.fallback.hidden = false;
    [els.playAll, els.stopAll, els.nowbarPause, els.nowbarStop, ...els.rateBtns].forEach((b) => { b.disabled = true; });
  }

  function startQueue(items) {
    if (!Speech.supported) { toast('이 브라우저에서는 음성 듣기를 지원하지 않습니다.'); return; }
    if (!items || !items.length) { toast('들을 기사가 없습니다.'); return; }
    Speech.runId += 1;
    const run = Speech.runId;
    clearTimeout(Speech.timer);
    try { synth.cancel(); } catch (e) { /* ignore */ }
    Speech.queue = items;
    Speech.itemIndex = 0;
    Speech.chunkIndex = 0;
    Speech.state = 'speaking';
    Speech.currentUtterance = null;
    updateSpeechUI();
    Speech.timer = setTimeout(() => {
      if (run === Speech.runId) speakCurrentChunk(run);
    }, 70);
  }

  function speakCurrentChunk(run) {
    if (run !== Speech.runId || Speech.state === 'idle') return;
    const item = Speech.queue[Speech.itemIndex];
    if (!item) { finishQueue(run); return; }
    if (Speech.chunkIndex >= item.chunks.length) { advanceItem(run); return; }
    if (!item.chunks.length) { advanceItem(run); return; }

    let u;
    try { u = new window.SpeechSynthesisUtterance(item.chunks[Speech.chunkIndex]); }
    catch (e) { stopSpeech(false); toast('음성 읽기를 시작하지 못했습니다.'); return; }
    u.lang = item.lang;
    u.rate = Speech.rate;
    const voice = pickVoice(item.lang);
    if (voice) u.voice = voice;
    u.onend = () => {
      if (run !== Speech.runId) return;
      Speech.chunkIndex += 1;
      // 문장 사이에 짧게 쉬어 자연스러운 호흡을 만든다.
      const moreChunks = Speech.chunkIndex < item.chunks.length;
      Speech.timer = setTimeout(() => {
        if (run === Speech.runId) speakCurrentChunk(run);
      }, moreChunks ? 140 : 0);
    };
    u.onerror = (ev) => {
      if (run !== Speech.runId) return;
      const err = ev && ev.error;
      if (err === 'interrupted' || err === 'canceled') return;
      Speech.chunkIndex += 1;
      speakCurrentChunk(run);
    };
    Speech.currentUtterance = u;
    try { synth.speak(u); } catch (e) { stopSpeech(false); toast('음성 읽기를 시작하지 못했습니다.'); return; }
    updateSpeechUI();
  }

  function advanceItem(run) {
    if (run !== Speech.runId) return;
    Speech.itemIndex += 1;
    Speech.chunkIndex = 0;
    if (Speech.itemIndex >= Speech.queue.length) { finishQueue(run); return; }
    updateSpeechUI();
    Speech.timer = setTimeout(() => {
      if (run === Speech.runId) speakCurrentChunk(run);
    }, 120);
  }

  function finishQueue(run) {
    if (run !== Speech.runId) return;
    const wasMulti = Speech.queue.length > 1;
    Speech.state = 'idle';
    Speech.queue = [];
    Speech.itemIndex = -1;
    Speech.chunkIndex = 0;
    Speech.currentUtterance = null;
    updateSpeechUI();
    toast(wasMulti ? '전체 기사를 다 들었어요. 수고했어요!' : '기사 듣기를 마쳤어요.');
  }

  function currentSpeechItem() {
    if (Speech.state === 'idle') return null;
    return Speech.queue[Speech.itemIndex] || null;
  }

  function pauseSpeech() {
    if (!Speech.supported || Speech.state !== 'speaking') return;
    try { synth.pause(); } catch (e) { /* ignore */ }
    Speech.state = 'paused';
    updateSpeechUI();
  }

  function resumeSpeech() {
    if (!Speech.supported || Speech.state !== 'paused') return;
    try { synth.resume(); } catch (e) { /* ignore */ }
    Speech.state = 'speaking';
    updateSpeechUI();
  }

  function togglePauseSpeech() {
    if (Speech.state === 'speaking') pauseSpeech();
    else if (Speech.state === 'paused') resumeSpeech();
  }

  function stopSpeech(showToast = true) {
    const wasActive = Speech.state !== 'idle';
    Speech.runId += 1;
    clearTimeout(Speech.timer);
    if (synth) { try { synth.cancel(); } catch (e) { /* ignore */ } }
    Speech.state = 'idle';
    Speech.queue = [];
    Speech.itemIndex = -1;
    Speech.chunkIndex = 0;
    Speech.currentUtterance = null;
    updateSpeechUI();
    if (showToast && wasActive) toast('읽기를 멈췄어요.');
  }

  function setRate(rate) {
    const next = Number(rate) || 1;
    Speech.rate = next;
    updateRateUI();
    if (Speech.state === 'idle') { toast(`읽기 속도 ${next.toFixed(1)}x`); return; }
    // 읽는 도중이면 현재 문단부터 새 속도로 다시 시작
    const run = Speech.runId + 1;
    Speech.runId = run;
    clearTimeout(Speech.timer);
    try { synth.cancel(); } catch (e) { /* ignore */ }
    Speech.state = 'speaking';
    updateSpeechUI();
    Speech.timer = setTimeout(() => {
      if (run === Speech.runId) speakCurrentChunk(run);
    }, 70);
    toast(`읽기 속도 ${next.toFixed(1)}x로 바꿨어요.`);
  }

  function updateRateUI() {
    const label = `${Speech.rate.toFixed(1)}x`;
    els.rateBtns.forEach((b) => {
      const on = Number(b.dataset.rate) === Speech.rate;
      b.classList.toggle('is-on', on);
      b.setAttribute('aria-pressed', String(on));
    });
    $$('[data-rate-label]').forEach((el) => { el.textContent = label; });
  }

  function updateSpeechUI() {
    const cur = currentSpeechItem();
    $$('.card.is-reading', els.content).forEach((c) => c.classList.remove('is-reading'));
    if (cur && cur.el) cur.el.classList.add('is-reading');

    const active = Speech.state === 'speaking' || Speech.state === 'paused';
    els.nowbar.hidden = !active;
    els.nowbar.classList.toggle('is-paused', Speech.state === 'paused');
    if (active && cur) {
      els.nowbarTitle.textContent = cur.title;
      els.nowbarState.textContent = Speech.state === 'paused'
        ? `일시정지됨 · ${Speech.rate.toFixed(1)}x`
        : `읽는 중 · ${Speech.rate.toFixed(1)}x · ${cur.lang === 'en-US' ? 'English' : '한국어'}`;
      els.nowbarPause.textContent = Speech.state === 'paused' ? '▶ 계속 듣기' : '⏸ 일시정지';
    }
    // 카드별 일시정지 버튼 표시도 현재 기사에 맞춰 바꿔 준다
    $$('.sp-btn--pause', els.content).forEach((b) => {
      const isCur = cur && b.dataset.article === cur.id;
      b.textContent = (isCur && Speech.state === 'paused') ? '▶ 계속 듣기' : '⏸ 일시정지';
    });
  }

  function speakWord(word) {
    if (!Speech.supported) { toast('이 브라우저에서는 발음 듣기를 지원하지 않습니다.'); return; }
    if (Speech.state !== 'idle') stopSpeech(false);
    try {
      synth.cancel();
      const u = new window.SpeechSynthesisUtterance(word);
      u.lang = 'en-US';
      u.rate = 0.85;
      const voice = pickVoice('en-US');
      if (voice) u.voice = voice;
      synth.speak(u);
    } catch (e) { toast('발음 듣기를 시작하지 못했습니다.'); }
  }

  function handleSpeechButton(action, id) {
    const def = state.articles.get(id);
    if (!Speech.supported) { toast('이 브라우저에서는 음성 듣기를 지원하지 않습니다.'); return; }
    if (action === 'play') {
      if (def) startQueue([def]);
    } else if (action === 'pause') {
      const cur = currentSpeechItem();
      if (cur && cur.id === id) togglePauseSpeech();
      else if (cur) { togglePauseSpeech(); }
      else toast('먼저 🔊 듣기를 눌러 주세요.');
    } else if (action === 'stop') {
      stopSpeech();
    }
  }

  function visibleSpeechItems() {
    if (!state.issue) return [];
    const order = [];
    if (state.tab === 'all' || state.tab === 'news') state.issue.news.forEach((n) => order.push(n.id));
    if (state.tab === 'all' || state.tab === 'editorial') order.push(state.issue.editorial.id);
    if (state.tab === 'all' || state.tab === 'english') state.issue.english.forEach((e) => order.push(e.id));
    return order.map((id) => state.articles.get(id)).filter(Boolean);
  }

  /* ═════════════════════════ 형광펜·어휘 ═════════════════════════ */
  function makeHighlightMatcher(vocab) {
    const map = new Map();
    vocab.forEach((v) => {
      (v.forms && v.forms.length ? v.forms : [v.word]).forEach((f) => map.set(f.toLowerCase(), v));
    });
    const forms = Array.from(map.keys()).sort((a, b) => b.length - a.length);
    const pattern = new RegExp(`(?<![A-Za-z])(${forms.map(escapeRegExp).join('|')})(?![A-Za-z])`, 'gi');
    return { pattern, map };
  }

  function highlightText(text, matcher) {
    const re = new RegExp(matcher.pattern.source, matcher.pattern.flags);
    let out = '';
    let last = 0;
    let m;
    while ((m = re.exec(text)) !== null) {
      out += esc(text.slice(last, m.index));
      const v = matcher.map.get(m[0].toLowerCase());
      if (!v) { out += esc(m[0]); last = m.index + m[0].length; continue; }
      const cls = v.style === 'mint' ? 'hl--mint' : 'hl--yellow';
      out += `<mark class="hl ${cls}" data-vocab="${esc(v.id)}" tabindex="0" role="button" aria-label="${esc(m[0])}: ${esc(v.meaning)}">${esc(m[0])}</mark>`;
      last = m.index + m[0].length;
    }
    out += esc(text.slice(last));
    return out;
  }

  function activateVocab(vocabId, markEl, fromCard) {
    const v = state.vocab.get(vocabId);
    const marks = $$(`.hl[data-vocab="${CSS.escape(vocabId)}"]`, els.content);
    if (fromCard && marks.some((m) => m.classList.contains('is-active'))) {
      marks.forEach((m) => m.classList.remove('is-active'));
      return;
    }
    $$('.hl.is-active', els.content).forEach((m) => m.classList.remove('is-active'));
    $$('.vocab-card.is-active', els.content).forEach((c) => c.classList.remove('is-active'));
    marks.forEach((m) => m.classList.add('is-active'));

    const card = $(`[data-vocab-card="${CSS.escape(vocabId)}"]`, els.content);
    if (card) {
      card.classList.add('is-active');
      card.classList.remove('is-flash');
      void card.offsetWidth;
      card.classList.add('is-flash');
    }
    if (!fromCard && markEl) {
      if (card) {
        const r = card.getBoundingClientRect();
        const inView = r.top >= 0 && r.bottom <= window.innerHeight;
        if (!inView) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
      if (v) toast(`${v.word} · ${v.pos} — ${v.meaning}`);
    } else if (fromCard && marks[0]) {
      marks[0].scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
  }

  /* ───────── 중심문장 형광펜 ───────── */
  function clearMainHighlights(card) {
    $$('mark.main-hl', card).forEach((m) => {
      const parent = m.parentNode;
      if (!parent) return;
      while (m.firstChild) parent.insertBefore(m.firstChild, m);
      parent.removeChild(m);
      parent.normalize();
    });
  }

  function collectHighlightableTextNodes(root) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode(node) {
        if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
        const p = node.parentElement;
        if (p && p.closest('mark.main-hl')) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      },
    });
    const out = [];
    while (walker.nextNode()) out.push(walker.currentNode);
    return out;
  }

  function applyMainHighlights(card, sentences) {
    const scope = card.querySelector('.card__body') || card.querySelector('.ed-paras');
    if (!scope || !Array.isArray(sentences)) return 0;
    let applied = 0;
    sentences.forEach((sentence) => {
      const target = String(sentence || '');
      if (!target) return;
      const nodes = collectHighlightableTextNodes(scope);
      for (const node of nodes) {
        const idx = node.nodeValue.indexOf(target);
        if (idx === -1) continue;
        const range = document.createRange();
        range.setStart(node, idx);
        range.setEnd(node, idx + target.length);
        const mark = document.createElement('mark');
        mark.className = 'main-hl';
        try {
          range.surroundContents(mark);
          applied += 1;
        } catch (e) { /* 문장이 여러 노드에 걸친 경우는 건너뛴다 */ }
        break;
      }
    });
    return applied;
  }

  function toggleMainHighlight(btn) {
    const card = btn.closest('.card');
    if (!card) return;
    const on = btn.getAttribute('aria-pressed') === 'true';
    clearMainHighlights(card);
    if (on) {
      btn.setAttribute('aria-pressed', 'false');
      toast('중심문장 형광펜을 지웠어요.');
      return;
    }
    const sentences = state.mainSentences.get(btn.dataset.mainHl) || [];
    const count = applyMainHighlights(card, sentences);
    btn.setAttribute('aria-pressed', String(count > 0));
    if (count) toast(`중심문장 ${count}곳에 형광펜을 칠했어요.`);
    else toast('표시할 중심문장을 찾지 못했어요.');
  }

  function toggleTranslation(btn) {
    const id = btn.dataset.toggleTranslation;
    const panel = document.getElementById(`trans-${id}`);
    if (!panel) return;
    const willOpen = panel.hasAttribute('hidden');
    if (willOpen) panel.removeAttribute('hidden');
    else panel.setAttribute('hidden', '');
    btn.setAttribute('aria-expanded', String(willOpen));
    btn.textContent = willOpen ? '📖 한국어 해석 숨기기' : '📖 한국어 해석 보기';
  }

  /* ═════════════════════════ 렌더링 ═════════════════════════ */
  function speakerHTML(id, langLabel) {
    const dis = Speech.supported ? '' : ' disabled';
    return `
      <div class="speaker" role="group" aria-label="${esc(langLabel)} 기사 듣기 조절">
        <button type="button" class="sp-btn sp-btn--play" data-speech="play" data-article="${esc(id)}"${dis}>🔊 듣기</button>
        <button type="button" class="sp-btn sp-btn--pause" data-speech="pause" data-article="${esc(id)}"${dis}>⏸ 일시정지</button>
        <button type="button" class="sp-btn sp-btn--stop" data-speech="stop" data-article="${esc(id)}"${dis}>⏹ 정지</button>
        <span class="speaker__hint">${esc(langLabel)} · <span data-rate-label>${Speech.rate.toFixed(1)}x</span></span>
      </div>`;
  }

  function sourceLineHTML(item, opts = {}) {
    const byline = opts.byline ? `<span class="source-line__byline">${esc(opts.byline)}</span><span class="source-line__dot">·</span>` : '';
    return `
      <p class="source-line">
        <span class="source-line__name">${esc(item.source)}</span>
        <span class="source-line__dot">·</span>
        ${byline}
        <time datetime="${esc(item.date)}">${formatDateDot(item.date)} ${esc(item.time || '')}</time>
        <span class="source-line__dot">·</span>
        <a class="source-link" href="${esc(item.url)}" target="_blank" rel="noopener noreferrer">원문 기사 보기 ↗</a>
      </p>`;
  }

  function readMinutesKo(text) {
    const chars = String(text).replace(/\s/g, '').length;
    return Math.max(2, Math.round(chars / 460));
  }
  function readMinutesEn(paragraphs) {
    const words = paragraphs.join(' ').split(/\s+/).filter(Boolean).length;
    return Math.max(1, Math.round(words / 170));
  }

  function toolsHTML(id, langLabel) {
    return `
      <div class="card-tools">
        ${speakerHTML(id, langLabel)}
        <button type="button" class="btn btn--mark" data-main-hl="${esc(id)}" aria-pressed="false" title="이 기사의 중심문장에 형광펜을 칠하거나 지웁니다">🖍️ 중심문장</button>
      </div>`;
  }

  function newsCardHTML(n) {
    const readMin = readMinutesKo([n.summary, ...n.body].join(' '));
    const keyPoints = (n.keyPoints || []).map((k) => `<li>${esc(k)}</li>`).join('');
    const body = (n.body || []).map((p) => `<p>${esc(p)}</p>`).join('');
    const background = (n.background || []).map((b) => `<div><dt>${esc(b.term)}</dt><dd>${esc(b.desc)}</dd></div>`).join('');
    const discussion = (n.discussion || []).map((q) => `<li>${esc(q)}</li>`).join('');
    const keywords = (n.keywords || []).map((k) => `<span class="kw">${esc(k)}</span>`).join('');
    const related = (n.related || []).map((r) => `<a href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">${esc(r.source)}: ${esc(r.title)} ↗</a>`).join('');
    return `
      <article class="card card--news" id="${esc(n.id)}" data-id="${esc(n.id)}" data-tab-section="news" data-cat="${esc(n.catKey || 'politics')}" aria-labelledby="title-${esc(n.id)}">
        <header class="card__head">
          <div class="card__meta">
            <span class="chip chip--${esc(n.catKey || 'politics')}">${esc(n.category)}</span>
            <span class="card__tag">주요 뉴스</span>
            <span class="card__readtime">읽기 약 ${readMin}분</span>
            <span class="card__reading">🔊 지금 읽는 중</span>
          </div>
          <h3 class="card__title" id="title-${esc(n.id)}">${esc(n.title)}</h3>
          ${sourceLineHTML(n)}
        </header>
        ${toolsHTML(n.id, '한국어')}
        <p class="card__lead">${esc(n.summary)}</p>
        <div class="card__body">${body}</div>
        ${keyPoints ? `<div class="keypoints"><h4 class="keypoints__title">3줄 핵심</h4><ul>${keyPoints}</ul></div>` : ''}
        ${n.quote ? `<blockquote class="quote">“${esc(n.quote.text)}”<cite>— ${esc(n.quote.who)}</cite></blockquote>` : ''}
        ${background ? `<section class="box box--bg" aria-label="배경지식"><h4 class="box__title">📚 중·고등 눈높이 배경지식</h4><dl class="bg-list">${background}</dl></section>` : ''}
        ${discussion ? `<section class="box box--discuss" aria-label="논술 생각거리"><h4 class="box__title">✍️ 논술 생각거리</h4><ol>${discussion}</ol></section>` : ''}
        ${keywords ? `<div class="keywords" aria-label="핵심 키워드">${keywords}</div>` : ''}
        <footer class="card__foot">
          <span class="foot-line"><strong>출처</strong> · <a href="${esc(n.url)}" target="_blank" rel="noopener noreferrer">${esc(n.source)}, 「${esc(n.sourceTitle || n.title)}」 (${esc(n.date)}) ↗</a></span>
          ${related ? `<span class="foot-line"><strong>참고 기사</strong> · <span class="foot-refs">${related}</span></span>` : ''}
        </footer>
      </article>`;
  }

  function editorialCardHTML(ed) {
    const readMin = readMinutesKo([ed.summary, ...(ed.summaryParas || []), ...(ed.claims || [])].join(' '));
    const paras = (ed.summaryParas || []).map((p) => `<p>${esc(p)}</p>`).join('');
    const claims = (ed.claims || []).map((c) => `<li>${esc(c)}</li>`).join('');
    const evidence = (ed.evidence || []).map((c) => `<li>${esc(c)}</li>`).join('');
    const issues = (ed.issues || []).map((c) => `<li>${esc(c)}</li>`).join('');
    const counter = (ed.counterpoints || []).map((c) => `<li>${esc(c)}</li>`).join('');
    const keywords = (ed.keywords || []).map((k) => `<span class="kw">${esc(k)}</span>`).join('');
    return `
      <article class="card card--editorial" id="${esc(ed.id)}" data-id="${esc(ed.id)}" data-tab-section="editorial" aria-labelledby="title-${esc(ed.id)}">
        <header class="card__head">
          <div class="card__meta">
            <span class="chip chip--editorial">오늘의 사설</span>
            <span class="card__tag">논술 분석 포함</span>
            <span class="card__readtime">읽기 약 ${readMin}분</span>
            <span class="card__reading">🔊 지금 읽는 중</span>
          </div>
          <h3 class="card__title" id="title-${esc(ed.id)}">${esc(ed.title)}</h3>
          ${sourceLineHTML(ed)}
        </header>
        ${toolsHTML(ed.id, '한국어')}
        <p class="ed-summary">${esc(ed.summary)}</p>
        <div class="ed-paras">${paras}</div>
        ${claims ? `<section class="ed-claims" aria-label="사설의 핵심 주장"><h4 class="ed-claims__title">📌 사설이 주장하는 것</h4><ol>${claims}</ol></section>` : ''}
        <div class="analysis-grid">
          <section class="analysis analysis--evidence" aria-label="근거">
            <h4 class="analysis__title">🔎 근거</h4>
            <ul>${evidence}</ul>
          </section>
          <section class="analysis analysis--issues" aria-label="생각할 쟁점">
            <h4 class="analysis__title">🧭 생각할 쟁점</h4>
            <ul>${issues}</ul>
            ${counter ? `<div class="counterpoints"><h5 class="counterpoints__title">다른 시각 · 반론</h5><ul>${counter}</ul></div>` : ''}
          </section>
        </div>
        ${keywords ? `<div class="keywords" aria-label="핵심 키워드">${keywords}</div>` : ''}
        <footer class="card__foot">
          <span class="foot-line"><strong>출처</strong> · <a href="${esc(ed.url)}" target="_blank" rel="noopener noreferrer">${esc(ed.source)}, 「${esc(ed.sourceTitle || ed.title)}」 (${esc(ed.date)}) ↗</a></span>
        </footer>
      </article>`;
  }

  function englishCardHTML(e) {
    const matcher = makeHighlightMatcher(e.vocab || []);
    const readMin = readMinutesEn(e.paragraphs || []);
    const paras = (e.paragraphs || []).map((p) => `<p>${highlightText(p, matcher)}</p>`).join('');
    const trans = (e.translation || []).map((p) => `<p>${esc(p)}</p>`).join('');
    const dis = Speech.supported ? '' : ' disabled';
    const vocabCards = (e.vocab || []).map((v) => `
      <li class="vocab-card" data-vocab-card="${esc(v.id)}" id="vocab-${esc(v.id)}">
        <div class="vocab-card__top">
          <strong class="vocab-card__word">${esc(v.word)}</strong>
          <span class="vocab-card__pos">${esc(v.pos)}</span>
          <button type="button" class="vocab-card__speak" data-speak-word="${esc(v.word)}" aria-label="${esc(v.word)} 발음 듣기" title="발음 듣기"${dis}>🔊</button>
        </div>
        <p class="vocab-card__meaning">${esc(v.meaning)}</p>
        ${v.note ? `<p class="vocab-card__note">${esc(v.note)}</p>` : ''}
      </li>`).join('');
    return `
      <article class="card card--en" id="${esc(e.id)}" data-id="${esc(e.id)}" data-tab-section="english" aria-labelledby="title-${esc(e.id)}">
        <header class="card__head">
          <div class="card__meta">
            <span class="chip chip--english">ENGLISH</span>
            <span class="card__tag">영자 타임즈</span>
            <span class="card__readtime">읽기 약 ${readMin}분</span>
            <span class="card__reading">🔊 지금 읽는 중</span>
          </div>
          <h3 class="card__title card__title--en" id="title-${esc(e.id)}" lang="en">${esc(e.title)}</h3>
          ${sourceLineHTML(e, { byline: e.byline })}
        </header>
        ${speakerHTML(e.id, 'English · en-US')}
        <div class="en-tools">
          <button type="button" class="btn btn--toggle" data-toggle-translation="${esc(e.id)}" aria-expanded="false" aria-controls="trans-${esc(e.id)}">📖 한국어 해석 보기</button>
          <span class="legend" aria-label="형광펜 안내"><span><i class="legend__mark legend__mark--yellow"></i><i class="legend__mark legend__mark--mint"></i>핵심 어휘 형광펜</span><span>형광펜 단어를 누르면 뜻 카드로 이동</span></span>
        </div>
        <div class="en-body" lang="en">${paras}</div>
        <div class="translation" id="trans-${esc(e.id)}" hidden>
          <h4 class="translation__title">🇰🇷 한국어 해석</h4>
          ${trans}
        </div>
        <section class="vocab" aria-label="핵심 어휘 단어장">
          <h4 class="vocab__title">📒 핵심 어휘 <span class="vocab__count">${(e.vocab || []).length}개</span></h4>
          <ul class="vocab-grid">${vocabCards}</ul>
        </section>
        <footer class="card__foot">
          <span class="foot-line"><strong>출처</strong> · <a href="${esc(e.url)}" target="_blank" rel="noopener noreferrer">${esc(e.source)}, 「${esc(e.title)}」 (${esc(e.date)}) ↗</a></span>
        </footer>
      </article>`;
  }

  function briefsHTML(briefs) {
    if (!briefs || !briefs.length) return '';
    const items = briefs.map((b, i) => `
      <li class="brief-item">
        <span class="brief-item__num" aria-hidden="true">${String(i + 1).padStart(2, '0')}</span>
        <p class="brief-item__text">${esc(b.text)}</p>
        <span class="brief-item__source">출처 · ${esc(b.source)} · ${esc(b.date)} · <a href="${esc(b.url)}" target="_blank" rel="noopener noreferrer">원문 보기 ↗</a></span>
      </li>`).join('');
    return `
      <section class="section" data-tab-section="briefs" aria-labelledby="briefs-title">
        <div class="section__head">
          <span class="section__kicker">IN SHORT</span>
          <h2 class="section__title" id="briefs-title">오늘의 한 줄 뉴스</h2>
          <span class="section__count">${briefs.length}건</span>
        </div>
        <div class="briefs-card"><ol class="briefs-list">${items}</ol></div>
      </section>`;
  }

  function heroHTML(issue) {
    const dt = parseDate(issue.issue.date);
    const front = [
      { tag: '주요뉴스', title: issue.news[0].title, href: `#${issue.news[0].id}` },
      { tag: '사설', title: issue.editorial.title, href: `#${issue.editorial.id}` },
      { tag: '영자타임즈', title: issue.english[0].title, href: `#${issue.english[0].id}` },
    ];
    return `
      <section class="hero" aria-label="오늘의 첫 화면">
        <div class="hero__date">
          <span class="hero__day">${pad2(dt.getDate())}</span>
          <span class="hero__month">${dt.getFullYear()}년 ${dt.getMonth() + 1}월 · ${['일', '월', '화', '수', '목', '금', '토'][dt.getDay()]}요일</span>
          <span class="hero__edition">제${esc(issue.issue.edition)}호</span>
        </div>
        <div class="hero__front">
          <p class="hero__front-label">오늘 이 신문에서</p>
          <ol class="hero__list">
            ${front.map((f, i) => `
              <li class="hero__item">
                <span class="hero__num">${String(i + 1).padStart(2, '0')}</span>
                <span class="hero__tag">${esc(f.tag)}</span>
                <a class="hero__link" href="${esc(f.href)}">${esc(f.title)}</a>
              </li>`).join('')}
          </ol>
        </div>
      </section>`;
  }

  function updateTabLabels(issue) {
    const counts = {
      all: issue.news.length + 1 + issue.english.length,
      news: issue.news.length,
      editorial: 1,
      english: issue.english.length,
    };
    $$('.tab', els.tabs).forEach((b) => {
      const key = b.dataset.tab;
      const label = TAB_LABELS[key] || b.textContent;
      b.innerHTML = `${esc(label)}<span class="tab__count">${counts[key]}</span>`;
    });
  }

  function updateStatus() {
    // 성공적으로 신문이 그려지면 상단 안내 줄은 숨긴다. (로딩·오류 안내에만 사용)
    if (!els.status) return;
    els.status.textContent = '';
    els.status.hidden = true;
    els.status.classList.remove('is-error');
  }

  function renderIssue() {
    const issue = state.issue;
    state.vocab.clear();
    state.mainSentences.clear();
    (issue.english || []).forEach((e) => (e.vocab || []).forEach((v) => state.vocab.set(v.id, v)));
    (issue.news || []).forEach((n) => state.mainSentences.set(n.id, n.mainSentences || []));
    if (issue.editorial) state.mainSentences.set(issue.editorial.id, issue.editorial.mainSentences || []);

    const newsHTML = issue.news.map(newsCardHTML).join('');
    const editorialHTML = editorialCardHTML(issue.editorial);
    const englishHTML = issue.english.map(englishCardHTML).join('');

    els.content.innerHTML = `
      ${heroHTML(issue)}
      <section class="section" id="section-news" data-tab-section="news" aria-labelledby="sec-news-title">
        <div class="section__head">
          <span class="section__kicker">01 · TODAY'S NEWS</span>
          <h2 class="section__title" id="sec-news-title">오늘의 주요 뉴스</h2>
          <span class="section__count">${issue.news.length}편</span>
        </div>
        <div class="cards">${newsHTML}</div>
      </section>
      <section class="section" id="section-editorial" data-tab-section="editorial" aria-labelledby="sec-editorial-title">
        <div class="section__head">
          <span class="section__kicker">02 · EDITORIAL</span>
          <h2 class="section__title" id="sec-editorial-title">오늘의 사설</h2>
          <span class="section__count">1편</span>
        </div>
        <div class="cards">${editorialHTML}</div>
      </section>
      <section class="section" id="section-english" data-tab-section="english" aria-labelledby="sec-english-title">
        <div class="section__head">
          <span class="section__kicker">03 · ENGLISH EDITION</span>
          <h2 class="section__title" id="sec-english-title">영자 타임즈</h2>
          <span class="section__count">${issue.english.length}편</span>
        </div>
        <div class="cards">${englishHTML}</div>
      </section>
      ${briefsHTML(issue.briefs)}
    `;

    registerArticles();
    applyTabVisibility();
    updateTabLabels(issue);
    updateStatus();
    updateRateUI();
    updateSpeechUI();
  }

  function registerArticles() {
    state.articles.clear();
    const issue = state.issue;

    issue.news.forEach((n) => {
      const el = document.getElementById(n.id);
      state.articles.set(n.id, buildSpeechItem({
        id: n.id,
        section: 'news',
        title: n.title,
        lang: 'ko-KR',
        el,
        parts: [n.title, n.summary, ...(n.body || []), '생각해 볼 거리.', ...(n.discussion || [])],
      }));
    });

    const ed = issue.editorial;
    state.articles.set(ed.id, buildSpeechItem({
      id: ed.id,
      section: 'editorial',
      title: ed.title,
      lang: 'ko-KR',
      el: document.getElementById(ed.id),
      parts: [ed.title, ed.summary, ...(ed.summaryParas || []), '핵심 주장.', ...(ed.claims || []), '생각할 쟁점.', ...(ed.issues || [])],
    }));

    issue.english.forEach((e) => {
      state.articles.set(e.id, buildSpeechItem({
        id: e.id,
        section: 'english',
        title: e.title,
        lang: 'en-US',
        el: document.getElementById(e.id),
        parts: [e.title, ...(e.paragraphs || [])],
      }));
    });
  }

  function applyTabVisibility() {
    $$('[data-tab-section]', els.content).forEach((section) => {
      const s = section.dataset.tabSection;
      let show;
      if (state.tab === 'all') show = true;
      else if (state.tab === 'news') show = s === 'news' || s === 'briefs';
      else show = s === state.tab;
      section.classList.toggle('is-hidden', !show);
    });
  }

  function setTab(tab) {
    if (!TAB_LABELS[tab]) tab = 'all';
    state.tab = tab;
    $$('.tab', els.tabs).forEach((b) => {
      const on = b.dataset.tab === tab;
      b.classList.toggle('is-on', on);
      b.setAttribute('aria-selected', String(on));
    });
    applyTabVisibility();
    updateStatus();
  }

  /* ═════════════════════════ 불러오기 ═════════════════════════ */
  function populateIssueSelect() {
    const options = [];
    if (state.index && Array.isArray(state.index.issues) && state.index.issues.length) {
      state.index.issues.forEach((i) => options.push({ value: i.date, label: i.label || formatDateKo(i.date) }));
    }
    if (!options.some((o) => o.value === state.issueDate) && state.issue) {
      options.unshift({ value: state.issueDate, label: `${formatDateKo(state.issueDate)} · 제${state.issue.issue.edition}호` });
    }
    els.issueSelect.innerHTML = options.map((o) => `<option value="${esc(o.value)}">${esc(o.label)}</option>`).join('');
    els.issueSelect.value = state.issueDate;
  }

  async function loadIssue(dateOrLatest) {
    let url;
    if (!dateOrLatest || dateOrLatest === 'latest') {
      url = 'data/latest.json';
    } else {
      const entry = state.index && state.index.issues
        ? state.index.issues.find((i) => i.date === dateOrLatest)
        : null;
      url = entry ? entry.file : `data/${dateOrLatest}.json`;
    }
    let data;
    try {
      data = await fetchJSON(url);
    } catch (err) {
      if (url !== 'data/latest.json') data = await fetchJSON('data/latest.json');
      else throw err;
    }

    stopSpeech(false);
    state.issue = data;
    state.issueDate = data.issue.id;
    state.vocab.clear();

    document.documentElement.lang = 'ko';
    document.title = `${data.issue.masthead}${data.issue.englishName ? ` · ${data.issue.englishName}` : ''} — ${formatDateKo(data.issue.date)}`;
    els.todayLabel.textContent = formatDateKo(data.issue.date);
    els.editionNo.textContent = `제${data.issue.edition}호`;
    if (els.footerUpdated) {
      els.footerUpdated.textContent = `${data.issue.date} ${(data.issue.updatedAt || '').slice(11, 16) || ''} 기준`.trim();
    }

    populateIssueSelect();
    renderIssue();

    try { localStorage.setItem('teen-news-date', state.issueDate); } catch (e) { /* ignore */ }
    try {
      const url2 = new URL(window.location.href);
      url2.searchParams.set('date', state.issueDate);
      window.history.replaceState(null, '', url2.toString());
    } catch (e) { /* ignore */ }
  }

  function showLoadError(err) {
    console.error('[teen-news] 불러오기 실패:', err);
    els.status.hidden = false;
    els.status.textContent = '신문 데이터를 불러오지 못했어요. 인터넷 연결을 확인하거나 로컬 서버(예: python3 -m http.server)로 열어 주세요.';
    els.status.classList.add('is-error');
    els.content.innerHTML = `
      <div class="card">
        <h2 class="card__title">신문을 불러올 수 없습니다</h2>
        <p class="card__lead">data/index.json 또는 data/latest.json 파일을 찾지 못했습니다.</p>
        <div class="card__body">
          <p>이 앱은 정적 파일을 <strong>HTTP(S)</strong>로 열 때 데이터를 읽습니다. 폴더를 그대로 두고 다음 방법으로 열어 보세요.</p>
          <p>1) 터미널에서 <code>python3 -m http.server 8000</code> 실행 후 <code>http://localhost:8000/</code> 열기<br>2) GitHub Pages에 배포한 주소로 열기</p>
        </div>
      </div>`;
  }

  /* ═════════════════════════ 이벤트 ═════════════════════════ */
  function bindStaticEvents() {
    els.tabs.addEventListener('click', (e) => {
      const btn = e.target.closest('.tab');
      if (btn) setTab(btn.dataset.tab);
    });
    els.tabs.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      const tabs = $$('.tab', els.tabs);
      const i = tabs.indexOf(document.activeElement);
      if (i < 0) return;
      e.preventDefault();
      const next = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
      next.focus();
      setTab(next.dataset.tab);
    });

    els.themeToggle.addEventListener('click', () => {
      const next = state.theme === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      try { localStorage.setItem('teen-news-theme', next); } catch (e) { /* ignore */ }
    });

    els.issueSelect.addEventListener('change', async () => {
      const date = els.issueSelect.value;
      els.issueSelect.disabled = true;
      try { await loadIssue(date); toast(`${formatDateKo(date)} 호를 열었어요.`); }
      catch (err) { showLoadError(err); }
      finally { els.issueSelect.disabled = false; }
    });

    els.playAll.addEventListener('click', () => {
      if (!Speech.supported) { toast('이 브라우저에서는 음성 듣기를 지원하지 않습니다.'); return; }
      const items = visibleSpeechItems();
      if (!items.length) { toast('들을 기사가 없습니다.'); return; }
      startQueue(items);
      toast(items.length > 1 ? `${TAB_LABELS[state.tab]} ${items.length}편을 이어서 들려드려요.` : '기사를 들려드려요.');
    });
    els.stopAll.addEventListener('click', () => stopSpeech());
    els.nowbarPause.addEventListener('click', togglePauseSpeech);
    els.nowbarStop.addEventListener('click', () => stopSpeech());
    els.rateBtns.forEach((b) => b.addEventListener('click', () => setRate(Number(b.dataset.rate))));

    // 본문(카드) 위임 이벤트
    els.content.addEventListener('click', (e) => {
      const spBtn = e.target.closest('[data-speech]');
      if (spBtn) { handleSpeechButton(spBtn.dataset.speech, spBtn.dataset.article); return; }
      const mainBtn = e.target.closest('[data-main-hl]');
      if (mainBtn) { toggleMainHighlight(mainBtn); return; }
      const wordBtn = e.target.closest('[data-speak-word]');
      if (wordBtn) { speakWord(wordBtn.dataset.speakWord); return; }
      const toggle = e.target.closest('[data-toggle-translation]');
      if (toggle) { toggleTranslation(toggle); return; }
      const mark = e.target.closest('.hl');
      if (mark) { activateVocab(mark.dataset.vocab, mark, false); return; }
      const vcard = e.target.closest('.vocab-card');
      if (vcard) { activateVocab(vcard.dataset.vocabCard, null, true); }
    });
    els.content.addEventListener('keydown', (e) => {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      const mark = e.target.closest && e.target.closest('.hl');
      if (mark) {
        e.preventDefault();
        activateVocab(mark.dataset.vocab, mark, false);
      }
    });
  }

  async function boot() {
    let savedTheme = 'light';
    try { savedTheme = localStorage.getItem('teen-news-theme') || 'light'; } catch (e) { /* ignore */ }
    applyTheme(savedTheme);
    bindStaticEvents();
    initSpeechSupportUI();
    updateRateUI();

    try {
      state.index = await fetchJSON('data/index.json').catch(() => null);
      const params = new URLSearchParams(window.location.search);
      let wanted = params.get('date');
      if (!wanted) { try { wanted = localStorage.getItem('teen-news-date'); } catch (e) { /* ignore */ } }
      const available = state.index && Array.isArray(state.index.issues)
        ? state.index.issues.map((i) => i.date)
        : [];
      if (!wanted || (available.length && !available.includes(wanted))) {
        wanted = (state.index && state.index.latest) || 'latest';
      }
      await loadIssue(wanted);
    } catch (err) {
      showLoadError(err);
    }
  }

  // 테스트/디버그용으로 읽기 전용 핸들 노출 (동작에는 영향 없음)
  window.__teenNews = {
    getState: () => ({ tab: state.tab, issueDate: state.issueDate, theme: state.theme }),
    getSpeech: () => ({ supported: Speech.supported, state: Speech.state, rate: Speech.rate, itemIndex: Speech.itemIndex, chunkIndex: Speech.chunkIndex, queue: Speech.queue.map((q) => ({ id: q.id, lang: q.lang, title: q.title, chunks: q.chunks.length, chunkTexts: q.chunks })) }),
    getVoiceFor: (lang) => { const v = pickVoice(lang); return v ? { name: v.name, lang: v.lang } : null; },
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
