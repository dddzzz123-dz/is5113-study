# -*- coding: utf-8 -*-
"""
Generates a clean, minimalist, zero-dependency offline Textbook Reader
for IS5113 (AI Ethics & Regulation).
"""
import json
from pathlib import Path
from textbook_data import GLOSSARY
from chapters_data import CHAPTERS
from glossary_zh import ZH_DEFS

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>IS5113 · AI Ethics &amp; Regulation — Interactive Textbook Reader</title>
<style>
:root {
  --bg: #FFFFFF;
  --sidebar: #F7F7F5;
  --inspector: #FAFAF8;
  --border: #E5E5E0;
  --border-strong: #D0D0C8;
  --ink: #000000;
  --ink-2: #111111;
  --ink-3: #222222;
  --accent: #1D4ED8;
  --accent-soft: #EFF6FF;
  --highlight: #FEF3C7;
  --highlight-border: #D97706;
  --ok: #15803D;
  --ok-bg: #F0FDF4;
  --err: #B91C1C;
  --err-bg: #FEF2F2;
  --serif: Georgia, Cambria, 'Times New Roman', 'Noto Serif SC', 'Songti SC', serif;
  --sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { height: 100%; }
body {
  font-family: var(--sans);
  background: var(--bg);
  color: var(--ink);
  font-size: 15px;
  line-height: 1.65;
  -webkit-font-smoothing: antialiased;
}

/* App Shell */
.shell {
  display: grid;
  grid-template-columns: 256px 1fr 348px;
  height: 100vh;
  overflow: hidden;
  transition: grid-template-columns 0.2s ease;
}
body.sidebar-collapsed .shell {
  grid-template-columns: 0px 1fr 348px;
}
body.sidebar-collapsed .sidebar {
  border-right: none;
  overflow: hidden;
  opacity: 0;
  pointer-events: none;
}
@media (max-width: 1120px) {
  .shell { grid-template-columns: 224px 1fr 310px; }
  body.sidebar-collapsed .shell { grid-template-columns: 0px 1fr 310px; }
}
@media (max-width: 880px) {
  .shell { grid-template-columns: 1fr; height: auto; overflow: visible; }
  body.sidebar-collapsed .shell { grid-template-columns: 1fr; }
  body.sidebar-collapsed .sidebar { display: none; }
  .sidebar, .inspector { height: auto; border: none; border-bottom: 1px solid var(--border); }
}

/* Left Sidebar (TOC) */
.sidebar {
  background: var(--sidebar);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow-y: auto;
}
.sidebar-header {
  padding: 18px 16px 15px;
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 8px;
}
.icon-btn {
  appearance: none;
  background: transparent;
  border: 1px solid transparent;
  color: var(--ink-3);
  width: 28px;
  height: 28px;
  border-radius: 5px;
  cursor: pointer;
  display: grid;
  place-items: center;
  flex-shrink: 0;
  transition: all 0.12s;
}
.icon-btn:hover {
  background: #E8E8E2;
  color: var(--ink);
}
.course-code {
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ink-3);
}
.course-title {
  font-family: var(--serif);
  font-size: 17px;
  font-weight: 700;
  color: var(--ink);
  margin-top: 3px;
  line-height: 1.3;
}
.course-meta {
  font-size: 12px;
  color: var(--ink-3);
  margin-top: 6px;
}

.toc {
  padding: 12px 10px;
  flex: 1;
}
.toc-label {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-3);
  padding: 6px 10px 8px;
}
.toc-item {
  width: 100%;
  text-align: left;
  background: transparent;
  border: none;
  border-radius: 6px;
  padding: 9px 10px;
  cursor: pointer;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 8px;
  color: var(--ink-2);
  margin-bottom: 2px;
  transition: background 0.12s;
}
.toc-item:hover { background: #ECECE7; color: var(--ink); }
.toc-item.active { background: #E6E6DF; color: var(--ink); font-weight: 600; }
.toc-mod {
  font-family: var(--mono);
  font-size: 11px;
  color: var(--ink-3);
  display: block;
}
.toc-name {
  font-size: 13px;
  line-height: 1.35;
  display: block;
  margin-top: 1px;
}
.toc-check {
  font-size: 12px;
  color: var(--ok);
  flex-shrink: 0;
  margin-top: 2px;
}

.sidebar-footer {
  padding: 12px 16px;
  border-top: 1px solid var(--border);
  font-size: 12px;
  color: var(--ink-3);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

/* Center Reading Pane */
.reader-col {
  height: 100vh;
  overflow-y: auto;
  background: var(--bg);
}
.reader-toolbar {
  position: sticky;
  top: 0;
  background: rgba(255,255,255,0.95);
  backdrop-filter: blur(6px);
  border-bottom: 1px solid var(--border);
  padding: 10px 28px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  z-index: 20;
}
.toolbar-left {
  font-size: 12.5px;
  color: var(--ink-3);
  font-family: var(--mono);
}
.toolbar-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn {
  appearance: none;
  background: var(--bg);
  border: 1px solid var(--border-strong);
  color: var(--ink-2);
  font-size: 12.5px;
  font-weight: 500;
  padding: 5px 11px;
  border-radius: 5px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 5px;
  transition: all 0.12s;
}
.btn:hover { border-color: var(--ink); color: var(--ink); }
.btn.active { background: var(--ink); color: #fff; border-color: var(--ink); }
.btn-accent { background: var(--accent); color: #fff; border-color: var(--accent); }
.btn-accent:hover { background: #1e40af; color: #fff; border-color: #1e40af; }

.article {
  max-width: 760px;
  margin: 0 auto;
  padding: 36px 32px 96px;
}
.chapter-header-box {
  border-top: 1px solid var(--border);
  border-bottom: 2px solid #0F172A;
  background: #F8FAFC;
  padding: 18px 20px 16px;
  margin-bottom: 14px;
}
.chapter-kicker {
  font-family: var(--mono);
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: #000000;
  margin-bottom: 4px;
}
.chapter-h1 {
  font-family: var(--serif);
  font-size: 27px;
  font-weight: 700;
  line-height: 1.25;
  color: #000000;
  letter-spacing: -0.01em;
}
.chapter-zh {
  font-size: 14.5px;
  font-weight: 600;
  color: #000000;
  margin-top: 4px;
}
.reading-tip {
  margin-top: 10px;
  font-size: 12px;
  color: #111111;
}

.sec {
  margin-top: 30px;
}
.sec-h2 {
  font-family: var(--sans);
  font-size: 17.5px;
  font-weight: 700;
  color: #000000;
  margin-bottom: 12px;
  padding-bottom: 6px;
  border-bottom: 1px solid #CBD5E1;
  line-height: 1.35;
}
.sec-num {
  color: #000000;
  margin-right: 6px;
}
.para-block {
  margin-bottom: 14px;
}
.para-en {
  font-family: var(--sans);
  font-size: 15px;
  line-height: 1.72;
  color: #000000;
}
.para-zh {
  margin-top: 4px;
  font-size: 13.5px;
  line-height: 1.62;
  color: #000000;
}
body.en-only .para-zh,
body.en-only .bullet-zh { display: none; }

/* Print-Grade Bullet Lists (Matching PDF Rhythm) */
.pdf-bullets {
  list-style: none;
  margin: 8px 0 16px;
  padding: 0;
}
.pdf-bullets li {
  position: relative;
  padding-left: 18px;
  margin-bottom: 12px;
}
.pdf-bullets li::before {
  content: "•";
  position: absolute;
  left: 2px;
  top: 0;
  color: #000000;
  font-weight: 700;
  font-size: 16px;
  line-height: 1.65;
}
.bullet-en {
  font-family: var(--sans);
  font-size: 15px;
  line-height: 1.7;
  color: #000000;
}
.bullet-lead {
  font-weight: 700;
  color: #000000;
}
.bullet-zh {
  margin-top: 3px;
  font-size: 13.5px;
  line-height: 1.6;
  color: #000000;
}

/* Framed Callout Boxes (Matching PDF Boxes: Kohlberg, Rawls, GDPR, LuxeStay, Meta-Problem) */
.pdf-callout {
  background: #F8FAFC;
  border: 1px solid #CBD5E1;
  border-left: 4px solid #0F172A;
  border-radius: 3px;
  padding: 16px 20px 10px;
  margin: 18px 0 20px;
}
.pdf-callout-title {
  font-family: var(--sans);
  font-size: 15px;
  font-weight: 700;
  color: #0F172A;
  margin-bottom: 10px;
  padding-bottom: 8px;
  border-bottom: 1px solid #E2E8F0;
}

/* Subtle Low-Noise Clickable Terms */
.term {
  cursor: pointer;
  border-bottom: 1px dotted #94A3B8;
  padding: 0 1px;
  border-radius: 2px;
  transition: background 0.12s, border-color 0.12s;
}
.term:hover {
  background: var(--accent-soft);
  border-bottom: 1.5px solid var(--accent);
}
.term.saved {
  background: var(--highlight);
  border-bottom: 1.5px solid var(--highlight-border);
}
.term.selected {
  background: #DBEAFE;
  border-bottom: 1.5px solid var(--accent);
}

/* Dark-Header Print Tables (Matching PDF Tables) */
.tb-table {
  width: 100%;
  border-collapse: collapse;
  margin: 14px 0 20px;
  font-size: 13.5px;
  border: 1px solid #CBD5E1;
}
.tb-table th, .tb-table td {
  border: 1px solid #CBD5E1;
  padding: 9px 12px;
  text-align: left;
  vertical-align: top;
  line-height: 1.58;
}
.tb-table th {
  background: #0F172A;
  color: #FFFFFF;
  font-size: 12.5px;
  font-weight: 600;
  letter-spacing: 0.01em;
}
.tb-table tbody tr:nth-child(even) {
  background: #F8FAFC;
}
.tb-table td:first-child {
  font-weight: 600;
  color: #0F172A;
}

/* End-of-Chapter Concept Digest & Verification */
.end-section {
  margin-top: 52px;
  padding-top: 32px;
  border-top: 2px solid var(--ink);
}
.end-kicker {
  font-family: var(--mono);
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--ink-3);
  margin-bottom: 6px;
}
.end-title {
  font-family: var(--serif);
  font-size: 22px;
  font-weight: 700;
  margin-bottom: 14px;
}
.digest-list {
  list-style: none;
  margin-bottom: 36px;
}
.digest-list li {
  padding: 10px 0 10px 22px;
  position: relative;
  border-bottom: 1px solid var(--border);
  font-size: 14.5px;
  line-height: 1.65;
  color: var(--ink);
}
.digest-list li::before {
  content: "—";
  position: absolute;
  left: 0;
  color: var(--accent);
  font-weight: 700;
}

.q-card {
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 20px 22px;
  margin-bottom: 16px;
  background: var(--inspector);
}
.q-num {
  font-family: var(--mono);
  font-size: 11px;
  color: var(--ink-3);
  text-transform: uppercase;
  margin-bottom: 6px;
}
.q-stem {
  font-family: var(--serif);
  font-size: 15.5px;
  font-weight: 700;
  line-height: 1.55;
  margin-bottom: 14px;
}
.q-opts {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.q-opt {
  text-align: left;
  background: var(--bg);
  border: 1px solid var(--border-strong);
  border-radius: 5px;
  padding: 10px 13px;
  font-size: 14px;
  line-height: 1.5;
  color: var(--ink);
  cursor: pointer;
  user-select: text;
  -webkit-user-select: text;
  transition: border-color 0.12s;
}
.q-opt:hover:not(.disabled) { border-color: var(--ink); }
.q-opt.disabled { cursor: text; }
.q-opt.correct { border-color: var(--ok); background: var(--ok-bg); color: var(--ok); font-weight: 600; }
.q-opt.wrong { border-color: var(--err); background: var(--err-bg); color: var(--err); }
.q-explain {
  margin-top: 12px;
  padding-top: 10px;
  border-top: 1px solid var(--border);
  font-size: 13.5px;
  color: var(--ink-2);
  display: none;
}
.q-explain.show { display: block; }

.chapter-nav {
  margin-top: 40px;
  padding-top: 20px;
  border-top: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
}

/* Right Inspector & Wordbook */
.inspector {
  background: var(--inspector);
  border-left: 1px solid var(--border);
  height: 100vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}
.insp-tabs {
  display: grid;
  grid-template-columns: 1fr 1fr;
  border-bottom: 1px solid var(--border);
  background: var(--sidebar);
}
.insp-tab {
  appearance: none;
  border: none;
  background: transparent;
  padding: 13px 12px;
  font-size: 13px;
  font-weight: 600;
  color: var(--ink-3);
  cursor: pointer;
  border-bottom: 2px solid transparent;
}
.insp-tab.active {
  color: var(--ink);
  background: var(--inspector);
  border-bottom-color: var(--ink);
}
.insp-body {
  padding: 20px 18px;
  overflow-y: auto;
  flex: 1;
}

.dict-empty {
  color: var(--ink-3);
  font-size: 13.5px;
  line-height: 1.7;
  padding-top: 12px;
}
.dict-term {
  font-family: var(--serif);
  font-size: 22px;
  font-weight: 700;
  line-height: 1.25;
  color: var(--ink);
}
.dict-meta {
  font-family: var(--mono);
  font-size: 11.5px;
  color: var(--ink-3);
  margin-top: 4px;
}
.dict-actions {
  display: flex;
  gap: 8px;
  margin: 14px 0 18px;
}
.dict-section {
  margin-bottom: 16px;
}
.dict-label {
  font-family: var(--mono);
  font-size: 10.5px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--ink-3);
  margin-bottom: 5px;
}
.dict-en {
  font-family: var(--serif);
  font-size: 14.5px;
  line-height: 1.65;
  color: var(--ink);
}
.dict-usage {
  font-size: 13.5px;
  line-height: 1.6;
  color: var(--ink-2);
  padding-left: 10px;
  border-left: 2px solid var(--accent);
}
.dict-zh-def {
  margin-top: 7px;
  padding-left: 10px;
  border-left: 2px solid var(--border);
  font-size: 13px;
  line-height: 1.6;
  color: var(--ink-2);
}
.dict-zh-title {
  font-size: 14px;
  font-weight: 600;
  color: var(--ink-2);
  margin-top: 3px;
}
.inspector.insp-en-only .dict-zh-def,
.inspector.insp-en-only .dict-zh-title,
.inspector.insp-en-only .wb-zh { display: none; }

/* Wordbook List & Drill */
.wb-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 14px;
}
.wb-item {
  border-bottom: 1px solid var(--border);
  padding: 12px 0;
}
.wb-item-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
}
.wb-word {
  font-family: var(--serif);
  font-size: 15px;
  font-weight: 700;
  cursor: pointer;
  color: var(--ink);
}
.wb-word:hover { color: var(--accent); }
.wb-def {
  font-size: 13px;
  color: var(--ink-2);
  margin-top: 4px;
  line-height: 1.55;
}
.wb-rm {
  background: none;
  border: none;
  color: var(--ink-3);
  font-size: 12px;
  cursor: pointer;
}
.wb-rm:hover { color: var(--err); }

.drill-box {
  background: var(--bg);
  border: 1px solid var(--border-strong);
  border-radius: 6px;
  padding: 16px;
  margin-bottom: 16px;
}
.drill-input {
  width: 100%;
  padding: 8px 10px;
  border: 1px solid var(--border-strong);
  border-radius: 4px;
  font-family: var(--serif);
  font-size: 14px;
  margin: 10px 0;
  outline: none;
}
.drill-input:focus { border-color: var(--accent); }

/* Selection Floating Bar & Custom Right-Click Context Menu */
.sel-bar {
  position: fixed;
  display: none;
  background: var(--ink);
  color: #fff;
  padding: 5px 10px;
  border-radius: 5px;
  font-size: 12px;
  z-index: 60;
  cursor: pointer;
  box-shadow: 0 4px 14px rgba(0,0,0,0.18);
}
.ctx-menu {
  position: fixed;
  display: none;
  background: var(--bg);
  border: 1px solid var(--border-strong);
  border-radius: 7px;
  box-shadow: 0 10px 28px rgba(0,0,0,0.14);
  min-width: 210px;
  padding: 5px;
  z-index: 90;
}
.ctx-header {
  padding: 5px 10px 6px;
  font-family: var(--serif);
  font-size: 12.5px;
  font-weight: 700;
  color: var(--ink-3);
  border-bottom: 1px solid var(--border);
  margin-bottom: 4px;
  max-width: 240px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.ctx-item {
  width: 100%;
  text-align: left;
  background: transparent;
  border: none;
  border-radius: 4px;
  padding: 7px 10px;
  font-size: 13px;
  color: var(--ink);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.ctx-item:hover { background: var(--sidebar); }
.ctx-item.primary { color: var(--accent); font-weight: 600; }
.wb-note-input {
  width: 100%;
  margin-top: 5px;
  padding: 5px 8px;
  font-size: 12.5px;
  font-family: var(--sans);
  border: 1px solid var(--border);
  border-radius: 4px;
  background: var(--bg);
  color: var(--ink);
  outline: none;
}
.wb-note-input:focus { border-color: var(--accent); }
</style>
</head>
<body>

<div class="shell">
  <!-- LEFT: TEXTBOOK TOC -->
  <aside class="sidebar">
    <div class="sidebar-header">
      <div>
        <div class="course-code">CityU · IS5113</div>
        <div class="course-title">AI Ethics &amp; Regulation</div>
        <div class="course-meta">Complete Textbook · M1–M9 · Offline</div>
      </div>
      <button class="icon-btn" id="btn-collapse-sidebar" title="收起目录 (Collapse Sidebar)">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="9" y1="3" x2="9" y2="21"/><polyline points="15 9 12 12 15 15"/></svg>
      </button>
    </div>
    <nav class="toc" id="toc"></nav>
    <div class="sidebar-footer">
      <span>Local Auto-Save</span>
      <span id="toc-progress">0/9 verified</span>
    </div>
  </aside>

  <!-- CENTER: TEXTBOOK READER -->
  <main class="reader-col" id="reader-col">
    <div class="reader-toolbar">
      <div style="display:flex;align-items:center;gap:10px;">
        <button class="icon-btn" id="btn-toggle-sidebar" title="展开/收起目录 (Toggle TOC)">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="9" y1="3" x2="9" y2="21"/></svg>
        </button>
        <div class="toolbar-left" id="toolbar-crumb">Module 1</div>
      </div>
      <div class="toolbar-actions">
        <button class="btn" id="btn-en-only">English Only</button>
        <button class="btn active" id="btn-bilingual">Bilingual</button>
      </div>
    </div>
    <article class="article" id="article"></article>
  </main>

  <!-- RIGHT: DICTIONARY & WORDBOOK -->
  <aside class="inspector">
    <div class="insp-tabs">
      <button class="insp-tab active" data-tab="dict">Term Inspector</button>
      <button class="insp-tab" data-tab="wb" id="wb-tab-btn">Wordbook (0)</button>
    </div>
    <div class="insp-body" id="insp-body"></div>
  </aside>
</div>

<div class="sel-bar" id="sel-bar">+ Add to Wordbook</div>
<div class="ctx-menu" id="ctx-menu">
  <div class="ctx-header" id="ctx-word"></div>
  <button class="ctx-item primary" id="ctx-add"><span>+ 加入生词本 (Add to Wordbook)</span></button>
  <button class="ctx-item" id="ctx-speak"><span>朗读发音 (Listen)</span></button>
  <button class="ctx-item" id="ctx-copy"><span>复制文本 (Copy)</span></button>
</div>

<script>
const GLOSSARY = __GLOSSARY_JSON__;
const CHAPTERS = __CHAPTERS_JSON__;

const WB_KEY = 'is5113_reader_wordbook_v2';
const DONE_KEY = 'is5113_reader_verified_v2';

// Wordbook stores array of { term, en_def, usage, zh, m, custom? }
let wordbook = [];
let verifiedChapters = {};
try { wordbook = JSON.parse(localStorage.getItem(WB_KEY) || '[]'); } catch(e) { wordbook = []; }
try { verifiedChapters = JSON.parse(localStorage.getItem(DONE_KEY) || '{}'); } catch(e) { verifiedChapters = {}; }

function saveState() {
  try {
    localStorage.setItem(WB_KEY, JSON.stringify(wordbook));
    localStorage.setItem(DONE_KEY, JSON.stringify(verifiedChapters));
  } catch(e) {}
  updateCounts();
}

let currentChapterId = 8; // Default open or M1? Let's start at Module 1, user can jump to M8/M9 in 1 click.
currentChapterId = 1;
let currentTerm = null;
let inspTab = 'dict';
let quizState = {}; // { chapterId: { qIdx: chosenIdx } }
let wbDrillActive = false;
let wbDrillItem = null;

function isSaved(term) {
  return wordbook.some(w => w.term.toLowerCase() === term.toLowerCase());
}

function toggleWordbook(term, customObj) {
  const idx = wordbook.findIndex(w => w.term.toLowerCase() === term.toLowerCase());
  if (idx >= 0) {
    wordbook.splice(idx, 1);
  } else {
    const g = GLOSSARY[term];
    if (g) {
      wordbook.unshift({ term, en_def: g.en_def, zh_def: g.zh_def || '', usage: g.usage, zh: g.zh, m: g.m });
    } else if (customObj) {
      wordbook.unshift(customObj);
    }
  }
  saveState();
  refreshTermHighlights();
  renderInspector();
}

function speak(text) {
  if (!('speechSynthesis' in window)) return;
  try {
    window.speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'en-US';
    u.rate = 0.94;
    window.speechSynthesis.speak(u);
  } catch(e) {}
}

function updateCounts() {
  document.getElementById('wb-tab-btn').textContent = `Wordbook (${wordbook.length})`;
  const doneCount = Object.keys(verifiedChapters).filter(k => verifiedChapters[k]).length;
  document.getElementById('toc-progress').textContent = `${doneCount}/${CHAPTERS.length} verified`;
}

// Parse **bold**, *italic*, and [[Term]] / [[Key|Display]] into clean HTML
function parseTerms(text) {
  let s = text
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/\*([^*]+)\*/g, '<em>$1</em>');
  return s.replace(/\[\[([^\]]+)\]\]/g, (_, inner) => {
    const parts = inner.split('|');
    const key = parts[0].trim();
    const label = (parts[1] || parts[0]).trim();
    const savedCls = isSaved(key) ? ' saved' : '';
    const selCls = currentTerm === key ? ' selected' : '';
    return `<span class="term${savedCls}${selCls}" data-term="${key.replace(/"/g, '&quot;')}">${label}</span>`;
  });
}

function refreshTermHighlights() {
  document.querySelectorAll('.term').forEach(el => {
    const k = el.dataset.term;
    el.classList.toggle('saved', isSaved(k));
    el.classList.toggle('selected', currentTerm === k);
  });
}

function renderTOC() {
  const toc = document.getElementById('toc');
  toc.innerHTML = `<div class="toc-label">Textbook Contents</div>` +
    CHAPTERS.map(ch => `
      <button class="toc-item ${ch.id === currentChapterId ? 'active' : ''}" data-cid="${ch.id}">
        <div>
          <span class="toc-mod">Chapter ${ch.id} · ${ch.code}</span>
          <span class="toc-name">${ch.title}</span>
        </div>
        ${verifiedChapters[ch.id] ? '<span class="toc-check" title="Concept Check Passed">✓</span>' : ''}
      </button>
    `).join('');
  toc.querySelectorAll('.toc-item').forEach(b => {
    b.onclick = () => {
      currentChapterId = Number(b.dataset.cid);
      renderTOC();
      renderChapter();
      document.getElementById('reader-col').scrollTop = 0;
    };
  });
}

function renderChapter() {
  const ch = CHAPTERS.find(x => x.id === currentChapterId);
  document.getElementById('toolbar-crumb').textContent = `Chapter ${ch.id} · ${ch.code}`;
  const art = document.getElementById('article');

  let html = `
    <div class="chapter-header-box">
      <div class="chapter-kicker">Chapter ${ch.id} · ${ch.code}</div>
      <h1 class="chapter-h1">${ch.title}</h1>
      <div class="chapter-zh">${ch.zh_title}</div>
    </div>
    <div class="reading-tip">点击虚线术语查看双语定义与考场例句；选中页面任意词句右键即可加入生词本。</div>
  `;

  function renderBulletItems(items) {
    return `<ul class="pdf-bullets">` + items.map(it => `
      <li>
        <div class="bullet-en">${it.lead ? `<span class="bullet-lead">${parseTerms(it.lead)}:</span> ` : ''}${parseTerms(it.en)}</div>
        ${it.zh ? `<div class="bullet-zh">${it.zh}</div>` : ''}
      </li>
    `).join('') + `</ul>`;
  }

  ch.sections.forEach(sec => {
    html += `<section class="sec"><h2 class="sec-h2"><span class="sec-num">${sec.num}</span>${sec.title}</h2>`;
    sec.blocks.forEach(b => {
      if (b.type === 'table') {
        html += `<table class="tb-table"><thead><tr>${b.headers.map(h => `<th>${parseTerms(h)}</th>`).join('')}</tr></thead><tbody>`;
        b.rows.forEach(r => {
          html += `<tr>${r.map(c => `<td>${parseTerms(c)}</td>`).join('')}</tr>`;
        });
        html += `</tbody></table>`;
      } else if (b.type === 'bullets') {
        html += renderBulletItems(b.items);
      } else if (b.type === 'callout') {
        html += `
          <div class="pdf-callout">
            <div class="pdf-callout-title">${parseTerms(b.title)}</div>
            ${renderBulletItems(b.items)}
          </div>
        `;
      } else {
        html += `
          <div class="para-block">
            <p class="para-en">${parseTerms(b.en)}</p>
            ${b.zh ? `<p class="para-zh">${b.zh}</p>` : ''}
          </div>
        `;
      }
    });
    html += `</section>`;
  });

  // End-of-Chapter Concept Digest & Comprehension Verification
  if (!quizState[ch.id]) quizState[ch.id] = {};
  html += `
    <section class="end-section">
      <div class="end-kicker">End of ${ch.code} · Concept Digest</div>
      <h2 class="end-title">Key English Concepts to Retain</h2>
      <ul class="digest-list">
        ${ch.digest.map(d => `<li>${d}</li>`).join('')}
      </ul>

      <div class="end-kicker">Comprehension Check</div>
      <h2 class="end-title">Verify Your Understanding (${ch.quiz.length} Questions)</h2>
      <div id="chapter-quiz">
        ${ch.quiz.map((q, qi) => {
          const chosen = quizState[ch.id][qi];
          const answered = chosen !== undefined;
          return `
            <div class="q-card">
              <div class="q-num">Question ${qi + 1} of ${ch.quiz.length}</div>
              <div class="q-stem">${q.q}</div>
              <div class="q-opts">
                ${q.options.map((opt, oi) => {
                  let cls = '';
                  if (answered) {
                    if (oi === q.answer) cls = ' correct';
                    else if (oi === chosen) cls = ' wrong';
                  }
                  return `<div class="q-opt${cls}${answered ? ' disabled' : ''}" role="button" tabindex="0" data-qi="${qi}" data-oi="${oi}">${opt}</div>`;
                }).join('')}
              </div>
              <div class="q-explain${answered ? ' show' : ''}"><strong>Explanation:</strong> ${q.explain}</div>
            </div>
          `;
        }).join('')}
      </div>

      <div class="chapter-nav">
        ${ch.id > 1 ? `<button class="btn" id="prev-ch">← Chapter ${ch.id - 1}</button>` : '<span></span>'}
        ${ch.id < CHAPTERS.length ? `<button class="btn btn-accent" id="next-ch">Continue to Chapter ${ch.id + 1} →</button>` : '<span style="font-size:13px;color:var(--ok);font-weight:600;">End of Textbook</span>'}
      </div>
    </section>
  `;

  art.innerHTML = html;

  // Bind term clicks
  art.querySelectorAll('.term').forEach(el => {
    el.onclick = () => {
      currentTerm = el.dataset.term;
      inspTab = 'dict';
      setActiveInspTab();
      refreshTermHighlights();
      renderInspector();
    };
  });

  // Bind quiz clicks (ignore if user is selecting text inside an option!)
  art.querySelectorAll('.q-opt').forEach(btn => {
    btn.onclick = () => {
      if (btn.classList.contains('disabled')) return;
      const sel = window.getSelection ? window.getSelection().toString().trim() : '';
      if (sel.length > 0) return;
      const qi = Number(btn.dataset.qi);
      const oi = Number(btn.dataset.oi);
      quizState[ch.id][qi] = oi;
      // Check if all answered correctly
      const allCorrect = ch.quiz.every((q, idx) => quizState[ch.id][idx] === q.answer);
      if (allCorrect) {
        verifiedChapters[ch.id] = true;
        saveState();
        renderTOC();
      }
      renderChapter();
    };
  });

  const prev = document.getElementById('prev-ch');
  if (prev) prev.onclick = () => { currentChapterId--; renderTOC(); renderChapter(); document.getElementById('reader-col').scrollTop = 0; };
  const next = document.getElementById('next-ch');
  if (next) next.onclick = () => { currentChapterId++; renderTOC(); renderChapter(); document.getElementById('reader-col').scrollTop = 0; };
}

function setActiveInspTab() {
  document.querySelectorAll('.insp-tab').forEach(t => {
    t.classList.toggle('active', t.dataset.tab === inspTab);
  });
}

function renderInspector() {
  const body = document.getElementById('insp-body');
  if (inspTab === 'dict') {
    if (!currentTerm || !GLOSSARY[currentTerm]) {
      body.innerHTML = `
        <div class="dict-empty">
          <p style="font-weight:600;color:var(--ink);margin-bottom:8px;">English-First Term Inspector</p>
          <p>Click any dotted-underlined concept in the textbook to read its <strong>English-to-English definition</strong> and see how to deploy it in an exam sentence.</p>
          <p style="margin-top:10px;">Save unfamiliar terms to your <strong>Wordbook</strong>, then practice recalling them from English definitions.</p>
        </div>
      `;
      return;
    }
    const g = GLOSSARY[currentTerm];
    const saved = isSaved(currentTerm);
    const inspEnOnly = document.querySelector('.inspector').classList.contains('insp-en-only');
    body.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;">
        <div>
          <div class="dict-term">${currentTerm}</div>
          <div class="dict-zh-title">${g.zh}</div>
          <div class="dict-meta">Module ${g.m}</div>
        </div>
        <button class="btn ${inspEnOnly ? '' : 'active'}" id="dict-lang-btn" style="flex-shrink:0;">
          ${inspEnOnly ? 'EN' : '双语'}
        </button>
      </div>
      <div class="dict-actions">
        <button class="btn ${saved ? 'active' : 'btn-accent'}" id="dict-save-btn">
          ${saved ? 'Saved in Wordbook' : '+ Add to Wordbook'}
        </button>
        <button class="btn" id="dict-speak-btn" title="Pronounce">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
          Listen
        </button>
      </div>
      <div class="dict-section">
        <div class="dict-label">Definition · 释义</div>
        <div class="dict-en">${g.en_def}</div>
        ${g.zh_def ? `<div class="dict-zh-def">${g.zh_def}</div>` : ''}
      </div>
      <div class="dict-section">
        <div class="dict-label">Exam Usage Example · 考场例句</div>
        <div class="dict-usage">${g.usage}</div>
      </div>
    `;
    document.getElementById('dict-lang-btn').onclick = () => {
      document.querySelector('.inspector').classList.toggle('insp-en-only');
      renderInspector();
    };
    document.getElementById('dict-save-btn').onclick = () => toggleWordbook(currentTerm);
    document.getElementById('dict-speak-btn').onclick = () => speak(currentTerm);
  } else {
    // Wordbook view
    if (!wordbook.length) {
      body.innerHTML = `
        <div class="dict-empty">
          <p style="font-weight:600;color:var(--ink);margin-bottom:8px;">Your Wordbook is empty</p>
          <p>As you read through Modules 1–9, click underlined terms and add unfamiliar words here. You can also highlight any phrase in the text to save it.</p>
        </div>
      `;
      return;
    }

    let drillHtml = '';
    if (wbDrillActive && wbDrillItem) {
      drillHtml = `
        <div class="drill-box">
          <div class="dict-label">EN → EN Recall Practice</div>
          <div style="font-family:var(--serif);font-size:14px;line-height:1.6;margin-top:6px;">"${wbDrillItem.en_def}"</div>
          <input type="text" class="drill-input" id="drill-input" placeholder="Type the English term..." autocomplete="off">
          <div style="display:flex;gap:6px;">
            <button class="btn btn-accent" id="drill-check">Check</button>
            <button class="btn" id="drill-reveal">Reveal</button>
            <button class="btn" id="drill-next">Next</button>
          </div>
          <div id="drill-fb" style="margin-top:10px;font-size:13px;"></div>
        </div>
      `;
    }

    body.innerHTML = `
      <div class="wb-controls">
        <button class="btn ${wbDrillActive ? 'active' : 'btn-accent'}" id="wb-drill-toggle">
          ${wbDrillActive ? 'Close EN-EN Drill' : 'Practice EN → EN'}
        </button>
        <button class="btn" id="wb-copy">Copy Notes</button>
      </div>
      ${drillHtml}
      <div>
        ${wordbook.map((w, idx) => `
          <div class="wb-item">
            <div class="wb-item-head">
              <span class="wb-word" data-w="${w.term.replace(/"/g, '&quot;')}">${w.term}</span>
              <button class="wb-rm" data-rm="${w.term.replace(/"/g, '&quot;')}">Remove</button>
            </div>
            ${w.custom
              ? `<input class="wb-note-input" data-idx="${idx}" value="${(w.en_def || '').replace(/"/g, '&quot;')}" placeholder="添加英文/中文笔记 (自动保存)...">`
              : `<div class="wb-def">${w.en_def}</div>`
            }
            ${w.zh_def ? `<div class="wb-zh" style="font-size:12.5px;color:var(--ink-3);margin-top:4px;padding-left:8px;border-left:2px solid var(--border);">${w.zh_def}</div>` : ''}
            ${w.zh ? `<div style="font-size:12px;color:var(--ink-3);margin-top:3px;">M${w.m || currentChapterId} · ${w.zh}</div>` : (w.custom ? `<div style="font-size:11.5px;color:var(--ink-3);margin-top:3px;">M${w.m || currentChapterId} · Custom</div>` : '')}
          </div>
        `).join('')}
      </div>
    `;

    document.getElementById('wb-drill-toggle').onclick = () => {
      wbDrillActive = !wbDrillActive;
      if (wbDrillActive) wbDrillItem = wordbook[Math.floor(Math.random() * wordbook.length)];
      renderInspector();
    };
    document.getElementById('wb-copy').onclick = () => {
      const txt = wordbook.map(w => `${w.term} (M${w.m || ''})\n- EN: ${w.en_def}\n- Usage: ${w.usage || ''}\n- ZH: ${w.zh || ''}`).join('\n\n');
      navigator.clipboard && navigator.clipboard.writeText(txt).then(() => alert('Wordbook copied to clipboard.'));
    };

    if (wbDrillActive && wbDrillItem) {
      const inp = document.getElementById('drill-input');
      inp.focus();
      const checkFn = () => {
        const val = inp.value.trim().toLowerCase();
        const target = wbDrillItem.term.toLowerCase();
        const ok = val.length >= 3 && (target.includes(val) || val.includes(target));
        document.getElementById('drill-fb').innerHTML = ok
          ? `<span style="color:var(--ok);font-weight:600;">Correct: ${wbDrillItem.term}</span><div style="color:var(--ink-2);margin-top:4px;">Usage: ${wbDrillItem.usage || ''}</div>`
          : `<span style="color:var(--err);font-weight:600;">Answer: ${wbDrillItem.term}</span><div style="color:var(--ink-2);margin-top:4px;">Usage: ${wbDrillItem.usage || ''}</div>`;
      };
      document.getElementById('drill-check').onclick = checkFn;
      inp.onkeydown = e => { if (e.key === 'Enter') checkFn(); };
      document.getElementById('drill-reveal').onclick = () => {
        document.getElementById('drill-fb').innerHTML = `<strong>${wbDrillItem.term}</strong> — ${wbDrillItem.zh || ''}<div style="color:var(--ink-2);margin-top:4px;">${wbDrillItem.usage || ''}</div>`;
      };
      document.getElementById('drill-next').onclick = () => {
        wbDrillItem = wordbook[Math.floor(Math.random() * wordbook.length)];
        renderInspector();
      };
    }

    body.querySelectorAll('.wb-word').forEach(el => {
      el.onclick = () => {
        if (GLOSSARY[el.dataset.w]) {
          currentTerm = el.dataset.w;
          inspTab = 'dict';
          setActiveInspTab();
          refreshTermHighlights();
          renderInspector();
        }
      };
    });
    body.querySelectorAll('.wb-rm').forEach(el => {
      el.onclick = () => toggleWordbook(el.dataset.rm);
    });
    body.querySelectorAll('.wb-note-input').forEach(inp => {
      inp.onchange = () => {
        const i = Number(inp.dataset.idx);
        if (wordbook[i]) { wordbook[i].en_def = inp.value; saveState(); }
      };
    });
  }
}

// Language toggle
document.getElementById('btn-en-only').onclick = () => {
  document.body.classList.add('en-only');
  document.getElementById('btn-en-only').classList.add('active');
  document.getElementById('btn-bilingual').classList.remove('active');
};
document.getElementById('btn-bilingual').onclick = () => {
  document.body.classList.remove('en-only');
  document.getElementById('btn-bilingual').classList.add('active');
  document.getElementById('btn-en-only').classList.remove('active');
};

// Inspector tabs
document.querySelectorAll('.insp-tab').forEach(t => {
  t.onclick = () => {
    inspTab = t.dataset.tab;
    setActiveInspTab();
    renderInspector();
  };
});

// Sidebar Collapse / Expand Toggle
const SIDEBAR_KEY = 'is5113_sidebar_collapsed_v1';
function toggleSidebar() {
  document.body.classList.toggle('sidebar-collapsed');
  try { localStorage.setItem(SIDEBAR_KEY, document.body.classList.contains('sidebar-collapsed') ? '1' : '0'); } catch(e) {}
}
if (localStorage.getItem(SIDEBAR_KEY) === '1') {
  document.body.classList.add('sidebar-collapsed');
}
document.getElementById('btn-collapse-sidebar').onclick = toggleSidebar;
document.getElementById('btn-toggle-sidebar').onclick = toggleSidebar;

// Global Selection + Right-Click Context Menu to add ANY word/phrase on the page to Wordbook
const selBar = document.getElementById('sel-bar');
const ctxMenu = document.getElementById('ctx-menu');
let pendingSelection = '';
let pendingContext = '';

function getSelectedTextWithContext() {
  const s = window.getSelection ? window.getSelection() : null;
  if (!s || s.isCollapsed) return null;
  const txt = s.toString().trim();
  if (txt.length < 2 || txt.length > 80) return null;
  const node = s.anchorNode;
  const ctx = node && node.textContent ? node.textContent.trim().slice(0, 140) : '';
  return { txt, ctx, range: s.getRangeAt(0) };
}

function addSelectionToWordbook(phrase, contextSnippet) {
  const matchKey = Object.keys(GLOSSARY).find(k => k.toLowerCase() === phrase.toLowerCase());
  if (matchKey) {
    if (!isSaved(matchKey)) toggleWordbook(matchKey);
    currentTerm = matchKey;
    inspTab = 'dict';
    setActiveInspTab();
    renderInspector();
  } else {
    if (!isSaved(phrase)) {
      toggleWordbook(phrase, {
        term: phrase,
        en_def: contextSnippet ? `Context: "${contextSnippet}"` : `Saved from Module ${currentChapterId}`,
        zh_def: '',
        usage: '',
        zh: '',
        m: currentChapterId,
        custom: true
      });
    }
    inspTab = 'wb';
    setActiveInspTab();
    renderInspector();
  }
}

document.addEventListener('mouseup', (e) => {
  if (e.target.closest('#sel-bar') || e.target.closest('#ctx-menu') || e.target.tagName === 'INPUT') return;
  ctxMenu.style.display = 'none';
  const info = getSelectedTextWithContext();
  if (info) {
    const rect = info.range.getBoundingClientRect();
    pendingSelection = info.txt;
    pendingContext = info.ctx;
    selBar.style.left = Math.min(window.innerWidth - 150, Math.max(12, rect.left + rect.width / 2 - 65)) + 'px';
    selBar.style.top = Math.max(12, rect.top - 34) + 'px';
    selBar.style.display = 'block';
  } else {
    selBar.style.display = 'none';
  }
});

document.addEventListener('contextmenu', (e) => {
  const info = getSelectedTextWithContext();
  const termEl = e.target.closest('.term');
  if (info || termEl) {
    e.preventDefault();
    selBar.style.display = 'none';
    pendingSelection = info ? info.txt : termEl.dataset.term;
    pendingContext = info ? info.ctx : '';
    document.getElementById('ctx-word').textContent = pendingSelection;
    document.getElementById('ctx-add').innerHTML = isSaved(pendingSelection)
      ? '<span>已在生词本中 (View in Wordbook)</span>'
      : '<span>+ 加入生词本 (Add to Wordbook)</span>';
    const x = Math.min(window.innerWidth - 230, e.clientX);
    const y = Math.min(window.innerHeight - 140, e.clientY);
    ctxMenu.style.left = x + 'px';
    ctxMenu.style.top = y + 'px';
    ctxMenu.style.display = 'block';
  } else {
    ctxMenu.style.display = 'none';
  }
});

document.addEventListener('mousedown', (e) => {
  if (!e.target.closest('#ctx-menu')) ctxMenu.style.display = 'none';
  if (!e.target.closest('#sel-bar')) selBar.style.display = 'none';
});

selBar.onclick = () => {
  selBar.style.display = 'none';
  if (!pendingSelection) return;
  addSelectionToWordbook(pendingSelection, pendingContext);
  window.getSelection().removeAllRanges();
};
document.getElementById('ctx-add').onclick = () => {
  ctxMenu.style.display = 'none';
  if (!pendingSelection) return;
  addSelectionToWordbook(pendingSelection, pendingContext);
  window.getSelection().removeAllRanges();
};
document.getElementById('ctx-speak').onclick = () => {
  ctxMenu.style.display = 'none';
  if (pendingSelection) speak(pendingSelection);
};
document.getElementById('ctx-copy').onclick = () => {
  ctxMenu.style.display = 'none';
  if (pendingSelection && navigator.clipboard) navigator.clipboard.writeText(pendingSelection);
};

// Init
updateCounts();
renderTOC();
renderChapter();
renderInspector();
</script>
</body>
</html>
"""

def main():
    out_dir = Path(__file__).resolve().parent
    merged_glossary = {
        k: {**v, "zh_def": ZH_DEFS.get(k, "")}
        for k, v in GLOSSARY.items()
    }
    html = (
        HTML_TEMPLATE
        .replace("__GLOSSARY_JSON__", json.dumps(merged_glossary, ensure_ascii=False))
        .replace("__CHAPTERS_JSON__", json.dumps(CHAPTERS, ensure_ascii=False))
    )
    out_path = out_dir / "index.html"
    out_path.write_text(html, encoding="utf-8")
    print(f"Generated {out_path} ({len(html):,} bytes, {len(GLOSSARY)} glossary terms, {len(CHAPTERS)} chapters)")

if __name__ == "__main__":
    main()
