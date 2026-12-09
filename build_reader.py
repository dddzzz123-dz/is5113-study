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
  --reader-size: 15px;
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
.mobile-only { display: none; }
.drawer-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.32);
  z-index: 65;
  display: none;
}
.drawer-backdrop.open { display: block; }

@media (max-width: 960px) {
  .mobile-only { display: inline-flex; }
  .shell, body.sidebar-collapsed .shell {
    grid-template-columns: 1fr;
    height: 100vh;
    overflow: hidden;
  }
  .sidebar {
    position: fixed;
    top: 0; left: 0; bottom: 0;
    width: min(290px, 84vw);
    z-index: 70;
    transform: translateX(-105%);
    transition: transform 0.2s ease;
    box-shadow: 4px 0 24px rgba(0,0,0,0.12);
    opacity: 1 !important;
    pointer-events: auto !important;
    border-right: 1px solid var(--border) !important;
  }
  body.mobile-toc-open .sidebar { transform: translateX(0); }
  .inspector {
    position: fixed;
    top: 0; right: 0; bottom: 0;
    width: min(360px, 90vw);
    z-index: 70;
    transform: translateX(105%);
    transition: transform 0.2s ease;
    box-shadow: -4px 0 24px rgba(0,0,0,0.12);
  }
  body.mobile-insp-open .inspector { transform: translateX(0); }
  .reader-toolbar { padding: 8px 14px; flex-wrap: wrap; gap: 8px; }
  .article { padding: 24px 16px 84px; }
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
  font-size: var(--reader-size);
  line-height: 1.72;
  color: #000000;
}
.para-zh {
  margin-top: 4px;
  font-size: calc(var(--reader-size) - 1.5px);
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
  font-size: var(--reader-size);
  line-height: 1.7;
  color: #000000;
}
.bullet-lead {
  font-weight: 700;
  color: #000000;
}
.bullet-zh {
  margin-top: 3px;
  font-size: calc(var(--reader-size) - 1.5px);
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
.table-wrap {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  margin: 14px 0 20px;
}
.tb-table {
  width: 100%;
  min-width: 480px;
  border-collapse: collapse;
  font-size: calc(var(--reader-size) - 1.5px);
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
  font-size: var(--reader-size);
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
  font-size: calc(var(--reader-size) + 0.5px);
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
  font-size: calc(var(--reader-size) - 1px);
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

/* Instant Offline Dictionary Popover & Right-Click Context Menu */
.sel-bar {
  position: fixed;
  display: none;
  background: #FFFFFF;
  color: #000000;
  border: 1px solid #94A3B8;
  border-radius: 7px;
  padding: 10px 12px;
  font-size: 12.5px;
  z-index: 80;
  max-width: 310px;
  min-width: 220px;
  box-shadow: 0 10px 28px rgba(0,0,0,0.14);
}
.sel-pop-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
  margin-bottom: 4px;
}
.sel-pop-word {
  font-family: var(--serif);
  font-size: 15px;
  font-weight: 700;
  color: #000000;
}
.sel-pop-phon {
  font-family: var(--mono);
  font-size: 11px;
  color: #333333;
}
.sel-pop-zh {
  font-size: 12.5px;
  color: #000000;
  line-height: 1.5;
  margin-bottom: 4px;
}
.sel-pop-en {
  font-size: 12px;
  color: #222222;
  line-height: 1.45;
  margin-bottom: 8px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.sel-pop-actions {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  padding-top: 6px;
  border-top: 1px solid var(--border);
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
/* Notes Tab */
.note-composer {
  background: var(--bg);
  border: 1px solid var(--border-strong);
  border-radius: 6px;
  padding: 12px;
  margin-bottom: 14px;
}
.note-quote {
  font-size: 12.5px;
  color: #000000;
  background: #F8FAFC;
  border-left: 3px solid var(--accent);
  padding: 6px 8px;
  margin-bottom: 8px;
  line-height: 1.5;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 6px;
}
.note-textarea {
  width: 100%;
  min-height: 68px;
  resize: vertical;
  padding: 8px 9px;
  border: 1px solid var(--border-strong);
  border-radius: 4px;
  font-family: var(--sans);
  font-size: 13px;
  color: #000000;
  background: var(--bg);
  outline: none;
  line-height: 1.55;
}
.note-textarea:focus { border-color: var(--accent); }
.note-cat-row {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
  margin-bottom: 10px;
}
.note-card {
  border-bottom: 1px solid var(--border);
  padding: 11px 0;
}
.note-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
  font-size: 11.5px;
  color: #222222;
  margin-bottom: 5px;
}
.note-tag {
  font-family: var(--mono);
  font-size: 11px;
  font-weight: 600;
  padding: 1px 6px;
  border: 1px solid var(--border-strong);
  border-radius: 3px;
  background: var(--bg);
  color: #000000;
}
.note-body {
  font-size: 13.5px;
  color: #000000;
  line-height: 1.6;
  white-space: pre-wrap;
}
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
        <div style="display:inline-flex;align-items:center;gap:4px;margin-right:4px;">
          <button class="btn" id="btn-font-dec" title="缩小字号">A-</button>
          <span id="font-size-label" style="font-family:var(--mono);font-size:11.5px;min-width:32px;text-align:center;">15px</span>
          <button class="btn" id="btn-font-inc" title="放大字号">A+</button>
        </div>
        <button class="btn" id="btn-en-only">English Only</button>
        <button class="btn active" id="btn-bilingual">Bilingual</button>
        <button class="btn mobile-only" id="btn-mobile-insp">词典 / 生词本 (<span id="mobile-wb-cnt">0</span>)</button>
      </div>
    </div>
    <article class="article" id="article"></article>
  </main>

  <!-- RIGHT: DICTIONARY, WORDBOOK & NOTES -->
  <aside class="inspector">
    <div class="insp-tabs" style="grid-template-columns: 1fr 1fr 1fr auto;">
      <button class="insp-tab active" data-tab="dict">词典</button>
      <button class="insp-tab" data-tab="wb" id="wb-tab-btn">生词 (0)</button>
      <button class="insp-tab" data-tab="notes" id="notes-tab-btn">笔记 (0)</button>
      <button class="icon-btn mobile-only" id="btn-close-insp" title="关闭" style="margin:6px;">✕</button>
    </div>
    <div class="insp-body" id="insp-body"></div>
  </aside>
</div>

<div class="drawer-backdrop" id="drawer-backdrop"></div>

<div class="sel-bar" id="sel-bar"></div>
<div class="ctx-menu" id="ctx-menu">
  <div class="ctx-header" id="ctx-word"></div>
  <button class="ctx-item primary" id="ctx-lookup"><span>查看释义 (Show Definition)</span></button>
  <button class="ctx-item primary" id="ctx-add"><span>+ 加入生词本 (Add to Wordbook)</span></button>
  <button class="ctx-item primary" id="ctx-note"><span>+ 添加笔记 (Add Note)</span></button>
  <button class="ctx-item" id="ctx-speak"><span>朗读发音 (Listen)</span></button>
  <button class="ctx-item" id="ctx-copy"><span>复制文本 (Copy)</span></button>
</div>

<script>
const GLOSSARY = __GLOSSARY_JSON__;
const CHAPTERS = __CHAPTERS_JSON__;
const OFFLINE_DICT = __OFFLINE_DICT_JSON__;

const WB_KEY = 'is5113_reader_wordbook_v2';
const NOTES_KEY = 'is5113_reader_notes_v1';
const DONE_KEY = 'is5113_reader_verified_v2';
const CHAPTER_KEY = 'is5113_last_chapter_v1';
const SCROLL_KEY = 'is5113_scroll_pos_v1';
const LANG_KEY = 'is5113_lang_mode_v1';

// Wordbook & Notes state
let wordbook = [];
let notes = [];
let verifiedChapters = {};
let scrollPositions = {};
try { wordbook = JSON.parse(localStorage.getItem(WB_KEY) || '[]'); } catch(e) { wordbook = []; }
try { notes = JSON.parse(localStorage.getItem(NOTES_KEY) || '[]'); } catch(e) { notes = []; }
try { verifiedChapters = JSON.parse(localStorage.getItem(DONE_KEY) || '{}'); } catch(e) { verifiedChapters = {}; }
try { scrollPositions = JSON.parse(localStorage.getItem(SCROLL_KEY) || '{}'); } catch(e) { scrollPositions = {}; }

function saveState() {
  try {
    localStorage.setItem(WB_KEY, JSON.stringify(wordbook));
    localStorage.setItem(NOTES_KEY, JSON.stringify(notes));
    localStorage.setItem(DONE_KEY, JSON.stringify(verifiedChapters));
  } catch(e) {}
  updateCounts();
}

let noteFilter = 'all';
let pendingNoteQuote = '';
let editingNoteId = null;
const NOTE_CATS = ['考点摘录', '案例思路', '疑问待查', '背诵口诀'];

function getInitialChapterId() {
  const hashMatch = (window.location.hash || '').match(/^#m(\d+)$/i);
  if (hashMatch) {
    const id = Number(hashMatch[1]);
    if (CHAPTERS.some(c => c.id === id)) return id;
  }
  try {
    const saved = Number(localStorage.getItem(CHAPTER_KEY));
    if (CHAPTERS.some(c => c.id === saved)) return saved;
  } catch(e) {}
  return 1;
}

function setChapter(id, restoreScroll) {
  currentChapterId = id;
  try {
    localStorage.setItem(CHAPTER_KEY, String(id));
    if (history.replaceState) history.replaceState(null, '', '#m' + id);
  } catch(e) {}
  renderTOC();
  renderChapter();
  const col = document.getElementById('reader-col');
  col.scrollTop = restoreScroll && scrollPositions[id] ? scrollPositions[id] : 0;
}

let currentChapterId = getInitialChapterId();
let currentTerm = null;
let currentInspEntry = null; // supports both GLOSSARY terms and OFFLINE_DICT words
let inspTab = 'dict';

// Unified Offline Lookup: GLOSSARY (85 flagship terms) -> OFFLINE_DICT (3,086+ words + stemming)
function lookupOffline(rawPhrase) {
  if (!rawPhrase) return null;
  const clean = rawPhrase.trim().replace(/^[^a-zA-Z0-9]+|[^a-zA-Z0-9]+$/g, '');
  if (!clean) return null;
  // 1. Check flagship GLOSSARY
  const gKey = Object.keys(GLOSSARY).find(k => k.toLowerCase() === clean.toLowerCase());
  if (gKey) {
    const g = GLOSSARY[gKey];
    return { term: gKey, phonetic: '', en_def: g.en_def, zh_def: g.zh_def || '', usage: g.usage || '', zh: g.zh || '', m: g.m, source: 'glossary' };
  }
  // 2. Check OFFLINE_DICT (exact + morphological fallback)
  const low = clean.toLowerCase();
  const candidates = [low];
  if (low.endsWith('ies') && low.length > 4) candidates.push(low.slice(0, -3) + 'y');
  if (low.endsWith('ied') && low.length > 4) candidates.push(low.slice(0, -3) + 'y');
  for (const suf of ['s', 'es', 'ed', 'ing', 'ly', 'er', 'est']) {
    if (low.endsWith(suf) && low.length - suf.length >= 3) {
      const base = low.slice(0, -suf.length);
      candidates.push(base);
      if (['ed', 'ing', 'er', 'est'].includes(suf)) candidates.push(base + 'e');
    }
  }
  for (const c of candidates) {
    if (OFFLINE_DICT[c]) {
      const d = OFFLINE_DICT[c];
      return { term: clean, phonetic: d.p || '', en_def: d.e || '', zh_def: d.z || '', usage: '', zh: '', m: currentChapterId, source: 'dict' };
    }
  }
  return null;
}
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
  document.getElementById('wb-tab-btn').textContent = `生词 (${wordbook.length})`;
  const ntab = document.getElementById('notes-tab-btn');
  if (ntab) ntab.textContent = `笔记 (${notes.length})`;
  const mcnt = document.getElementById('mobile-wb-cnt');
  if (mcnt) mcnt.textContent = wordbook.length + notes.length;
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
      closeMobileDrawers();
      setChapter(Number(b.dataset.cid), false);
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
        html += `<div class="table-wrap"><table class="tb-table"><thead><tr>${b.headers.map(h => `<th>${parseTerms(h)}</th>`).join('')}</tr></thead><tbody>`;
        b.rows.forEach(r => {
          html += `<tr>${r.map(c => `<td>${parseTerms(c)}</td>`).join('')}</tr>`;
        });
        html += `</tbody></table></div>`;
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
      currentInspEntry = lookupOffline(currentTerm);
      inspTab = 'dict';
      setActiveInspTab();
      refreshTermHighlights();
      renderInspector();
      openMobileInspectorIfNarrow();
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
  if (prev) prev.onclick = () => setChapter(currentChapterId - 1, false);
  const next = document.getElementById('next-ch');
  if (next) next.onclick = () => setChapter(currentChapterId + 1, false);
}

function setActiveInspTab() {
  document.querySelectorAll('.insp-tab').forEach(t => {
    t.classList.toggle('active', t.dataset.tab === inspTab);
  });
}

function downloadFile(filename, content, mime) {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = filename;
  document.body.appendChild(a); a.click();
  document.body.removeChild(a);
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function openNoteComposer(quoteText) {
  pendingNoteQuote = (quoteText || '').trim();
  editingNoteId = null;
  inspTab = 'notes';
  setActiveInspTab();
  renderInspector();
  openMobileInspectorIfNarrow();
  setTimeout(() => {
    const ta = document.getElementById('note-input');
    if (ta) ta.focus();
  }, 30);
}

function renderNotesTab(body) {
  const filtered = notes.filter(n => noteFilter === 'all' || n.cat === noteFilter);
  const editing = editingNoteId ? notes.find(n => n.id === editingNoteId) : null;
  const activeQuote = editing ? (editing.quote || '') : pendingNoteQuote;
  const activeText = editing ? (editing.text || '') : '';
  const activeCat = editing ? (editing.cat || NOTE_CATS[0]) : NOTE_CATS[0];

  body.innerHTML = `
    <div class="wb-controls" style="flex-wrap:wrap;">
      <span style="font-size:12.5px;font-weight:700;">共 ${notes.length} 条笔记</span>
      <div style="display:flex;gap:5px;">
        <button class="btn" id="notes-export-md">导出 MD</button>
        <button class="btn" id="notes-copy">复制全部</button>
      </div>
    </div>

    <div class="note-composer">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;gap:6px;">
        <span style="font-size:12px;font-weight:700;">${editing ? '编辑笔记' : `新建笔记 · Module ${currentChapterId}`}</span>
        <select id="note-cat-sel" class="btn" style="padding:3px 8px;font-size:12px;">
          ${NOTE_CATS.map(c => `<option value="${c}" ${c === activeCat ? 'selected' : ''}>${c}</option>`).join('')}
        </select>
      </div>
      ${activeQuote ? `
        <div class="note-quote">
          <span>“${activeQuote}”</span>
          <button class="wb-rm" id="note-clear-quote" title="移除摘录">✕</button>
        </div>
      ` : ''}
      <textarea id="note-input" class="note-textarea" placeholder="写下你的理解、答题思路或记忆口诀 (Ctrl+Enter 快速保存)...">${activeText}</textarea>
      <div style="display:flex;justify-content:flex-end;gap:6px;margin-top:8px;">
        ${editing ? `<button class="btn" id="note-cancel-edit">取消</button>` : ''}
        <button class="btn btn-accent" id="note-save-btn">${editing ? '更新笔记' : '保存笔记'}</button>
      </div>
    </div>

    <div class="note-cat-row">
      <button class="btn ${noteFilter === 'all' ? 'active' : ''}" data-nf="all">全部</button>
      ${NOTE_CATS.map(c => `<button class="btn ${noteFilter === c ? 'active' : ''}" data-nf="${c}">${c}</button>`).join('')}
    </div>

    <div>
      ${filtered.length ? filtered.map(n => `
        <div class="note-card">
          <div class="note-meta">
            <div>
              <span class="note-tag">${n.cat}</span>
              <span style="margin-left:6px;font-family:var(--mono);">M${n.m}</span>
            </div>
            <div style="display:flex;gap:8px;">
              <button class="wb-rm" data-nedit="${n.id}">编辑</button>
              <button class="wb-rm" data-ndel="${n.id}">删除</button>
            </div>
          </div>
          ${n.quote ? `<div class="note-quote" style="margin-bottom:6px;"><span>“${n.quote}”</span></div>` : ''}
          ${n.text ? `<div class="note-body">${n.text.replace(/</g, '&lt;')}</div>` : ''}
        </div>
      `).join('') : `<div class="dict-empty">暂无笔记。选中网页中任意句子，右键点击「+ 添加笔记」即可带原文摘录记笔记。</div>`}
    </div>
  `;

  const clearQ = document.getElementById('note-clear-quote');
  if (clearQ) clearQ.onclick = () => { pendingNoteQuote = ''; if (editing) editing.quote = ''; renderInspector(); };

  const saveFn = () => {
    const text = document.getElementById('note-input').value.trim();
    const cat = document.getElementById('note-cat-sel').value;
    if (!text && !activeQuote) return;
    if (editing) {
      editing.text = text;
      editing.cat = cat;
      editingNoteId = null;
    } else {
      notes.unshift({
        id: 'n_' + Date.now() + '_' + Math.random().toString(36).slice(2, 6),
        m: currentChapterId,
        cat,
        quote: pendingNoteQuote,
        text,
        createdAt: new Date().toISOString()
      });
      pendingNoteQuote = '';
    }
    saveState();
    renderInspector();
  };
  document.getElementById('note-save-btn').onclick = saveFn;
  document.getElementById('note-input').onkeydown = (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') saveFn();
  };
  const cancelEdit = document.getElementById('note-cancel-edit');
  if (cancelEdit) cancelEdit.onclick = () => { editingNoteId = null; renderInspector(); };

  body.querySelectorAll('[data-nf]').forEach(b => {
    b.onclick = () => { noteFilter = b.dataset.nf; renderInspector(); };
  });
  body.querySelectorAll('[data-nedit]').forEach(b => {
    b.onclick = () => { editingNoteId = b.dataset.nedit; renderInspector(); };
  });
  body.querySelectorAll('[data-ndel]').forEach(b => {
    b.onclick = () => {
      notes = notes.filter(x => x.id !== b.dataset.ndel);
      if (editingNoteId === b.dataset.ndel) editingNoteId = null;
      saveState(); renderInspector();
    };
  });

  document.getElementById('notes-copy').onclick = () => {
    const txt = notes.map((n, i) => `${i + 1}. [${n.cat} · M${n.m}]${n.quote ? `\n> ${n.quote}` : ''}${n.text ? `\n${n.text}` : ''}`).join('\n\n');
    navigator.clipboard && navigator.clipboard.writeText(txt).then(() => alert('已复制全部笔记到剪贴板！'));
  };
  document.getElementById('notes-export-md').onclick = () => {
    const lines = ['# IS5113 学习笔记\n'];
    notes.forEach((n, i) => {
      lines.push(`## ${i + 1}. [${n.cat}] Module ${n.m}`);
      if (n.quote) lines.push(`> ${n.quote}\n`);
      if (n.text) lines.push(n.text + '\n');
    });
    downloadFile('IS5113_Notes.md', lines.join('\n'), 'text/markdown;charset=utf-8');
  };
}

function renderInspector() {
  const body = document.getElementById('insp-body');
  if (inspTab === 'notes') {
    renderNotesTab(body);
    return;
  }
  if (inspTab === 'dict') {
    const entry = currentInspEntry || (currentTerm ? lookupOffline(currentTerm) : null);
    if (!entry) {
      body.innerHTML = `
        <div class="dict-empty">
          <p style="font-weight:700;color:#000;margin-bottom:8px;">Offline Bilingual Dictionary (3,000+ Words)</p>
          <p>点击正文虚线术语，或<strong>双击 / 划选网页中任意英文单词</strong>，即可立刻查看离线英英 + 中文释义。</p>
          <p style="margin-top:10px;">右键点击选中单词可直接<strong>查看释义</strong>或<strong>加入生词本</strong>（自动带入中英文释义，无需手动查词）。</p>
        </div>
      `;
      return;
    }
    const saved = isSaved(entry.term);
    const inspEnOnly = document.querySelector('.inspector').classList.contains('insp-en-only');
    body.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;">
        <div>
          <div class="dict-term">${entry.term}</div>
          ${entry.phonetic ? `<div class="dict-meta">/${entry.phonetic}/</div>` : ''}
          ${entry.zh ? `<div class="dict-zh-title">${entry.zh}</div>` : ''}
          <div class="dict-meta">${entry.source === 'glossary' ? `Module ${entry.m} · Core Concept` : `Offline Dictionary · M${entry.m || currentChapterId}`}</div>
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
        ${entry.en_def ? `<div class="dict-en">${entry.en_def}</div>` : ''}
        ${entry.zh_def ? `<div class="dict-zh-def">${entry.zh_def}</div>` : ''}
      </div>
      ${entry.usage ? `
      <div class="dict-section">
        <div class="dict-label">Exam Usage Example · 考场例句</div>
        <div class="dict-usage">${entry.usage}</div>
      </div>` : ''}
    `;
    document.getElementById('dict-lang-btn').onclick = () => {
      document.querySelector('.inspector').classList.toggle('insp-en-only');
      renderInspector();
    };
    document.getElementById('dict-save-btn').onclick = () => {
      if (isSaved(entry.term)) {
        toggleWordbook(entry.term);
      } else {
        toggleWordbook(entry.term, {
          term: entry.term,
          phonetic: entry.phonetic || '',
          en_def: entry.en_def || '',
          zh_def: entry.zh_def || '',
          usage: entry.usage || '',
          zh: entry.zh || '',
          m: entry.m || currentChapterId,
          custom: false
        });
      }
    };
    document.getElementById('dict-speak-btn').onclick = () => speak(entry.term);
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
      <div class="wb-controls" style="flex-wrap:wrap;">
        <button class="btn ${wbDrillActive ? 'active' : 'btn-accent'}" id="wb-drill-toggle">
          ${wbDrillActive ? 'Close EN-EN Drill' : 'Practice EN → EN'}
        </button>
        <div style="display:flex;gap:5px;flex-wrap:wrap;">
          <button class="btn" id="wb-export-md" title="下载 Markdown 笔记">导出 MD</button>
          <button class="btn" id="wb-export-csv" title="下载 CSV (Excel / Anki 可直接打开)">导出 CSV</button>
          <button class="btn" id="wb-copy">复制</button>
        </div>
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
      const txt = wordbook.map(w => `${w.term} (M${w.m || ''})\n- EN: ${w.en_def || ''}\n- ZH: ${w.zh_def || w.zh || ''}\n- Usage: ${w.usage || ''}`).join('\n\n');
      navigator.clipboard && navigator.clipboard.writeText(txt).then(() => alert('已复制生词本到剪贴板！'));
    };
    document.getElementById('wb-export-md').onclick = () => {
      const lines = ['# IS5113 Wordbook (生词本)\n'];
      wordbook.forEach((w, i) => {
        lines.push(`## ${i + 1}. ${w.term}${w.phonetic ? ` /${w.phonetic}/` : ''} (Module ${w.m || ''})`);
        if (w.zh) lines.push(`- **中文名称**: ${w.zh}`);
        if (w.en_def) lines.push(`- **English Definition**: ${w.en_def}`);
        if (w.zh_def) lines.push(`- **中文释义**: ${w.zh_def}`);
        if (w.usage) lines.push(`- **Exam Usage**: ${w.usage}`);
        lines.push('');
      });
      downloadFile('IS5113_Wordbook.md', lines.join('\n'), 'text/markdown;charset=utf-8');
    };
    document.getElementById('wb-export-csv').onclick = () => {
      const esc = s => '"' + String(s || '').replace(/"/g, '""') + '"';
      const rows = [['Term', 'Phonetic', 'Module', 'Chinese', 'English Definition', 'Chinese Definition', 'Exam Usage']];
      wordbook.forEach(w => rows.push([w.term, w.phonetic || '', 'M' + (w.m || ''), w.zh || '', w.en_def || '', w.zh_def || '', w.usage || '']));
      const csv = '\uFEFF' + rows.map(r => r.map(esc).join(',')).join('\r\n');
      downloadFile('IS5113_Wordbook.csv', csv, 'text/csv;charset=utf-8');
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
        const hit = lookupOffline(el.dataset.w);
        if (hit) {
          currentTerm = hit.term;
          currentInspEntry = hit;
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

// Language toggle (persisted)
function applyLangMode(mode) {
  const enOnly = mode === 'en';
  document.body.classList.toggle('en-only', enOnly);
  document.getElementById('btn-en-only').classList.toggle('active', enOnly);
  document.getElementById('btn-bilingual').classList.toggle('active', !enOnly);
  try { localStorage.setItem(LANG_KEY, mode); } catch(e) {}
}
applyLangMode(localStorage.getItem(LANG_KEY) || 'bi');
document.getElementById('btn-en-only').onclick = () => applyLangMode('en');
document.getElementById('btn-bilingual').onclick = () => applyLangMode('bi');

// Save scroll position per chapter (throttled)
let scrollTimer = null;
document.getElementById('reader-col').addEventListener('scroll', () => {
  if (scrollTimer) return;
  scrollTimer = setTimeout(() => {
    scrollTimer = null;
    scrollPositions[currentChapterId] = document.getElementById('reader-col').scrollTop;
    try { localStorage.setItem(SCROLL_KEY, JSON.stringify(scrollPositions)); } catch(e) {}
  }, 250);
});

// Inspector tabs
document.querySelectorAll('.insp-tab').forEach(t => {
  t.onclick = () => {
    inspTab = t.dataset.tab;
    setActiveInspTab();
    renderInspector();
  };
});

// Font Size Controls (13px - 22px, persisted)
const FONT_KEY = 'is5113_font_size_v1';
let readerFontSize = Number(localStorage.getItem(FONT_KEY)) || 15;
function applyFontSize(sz) {
  readerFontSize = Math.min(22, Math.max(13, sz));
  document.documentElement.style.setProperty('--reader-size', readerFontSize + 'px');
  document.getElementById('font-size-label').textContent = readerFontSize + 'px';
  try { localStorage.setItem(FONT_KEY, String(readerFontSize)); } catch(e) {}
}
applyFontSize(readerFontSize);
document.getElementById('btn-font-dec').onclick = () => applyFontSize(readerFontSize - 1);
document.getElementById('btn-font-inc').onclick = () => applyFontSize(readerFontSize + 1);

// Sidebar Collapse / Expand & Mobile Responsive Drawers
const SIDEBAR_KEY = 'is5113_sidebar_collapsed_v1';
const backdrop = document.getElementById('drawer-backdrop');
function isNarrow() { return window.innerWidth <= 960; }
function closeMobileDrawers() {
  document.body.classList.remove('mobile-toc-open', 'mobile-insp-open');
  backdrop.classList.remove('open');
}
function openMobileInspectorIfNarrow() {
  if (!isNarrow()) return;
  document.body.classList.remove('mobile-toc-open');
  document.body.classList.add('mobile-insp-open');
  backdrop.classList.add('open');
}
function toggleSidebar() {
  if (isNarrow()) {
    const opening = !document.body.classList.contains('mobile-toc-open');
    closeMobileDrawers();
    if (opening) {
      document.body.classList.add('mobile-toc-open');
      backdrop.classList.add('open');
    }
  } else {
    document.body.classList.toggle('sidebar-collapsed');
    try { localStorage.setItem(SIDEBAR_KEY, document.body.classList.contains('sidebar-collapsed') ? '1' : '0'); } catch(e) {}
  }
}
if (localStorage.getItem(SIDEBAR_KEY) === '1') {
  document.body.classList.add('sidebar-collapsed');
}
document.getElementById('btn-collapse-sidebar').onclick = toggleSidebar;
document.getElementById('btn-toggle-sidebar').onclick = toggleSidebar;
document.getElementById('btn-mobile-insp').onclick = openMobileInspectorIfNarrow;
document.getElementById('btn-close-insp').onclick = closeMobileDrawers;
backdrop.onclick = closeMobileDrawers;

// Global Selection + Right-Click Context Menu to add ANY word/phrase on the page to Wordbook
const selBar = document.getElementById('sel-bar');
const ctxMenu = document.getElementById('ctx-menu');
let pendingSelection = '';
let pendingContext = '';

function getSelectedTextWithContext() {
  const s = window.getSelection ? window.getSelection() : null;
  if (!s || s.isCollapsed) return null;
  const txt = s.toString().trim();
  if (txt.length < 2 || txt.length > 600) return null;
  const node = s.anchorNode;
  const ctx = node && node.textContent ? node.textContent.trim().slice(0, 140) : '';
  return { txt, ctx, range: s.getRangeAt(0) };
}

function openInInspector(phrase, contextSnippet) {
  const hit = lookupOffline(phrase);
  if (hit) {
    currentTerm = hit.term;
    currentInspEntry = hit;
  } else {
    currentTerm = phrase;
    currentInspEntry = {
      term: phrase,
      phonetic: '',
      en_def: contextSnippet ? `Context: "${contextSnippet}"` : 'Phrase from Module ' + currentChapterId,
      zh_def: '（离线词典未收录该短语，可加入生词本后补充笔记）',
      usage: '',
      zh: '',
      m: currentChapterId,
      source: 'custom'
    };
  }
  inspTab = 'dict';
  setActiveInspTab();
  refreshTermHighlights();
  renderInspector();
  openMobileInspectorIfNarrow();
}

function addSelectionToWordbook(phrase, contextSnippet) {
  const hit = lookupOffline(phrase);
  if (hit) {
    if (!isSaved(hit.term)) {
      toggleWordbook(hit.term, {
        term: hit.term,
        phonetic: hit.phonetic || '',
        en_def: hit.en_def || '',
        zh_def: hit.zh_def || '',
        usage: hit.usage || '',
        zh: hit.zh || '',
        m: hit.m || currentChapterId,
        custom: false
      });
    }
    currentTerm = hit.term;
    currentInspEntry = hit;
    inspTab = 'wb';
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

function showSelectionPopover(info) {
  const hit = lookupOffline(info.txt);
  const rect = info.range.getBoundingClientRect();
  pendingSelection = info.txt;
  pendingContext = info.ctx;
  const saved = isSaved(hit ? hit.term : info.txt);

  if (hit) {
    selBar.innerHTML = `
      <div class="sel-pop-head">
        <span class="sel-pop-word">${hit.term}</span>
        ${hit.phonetic ? `<span class="sel-pop-phon">/${hit.phonetic}/</span>` : ''}
      </div>
      ${hit.zh_def ? `<div class="sel-pop-zh">${hit.zh_def}</div>` : (hit.zh ? `<div class="sel-pop-zh">${hit.zh}</div>` : '')}
      ${hit.en_def ? `<div class="sel-pop-en">${hit.en_def}</div>` : ''}
      <div class="sel-pop-actions">
        <button class="btn ${saved ? 'active' : 'btn-accent'}" id="pop-add">${saved ? '已在生词本' : '+ 生词本'}</button>
        <button class="btn" id="pop-note">+ 记笔记</button>
        <button class="btn" id="pop-insp">详看</button>
        <button class="btn" id="pop-speak">发音</button>
      </div>
    `;
  } else {
    selBar.innerHTML = `
      <div class="sel-pop-head"><span class="sel-pop-word" style="font-size:13px;">${info.txt.slice(0, 46)}${info.txt.length > 46 ? '…' : ''}</span></div>
      <div class="sel-pop-actions" style="border-top:none;padding-top:2px;">
        <button class="btn btn-accent" id="pop-note">+ 记笔记</button>
        <button class="btn ${saved ? 'active' : ''}" id="pop-add">${saved ? '已在生词本' : '+ 生词本'}</button>
        <button class="btn" id="pop-speak">发音</button>
      </div>
    `;
  }

  selBar.style.display = 'block';
  const popW = selBar.offsetWidth || 260;
  const popH = selBar.offsetHeight || 110;
  const left = Math.min(window.innerWidth - popW - 12, Math.max(12, rect.left + rect.width / 2 - popW / 2));
  const top = rect.top - popH - 10 > 12 ? rect.top - popH - 10 : Math.min(window.innerHeight - popH - 12, rect.bottom + 10);
  selBar.style.left = left + 'px';
  selBar.style.top = top + 'px';

  document.getElementById('pop-add').onclick = () => {
    selBar.style.display = 'none';
    addSelectionToWordbook(pendingSelection, pendingContext);
    window.getSelection().removeAllRanges();
  };
  document.getElementById('pop-note').onclick = () => {
    selBar.style.display = 'none';
    openNoteComposer(pendingSelection);
    window.getSelection().removeAllRanges();
  };
  const inspBtn = document.getElementById('pop-insp');
  if (inspBtn) {
    inspBtn.onclick = () => {
      selBar.style.display = 'none';
      openInInspector(pendingSelection, pendingContext);
      window.getSelection().removeAllRanges();
    };
  }
  document.getElementById('pop-speak').onclick = () => speak(pendingSelection);
}

document.addEventListener('mouseup', (e) => {
  if (e.target.closest('#sel-bar') || e.target.closest('#ctx-menu') || e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
  ctxMenu.style.display = 'none';
  const info = getSelectedTextWithContext();
  if (info) {
    showSelectionPopover(info);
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
    const hit = lookupOffline(pendingSelection);
    document.getElementById('ctx-word').textContent = hit && hit.zh_def
      ? `${pendingSelection} · ${hit.zh_def.slice(0, 18)}`
      : pendingSelection;
    document.getElementById('ctx-add').innerHTML = isSaved(hit ? hit.term : pendingSelection)
      ? '<span>已在生词本中 (View in Wordbook)</span>'
      : '<span>+ 加入生词本 (自动带释义)</span>';
    const x = Math.min(window.innerWidth - 230, e.clientX);
    const y = Math.min(window.innerHeight - 170, e.clientY);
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

document.getElementById('ctx-lookup').onclick = () => {
  ctxMenu.style.display = 'none';
  if (!pendingSelection) return;
  openInInspector(pendingSelection, pendingContext);
  window.getSelection().removeAllRanges();
};
document.getElementById('ctx-add').onclick = () => {
  ctxMenu.style.display = 'none';
  if (!pendingSelection) return;
  addSelectionToWordbook(pendingSelection, pendingContext);
  window.getSelection().removeAllRanges();
};
document.getElementById('ctx-note').onclick = () => {
  ctxMenu.style.display = 'none';
  if (!pendingSelection) return;
  openNoteComposer(pendingSelection);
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

// Init (restore last chapter & scroll position from localStorage)
updateCounts();
setChapter(currentChapterId, true);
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
    dict_path = out_dir / "offline_dict.json"
    offline_dict_json = dict_path.read_text(encoding="utf-8") if dict_path.exists() else "{}"
    html = (
        HTML_TEMPLATE
        .replace("__GLOSSARY_JSON__", json.dumps(merged_glossary, ensure_ascii=False))
        .replace("__CHAPTERS_JSON__", json.dumps(CHAPTERS, ensure_ascii=False))
        .replace("__OFFLINE_DICT_JSON__", offline_dict_json)
    )
    out_path = out_dir / "index.html"
    out_path.write_text(html, encoding="utf-8")
    print(f"Generated {out_path} ({len(html):,} bytes, {len(GLOSSARY)} glossary terms, {len(CHAPTERS)} chapters)")

if __name__ == "__main__":
    main()
