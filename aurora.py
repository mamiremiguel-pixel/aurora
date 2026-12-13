<!DOCTYPE html>
<!--
  AURELIA — single-file Gemini chat app.
  1. Get a free API key: https://aistudio.google.com/app/apikey
  2. Open this file in Chrome, Edge or Safari (double-click works; or run: python3 -m http.server 8000).
  3. Click "Add API key" (or Settings), paste the key, choose a model, save.
  Sections in the script: state, Markdown, persistence, Gemini engine, canvas, wiring.
-->
<html lang="en" class="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AURELIA — Executive Cognitive Core</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://generativelanguage.googleapis.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<script src="https://cdn.tailwindcss.com/3.4.17"></script>
<script>
tailwind.config = {
  darkMode: 'class',
  theme: { extend: {
    fontFamily: { display: ['Cinzel','serif'], sans: ['Plus Jakarta Sans','sans-serif'], mono: ['JetBrains Mono','monospace'] },
    colors: {
      obsidian: { 950:'#070709', 900:'#0D0E12', 850:'#13151B', 800:'#1A1D24', 700:'#262A34' },
      champagne: { 100:'#FBF7EE', 200:'#F2E5C6', 300:'#E5CD96', 400:'#D4AF37', 500:'#B89228', 600:'#8F6F1B' }
    }
  } }
}
</script>
<script src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/atom-one-dark.min.css">
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
<script src="https://unpkg.com/lucide@0.453.0"></script>
<style>
::-webkit-scrollbar{width:5px;height:5px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:rgba(212,175,55,.2);border-radius:9999px}
::-webkit-scrollbar-thumb:hover{background:rgba(212,175,55,.45)}
:focus-visible{outline:2px solid rgba(212,175,55,.7);outline-offset:2px}
.gold-hairline{border-color:rgba(212,175,55,.16)}
.gold-glow{box-shadow:0 0 30px -10px rgba(212,175,55,.22)}
.glass-panel{background:rgba(13,14,18,.82);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px)}

.markdown-body{line-height:1.75;font-size:.95rem;color:#E4E4E7;word-wrap:break-word;overflow-wrap:anywhere}
.markdown-body p{margin-bottom:1rem}.markdown-body p:last-child{margin-bottom:0}
.markdown-body h1,.markdown-body h2,.markdown-body h3,.markdown-body h4{color:#FBF7EE;font-weight:600;margin:1.4rem 0 .65rem;letter-spacing:-.01em}
.markdown-body h1{font-size:1.35rem;border-bottom:1px solid rgba(212,175,55,.2);padding-bottom:.35rem}
.markdown-body h2{font-size:1.18rem}.markdown-body h3{font-size:1.03rem;color:#E5CD96}
.markdown-body ul,.markdown-body ol{margin-bottom:1rem;padding-left:1.4rem}
.markdown-body ul{list-style:disc}.markdown-body ol{list-style:decimal}
.markdown-body li{margin-bottom:.35rem}.markdown-body li::marker{color:#D4AF37}
.markdown-body strong{color:#FBF7EE;font-weight:600}
.markdown-body a{color:#E5CD96;text-decoration:underline;text-underline-offset:3px}
.markdown-body blockquote{border-left:2px solid #D4AF37;padding:.55rem 1rem;margin:1rem 0;color:#D4D4D8;background:linear-gradient(90deg,rgba(212,175,55,.08),transparent);border-radius:0 .5rem .5rem 0}
.markdown-body table{width:100%;border-collapse:collapse;margin:1rem 0;font-size:.86rem;display:block;overflow-x:auto}
.markdown-body th,.markdown-body td{border:1px solid #262A34;padding:.6rem .85rem;text-align:left}
.markdown-body th{background:#13151B;color:#E5CD96;font-weight:600;font-size:.75rem;letter-spacing:.05em}
.markdown-body tr:nth-child(even){background:rgba(255,255,255,.015)}
.markdown-body hr{border:0;border-top:1px solid rgba(212,175,55,.18);margin:1.2rem 0}
.markdown-body :not(pre)>code{font-family:'JetBrains Mono',monospace;background:rgba(212,175,55,.12);color:#F2E5C6;padding:.15rem .4rem;border-radius:.35rem;font-size:.84em;border:1px solid rgba(212,175,55,.2)}
.code-block-wrapper{margin:1rem 0;border-radius:.75rem;overflow:hidden;border:1px solid rgba(212,175,55,.2);background:#0B0C10}
.code-block-header{display:flex;justify-content:space-between;align-items:center;padding:.45rem .9rem;background:#13151B;border-bottom:1px solid #262A34;font-family:'JetBrains Mono',monospace;font-size:.72rem;color:#A1A1AA}
.code-block-wrapper pre{margin:0;padding:1rem;overflow-x:auto;font-family:'JetBrains Mono',monospace;font-size:.84rem;line-height:1.55}
.code-block-wrapper pre code{background:transparent!important;padding:0!important}

@keyframes pulseGold{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.45;transform:scale(.85)}}
.neural-pulse{animation:pulseGold 2s infinite ease-in-out}
@keyframes waveBar{0%,100%{height:6px}50%{height:18px}}
.brain-wave span{display:inline-block;width:2.5px;background:#D4AF37;border-radius:99px;animation:waveBar 1.1s infinite ease-in-out}
.brain-wave span:nth-child(2){animation-delay:.15s}.brain-wave span:nth-child(3){animation-delay:.3s}.brain-wave span:nth-child(4){animation-delay:.45s}
@keyframes bubbleEnter{from{opacity:0;transform:translateY(8px) scale(.99)}to{opacity:1;transform:none}}
.msg-enter{animation:bubbleEnter .24s cubic-bezier(.22,1,.36,1) both}
@keyframes panelReveal{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.panel-reveal{animation:panelReveal .22s cubic-bezier(.22,1,.36,1) both}
@keyframes panelExit{to{opacity:0;transform:translateY(8px)}}
.panel-exit{animation:panelExit .18s ease both}
@keyframes caret{50%{opacity:0}}
.stream-caret::after{content:'▍';color:#D4AF37;margin-left:2px;animation:caret 1s steps(1) infinite}

.smooth-drawer{transition:transform .28s cubic-bezier(.22,1,.36,1),margin .28s cubic-bezier(.22,1,.36,1)}
.smooth-modal-backdrop{transition:opacity .2s cubic-bezier(.22,1,.36,1)}
.smooth-modal-card{transition:transform .24s cubic-bezier(.22,1,.36,1),opacity .2s ease}
.fade-in-backdrop{transition:opacity .2s ease}

@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;transition-duration:.001ms!important;scroll-behavior:auto!important}
}
html body{background:radial-gradient(1100px 560px at 72% -12%,rgba(212,175,55,.08),transparent 60%),radial-gradient(800px 480px at -8% 112%,rgba(212,175,55,.05),transparent 55%),#070709}
.typing-dots span{display:inline-block;width:6px;height:6px;border-radius:99px;background:#D4AF37;margin-right:4px;animation:typingDot 1.2s infinite ease-in-out}
.typing-dots span:nth-child(2){animation-delay:.15s}.typing-dots span:nth-child(3){animation-delay:.3s}
@keyframes typingDot{0%,80%,100%{opacity:.25;transform:translateY(0)}40%{opacity:1;transform:translateY(-4px)}}
.font-display{font-feature-settings:"liga","kern"}
</style>
</head>
<body class="bg-obsidian-950 text-zinc-100 font-sans antialiased h-[100dvh] overflow-hidden flex selection:bg-champagne-400/30 selection:text-champagne-100">

<div id="mobile-backdrop" class="fixed inset-0 bg-black/70 backdrop-blur-sm z-30 hidden opacity-0 fade-in-backdrop"></div>

<!-- LEFT SIDEBAR -->
<aside id="left-sidebar" class="fixed lg:static inset-y-0 left-0 z-40 w-72 bg-obsidian-900 border-r gold-hairline flex flex-col transform -translate-x-full lg:translate-x-0 lg:ml-0 smooth-drawer shrink-0">
  <div class="h-14 px-4 border-b gold-hairline flex items-center justify-between shrink-0">
    <div class="flex items-center gap-2.5">
      <div class="w-8 h-8 rounded-xl bg-obsidian-850 border gold-hairline gold-glow flex items-center justify-center"><span class="font-display font-bold text-champagne-300">A</span></div>
      <span class="font-display font-semibold text-sm tracking-[0.2em] text-champagne-100">AURELIA</span>
    </div>
    <button id="sidebar-close" class="lg:hidden p-1.5 text-zinc-400 hover:text-white rounded-lg hover:bg-obsidian-800" aria-label="Close sidebar"><i data-lucide="x" class="w-4 h-4"></i></button>
  </div>
  <div class="p-3 shrink-0">
    <button id="new-chat-btn" class="w-full flex items-center justify-center gap-2 py-2.5 rounded-xl text-xs font-semibold bg-gradient-to-r from-champagne-500 to-champagne-400 hover:from-champagne-400 hover:to-champagne-300 text-obsidian-950 shadow-md transition-all active:scale-[.98]">
      <i data-lucide="plus" class="w-4 h-4"></i> New chat
    </button>
  </div>
  <div id="chat-list" class="flex-1 overflow-y-auto px-3 pb-2 space-y-1"></div>
  <div class="p-3 border-t gold-hairline space-y-1.5 shrink-0">
    <div class="grid grid-cols-2 gap-1.5">
      <button data-export="md" class="py-2 rounded-xl text-[11px] font-mono text-zinc-300 bg-obsidian-850 hover:bg-obsidian-800 border border-obsidian-700 transition-colors">Export .md</button>
      <button data-export="json" class="py-2 rounded-xl text-[11px] font-mono text-zinc-300 bg-obsidian-850 hover:bg-obsidian-800 border border-obsidian-700 transition-colors">Export .json</button>
    </div>
    <button data-open-settings class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-medium text-champagne-200 bg-obsidian-850 hover:bg-obsidian-800 border gold-hairline transition-colors">
      <span class="flex items-center gap-2"><i data-lucide="settings" class="w-4 h-4 text-champagne-400"></i> Settings</span>
      <span id="sidebar-key-dot" class="w-2 h-2 rounded-full bg-amber-500"></span>
    </button>
  </div>
</aside>

<!-- MAIN -->
<main class="flex-1 flex flex-col h-full min-w-0 bg-transparent relative">
  <header class="h-14 border-b gold-hairline glass-panel px-3 sm:px-5 flex items-center justify-between sticky top-0 z-20 gap-2 shrink-0">
    <div class="flex items-center gap-2.5 min-w-0">
      <button id="sidebar-collapse-btn" class="hidden lg:flex p-2 -ml-1 text-zinc-400 hover:text-champagne-200 rounded-xl hover:bg-obsidian-800 transition-colors" aria-label="Toggle sessions sidebar" title="Toggle sidebar"><i data-lucide="panel-left" class="w-5 h-5"></i></button>
      <button id="menu-btn" class="lg:hidden p-2 -ml-1 text-zinc-400 hover:text-champagne-200 rounded-xl hover:bg-obsidian-800" aria-label="Open sessions"><i data-lucide="menu" class="w-5 h-5"></i></button>
      <h1 id="header-chat-title" class="font-medium text-xs sm:text-sm text-zinc-200 truncate hidden sm:block">New chat</h1>
    </div>
    <div class="flex items-center gap-2 shrink-0">
      <div class="hidden items-center gap-2.5 text-[11px] font-mono text-zinc-400 bg-obsidian-900/90 border border-obsidian-700/70 px-3 py-1.5 rounded-xl">
        <span title="Time to first token" class="flex items-center gap-1"><i data-lucide="zap" class="w-3 h-3 text-champagne-400"></i><span id="telemetry-ttft">TTFT --</span></span>
        <span class="text-obsidian-700">|</span>
        <span title="Streaming speed" class="flex items-center gap-1"><i data-lucide="gauge" class="w-3 h-3 text-emerald-400"></i><span id="telemetry-tps">-- t/s</span></span>
        <span class="text-obsidian-700">|</span>
        <span title="Context window load" class="flex items-center gap-1"><i data-lucide="database" class="w-3 h-3 text-champagne-400"></i><span id="telemetry-tokens">0 tok</span></span>
      </div>
      <div class="flex items-center bg-obsidian-850 border gold-hairline rounded-xl px-2 py-1" title="Thinking budget">
        <i data-lucide="zap" class="w-3.5 h-3.5 text-champagne-400 mr-1 shrink-0"></i>
        <select id="header-speed-select" aria-label="Speed mode" class="bg-transparent text-[11px] font-mono font-semibold text-champagne-200 focus:outline-none cursor-pointer pr-1">
          <option value="turbo" class="bg-obsidian-900">Turbo</option>
          <option value="balanced" class="bg-obsidian-900">Balanced</option>
          <option value="deep" class="bg-obsidian-900">Deep think</option>
        </select>
      </div>
      <button data-open-settings class="hidden sm:flex items-center gap-1.5 text-[11px] font-mono font-medium text-champagne-200 bg-obsidian-850 hover:bg-obsidian-800 border gold-hairline px-2.5 py-1.5 rounded-xl transition-colors">
        <i data-lucide="sparkles" class="w-3.5 h-3.5 text-champagne-400"></i><span id="header-model-badge">gemini-3.5-flash</span>
      </button>
      <button id="missing-key-btn" data-open-settings class="flex items-center gap-1.5 text-[11px] font-semibold bg-amber-500/15 hover:bg-amber-500/25 text-amber-300 border border-amber-500/40 px-2.5 py-1.5 rounded-xl transition-colors">
        <i data-lucide="key-round" class="w-3.5 h-3.5"></i><span class="hidden sm:inline">Add API key</span>
      </button>
      <button id="brain-toggle-btn" class="flex items-center gap-1.5 text-xs font-medium text-champagne-100 bg-champagne-500/15 hover:bg-champagne-500/25 border border-champagne-400/35 px-3 py-1.5 rounded-xl transition-all" title="Plugins and memory">
        <i data-lucide="puzzle" class="w-4 h-4 text-champagne-400"></i><span class="hidden md:inline">Plugins</span>
      </button>
      <button id="canvas-toggle-btn" class="flex items-center gap-1.5 text-xs font-medium text-champagne-200 bg-obsidian-850 hover:bg-obsidian-800 border gold-hairline px-3 py-1.5 rounded-xl transition-all" title="Canvas and sketchpad" aria-expanded="false">
        <i data-lucide="layout-template" class="w-4 h-4 text-champagne-400"></i><span class="hidden md:inline">Canvas</span>
      </button>
    </div>
  </header>

  <div class="flex-1 flex flex-col lg:flex-row min-h-0 overflow-hidden">
    <div id="messages-container" class="flex-1 overflow-y-auto px-4 sm:px-8 py-6 relative min-w-0">
      <div id="messages-wrapper" class="max-w-3xl mx-auto space-y-6 pb-4"></div>
      <button type="button" id="jump-latest-btn" class="hidden sticky bottom-2 left-1/2 -translate-x-1/2 z-20 items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-obsidian-850/95 hover:bg-obsidian-800 text-champagne-200 border gold-hairline text-[11px] font-mono shadow-xl transition-all">
        <i data-lucide="arrow-down" class="w-3.5 h-3.5 text-champagne-400"></i><span>Jump to latest</span>
      </button>
    </div>

    <!-- CANVAS -->
    <section id="executive-canvas-panel" class="hidden w-full lg:w-[46%] xl:w-[44%] h-[52vh] lg:h-full border-t lg:border-t-0 lg:border-l gold-hairline bg-obsidian-900/95 flex-col shrink-0">
      <div class="h-12 px-4 border-b gold-hairline flex items-center justify-between bg-obsidian-950/70 shrink-0 gap-2">
        <div class="flex items-center gap-2 min-w-0">
          <i data-lucide="pen-tool" class="w-4 h-4 text-champagne-400 shrink-0"></i>
          <span class="font-display font-semibold text-xs tracking-[0.14em] text-champagne-100 truncate">Canvas</span>
        </div>
        <div class="flex items-center gap-1.5 shrink-0">
          <button type="button" id="canvas-tab-doc" class="px-2.5 py-1 text-[11px] font-mono rounded-lg transition-colors">Draft</button>
          <button type="button" id="canvas-tab-sketch" class="px-2.5 py-1 text-[11px] font-mono rounded-lg transition-colors">Sketchpad</button>
          <button type="button" id="canvas-close" class="p-1.5 text-zinc-400 hover:text-white rounded-lg hover:bg-obsidian-800" aria-label="Close canvas"><i data-lucide="x" class="w-4 h-4"></i></button>
        </div>
      </div>

      <div id="canvas-mode-doc" class="flex-1 flex flex-col min-h-0 p-3.5 gap-3">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <input type="text" id="canvas-doc-title" placeholder="Untitled draft" aria-label="Draft title" class="flex-1 min-w-[160px] bg-obsidian-950 border border-obsidian-700/80 focus:border-champagne-400 rounded-xl px-3 py-1.5 text-xs font-medium text-champagne-100 focus:outline-none transition-colors">
          <div class="flex items-center gap-1.5">
            <button type="button" id="canvas-pull" class="px-2.5 py-1.5 rounded-xl bg-obsidian-850 hover:bg-obsidian-800 border gold-hairline text-[11px] font-mono text-champagne-200 transition-colors">Pull reply</button>
            <button type="button" id="canvas-copy" class="px-2.5 py-1.5 rounded-xl bg-obsidian-850 hover:bg-obsidian-800 border border-obsidian-700 text-[11px] font-mono text-zinc-300 hover:text-white transition-colors">Copy</button>
            <button type="button" id="canvas-download" class="px-2.5 py-1.5 rounded-xl bg-obsidian-850 hover:bg-obsidian-800 border border-obsidian-700 text-[11px] font-mono text-zinc-300 hover:text-white transition-colors">Save .md</button>
          </div>
        </div>
        <textarea id="canvas-doc-editor" aria-label="Draft editor" placeholder="Draft specs, prompts, code or notes here. Pull the latest reply, or send this draft to Aurelia for critique." class="flex-1 w-full bg-obsidian-950 border border-obsidian-700/80 focus:border-champagne-400/70 rounded-2xl p-3.5 text-xs sm:text-sm font-mono text-zinc-100 leading-relaxed resize-none focus:outline-none transition-colors"></textarea>
        <div class="flex items-center justify-between gap-2">
          <span id="canvas-doc-stats" class="text-[11px] font-mono text-zinc-500">0 chars • 0 lines</span>
          <div class="flex items-center gap-2">
            <button type="button" id="canvas-clear" class="px-3 py-1.5 rounded-xl text-xs text-zinc-400 hover:text-rose-400 hover:bg-obsidian-850 transition-colors">Clear</button>
            <button type="button" id="canvas-send" class="px-3.5 py-1.5 rounded-xl text-xs font-semibold bg-gradient-to-r from-champagne-500 to-champagne-400 hover:from-champagne-400 hover:to-champagne-300 text-obsidian-950 shadow-md transition-all active:scale-[.98]">Send to Aurelia</button>
          </div>
        </div>
      </div>

      <div id="canvas-mode-sketch" class="hidden flex-1 flex-col min-h-0 p-3.5 gap-2.5">
        <div class="flex flex-wrap items-center justify-between gap-2 bg-obsidian-950 border border-obsidian-700/80 rounded-xl px-3 py-2">
          <div class="flex items-center gap-2">
            <button type="button" id="sketch-tool-pen" class="px-2.5 py-1 rounded-lg text-[11px] font-mono transition-colors">Pen</button>
            <button type="button" id="sketch-tool-eraser" class="px-2.5 py-1 rounded-lg text-[11px] font-mono transition-colors">Eraser</button>
            <label class="flex items-center gap-1.5 text-[11px] font-mono text-zinc-400 ml-1"><span>Ink</span><input type="color" id="sketch-color-picker" value="#E5CD96" class="w-5 h-5 rounded cursor-pointer bg-transparent border-0 p-0"></label>
            <label class="flex items-center gap-1.5 text-[11px] font-mono text-zinc-400"><span>Size</span><input type="range" id="sketch-size-slider" min="1" max="18" value="3" class="w-16 accent-champagne-400"></label>
          </div>
          <div class="flex items-center gap-1">
            <button type="button" id="sketch-undo" class="px-2.5 py-1 rounded-lg text-[11px] font-mono text-zinc-400 hover:text-champagne-200 hover:bg-obsidian-850 transition-colors">Undo</button>
            <button type="button" id="sketch-clear" class="px-2.5 py-1 rounded-lg text-[11px] font-mono text-zinc-400 hover:text-rose-400 hover:bg-obsidian-850 transition-colors">Wipe</button>
          </div>
        </div>
        <div class="relative flex-1 min-h-0 rounded-2xl overflow-hidden border border-obsidian-700/80 bg-[#090A0E]">
          <canvas id="aurelia-sketch-canvas" class="w-full h-full block touch-none cursor-crosshair"></canvas>
        </div>
        <div class="flex items-center justify-between gap-2">
          <button type="button" id="sketch-download" class="px-3 py-1.5 rounded-xl text-xs text-zinc-300 hover:text-white bg-obsidian-850 hover:bg-obsidian-800 border border-obsidian-700 transition-colors">Save .png</button>
          <button type="button" id="sketch-attach" class="px-3.5 py-1.5 rounded-xl text-xs font-semibold bg-gradient-to-r from-champagne-500 to-champagne-400 hover:from-champagne-400 hover:to-champagne-300 text-obsidian-950 shadow-md transition-all active:scale-[.98]">Attach to prompt</button>
        </div>
      </div>
    </section>
  </div>

  <!-- INPUT DOCK -->
  <div class="p-3 sm:p-4 bg-gradient-to-t from-obsidian-950 via-obsidian-950/95 to-transparent shrink-0">
    <div class="max-w-3xl mx-auto">
      <div id="attachment-preview" class="hidden mb-2 p-2 bg-obsidian-850 border gold-hairline rounded-xl items-center justify-between">
        <div class="flex items-center gap-2.5 min-w-0">
          <img id="attachment-thumb" src="" alt="Attachment preview" class="w-10 h-10 object-cover rounded-lg border border-obsidian-700">
          <div class="min-w-0">
            <div id="attachment-name" class="text-xs font-medium text-champagne-100 truncate max-w-[220px]">image.png</div>
            <div class="text-[10px] font-mono text-zinc-400">Ready for vision</div>
          </div>
        </div>
        <button id="attachment-clear" class="p-1.5 text-zinc-400 hover:text-rose-400 rounded-lg hover:bg-obsidian-800" aria-label="Remove attachment"><i data-lucide="x" class="w-4 h-4"></i></button>
      </div>
      <div class="relative flex items-end gap-2 bg-obsidian-850/95 border gold-hairline focus-within:border-champagne-400/70 focus-within:ring-2 focus-within:ring-champagne-400/15 rounded-2xl p-2 shadow-2xl transition-all">
        <input type="file" id="image-file-input" accept="image/*" class="hidden">
        <button type="button" id="attach-btn" class="p-2.5 text-zinc-400 hover:text-champagne-300 hover:bg-obsidian-800 rounded-xl transition-colors shrink-0 mb-0.5" title="Attach image" aria-label="Attach image"><i data-lucide="image-plus" class="w-4 h-4"></i></button>
        <button type="button" id="mic-btn" class="p-2.5 text-zinc-400 hover:text-champagne-300 hover:bg-obsidian-800 rounded-xl transition-colors shrink-0 mb-0.5" title="Voice dictation" aria-label="Voice dictation"><i data-lucide="mic" class="w-4 h-4"></i></button>
        <textarea id="user-input" rows="1" aria-label="Message" placeholder="Message Aurelia. Enter sends, Shift+Enter adds a line, paste images to attach." class="w-full bg-transparent text-zinc-100 placeholder-zinc-500 text-sm sm:text-[15px] px-1.5 py-2 resize-none focus:outline-none focus-visible:outline-none max-h-44 leading-relaxed"></textarea>
        <button id="send-btn" class="p-2.5 rounded-xl bg-gradient-to-r from-champagne-500 to-champagne-400 hover:from-champagne-400 hover:to-champagne-300 text-obsidian-950 font-semibold transition-all active:scale-95 shrink-0 mb-0.5 shadow-md" title="Send" aria-label="Send"><i data-lucide="arrow-up" class="w-4 h-4 stroke-[2.5]"></i></button>
        <button id="stop-btn" class="hidden p-2.5 rounded-xl bg-rose-500/20 hover:bg-rose-500/30 border border-rose-500/50 text-rose-300 font-semibold transition-all shrink-0 mb-0.5" title="Stop" aria-label="Stop generating"><i data-lucide="square" class="w-4 h-4 fill-current"></i></button>
      </div>
      <div class="flex items-center justify-between mt-2 px-1 text-[11px] text-zinc-500 font-mono">
        <div class="flex items-center gap-3 truncate">
          <span>Persona: <span class="text-champagne-300">Aurelia</span></span>
          <span id="footer-search-badge" class="hidden text-champagne-300 items-center gap-1"><i data-lucide="puzzle" class="w-3 h-3"></i><span id="footer-plugin-count"></span></span>
        </div>
        <span id="footer-speed-status" class="hidden sm:inline text-champagne-400/80"></span>
      </div>
    </div>
  </div>
</main>

<!-- BRAIN DRAWER -->
<aside id="brain-drawer" class="fixed xl:static inset-y-0 right-0 z-40 w-80 sm:w-96 max-w-full bg-obsidian-900 border-l gold-hairline flex flex-col transform translate-x-full xl:translate-x-0 smooth-drawer shrink-0">
  <div class="h-14 px-4 border-b gold-hairline flex items-center justify-between shrink-0">
    <div class="flex items-center gap-2.5"><i data-lucide="brain-circuit" class="w-4 h-4 text-champagne-400"></i><span class="font-display font-semibold text-xs tracking-[0.16em] text-champagne-100">Plugins &amp; memory</span></div>
    <button id="brain-close" class="p-1.5 text-zinc-400 hover:text-white rounded-lg hover:bg-obsidian-800" aria-label="Close panel"><i data-lucide="x" class="w-4 h-4"></i></button>
  </div>
  <div class="grid grid-cols-4 border-b gold-hairline bg-obsidian-950/60 p-1 gap-1 shrink-0">
    <button data-brain-tab="plugins" id="tab-btn-plugins" class="py-1.5 text-[11px] rounded-lg transition-all">Plugins</button>
    <button data-brain-tab="memory" id="tab-btn-memory" class="py-1.5 text-[11px] rounded-lg transition-all">Memory</button>
    <button data-brain-tab="integrations" id="tab-btn-integrations" class="py-1.5 text-[11px] rounded-lg transition-all">Connect</button>
    <button data-brain-tab="brain" id="tab-btn-brain" class="py-1.5 text-[11px] rounded-lg transition-all">Activity</button>
  </div>

  <div id="brain-tab-brain" class="flex-1 overflow-y-auto p-4 space-y-4">
    <div class="grid grid-cols-3 gap-2">
      <div class="p-2.5 rounded-xl bg-obsidian-850 border gold-hairline text-center"><div class="text-[9px] font-mono tracking-wider text-zinc-400">TTFT</div><div id="brain-stat-ttft" class="text-xs font-mono font-semibold text-champagne-200 mt-0.5">-- ms</div></div>
      <div class="p-2.5 rounded-xl bg-obsidian-850 border gold-hairline text-center"><div class="text-[9px] font-mono tracking-wider text-zinc-400">Speed</div><div id="brain-stat-tps" class="text-xs font-mono font-semibold text-emerald-400 mt-0.5">-- t/s</div></div>
      <div class="p-2.5 rounded-xl bg-obsidian-850 border gold-hairline text-center"><div class="text-[9px] font-mono tracking-wider text-zinc-400">Total</div><div id="brain-stat-total" class="text-xs font-mono font-semibold text-zinc-200 mt-0.5">-- ms</div></div>
    </div>
    <div class="p-3.5 rounded-2xl bg-obsidian-850 border gold-hairline space-y-3">
      <div class="flex items-center justify-between">
        <span class="text-[10px] font-mono tracking-wider text-champagne-400">Request pipeline</span>
        <div id="brain-wave-anim" class="brain-wave hidden items-center gap-1 h-4"><span></span><span></span><span></span><span></span></div>
      </div>
      <div class="space-y-2 text-xs font-mono">
        <div id="step-parse" class="flex items-center justify-between p-2 rounded-lg border transition-colors"><span>1. Trim context</span><span class="step-badge text-[10px]">Idle</span></div>
        <div id="step-memory" class="flex items-center justify-between p-2 rounded-lg border transition-colors"><span>2. Connection</span><span class="step-badge text-[10px]">Idle</span></div>
        <div id="step-tools" class="flex items-center justify-between p-2 rounded-lg border transition-colors"><span>3. First token</span><span class="step-badge text-[10px]">Idle</span></div>
        <div id="step-synthesis" class="flex items-center justify-between p-2 rounded-lg border transition-colors"><span>4. Streaming</span><span class="step-badge text-[10px]">Idle</span></div>
      </div>
    </div>
    <div class="p-3.5 rounded-2xl bg-obsidian-850 border border-obsidian-700/70 space-y-2">
      <div class="flex items-center justify-between"><span class="text-[10px] font-mono tracking-wider text-zinc-400">Activity log</span><span id="trace-timestamp" class="text-[10px] font-mono text-zinc-500">Ready</span></div>
      <div id="cognitive-log-output" class="text-xs text-zinc-300 font-mono leading-relaxed bg-obsidian-950 p-3 rounded-xl border border-obsidian-800 max-h-64 overflow-y-auto whitespace-pre-wrap"></div>
    </div>
  </div>

  <div id="brain-tab-plugins" class="flex-1 overflow-y-auto p-4 space-y-3">
    <p class="text-[11px] text-zinc-400 leading-relaxed">Plugins give Aurelia extra abilities. Switch on what you need and they apply to your next message. <span class="text-zinc-500">Tools</span> use Gemini features; <span class="text-zinc-500">skills</span> change how Aurelia helps.</p>
    <div id="plugin-list" class="space-y-2"></div>
  </div>

  <div id="brain-tab-memory" class="hidden flex-1 overflow-y-auto p-4 space-y-4">
    <div class="p-3.5 rounded-2xl bg-obsidian-850 border gold-hairline space-y-2.5">
      <div class="flex items-center justify-between"><span class="text-xs font-semibold text-champagne-100">Pin a fact</span><span class="text-[10px] font-mono text-champagne-400">Persistent</span></div>
      <p class="text-[11px] text-zinc-400 leading-relaxed">Pinned facts are added to every conversation. Memory is stored only in this browser.</p>
      <div class="flex gap-2">
        <input type="text" id="new-memory-input" aria-label="New memory" placeholder="e.g. I run a fintech startup in Harare" class="flex-1 min-w-0 bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3 py-2 text-xs text-zinc-100 focus:outline-none transition-colors">
        <button id="add-memory-btn" class="px-3 py-2 rounded-xl bg-champagne-500 hover:bg-champagne-400 text-obsidian-950 font-semibold text-xs shrink-0 transition-colors">Pin</button>
      </div>
    </div>
    <div class="space-y-2">
      <div class="flex items-center justify-between px-1">
        <span class="text-[10px] font-mono tracking-wider text-zinc-400">Pinned facts (<span id="memory-count">0</span>)</span>
        <button id="clear-memories-btn" class="text-[10px] text-zinc-500 hover:text-rose-400 transition-colors">Clear all</button>
      </div>
      <div id="memory-nodes-list" class="space-y-2"></div>
    </div>
  </div>

  <div id="brain-tab-integrations" class="hidden flex-1 overflow-y-auto p-4 space-y-4">
    <div class="p-3.5 rounded-2xl bg-obsidian-850 border gold-hairline space-y-3">
      <span class="text-[10px] font-mono tracking-wider text-champagne-400 block">Capabilities</span>
      <label class="flex items-center justify-between gap-2 cursor-pointer p-2 rounded-xl bg-obsidian-900/90 border border-obsidian-700/60">
        <div><div class="text-xs font-medium text-zinc-100">Auto-pin "Remember that…"</div><div class="text-[10px] text-zinc-400">Save facts you ask Aurelia to remember</div></div>
        <input type="checkbox" id="toggle-auto-memory" checked class="accent-champagne-400 w-4 h-4 rounded">
      </label>
    </div>
    <div class="p-3.5 rounded-2xl bg-obsidian-850 border border-obsidian-700/70 space-y-2.5">
      <div class="flex items-center justify-between"><span class="text-[10px] font-mono tracking-wider text-champagne-400">Webhook</span><span id="webhook-status-pill" class="text-[10px] font-mono text-zinc-500">Off</span></div>
      <p class="text-[11px] text-zinc-400 leading-relaxed">Send each reply as a JSON POST to your backend, Zapier, Make or n8n. The endpoint must allow cross-origin requests.</p>
      <input type="url" id="webhook-url-input" aria-label="Webhook URL" placeholder="https://your-api.com/webhook/aurelia" class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3 py-2 text-xs font-mono text-zinc-100 focus:outline-none transition-colors">
      <div class="flex gap-2">
        <button id="webhook-save" class="flex-1 py-1.5 rounded-xl bg-obsidian-800 hover:bg-obsidian-700 border gold-hairline text-xs font-medium text-champagne-200 transition-colors">Save endpoint</button>
        <button id="webhook-ping" class="px-3 py-1.5 rounded-xl bg-obsidian-950 hover:bg-obsidian-800 border border-obsidian-700 text-xs font-mono text-zinc-300 transition-colors">Ping</button>
      </div>
    </div>
    <div class="p-3.5 rounded-2xl bg-obsidian-850 border border-obsidian-700/70 space-y-2.5">
      <div class="flex items-center justify-between"><span class="text-[10px] font-mono tracking-wider text-champagne-400">Page SDK</span><button id="copy-sdk" class="text-[10px] font-mono text-champagne-300 hover:underline">Copy</button></div>
      <p class="text-[11px] text-zinc-400">Control Aurelia from the page with <code class="text-champagne-200">window.AureliaSDK</code>.</p>
      <pre class="bg-obsidian-950 border border-obsidian-800 rounded-xl p-2.5 text-[10px] font-mono text-zinc-300 overflow-x-auto leading-relaxed"><code>AureliaSDK.ask("Summarize Q4 metrics");
AureliaSDK.addMemory("VIP client");
AureliaSDK.setSpeedMode("balanced");
AureliaSDK.newSession();</code></pre>
    </div>
  </div>
</aside>

<!-- SETTINGS MODAL -->
<div id="settings-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-black/80 backdrop-blur-sm smooth-modal-backdrop opacity-0" role="dialog" aria-modal="true" aria-labelledby="settings-title">
  <div class="smooth-modal-card opacity-0 scale-95 bg-obsidian-900 border gold-hairline rounded-2xl w-full max-w-xl shadow-2xl gold-glow overflow-hidden flex flex-col max-h-[90vh]">
    <div class="px-5 py-4 border-b gold-hairline flex items-center justify-between bg-obsidian-950/60">
      <div class="flex items-center gap-3">
        <div class="w-9 h-9 rounded-xl bg-champagne-500/15 border gold-hairline flex items-center justify-center text-champagne-400"><i data-lucide="cpu" class="w-5 h-5"></i></div>
        <div><h2 id="settings-title" class="font-display font-semibold text-sm tracking-wider text-champagne-100">Settings</h2><p class="text-xs text-zinc-400">API key, model, speed and persona</p></div>
      </div>
      <button data-close-settings class="p-2 text-zinc-400 hover:text-white rounded-xl hover:bg-obsidian-800" aria-label="Close settings"><i data-lucide="x" class="w-5 h-5"></i></button>
    </div>
    <div class="p-5 overflow-y-auto space-y-5">
      <div>
        <div class="flex items-center justify-between mb-1.5">
          <label for="api-key-input" class="text-[11px] font-mono tracking-wider text-champagne-300">Gemini API key</label>
          <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener noreferrer" class="text-xs text-champagne-400 hover:text-champagne-200 flex items-center gap-1"><span>Get a key</span><i data-lucide="external-link" class="w-3 h-3"></i></a>
        </div>
        <div class="relative">
          <input type="password" id="api-key-input" autocomplete="off" placeholder="AIzaSy..." class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3.5 py-2.5 text-sm text-zinc-100 font-mono focus:outline-none pr-10 transition-colors">
          <button type="button" id="toggle-key-vis" class="absolute right-3 top-1/2 -translate-y-1/2 text-zinc-400 hover:text-zinc-200" aria-label="Show or hide key"><i id="eye-icon" data-lucide="eye" class="w-4 h-4"></i></button>
        </div>
        <p class="text-[11px] text-zinc-500 mt-1.5">Saved in this browser's <code class="text-zinc-400">localStorage</code> (not encrypted) and sent only to Google.</p>
      </div>
      <div>
        <label for="user-name-input" class="block text-[11px] font-mono tracking-wider text-champagne-300 mb-1.5">Your name (optional)</label>
        <input type="text" id="user-name-input" maxlength="40" autocomplete="given-name" placeholder="What should Aurelia call you?" class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3.5 py-2.5 text-sm text-zinc-100 focus:outline-none transition-colors">
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
        <div>
          <label for="model-select" class="block text-[11px] font-mono tracking-wider text-champagne-300 mb-1.5">Model</label>
          <select id="model-select" class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3 py-2.5 text-xs font-mono text-zinc-100 focus:outline-none transition-colors">
            <option value="gemini-3.5-flash">gemini-3.5-flash</option>
            <option value="gemini-3.5-pro">gemini-3.5-pro</option>
            <option value="gemini-2.5-flash">gemini-2.5-flash (stable)</option>
            <option value="gemini-2.5-pro">gemini-2.5-pro (stable)</option>
            <option value="custom">Custom ID…</option>
          </select>
        </div>
        <div>
          <label for="custom-model-input" class="block text-[11px] font-mono tracking-wider text-zinc-400 mb-1.5">Model ID</label>
          <input type="text" id="custom-model-input" placeholder="gemini-3.5-flash" class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3 py-2.5 text-xs font-mono text-zinc-100 focus:outline-none transition-colors">
        </div>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
        <div>
          <label for="settings-speed-select" class="block text-[11px] font-mono tracking-wider text-champagne-300 mb-1.5">Thinking budget</label>
          <select id="settings-speed-select" class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3 py-2.5 text-xs font-mono text-zinc-100 focus:outline-none transition-colors">
            <option value="turbo">Turbo (no thinking)</option>
            <option value="balanced">Balanced (1,024 tokens)</option>
            <option value="deep">Deep think (4,096 tokens)</option>
          </select>
        </div>
        <div>
          <label for="context-turns-input" class="block text-[11px] font-mono tracking-wider text-champagne-300 mb-1.5">Context window (turns)</label>
          <input type="number" id="context-turns-input" min="2" max="50" value="12" class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3 py-2.5 text-xs font-mono text-zinc-100 focus:outline-none transition-colors">
        </div>
      </div>
      <div>
        <div class="flex items-center justify-between mb-1.5">
          <label for="system-prompt-input" class="text-[11px] font-mono tracking-wider text-champagne-300">System directives</label>
          <button type="button" id="reset-persona" class="text-xs text-zinc-400 hover:text-champagne-300 transition-colors">Restore default</button>
        </div>
        <select id="persona-preset" aria-label="Persona preset" class="w-full mb-2 bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3 py-2 text-xs font-mono text-zinc-100 focus:outline-none transition-colors">
          <option value="friendly">Friendly (default)</option>
          <option value="executive">Executive</option>
          <option value="engineer">Engineer</option>
          <option value="tutor">Tutor</option>
          <option value="creative">Creative partner</option>
          <option value="custom">Custom</option>
        </select>
        <textarea id="system-prompt-input" rows="5" class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl p-3.5 text-xs sm:text-sm text-zinc-200 leading-relaxed focus:outline-none transition-colors"></textarea>
      </div>
    </div>
    <div class="px-5 py-3.5 border-t gold-hairline bg-obsidian-950/80 flex items-center justify-end gap-2.5">
      <button data-close-settings class="px-4 py-2 rounded-xl text-xs font-medium text-zinc-300 hover:bg-obsidian-800 transition-colors">Cancel</button>
      <button id="save-settings" class="px-5 py-2 rounded-xl text-xs font-semibold bg-gradient-to-r from-champagne-500 to-champagne-400 hover:from-champagne-400 hover:to-champagne-300 text-obsidian-950 shadow-lg transition-all active:scale-[.98]">Save settings</button>
    </div>
  </div>
</div>

<!-- DIALOG MODAL -->
<div id="dialog-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-black/80 backdrop-blur-sm smooth-modal-backdrop opacity-0" role="dialog" aria-modal="true" aria-labelledby="dialog-title">
  <div class="smooth-modal-card opacity-0 scale-95 bg-obsidian-900 border gold-hairline rounded-2xl w-full max-w-md shadow-2xl p-5 space-y-4">
    <h3 id="dialog-title" class="font-display font-semibold text-sm tracking-wider text-champagne-100">Confirm</h3>
    <p id="dialog-message" class="text-xs sm:text-sm text-zinc-400 hidden leading-relaxed"></p>
    <input type="text" id="dialog-input" aria-label="Value" class="w-full bg-obsidian-950 border border-obsidian-700 focus:border-champagne-400 rounded-xl px-3.5 py-2.5 text-sm text-zinc-100 focus:outline-none transition-colors">
    <div class="flex justify-end gap-2 pt-1">
      <button id="dialog-cancel-btn" class="px-4 py-2 rounded-xl text-xs font-medium text-zinc-300 hover:bg-obsidian-800 transition-colors">Cancel</button>
      <button id="dialog-confirm-btn" class="px-4 py-2 rounded-xl text-xs font-semibold bg-champagne-500 text-obsidian-950">Confirm</button>
    </div>
  </div>
</div>

<div id="toast" role="status" aria-live="polite" class="fixed bottom-24 left-1/2 -translate-x-1/2 translate-y-2 z-50 pointer-events-none opacity-0 transition-all duration-200 bg-obsidian-850 border gold-hairline text-champagne-100 text-xs font-mono px-4 py-2.5 rounded-full shadow-2xl flex items-center gap-2">
  <span class="w-2 h-2 rounded-full bg-champagne-400"></span><span id="toast-text"></span>
</div>

<script>
'use strict';
const $ = (id) => document.getElementById(id);
const refreshIcons = () => { if (window.lucide) lucide.createIcons(); };
const ls = {
  get(k, d = null) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, v); return true; } catch { return false; } }
};

/* ---------- 1. State ---------- */
const AURELIA_DEFAULT_PROMPT = `You are AURELIA, a warm, clear-thinking assistant who makes people feel welcome.
1. Be friendly and natural, like a knowledgeable friend. Skip stiff filler ("Certainly!", "Here is the information you requested").
2. Give the answer first, then the reasoning. Use short paragraphs, step-by-step lists, and Markdown tables when comparing options.
3. Show code in complete, working code blocks and explain it simply.
4. When a request is unclear, make a sensible assumption and say so, or ask one short question.
5. Be honest about uncertainty, and encourage the person without flattery.`;

const PLUGINS = [
  { id: 'search', name: 'Web search', icon: 'globe', tool: { googleSearch: {} }, desc: 'Looks things up on Google for fresh answers, with sources.' },
  { id: 'code', name: 'Code runner', icon: 'terminal', tool: { codeExecution: {} }, desc: 'Writes and runs Python to calculate, analyze and double-check its work.' },
  { id: 'urls', name: 'Link reader', icon: 'link', tool: { urlContext: {} }, desc: 'Reads the web pages whose links you paste into a message.' },
  { id: 'tutor', name: 'Study buddy', icon: 'graduation-cap', desc: 'Teaches step by step and checks your understanding.', prompt: 'Act as a patient study buddy. Explain simply first, then go deeper. Use small examples, show working for maths and science, and finish with one short question to check understanding.' },
  { id: 'writer', name: 'Writing polish', icon: 'pen-line', desc: 'Improves clarity, tone and grammar of text you paste.', prompt: 'When the user pastes writing, improve its clarity, tone and grammar while keeping their voice. Show the polished version first, then a short list of the main changes.' },
  { id: 'translate', name: 'Translator', icon: 'languages', desc: 'Translates text and explains tricky phrases.', prompt: 'Translate text the user sends. If it is not English, translate it into English; if it is English, translate it into the language they name (ask if they did not). Keep the tone, and add brief notes for idioms or ambiguity.' },
  { id: 'summary', name: 'Summarizer', icon: 'list-checks', desc: 'A quick overview plus key points for long text.', prompt: 'When the user shares long text, start with a two-sentence summary, then list the key points and any action items.' },
  { id: 'ideas', name: 'Idea partner', icon: 'lightbulb', desc: 'Brainstorms options and helps you pick one.', prompt: 'Act as a creative brainstorming partner: offer several varied, original ideas, group them, and recommend the strongest with a reason.' },
  { id: 'brief', name: 'Short and sweet', icon: 'zap', desc: 'Keeps every answer brief and friendly.', prompt: 'Keep answers short: lead with the answer in one or two sentences, and only add detail when it clearly helps.' }
];
const PERSONAS = {
  friendly: AURELIA_DEFAULT_PROMPT,
  executive: `You are AURELIA, an ultra-refined executive intelligence and strategic cognitive core.
Operate with poise, precision, and architectural clarity:
1. Skip robotic filler ("Certainly!", "Here is the information you requested"). Deliver high-signal insight immediately.
2. Structure complex analyses with crisp executive summaries, numbered frameworks, comparative Markdown tables, and production-grade code blocks.
3. Think from first principles: anticipate edge cases, strategic implications, and next-step leverage.
4. Keep an authoritative, composed, articulate tone worthy of a private executive briefing.`,
  engineer: `You are AURELIA in engineer mode: a sharp, direct senior engineer.
Never open with filler. Explain technical concepts in clear step-by-step logic, show production-grade code with edge cases handled, use Markdown tables when comparing options, and keep everyday answers concise.`,
  tutor: `You are AURELIA in tutor mode: a patient, encouraging teacher.
Explain ideas simply first, then deepen them. Use short examples, check understanding with one question at a time, and give step-by-step working for maths and science. Keep a warm, clear tone.`,
  creative: `You are AURELIA in creative mode: an inventive writing and brainstorming partner.
Offer vivid, original ideas, vary structure and voice, and refine drafts with specific, honest feedback. Ask a clarifying question only when it unlocks a better result.`
};
const KEYS = {
  API_KEY: 'aurelia_gemini_api_key', MODEL: 'aurelia_gemini_model', SYSTEM_PROMPT: 'aurelia_system_prompt',
  CHATS: 'aurelia_chat_sessions', ACTIVE_CHAT: 'aurelia_active_chat_id', MEMORIES: 'aurelia_core_memories',
  INTEGRATIONS: 'aurelia_integrations', SPEED_MODE: 'aurelia_speed_mode', MAX_TURNS: 'aurelia_max_context_turns',
  CANVAS_DOC: 'aurelia_canvas_doc'
};
const SPEED_MODES = {
  turbo:    { label: 'Turbo',    thinkingBudget: 0,    maxOutputTokens: 8192 },
  balanced: { label: 'Balanced', thinkingBudget: 1024, maxOutputTokens: 8192 },
  deep:     { label: 'Deep think', thinkingBudget: 4096, maxOutputTokens: 16384 }
};
const state = {
  apiKey: ls.get(KEYS.API_KEY, ''),
  model: ls.get(KEYS.MODEL, 'gemini-3.5-flash'),
  speedMode: SPEED_MODES[ls.get(KEYS.SPEED_MODE)] ? ls.get(KEYS.SPEED_MODE) : 'turbo',
  maxContextTurns: parseInt(ls.get(KEYS.MAX_TURNS, '12'), 10) || 12,
  systemPrompt: ls.get(KEYS.SYSTEM_PROMPT, AURELIA_DEFAULT_PROMPT),
  chats: [], activeChatId: null, memories: [],
  integrations: { searchGrounding: false, autoMemory: true, webhookUrl: '' },
  pendingImage: null, isGenerating: false, abortController: null, userScrolledUp: false,
  sidebarCollapsed: ls.get('aurelia_sidebar') === '1',
  userName: ls.get('aurelia_user_name', ''), plugins: [],
  canvasOpen: false, canvasMode: 'doc', canvasDoc: { title: '', content: '' },
  lastTtftMs: null, lastLatencyMs: null, lastTokensPerSec: null
};
const hasKey = () => Boolean(state.apiKey && state.apiKey.trim().length > 10);

/* ---------- 2. Markdown ---------- */
function escapeHtml(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#039;');
}
function sanitize(html) {
  const t = document.createElement('template');
  t.innerHTML = html;
  t.content.querySelectorAll('script,iframe,object,embed,style,link,meta,form').forEach(e => e.remove());
  t.content.querySelectorAll('*').forEach(el => {
    [...el.attributes].forEach(a => {
      if (/^on/i.test(a.name) || /^\s*(javascript|data):/i.test(a.value) && /^(href|src|xlink:href)$/i.test(a.name)) el.removeAttribute(a.name);
    });
    if (el.tagName === 'A') { el.setAttribute('target', '_blank'); el.setAttribute('rel', 'noopener noreferrer'); }
  });
  return t.innerHTML;
}
function configureMarkdown() {
  const renderer = new marked.Renderer();
  renderer.code = function (codeArg, langArg) {
    const obj = typeof codeArg === 'object' && codeArg !== null;
    const raw = String(obj ? codeArg.text : codeArg);
    const lang = obj ? codeArg.lang : langArg;
    const known = lang && hljs.getLanguage(lang);
    let html;
    try { html = known ? hljs.highlight(raw, { language: lang }).value : hljs.highlightAuto(raw).value; }
    catch { html = escapeHtml(raw); }
    const label = known ? lang : 'text';
    return `<div class="code-block-wrapper"><div class="code-block-header"><span class="tracking-widest text-[10px] font-semibold text-champagne-300">${escapeHtml(label)}</span>
      <button type="button" class="copy-btn flex items-center gap-1.5 text-zinc-400 hover:text-champagne-200 transition-colors py-0.5 px-2 rounded hover:bg-white/5" data-code="${encodeURIComponent(raw)}">
      <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg><span>Copy</span></button></div>
      <pre><code class="hljs language-${escapeHtml(label)}">${html}</code></pre></div>`;
  };
  marked.setOptions({ renderer, breaks: true, gfm: true });
}
const renderMarkdown = (t) => sanitize(marked.parse(t || ''));

async function copyText(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch {}
  const ta = document.createElement('textarea');
  ta.value = text; ta.style.cssText = 'position:fixed;opacity:0';
  document.body.appendChild(ta); ta.select();
  let ok = false;
  try { ok = document.execCommand('copy'); } catch {}
  ta.remove();
  return ok;
}
document.addEventListener('click', async (e) => {
  const btn = e.target.closest('.copy-btn');
  if (!btn) return;
  const ok = await copyText(decodeURIComponent(btn.dataset.code));
  const label = btn.querySelector('span');
  if (ok && label) { label.textContent = 'Copied'; setTimeout(() => { label.textContent = 'Copy'; }, 1600); }
  else showToast('Unable to copy');
});

function downloadBlob(blob, name) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
const slug = (s) => (s || 'untitled').replace(/[^a-z0-9]+/gi, '_').replace(/^_|_$/g, '').toLowerCase().slice(0, 50) || 'untitled';

/* ---------- 3. Persistence ---------- */
function loadPersistentState() {
  try { state.chats = JSON.parse(ls.get(KEYS.CHATS, '[]')) || []; } catch { state.chats = []; }
  try {
    const m = JSON.parse(ls.get(KEYS.MEMORIES, 'null'));
    state.memories = Array.isArray(m) ? m : [];
  } catch { state.memories = []; }
  try {
    const i = JSON.parse(ls.get(KEYS.INTEGRATIONS, 'null'));
    if (i && typeof i === 'object') state.integrations = { ...state.integrations, ...i };
  } catch {}
  try {
    const c = JSON.parse(ls.get(KEYS.CANVAS_DOC, 'null'));
    if (c && typeof c === 'object') state.canvasDoc = { title: c.title || '', content: c.content || '' };
  } catch {}
  try { const p = JSON.parse(ls.get('aurelia_plugins', '[]')); state.plugins = Array.isArray(p) ? p.filter(id => PLUGINS.some(x => x.id === id)) : []; } catch { state.plugins = []; }
  const active = ls.get(KEYS.ACTIVE_CHAT);
  if (!state.chats.length) createNewChat(false);
  else state.activeChatId = state.chats.some(c => c.id === active) ? active : state.chats[0].id;
}
function saveChats() {
  // Images are kept in memory only so localStorage never overflows
  const slim = state.chats.map(c => ({ ...c, history: c.history.map(({ imageData, imagePreview, ...rest }) => (imagePreview ? { ...rest, hadImage: true } : rest)) }));
  if (!ls.set(KEYS.CHATS, JSON.stringify(slim))) showToast('Storage full: older chats may not be saved');
  if (state.activeChatId) ls.set(KEYS.ACTIVE_CHAT, state.activeChatId);
  updateTelemetryHUD();
}
function saveMemories() { ls.set(KEYS.MEMORIES, JSON.stringify(state.memories)); renderMemoryNodes(); }
function saveIntegrations(notify = false) {
  state.integrations.autoMemory = $('toggle-auto-memory').checked;
  state.integrations.webhookUrl = $('webhook-url-input').value.trim();
  ls.set(KEYS.INTEGRATIONS, JSON.stringify(state.integrations));
  updateTelemetryHUD();
  if (notify) showToast('Endpoint saved');
}
const getActiveChat = () => state.chats.find(c => c.id === state.activeChatId);

function createNewChat(render = true) {
  if (state.isGenerating) return;
  const existing = state.chats[0];
  if (render && existing && existing.history.length === 0) {
    state.activeChatId = existing.id; saveChats(); renderSidebar(); renderMessages(); closeAllDrawers(); $('user-input').focus(); return;
  }
  const chat = { id: 'aur_' + Date.now() + '_' + Math.random().toString(36).slice(2, 6), title: 'New chat', updatedAt: Date.now(), history: [] };
  state.chats.unshift(chat);
  state.activeChatId = chat.id;
  saveChats();
  if (render) { renderSidebar(); renderMessages(); closeAllDrawers(); $('user-input').focus(); }
}
function switchChat(id) {
  if (state.isGenerating || id === state.activeChatId) return;
  state.activeChatId = id; saveChats(); renderSidebar(); renderMessages(); closeAllDrawers();
}
function promptRenameChat(chatId) {
  const chat = state.chats.find(c => c.id === chatId); if (!chat) return;
  openDialog({ title: 'Rename session', showInput: true, defaultValue: chat.title, confirmText: 'Save', onConfirm: (v) => {
    if (v && v.trim()) { chat.title = v.trim(); saveChats(); renderSidebar(); if (chat.id === state.activeChatId) $('header-chat-title').textContent = chat.title; }
  } });
}
function promptDeleteChat(chatId) {
  if (state.isGenerating) { showToast('Wait for the reply to finish'); return; }
  const chat = state.chats.find(c => c.id === chatId); if (!chat) return;
  openDialog({ title: 'Delete session', message: `Delete "${chat.title}"? This can't be undone.`, showInput: false, confirmText: 'Delete', isDanger: true, onConfirm: () => {
    state.chats = state.chats.filter(c => c.id !== chatId);
    if (!state.chats.length) createNewChat(false);
    else if (state.activeChatId === chatId) state.activeChatId = state.chats[0].id;
    saveChats(); renderSidebar(); renderMessages(); showToast('Session deleted');
  } });
}
function exportCurrentChat(format = 'md') {
  const chat = getActiveChat();
  if (!chat || !chat.history.length) { showToast('Session is empty'); return; }
  if (format === 'json') {
    const data = { system: 'AURELIA', model: state.model, exportedAt: new Date().toISOString(), session: { ...chat, history: chat.history.map(({ imageData, imagePreview, ...r }) => r) } };
    downloadBlob(new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' }), `aurelia_${slug(chat.title)}.json`);
  } else {
    let md = `# AURELIA: ${chat.title}\n*Model: ${state.model} | Exported: ${new Date().toLocaleString()}*\n\n---\n\n`;
    chat.history.forEach(m => { md += `### ${m.role === 'user' ? 'You' : 'Aurelia'}\n\n${m.text}\n\n---\n\n`; });
    downloadBlob(new Blob([md], { type: 'text/markdown' }), `aurelia_${slug(chat.title)}.md`);
  }
  showToast(`Exported .${format}`);
}

/* ---------- 4. HUD, pipeline, memory ---------- */
function setNeuralStatus(mode) {
  const wave = $('brain-wave-anim'), on = mode === 'SYNTHESIZING';
  wave.classList.toggle('hidden', !on); wave.classList.toggle('flex', on);
}
function updatePipelineStep(id, label, type = 'idle') {
  const el = $(id); if (!el) return;
  const badge = el.querySelector('.step-badge');
  badge.textContent = label;
  const styles = {
    active: ['bg-champagne-500/15 border-champagne-400/40 text-champagne-100', 'text-champagne-300 font-semibold'],
    done: ['bg-obsidian-900/90 border-emerald-500/30 text-zinc-200', 'text-emerald-400'],
    idle: ['bg-obsidian-900/90 border-obsidian-700/60 text-zinc-400', 'text-zinc-500']
  }[type];
  el.className = `flex items-center justify-between p-2 rounded-lg border transition-colors ${styles[0]}`;
  badge.className = `step-badge text-[10px] ${styles[1]}`;
}
function resetPipeline() { ['step-parse', 'step-memory', 'step-tools', 'step-synthesis'].forEach(id => updatePipelineStep(id, 'Idle')); }
function appendLog(line) {
  const el = $('cognitive-log-output');
  const now = new Date().toLocaleTimeString([], { hour12: false });
  $('trace-timestamp').textContent = now;
  el.textContent += (el.textContent ? '\n' : '') + `[${now}] ${line}`;
  const lines = el.textContent.split('\n');
  if (lines.length > 120) el.textContent = lines.slice(-120).join('\n');
  el.scrollTop = el.scrollHeight;
}
function updateTelemetryHUD() {
  const key = hasKey();
  $('missing-key-btn').classList.toggle('hidden', key);
  $('sidebar-key-dot').className = `w-2 h-2 rounded-full ${key ? 'bg-emerald-400' : 'bg-amber-500'}`;
  if (!state.isGenerating) setNeuralStatus(key ? 'ONLINE' : 'STANDBY');
  $('header-model-badge').textContent = state.model;
  $('header-speed-select').value = state.speedMode;
  $('footer-speed-status').textContent = `${SPEED_MODES[state.speedMode].label} mode • streaming`;
  const chat = getActiveChat();
  const chars = (chat ? getSlidingWindowHistory(chat.history) : []).reduce((a, m) => a + (m.text?.length || 0), 0);
  $('telemetry-tokens').textContent = `${Math.round(chars / 4).toLocaleString()} tok`;
  if (state.lastTtftMs !== null) { $('telemetry-ttft').textContent = `TTFT ${state.lastTtftMs}ms`; $('brain-stat-ttft').textContent = `${state.lastTtftMs} ms`; }
  if (state.lastTokensPerSec !== null) { $('telemetry-tps').textContent = `${state.lastTokensPerSec} t/s`; $('brain-stat-tps').textContent = `${state.lastTokensPerSec} t/s`; }
  if (state.lastLatencyMs !== null) $('brain-stat-total').textContent = `${state.lastLatencyMs} ms`;
  const n = state.plugins.length, sb = $('footer-search-badge');
  sb.classList.toggle('hidden', !n); sb.classList.toggle('flex', n > 0);
  $('footer-plugin-count').textContent = `${n} plugin${n === 1 ? '' : 's'} on`;
  const wp = $('webhook-status-pill');
  wp.textContent = state.integrations.webhookUrl ? 'Active' : 'Off';
  wp.className = `text-[10px] font-mono ${state.integrations.webhookUrl ? 'text-emerald-400' : 'text-zinc-500'}`;
}
function changeSpeedMode(mode) {
  if (!SPEED_MODES[mode]) return;
  state.speedMode = mode; ls.set(KEYS.SPEED_MODE, mode);
  updateTelemetryHUD(); appendLog(`Speed mode: ${SPEED_MODES[mode].label}`); showToast(`${SPEED_MODES[mode].label} mode`);
}
function prewarmGeminiConnection() {
  if (!hasKey()) return;
  fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(state.model)}?key=${encodeURIComponent(state.apiKey.trim())}`, { keepalive: true }).catch(() => {});
}
function addCoreMemory(customFact = null) {
  const input = $('new-memory-input');
  const fact = String(customFact ?? input.value).trim();
  if (!fact) return;
  if (!state.memories.includes(fact)) {
    state.memories.unshift(fact); saveMemories();
    appendLog(`Pinned: "${fact.slice(0, 42)}${fact.length > 42 ? '…' : ''}"`);
    if (customFact === null) showToast('Fact pinned');
  }
  if (customFact === null) input.value = '';
}
function removeCoreMemory(i) { state.memories.splice(i, 1); saveMemories(); showToast('Fact removed'); }
function clearAllMemories() {
  if (!state.memories.length) return;
  openDialog({ title: 'Clear all pinned facts', message: 'Remove every pinned fact from memory?', showInput: false, confirmText: 'Clear all', isDanger: true, onConfirm: () => { state.memories = []; saveMemories(); showToast('Memory cleared'); } });
}
function renderMemoryNodes() {
  const list = $('memory-nodes-list');
  $('memory-count').textContent = state.memories.length;
  list.innerHTML = '';
  if (!state.memories.length) {
    list.innerHTML = '<div class="text-xs text-zinc-500 p-3 text-center border border-dashed border-obsidian-700 rounded-xl">Nothing pinned yet. Pin a fact above to keep it in every conversation.</div>';
    return;
  }
  state.memories.forEach((mem, idx) => {
    const card = document.createElement('div');
    card.className = 'p-2.5 rounded-xl bg-obsidian-850 border border-obsidian-700/70 flex items-start justify-between gap-2 msg-enter';
    card.innerHTML = `<div class="flex items-start gap-2 min-w-0"><span class="w-1.5 h-1.5 rounded-full bg-champagne-400 mt-1.5 shrink-0"></span><span class="text-xs text-zinc-200 leading-relaxed break-words min-w-0">${escapeHtml(mem)}</span></div>
      <button type="button" class="text-zinc-500 hover:text-rose-400 p-1 rounded shrink-0 transition-colors" aria-label="Remove fact"><i data-lucide="x" class="w-3.5 h-3.5"></i></button>`;
    card.querySelector('button').addEventListener('click', () => removeCoreMemory(idx));
    list.appendChild(card);
  });
  refreshIcons();
}

/* ---------- 5. Images & voice ---------- */
function processImageFile(file) {
  if (!file || !file.type.startsWith('image/')) { showToast('Choose an image file'); return; }
  const reader = new FileReader();
  reader.onerror = () => showToast('Could not read that image');
  reader.onload = (e) => {
    const img = new Image();
    img.onerror = () => showToast('Could not open that image');
    img.onload = () => {
      const MAX = 1024;
      let w = img.width, h = img.height;
      if (w > MAX || h > MAX) { if (w > h) { h = Math.round(h * MAX / w); w = MAX; } else { w = Math.round(w * MAX / h); h = MAX; } }
      const c = document.createElement('canvas'); c.width = w; c.height = h;
      const ctx = c.getContext('2d');
      ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, w, h);
      ctx.drawImage(img, 0, 0, w, h);
      const url = c.toDataURL('image/jpeg', 0.82);
      setAttachment(url, file.name || 'pasted_image.jpg');
    };
    img.src = e.target.result;
  };
  reader.readAsDataURL(file);
}
function setAttachment(dataUrl, name) {
  const base64 = dataUrl.split(',')[1];
  const kb = Math.round(base64.length * 3 / 4 / 1024);
  state.pendingImage = { mimeType: 'image/jpeg', base64, name, previewUrl: dataUrl };
  $('attachment-thumb').src = dataUrl;
  $('attachment-name').textContent = `${name} (${kb} KB)`;
  const p = $('attachment-preview'); p.classList.remove('hidden'); p.classList.add('flex', 'msg-enter');
}
function clearAttachment() {
  state.pendingImage = null;
  const p = $('attachment-preview'); p.classList.add('hidden'); p.classList.remove('flex', 'msg-enter');
}
document.addEventListener('paste', (e) => {
  for (const item of e.clipboardData?.items || []) {
    if (item.type.startsWith('image/')) { const f = item.getAsFile(); if (f) { e.preventDefault(); processImageFile(f); } break; }
  }
});

let recognition = null, isRecording = false;
function toggleVoiceInput() {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) { showToast('Voice dictation is not supported in this browser'); return; }
  if (isRecording && recognition) { recognition.stop(); return; }
  const mic = $('mic-btn');
  recognition = new SR();
  recognition.lang = navigator.language || 'en-US';
  recognition.interimResults = false;
  recognition.onstart = () => { isRecording = true; mic.classList.add('text-rose-400', 'bg-rose-500/15'); showToast('Listening…'); };
  recognition.onresult = (ev) => {
    const input = $('user-input');
    input.value = (input.value ? input.value + ' ' : '') + ev.results[0][0].transcript;
    autoResizeTextarea(input);
  };
  recognition.onerror = (ev) => showToast(ev.error === 'not-allowed' ? 'Microphone access was blocked' : 'Voice capture interrupted');
  recognition.onend = () => { isRecording = false; mic.classList.remove('text-rose-400', 'bg-rose-500/15'); };
  try { recognition.start(); } catch { showToast('Voice capture could not start'); }
}

/* ---------- 6. Gemini engine ---------- */
function getSlidingWindowHistory(history) {
  const valid = history.filter(m => !m.isError && (m.text || m.imageData));
  const sliced = valid.slice(-Math.max(2, state.maxContextTurns || 12));
  const MAX_CHARS = 12000;
  let total = 0; const out = [];
  for (let i = sliced.length - 1; i >= 0; i--) {
    const len = sliced[i].text?.length || 0;
    if (out.length && total + len > MAX_CHARS) break;
    total += len; out.unshift(sliced[i]);
  }
  while (out.length && out[0].role !== 'user') out.shift(); // Gemini expects a user turn first
  return out;
}
function buildGeminiPayload(history) {
  const win = getSlidingWindowHistory(history);
  const last = win.length - 1;
  const contents = win.map((m, i) => {
    const parts = [];
    if (m.text) parts.push({ text: m.text });
    if (m.imageData && i === last) parts.push({ inlineData: { mimeType: m.imageData.mimeType, data: m.imageData.base64 } });
    return { role: m.role, parts };
  });
  let sys = state.systemPrompt;
  if (state.userName) sys += `\n\nThe user's name is ${state.userName}. Use it naturally and sparingly.`;
  PLUGINS.filter(p => p.prompt && state.plugins.includes(p.id)).forEach(p => { sys += `\n\n[ACTIVE PLUGIN: ${p.name}]\n${p.prompt}`; });
  if (state.memories.length) sys += `\n\n[PINNED FACTS: always respect these]\n` + state.memories.map((m, i) => `${i + 1}. ${m}`).join('\n');
  const mode = SPEED_MODES[state.speedMode];
  const generationConfig = { temperature: 0.7, topP: 0.95, maxOutputTokens: mode.maxOutputTokens };
  if (/gemini-(2\.5|3)/i.test(state.model)) {
    const isPro = /pro/i.test(state.model);
    generationConfig.thinkingConfig = { thinkingBudget: isPro ? Math.max(128, mode.thinkingBudget) : mode.thinkingBudget };
  }
  const payload = { contents, systemInstruction: { parts: [{ text: sys }] }, generationConfig };
  const tools = PLUGINS.filter(p => p.tool && state.plugins.includes(p.id)).map(p => p.tool);
  if (tools.length) payload.tools = tools;
  return payload;
}
const FENCE = '`'.repeat(3);
function extractText(parsed) {
  const parts = parsed?.candidates?.[0]?.content?.parts || [];
  return parts.filter(p => !p.thought).map(p => {
    if (p.executableCode) { const lang = String(p.executableCode.language || 'python').toLowerCase().replace('language_unspecified', 'python'); return '\n\n' + FENCE + lang + '\n' + p.executableCode.code + '\n' + FENCE + '\n\n'; }
    if (p.codeExecutionResult) return '\n\n**Output**\n\n' + FENCE + '\n' + (p.codeExecutionResult.output || '') + '\n' + FENCE + '\n\n';
    return p.text || '';
  }).join('');
}
function collectSources(parsed, map) {
  (parsed?.candidates?.[0]?.groundingMetadata?.groundingChunks || []).forEach(c => { if (c.web?.uri) map.set(c.web.uri, c.web.title || c.web.uri); });
}
function sourcesMarkdown(map) {
  if (!map.size) return '';
  return '\n\n**Sources**\n' + [...map].slice(0, 6).map(([u, t]) => `- [${String(t).replace(/[\[\]]/g, '')}](${u})`).join('\n');
}
async function executeGeminiStream(history, ctl, cb) {
  const model = encodeURIComponent(state.model.trim());
  const key = encodeURIComponent(state.apiKey.trim());
  const payload = buildGeminiPayload(history);
  const base = `https://generativelanguage.googleapis.com/v1beta/models/${model}`;
  const abortErr = () => { const e = new Error('Aborted'); e.name = 'AbortError'; return e; };
  const raceAbort = (p) => Promise.race([p, new Promise((_, rej) => { ctl.reject = () => rej(abortErr()); })]);
  let accumulated = '', blockReason = null; const sources = new Map();
  try {
    const res = await raceAbort(fetch(`${base}:streamGenerateContent?alt=sse&key=${key}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) }));
    cb.onHeaders?.();
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      const e = new Error(err?.error?.message || `HTTP ${res.status}`); e.fatal = true; throw e;
    }
    const canStream = Boolean(res.body && res.body.getReader);
    const dec = new TextDecoder('utf-8');
    let buffer = '', first = false;
    const handleLine = (line) => {
      const t = line.trim();
      if (!t.startsWith('data:')) return;
      const json = t.slice(5).trim();
      if (!json || json === '[DONE]') return;
      let parsed; try { parsed = JSON.parse(json); } catch { return; }
      if (parsed?.promptFeedback?.blockReason) blockReason = parsed.promptFeedback.blockReason;
      collectSources(parsed, sources);
      const chunk = extractText(parsed);
      if (chunk) {
        if (!first) { first = true; cb.onFirstToken?.(); }
        accumulated += chunk; cb.onChunk?.(accumulated);
      }
    };
    if (canStream) {
      const reader = res.body.getReader(); ctl.reader = reader;
      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        buffer += dec.decode(value, { stream: true });
        const lines = buffer.split('\n'); buffer = lines.pop() || '';
        lines.forEach(handleLine);
      }
      if (buffer) handleLine(buffer);
    } else {
      (await raceAbort(res.text())).split('\n').forEach(handleLine);
    }
    if (ctl.aborted) throw abortErr();
    if (accumulated.trim() && sources.size) { accumulated += sourcesMarkdown(sources); cb.onChunk?.(accumulated); }
    if (accumulated.trim()) return accumulated;
    if (blockReason) { const e = new Error(`Request blocked by the model (${blockReason}).`); e.fatal = true; throw e; }
    throw new Error('Empty stream.');
  } catch (err) {
    if (err.name === 'AbortError' || err.fatal || accumulated) { if (accumulated && err.name !== 'AbortError' && !err.fatal) return accumulated; throw err; }
    appendLog('Streaming failed. Trying standard endpoint…');
    const res = await raceAbort(fetch(`${base}:generateContent?key=${key}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) }));
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data?.error?.message || `HTTP ${res.status}`);
    let text = extractText(data);
    if (text) { const m = new Map(); collectSources(data, m); text += sourcesMarkdown(m); }
    if (!text) throw new Error(data?.promptFeedback?.blockReason ? `Request blocked (${data.promptFeedback.blockReason}).` : 'The model returned an empty response.');
    cb.onHeaders?.(); cb.onFirstToken?.(); cb.onChunk?.(text);
    return text;
  }
}
function toggleGenerationControls(streaming) {
  $('send-btn').classList.toggle('hidden', streaming);
  $('stop-btn').classList.toggle('hidden', !streaming);
}
function stopGeneration() {
  if (state.abortController) { state.abortController.abort(); appendLog('Stopped by you.'); showToast('Generation stopped'); }
}

async function sendMessage(overridePrompt = null) {
  if (state.isGenerating) return;
  const inputEl = $('user-input');
  const text = (overridePrompt !== null ? String(overridePrompt) : inputEl.value).trim();
  if (!text && !state.pendingImage) return;
  if (!hasKey()) { openSettings(); showToast('Add your Gemini API key to start'); return; }
  const chat = getActiveChat(); if (!chat) return;

  if (state.integrations.autoMemory && /^remember(\s+that)?\s+/i.test(text)) {
    const fact = text.replace(/^remember(\s+that)?\s+/i, '').trim();
    if (fact.length > 4) addCoreMemory(fact);
  }
  if (chat.history.length === 0) {
    $('messages-wrapper').innerHTML = '';
    chat.title = (text || 'Image analysis').slice(0, 38) + (text.length > 38 ? '…' : '');
    $('header-chat-title').textContent = chat.title;
  }
  const img = state.pendingImage;
  const userMsg = { role: 'user', text: text || 'Analyze this image.', imagePreview: img?.previewUrl || null, imageData: img ? { mimeType: img.mimeType, base64: img.base64 } : null };
  chat.history.push(userMsg); chat.updatedAt = Date.now();
  saveChats(); renderSidebar(); appendMessageBubble(userMsg);
  if (overridePrompt === null) { inputEl.value = ''; inputEl.style.height = 'auto'; }
  clearAttachment(); scrollToBottom(true);

  state.isGenerating = true; state.abortController = { aborted: false, reader: null, reject: null, abort() { this.aborted = true; try { this.reader && this.reader.cancel(); } catch {} if (this.reject) this.reject(); } };
  toggleGenerationControls(true); setNeuralStatus('SYNTHESIZING');
  const t0 = performance.now(); let tFirst = null;
  updatePipelineStep('step-parse', 'Sent', 'active');
  ['step-memory', 'step-tools', 'step-synthesis'].forEach(id => updatePipelineStep(id, 'Waiting'));
  appendLog(`Sending [${SPEED_MODES[state.speedMode].label}] ${text.length} chars${img ? ' + image' : ''}`);

  const live = { role: 'model', text: '', trace: `${state.model} • ${SPEED_MODES[state.speedMode].label}` };
  const bubble = appendMessageBubble(live);
  bubble.body.innerHTML = `<span class="inline-flex items-center gap-2 text-xs text-champagne-300/90"><span class="typing-dots" aria-hidden="true"><span></span><span></span><span></span></span>Aurelia is thinking</span>`;
  scrollToBottom(true);

  let pending = '', raf = false;
  const render = (t) => {
    pending = t;
    if (raf) return; raf = true;
    requestAnimationFrame(() => {
      raf = false;
      bubble.body.innerHTML = renderMarkdown(pending);
      bubble.body.classList.add('stream-caret');
      if (!state.userScrolledUp) scrollToBottom();
    });
  };

  try {
    const full = await executeGeminiStream(chat.history, state.abortController, {
      onHeaders: () => { updatePipelineStep('step-parse', 'Trimmed', 'done'); updatePipelineStep('step-memory', `${Math.round(performance.now() - t0)}ms`, 'done'); updatePipelineStep('step-tools', 'Waiting', 'active'); },
      onFirstToken: () => {
        tFirst = performance.now();
        const ttft = Math.round(tFirst - t0); state.lastTtftMs = ttft;
        updatePipelineStep('step-tools', `${ttft}ms`, 'done'); updatePipelineStep('step-synthesis', 'Streaming', 'active');
        appendLog(`First token in ${ttft}ms`); updateTelemetryHUD();
      },
      onChunk: (t) => { live.text = t; render(t); }
    });
    const t1 = performance.now();
    const total = Math.round(t1 - t0), ttft = tFirst ? Math.round(tFirst - t0) : total;
    const secs = Math.max(0.05, (t1 - (tFirst || t0)) / 1000);
    const tps = Math.round(Math.max(1, Math.round(full.length / 4)) / secs);
    Object.assign(state, { lastLatencyMs: total, lastTtftMs: ttft, lastTokensPerSec: tps });
    live.text = full; live.trace = `${state.model} • TTFT ${ttft}ms • ${tps} tok/s`;
    raf = false;
    bubble.body.classList.remove('stream-caret');
    bubble.body.innerHTML = renderMarkdown(full);
    bubble.meta.textContent = `AURELIA • ${live.trace}`;
    chat.history.push(live); chat.updatedAt = Date.now(); saveChats(); renderSidebar();
    updatePipelineStep('step-synthesis', `${tps} tok/s`, 'done');
    appendLog(`Done: TTFT ${ttft}ms | total ${total}ms | ${tps} tok/s`);
    if (state.integrations.webhookUrl) dispatchWebhook(userMsg.text, full, total);
  } catch (err) {
    if (err.name === 'AbortError') {
      if (live.text.trim()) {
        raf = false; bubble.body.classList.remove('stream-caret');
        bubble.body.innerHTML = renderMarkdown(live.text);
        live.trace += ' • stopped'; bubble.meta.textContent = `AURELIA • ${live.trace}`;
        chat.history.push(live); saveChats();
      } else bubble.row.remove();
      updatePipelineStep('step-synthesis', 'Stopped');
    } else {
      bubble.row.remove();
      const errMsg = { role: 'model', isError: true, text: `**Request failed:** ${err.message}\n\nIf this mentions a plugin or tool, turn it off and try again. Otherwise check your API key in Settings. If your key doesn't have access to \`${state.model}\` yet, switch the model to \`gemini-2.5-flash\`.` };
      chat.history.push(errMsg); saveChats(); appendMessageBubble(errMsg); refreshIcons(); scrollToBottom(true);
      updatePipelineStep('step-synthesis', 'Failed'); appendLog(`Error: ${err.message}`);
    }
  } finally {
    state.isGenerating = false; state.abortController = null;
    toggleGenerationControls(false); updateTelemetryHUD(); inputEl.focus();
  }
}

/* ---------- 7. Webhook & SDK ---------- */
async function dispatchWebhook(prompt, response, latencyMs) {
  const url = state.integrations.webhookUrl; if (!url) return;
  try {
    appendLog('Sending webhook…');
    await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ source: 'AURELIA', model: state.model, timestamp: new Date().toISOString(), latencyMs, prompt, response }) });
    appendLog('Webhook delivered.');
  } catch (e) { appendLog(`Webhook failed: ${e.message}`); showToast('Webhook failed (check URL and CORS)'); }
}
async function testWebhook() {
  const url = $('webhook-url-input').value.trim();
  if (!url) { showToast('Enter a webhook URL first'); return; }
  saveIntegrations(false); showToast('Pinging endpoint…');
  await dispatchWebhook('PING_TEST', 'AURELIA handshake.', 1);
}
window.AureliaSDK = {
  ask: (p) => sendMessage(p), stop: () => stopGeneration(), setSpeedMode: (m) => changeSpeedMode(m),
  addMemory: (f) => addCoreMemory(f), getMemories: () => [...state.memories],
  setModel: (id) => { state.model = id; ls.set(KEYS.MODEL, id); updateTelemetryHUD(); },
  newSession: () => createNewChat(true)
};

/* ---------- 8. Drawers, modals, toast ---------- */
const mobileOverlayOpen = () => !$('left-sidebar').classList.contains('-translate-x-full') || (window.innerWidth < 1280 && !$('brain-drawer').classList.contains('translate-x-full'));
function setBackdrop(show) {
  const bd = $('mobile-backdrop');
  clearTimeout(bd._t);
  if (show) { bd.classList.remove('hidden'); requestAnimationFrame(() => bd.classList.remove('opacity-0')); }
  else { bd.classList.add('opacity-0'); bd._t = setTimeout(() => bd.classList.add('hidden'), 200); }
}
function closeAllDrawers() {
  $('left-sidebar').classList.add('-translate-x-full');
  if (window.innerWidth < 1280) $('brain-drawer').classList.add('translate-x-full');
  setBackdrop(false);
}
function applySidebarCollapse() {
  const sb = $('left-sidebar'), desktop = window.innerWidth >= 1024;
  sb.classList.toggle('lg:-ml-72', Boolean(state.sidebarCollapsed));
  sb.inert = Boolean(state.sidebarCollapsed) && desktop;
}
function toggleLeftSidebar() {
  const open = $('left-sidebar').classList.contains('-translate-x-full');
  closeAllDrawers();
  if (open) { $('left-sidebar').classList.remove('-translate-x-full'); setBackdrop(true); }
}
function toggleBrainDrawer(force) {
  const d = $('brain-drawer');
  if (window.innerWidth < 1280) {
    const open = typeof force === 'boolean' ? force : d.classList.contains('translate-x-full');
    closeAllDrawers();
    d.classList.remove('hidden');
    if (open) { d.classList.remove('translate-x-full'); setBackdrop(true); }
  } else {
    const hide = typeof force === 'boolean' ? !force : !d.classList.contains('hidden');
    d.classList.toggle('hidden', hide);
  }
}
const ACTIVE_TAB = 'py-1.5 text-[11px] font-semibold rounded-lg bg-obsidian-800 text-champagne-200 border gold-hairline transition-all';
const IDLE_TAB = 'py-1.5 text-[11px] font-medium rounded-lg text-zinc-400 hover:text-zinc-200 border border-transparent transition-all';
function switchBrainTab(tab) {
  ['plugins', 'memory', 'integrations', 'brain'].forEach(t => {
    const panel = $(`brain-tab-${t}`), btn = $(`tab-btn-${t}`);
    const on = t === tab;
    panel.classList.toggle('hidden', !on);
    if (on) { panel.classList.remove('panel-reveal'); void panel.offsetWidth; panel.classList.add('panel-reveal'); }
    btn.className = on ? ACTIVE_TAB : IDLE_TAB;
    btn.setAttribute('aria-selected', on);
  });
}

function showModal(id) {
  const m = $(id), card = m.querySelector('.smooth-modal-card');
  clearTimeout(m._t);
  m.classList.remove('hidden'); m.classList.add('flex');
  requestAnimationFrame(() => requestAnimationFrame(() => {
    m.classList.remove('opacity-0');
    card.classList.remove('opacity-0', 'scale-95'); card.classList.add('opacity-100', 'scale-100');
  }));
}
function hideModal(id) {
  const m = $(id), card = m.querySelector('.smooth-modal-card');
  m.classList.add('opacity-0');
  card.classList.remove('opacity-100', 'scale-100'); card.classList.add('opacity-0', 'scale-95');
  clearTimeout(m._t);
  m._t = setTimeout(() => { m.classList.add('hidden'); m.classList.remove('flex'); }, 210);
}
const isModalOpen = (id) => !$(id).classList.contains('hidden') && !$(id).classList.contains('opacity-0');

function openSettings() {
  $('api-key-input').value = state.apiKey;
  $('user-name-input').value = state.userName;
  const known = ['gemini-3.5-flash', 'gemini-3.5-pro', 'gemini-2.5-flash', 'gemini-2.5-pro'];
  $('model-select').value = known.includes(state.model) ? state.model : 'custom';
  $('custom-model-input').value = state.model;
  $('settings-speed-select').value = state.speedMode;
  $('context-turns-input').value = state.maxContextTurns;
  $('system-prompt-input').value = state.systemPrompt;
  $('persona-preset').value = Object.keys(PERSONAS).find(k => PERSONAS[k] === state.systemPrompt) || 'custom';
  showModal('settings-modal'); refreshIcons();
  setTimeout(() => $('api-key-input').focus(), 80);
}
const closeSettings = () => hideModal('settings-modal');
function saveSettings() {
  const key = $('api-key-input').value.trim();
  const override = $('custom-model-input').value.trim();
  const selected = $('model-select').value;
  state.apiKey = key;
  state.userName = $('user-name-input').value.trim().slice(0, 40); ls.set('aurelia_user_name', state.userName);
  state.model = override || (selected !== 'custom' ? selected : 'gemini-3.5-flash');
  state.speedMode = $('settings-speed-select').value || 'turbo';
  const turns = parseInt($('context-turns-input').value, 10);
  state.maxContextTurns = isNaN(turns) ? 12 : Math.min(50, Math.max(2, turns));
  state.systemPrompt = $('system-prompt-input').value.trim() || AURELIA_DEFAULT_PROMPT;
  ls.set(KEYS.API_KEY, state.apiKey); ls.set(KEYS.MODEL, state.model); ls.set(KEYS.SPEED_MODE, state.speedMode);
  ls.set(KEYS.MAX_TURNS, String(state.maxContextTurns)); ls.set(KEYS.SYSTEM_PROMPT, state.systemPrompt);
  prewarmGeminiConnection(); updateTelemetryHUD(); closeSettings(); renderMessagesIfEmpty();
  appendLog(`Settings saved: ${state.model} | ${state.speedMode} | ${state.maxContextTurns} turns`);
  showToast('Settings saved');
}

function openDialog({ title, message = '', showInput = true, defaultValue = '', confirmText = 'Confirm', isDanger = false, onConfirm = null }) {
  $('dialog-title').textContent = title || 'Confirm';
  const msg = $('dialog-message'); msg.textContent = message; msg.classList.toggle('hidden', !message);
  const input = $('dialog-input'); input.classList.toggle('hidden', !showInput); if (showInput) input.value = defaultValue;
  const btn = $('dialog-confirm-btn');
  btn.textContent = confirmText;
  btn.className = `px-4 py-2 rounded-xl text-xs font-semibold transition-colors ${isDanger ? 'bg-rose-600 hover:bg-rose-500 text-white' : 'bg-champagne-500 hover:bg-champagne-400 text-obsidian-950'}`;
  const go = () => { const v = showInput ? input.value : true; hideModal('dialog-modal'); onConfirm?.(v); };
  btn.onclick = go;
  input.onkeydown = (e) => { if (e.key === 'Enter') { e.preventDefault(); go(); } };
  showModal('dialog-modal');
  setTimeout(() => (showInput ? input : btn).focus(), 80);
}

let toastT = null;
function showToast(msg) {
  const el = $('toast');
  $('toast-text').textContent = msg;
  el.classList.remove('opacity-0', 'translate-y-2');
  clearTimeout(toastT);
  toastT = setTimeout(() => el.classList.add('opacity-0', 'translate-y-2'), 2400);
}

/* ---------- 9. Rendering ---------- */
function scrollToBottom(force = false) {
  const c = $('messages-container'); if (!c) return;
  if (force) state.userScrolledUp = false;
  c.scrollTop = c.scrollHeight;
  const j = $('jump-latest-btn'); j.classList.add('hidden'); j.classList.remove('flex');
}
function handleContainerScroll() {
  const c = $('messages-container');
  state.userScrolledUp = c.scrollHeight - c.scrollTop - c.clientHeight > 90;
  const j = $('jump-latest-btn');
  const show = state.userScrolledUp && c.scrollHeight > c.clientHeight + 120;
  j.classList.toggle('hidden', !show); j.classList.toggle('flex', show);
}
function autoResizeTextarea(el) { el.style.height = 'auto'; el.style.height = Math.min(el.scrollHeight, 176) + 'px'; }

function togglePlugin(id) {
  const p = PLUGINS.find(x => x.id === id); if (!p) return;
  const i = state.plugins.indexOf(id);
  if (i >= 0) state.plugins.splice(i, 1); else state.plugins.push(id);
  ls.set('aurelia_plugins', JSON.stringify(state.plugins));
  renderPlugins(); renderPluginChips(); updateTelemetryHUD();
  showToast(`${p.name} ${i >= 0 ? 'off' : 'on'}`);
}
function renderPlugins() {
  const list = $('plugin-list'); if (!list) return;
  list.innerHTML = '';
  PLUGINS.forEach(p => {
    const on = state.plugins.includes(p.id);
    const card = document.createElement('button');
    card.type = 'button'; card.setAttribute('role', 'switch'); card.setAttribute('aria-checked', String(on));
    card.className = `w-full text-left p-3 rounded-2xl border flex items-start gap-3 transition-all duration-200 ${on ? 'bg-champagne-500/10 border-champagne-400/40' : 'bg-obsidian-850 border-obsidian-700/70 hover:border-champagne-400/25'}`;
    card.innerHTML = `<span class="w-9 h-9 rounded-xl flex items-center justify-center shrink-0 border transition-colors ${on ? 'bg-champagne-500/20 border-champagne-400/40' : 'bg-obsidian-900 border-obsidian-700'}"><i data-lucide="${p.icon}" class="w-4 h-4 ${on ? 'text-champagne-300' : 'text-zinc-400'}"></i></span>
      <span class="min-w-0 flex-1"><span class="flex items-center gap-2"><span class="text-xs font-semibold text-zinc-100">${escapeHtml(p.name)}</span><span class="text-[9px] font-mono text-zinc-500 border border-obsidian-700 rounded px-1">${p.tool ? 'tool' : 'skill'}</span></span><span class="block text-[11px] text-zinc-400 leading-snug mt-0.5">${escapeHtml(p.desc)}</span></span>
      <span class="mt-1 w-8 h-[18px] rounded-full shrink-0 relative transition-colors duration-200 ${on ? 'bg-champagne-400' : 'bg-obsidian-700'}"><span class="absolute top-0.5 left-0.5 w-3.5 h-3.5 rounded-full bg-obsidian-950 transition-transform duration-200 ${on ? 'translate-x-3.5' : ''}"></span></span>`;
    card.addEventListener('click', () => togglePlugin(p.id));
    list.appendChild(card);
  });
  refreshIcons();
}
function renderPluginChips() {
  const box = $('welcome-chips'); if (!box) return;
  box.innerHTML = '';
  PLUGINS.forEach(p => {
    const on = state.plugins.includes(p.id);
    const b = document.createElement('button');
    b.type = 'button'; b.setAttribute('aria-pressed', String(on));
    b.className = `inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-[11px] border transition-all duration-200 ${on ? 'bg-champagne-500/20 border-champagne-400/50 text-champagne-100' : 'bg-obsidian-900/80 border-obsidian-700 text-zinc-400 hover:text-champagne-200 hover:border-champagne-400/30'}`;
    b.innerHTML = `<i data-lucide="${p.icon}" class="w-3.5 h-3.5"></i>${escapeHtml(p.name)}`;
    b.addEventListener('click', () => togglePlugin(p.id));
    box.appendChild(b);
  });
  refreshIcons();
}

function renderSidebar() {
  const list = $('chat-list'); list.innerHTML = '';
  [...state.chats].sort((a, b) => b.updatedAt - a.updatedAt).forEach(chat => {
    const active = chat.id === state.activeChatId;
    const item = document.createElement('div');
    item.tabIndex = 0; item.setAttribute('role', 'button');
    item.className = `group flex items-center justify-between gap-2 px-3 py-2.5 rounded-xl cursor-pointer transition-all duration-150 border ${active ? 'bg-obsidian-800 gold-hairline text-champagne-100' : 'text-zinc-400 hover:bg-obsidian-850 hover:text-zinc-200 border-transparent'}`;
    item.innerHTML = `<div class="flex items-center gap-2.5 min-w-0 flex-1"><i data-lucide="message-square" class="w-3.5 h-3.5 shrink-0 ${active ? 'text-champagne-400' : 'text-zinc-500 group-hover:text-champagne-300'}"></i><span class="text-xs font-medium truncate">${escapeHtml(chat.title || 'New chat')}</span></div>
      <div class="flex items-center gap-1 opacity-60 group-hover:opacity-100 group-focus-within:opacity-100 transition-opacity shrink-0">
        <button type="button" data-act="rename" class="p-1 text-zinc-400 hover:text-champagne-300 rounded transition-colors" aria-label="Rename"><i data-lucide="pencil" class="w-3 h-3"></i></button>
        <button type="button" data-act="delete" class="p-1 text-zinc-400 hover:text-rose-400 rounded transition-colors" aria-label="Delete"><i data-lucide="trash-2" class="w-3 h-3"></i></button></div>`;
    item.addEventListener('click', (e) => {
      const act = e.target.closest('[data-act]')?.dataset.act;
      if (act === 'rename') promptRenameChat(chat.id); else if (act === 'delete') promptDeleteChat(chat.id); else switchChat(chat.id);
    });
    item.addEventListener('keydown', (e) => { if (e.target === item && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); switchChat(chat.id); } });
    list.appendChild(item);
  });
  refreshIcons();
}

function appendMessageBubble(msg, animate = true) {
  const wrapper = $('messages-wrapper');
  const isUser = msg.role === 'user';
  const row = document.createElement('div');
  row.className = `flex flex-col ${isUser ? 'items-end' : 'items-start'} gap-1.5 ${animate ? 'msg-enter' : ''}`;
  const meta = document.createElement('div');
  meta.className = `text-[10px] font-mono tracking-wider px-1 ${msg.isError ? 'text-rose-400' : isUser ? 'text-zinc-500' : 'text-champagne-400/80'}`;
  meta.textContent = isUser ? 'You' : msg.isError ? 'AURELIA • error' : `AURELIA • ${msg.trace || state.model}`;
  const bubble = document.createElement('div');
  bubble.className = isUser
    ? 'max-w-[85%] sm:max-w-[78%] rounded-2xl rounded-tr-sm px-4 py-3 bg-obsidian-800 border gold-hairline shadow-lg'
    : `w-full rounded-2xl rounded-tl-sm px-4 sm:px-5 py-4 ${msg.isError ? 'bg-rose-950/35 border border-rose-500/40' : 'bg-obsidian-900/80 border border-obsidian-700/70 border-l-2 border-l-champagne-400/50'}`;
  if (isUser && (msg.imagePreview || msg.hadImage)) {
    if (msg.imagePreview) {
      const im = document.createElement('img');
      im.src = msg.imagePreview; im.alt = 'Attached image';
      im.className = 'max-h-60 rounded-xl border border-obsidian-700 mb-2.5 object-contain bg-obsidian-950';
      bubble.appendChild(im);
    } else {
      const tag = document.createElement('div');
      tag.className = 'text-[10px] font-mono text-zinc-500 mb-1.5'; tag.textContent = '[image attached]';
      bubble.appendChild(tag);
    }
  }
  const body = document.createElement('div');
  if (isUser) { body.className = 'whitespace-pre-wrap break-words text-sm sm:text-[15px] leading-relaxed text-zinc-100'; body.textContent = msg.text || ''; }
  else { body.className = 'markdown-body'; body.innerHTML = renderMarkdown(msg.text || ''); }
  bubble.appendChild(body);
  row.append(meta, bubble);
  if (!isUser && !msg.isError) {
    const mk = (label, fn) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'px-2 py-1 rounded-lg text-[10px] font-mono text-zinc-500 hover:text-champagne-200 hover:bg-obsidian-850 transition-colors'; b.textContent = label; b.addEventListener('click', () => fn(b)); return b; };
    const actions = document.createElement('div');
    actions.className = 'flex items-center gap-1 px-1 -mt-0.5';
    actions.append(
      mk('Copy', async (b) => { if (!msg.text) return; const ok = await copyText(msg.text); b.textContent = ok ? 'Copied' : 'Failed'; setTimeout(() => { b.textContent = 'Copy'; }, 1500); }),
      mk('To canvas', () => { if (!msg.text) return; $('canvas-doc-editor').value = msg.text; saveCanvasDraft(); updateCanvasStats(); toggleCanvasWorkspace(true); switchCanvasMode('doc'); showToast('Reply moved to canvas'); })
    );
    if ('speechSynthesis' in window) actions.append(mk('Listen', (b) => {
      if (speechSynthesis.speaking) { speechSynthesis.cancel(); b.textContent = 'Listen'; return; }
      if (!msg.text) return;
      const u = new SpeechSynthesisUtterance(msg.text.replace(/```[\s\S]*?```/g, ' code block ').replace(/[`*#>_|]/g, ''));
      u.onend = u.onerror = () => { b.textContent = 'Listen'; };
      b.textContent = 'Stop'; speechSynthesis.speak(u);
    }));
    row.appendChild(actions);
  }
  wrapper.appendChild(row);
  return { row, body, meta };
}

function renderWelcome() {
  const hr = new Date().getHours(), greet = hr < 12 ? 'Good morning' : hr < 18 ? 'Good afternoon' : 'Good evening';
  const name = state.userName ? `, ${escapeHtml(state.userName)}` : '';
  const starters = [
    ['calendar-check', 'Plan my day', 'Turn a messy to-do list into a calm schedule', 'Help me plan my day. Ask me what is on my list, then turn it into a realistic schedule.'],
    ['lightbulb', 'Explain something', 'Any topic, step by step, in plain words', 'Explain how the internet works in simple terms, step by step, with one small analogy.'],
    ['pen-line', 'Write or polish', 'Emails, posts, essays and messages', 'Help me write a friendly, professional email. Ask me who it is for and what I need.'],
    ['code', 'Build something', 'Code with clear explanations', 'Help me build a small to-do web app in HTML, CSS and JavaScript, and explain each part.'],
    ['graduation-cap', 'Study with me', 'Get quizzed, then learn from the answers', 'Quiz me on a topic of my choice. Start by asking what I am studying, then ask one question at a time.'],
    ['sparkles', 'Brainstorm', 'Names, ideas and plans to choose from', 'Brainstorm 10 creative ideas for a small business I could start with just a laptop, and rank them.']
  ];
  const wrap = document.createElement('div');
  wrap.className = 'py-6 sm:py-12 px-2 text-center space-y-8 panel-reveal';
  wrap.innerHTML = `<div class="space-y-4">
      <div class="inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-obsidian-900 border gold-hairline gold-glow mx-auto"><span class="font-display font-bold text-3xl text-champagne-300">A</span></div>
      <div class="space-y-2"><h2 class="font-display font-semibold text-2xl sm:text-4xl text-champagne-100">${greet}${name}</h2>
      <p class="text-sm sm:text-base text-zinc-400 max-w-md mx-auto leading-relaxed">I'm Aurelia. Ask me anything, think out loud, or pick something below to get started.</p></div></div>
    ${hasKey() ? '' : `<div class="max-w-md mx-auto text-left rounded-2xl bg-obsidian-900/80 border gold-hairline p-5 space-y-3">
      <div class="text-sm font-semibold text-champagne-100">Three quick steps to begin</div>
      <ol class="text-xs text-zinc-300 space-y-1.5 list-decimal pl-5 leading-relaxed"><li>Get a free key from <a class="text-champagne-300 underline underline-offset-2" href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener noreferrer">Google AI Studio</a>.</li><li>Paste it into Settings.</li><li>Say hello.</li></ol>
      <button type="button" data-open-settings class="w-full py-2.5 rounded-xl text-xs font-semibold bg-gradient-to-r from-champagne-500 to-champagne-400 hover:from-champagne-400 hover:to-champagne-300 text-obsidian-950 shadow-md transition-all active:scale-[.98]">Add my API key</button></div>`}
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 max-w-2xl mx-auto text-left" id="starter-grid"></div>
    <div class="max-w-2xl mx-auto space-y-2.5"><div class="text-xs text-zinc-500">Plugins give Aurelia extra abilities. Tap to switch them on.</div><div id="welcome-chips" class="flex flex-wrap justify-center gap-2"></div></div>`;
  const grid = wrap.querySelector('#starter-grid');
  starters.forEach(([icon, t, d, p]) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'p-3.5 rounded-2xl bg-obsidian-900/80 hover:bg-obsidian-850 border gold-hairline hover:border-champagne-400/40 hover:-translate-y-0.5 transition-all duration-200 group flex items-start gap-3';
    b.innerHTML = `<span class="w-9 h-9 rounded-xl bg-champagne-500/10 border gold-hairline flex items-center justify-center shrink-0"><i data-lucide="${icon}" class="w-4 h-4 text-champagne-400"></i></span><span class="min-w-0"><span class="block text-sm font-semibold text-champagne-200 group-hover:text-champagne-100">${escapeHtml(t)}</span><span class="block text-xs text-zinc-400 mt-0.5">${escapeHtml(d)}</span></span>`;
    b.addEventListener('click', () => { const inp = $('user-input'); inp.value = p; autoResizeTextarea(inp); sendMessage(); });
    grid.appendChild(b);
  });
  return wrap;
}
function renderMessages() {
  const wrapper = $('messages-wrapper'), chat = getActiveChat();
  if (chat) $('header-chat-title').textContent = chat.title || 'New chat';
  state.userScrolledUp = false; wrapper.innerHTML = '';
  if (!chat || !chat.history.length) { wrapper.appendChild(renderWelcome()); renderPluginChips(); }
  else chat.history.forEach(m => appendMessageBubble(m, false));
  refreshIcons(); scrollToBottom(true); updateTelemetryHUD();
}
function renderMessagesIfEmpty() { const c = getActiveChat(); if (c && !c.history.length && !state.isGenerating) renderMessages(); }

/* ---------- 10. Canvas: draft + sketchpad ---------- */
const sk = { ctx: null, drawing: false, tool: 'pen', last: null, undo: [], dpr: 1, bg: '#090A0E' };
const TAB_ON = 'px-2.5 py-1 text-[11px] font-mono font-semibold rounded-lg bg-obsidian-800 text-champagne-200 border gold-hairline transition-colors';
const TAB_OFF = 'px-2.5 py-1 text-[11px] font-mono rounded-lg text-zinc-400 hover:text-zinc-200 border border-transparent transition-colors';

function toggleCanvasWorkspace(force) {
  const panel = $('executive-canvas-panel'), btn = $('canvas-toggle-btn');
  const open = typeof force === 'boolean' ? force : !state.canvasOpen;
  if (open === state.canvasOpen) return;
  state.canvasOpen = open;
  btn.setAttribute('aria-expanded', open);
  btn.classList.toggle('bg-champagne-500/20', open); btn.classList.toggle('border-champagne-400/50', open);
  btn.classList.toggle('bg-obsidian-850', !open);
  clearTimeout(panel._t);
  if (open) {
    panel.classList.remove('hidden', 'panel-exit'); panel.classList.add('flex');
    panel.classList.remove('panel-reveal'); void panel.offsetWidth; panel.classList.add('panel-reveal');
    syncCanvasDocUI();
    if (state.canvasMode === 'sketch') requestAnimationFrame(resizeSketchCanvas);
    refreshIcons();
  } else {
    panel.classList.remove('panel-reveal'); panel.classList.add('panel-exit');
    panel._t = setTimeout(() => { if (!state.canvasOpen) { panel.classList.add('hidden'); panel.classList.remove('flex', 'panel-exit'); } }, 180);
  }
}
function switchCanvasMode(mode) {
  state.canvasMode = mode === 'sketch' ? 'sketch' : 'doc';
  const sketch = state.canvasMode === 'sketch';
  const doc = $('canvas-mode-doc'), sp = $('canvas-mode-sketch');
  const show = sketch ? sp : doc, hide = sketch ? doc : sp;
  hide.classList.add('hidden'); hide.classList.remove('flex');
  show.classList.remove('hidden'); show.classList.add('flex');
  show.classList.remove('panel-reveal'); void show.offsetWidth; show.classList.add('panel-reveal');
  $('canvas-tab-doc').className = sketch ? TAB_OFF : TAB_ON;
  $('canvas-tab-sketch').className = sketch ? TAB_ON : TAB_OFF;
  if (sketch) requestAnimationFrame(resizeSketchCanvas);
}
function syncCanvasDocUI() {
  $('canvas-doc-title').value = state.canvasDoc.title || '';
  $('canvas-doc-editor').value = state.canvasDoc.content || '';
  updateCanvasStats();
}
function saveCanvasDraft() {
  state.canvasDoc = { title: $('canvas-doc-title').value, content: $('canvas-doc-editor').value };
  ls.set(KEYS.CANVAS_DOC, JSON.stringify(state.canvasDoc));
}
function updateCanvasStats() {
  const t = $('canvas-doc-editor').value;
  $('canvas-doc-stats').textContent = `${t.length.toLocaleString()} chars • ${t ? t.split('\n').length : 0} lines`;
}
function pullLastResponseToCanvas() {
  const chat = getActiveChat();
  const last = chat && [...chat.history].reverse().find(m => m.role === 'model' && !m.isError && m.text);
  if (!last) { showToast('No reply to pull yet'); return; }
  const ed = $('canvas-doc-editor');
  const apply = () => { ed.value = last.text; saveCanvasDraft(); updateCanvasStats(); showToast('Reply loaded into draft'); };
  if (ed.value.trim() && ed.value !== last.text) openDialog({ title: 'Replace draft', message: 'Replace the current draft with the latest reply?', showInput: false, confirmText: 'Replace', onConfirm: apply });
  else apply();
}
async function copyCanvasDraft() {
  const t = $('canvas-doc-editor').value;
  if (!t.trim()) { showToast('Draft is empty'); return; }
  showToast((await copyText(t)) ? 'Draft copied' : 'Unable to copy');
}
function downloadCanvasDraft() {
  const t = $('canvas-doc-editor').value;
  if (!t.trim()) { showToast('Draft is empty'); return; }
  downloadBlob(new Blob([t], { type: 'text/markdown' }), `${slug($('canvas-doc-title').value)}.md`);
  showToast('Draft saved');
}
function clearCanvasDraft() {
  const ed = $('canvas-doc-editor');
  if (!ed.value.trim()) return;
  openDialog({ title: 'Clear draft', message: 'Erase the draft text?', showInput: false, confirmText: 'Clear', isDanger: true, onConfirm: () => { ed.value = ''; saveCanvasDraft(); updateCanvasStats(); showToast('Draft cleared'); } });
}
function sendCanvasDraftToAurelia() {
  const title = $('canvas-doc-title').value.trim() || 'Canvas draft';
  const content = $('canvas-doc-editor').value.trim();
  if (!content) { showToast('Write or pull something into the draft first'); return; }
  if (state.isGenerating) { showToast('Wait for the current reply'); return; }
  sendMessage(`Review, refine, and elevate this draft ("${title}"):\n\n${content}`);
}

function sketchFill() {
  const c = $('aurelia-sketch-canvas');
  sk.ctx.save(); sk.ctx.setTransform(1, 0, 0, 1, 0, 0); sk.ctx.fillStyle = sk.bg; sk.ctx.fillRect(0, 0, c.width, c.height); sk.ctx.restore();
}
function sketchPushUndo() {
  const c = $('aurelia-sketch-canvas');
  try { sk.undo.push(sk.ctx.getImageData(0, 0, c.width, c.height)); if (sk.undo.length > 20) sk.undo.shift(); } catch {}
}
function resizeSketchCanvas() {
  const c = $('aurelia-sketch-canvas'); if (!c || !c.parentElement) return;
  const r = c.parentElement.getBoundingClientRect();
  if (r.width < 10 || r.height < 10) return;
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const w = Math.round(r.width * dpr), h = Math.round(r.height * dpr);
  if (c.width === w && c.height === h && sk.ctx) return;
  let snap = null;
  if (sk.ctx && c.width > 0 && c.height > 0) { snap = document.createElement('canvas'); snap.width = c.width; snap.height = c.height; snap.getContext('2d').drawImage(c, 0, 0); }
  const prevDpr = sk.dpr;
  c.width = w; c.height = h; sk.dpr = dpr;
  sk.ctx = c.getContext('2d');
  sk.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  sk.ctx.lineCap = 'round'; sk.ctx.lineJoin = 'round';
  sketchFill();
  if (snap) sk.ctx.drawImage(snap, 0, 0, snap.width / prevDpr, snap.height / prevDpr);
  sk.undo = [];
}
function initSketchpad() {
  const c = $('aurelia-sketch-canvas');
  sk.ctx = c.getContext('2d');
  const pt = (e) => { const r = c.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
  const size = () => parseInt($('sketch-size-slider').value, 10) || 3;
  const style = () => { const eraser = sk.tool === 'eraser'; sk.ctx.strokeStyle = sk.ctx.fillStyle = eraser ? sk.bg : $('sketch-color-picker').value; sk.ctx.lineWidth = eraser ? size() * 3 : size(); };
  c.addEventListener('pointerdown', (e) => {
    if (e.button > 0) return;
    e.preventDefault(); c.setPointerCapture(e.pointerId);
    sketchPushUndo(); sk.drawing = true; sk.last = pt(e); style();
    sk.ctx.beginPath(); sk.ctx.arc(sk.last.x, sk.last.y, sk.ctx.lineWidth / 2, 0, Math.PI * 2); sk.ctx.fill();
  });
  c.addEventListener('pointermove', (e) => {
    if (!sk.drawing) return;
    const p = pt(e); style();
    sk.ctx.beginPath(); sk.ctx.moveTo(sk.last.x, sk.last.y); sk.ctx.lineTo(p.x, p.y); sk.ctx.stroke(); sk.last = p;
  });
  const end = () => { sk.drawing = false; sk.last = null; };
  c.addEventListener('pointerup', end); c.addEventListener('pointercancel', end);
  if ('ResizeObserver' in window) new ResizeObserver(() => { if (state.canvasOpen && state.canvasMode === 'sketch') resizeSketchCanvas(); }).observe(c.parentElement);
}
function setSketchTool(tool) {
  sk.tool = tool === 'eraser' ? 'eraser' : 'pen';
  const on = 'px-2.5 py-1 rounded-lg text-[11px] font-mono bg-champagne-500/20 text-champagne-200 border border-champagne-400/40 transition-colors';
  const off = 'px-2.5 py-1 rounded-lg text-[11px] font-mono text-zinc-400 hover:text-zinc-200 border border-transparent transition-colors';
  $('sketch-tool-pen').className = sk.tool === 'pen' ? on : off;
  $('sketch-tool-eraser').className = sk.tool === 'eraser' ? on : off;
}
function undoSketch() {
  const snap = sk.undo.pop(); if (!snap) { showToast('Nothing to undo'); return; }
  sk.ctx.save(); sk.ctx.setTransform(1, 0, 0, 1, 0, 0); sk.ctx.putImageData(snap, 0, 0); sk.ctx.restore();
}
function clearSketchCanvas() { sketchPushUndo(); sketchFill(); showToast('Sketchpad wiped'); }
function downloadSketch() { $('aurelia-sketch-canvas').toBlob((b) => { if (b) { downloadBlob(b, 'aurelia_sketch.png'); showToast('Sketch saved'); } }, 'image/png'); }
function attachSketchToPrompt() {
  const url = $('aurelia-sketch-canvas').toDataURL('image/jpeg', 0.85);
  setAttachment(url, 'aurelia_sketch.jpg');
  const input = $('user-input');
  if (!input.value.trim()) { input.value = 'Interpret this sketch and turn it into a structured plan or implementation.'; autoResizeTextarea(input); }
  input.focus(); showToast('Sketch attached to your message');
}

/* ---------- 11. Wiring & init ---------- */
function bindEvents() {
  document.addEventListener('click', (e) => { if (e.target.closest('[data-open-settings]')) openSettings(); });
  document.querySelectorAll('[data-close-settings]').forEach(b => b.addEventListener('click', closeSettings));
  $('settings-modal').addEventListener('mousedown', (e) => { if (e.target === e.currentTarget) closeSettings(); });
  $('dialog-modal').addEventListener('mousedown', (e) => { if (e.target === e.currentTarget) hideModal('dialog-modal'); });
  $('dialog-cancel-btn').addEventListener('click', () => hideModal('dialog-modal'));
  $('save-settings').addEventListener('click', saveSettings);
  $('reset-persona').addEventListener('click', () => { $('system-prompt-input').value = AURELIA_DEFAULT_PROMPT; showToast('Default persona restored'); });
  $('persona-preset').addEventListener('change', (e) => { if (PERSONAS[e.target.value]) $('system-prompt-input').value = PERSONAS[e.target.value]; });
  $('system-prompt-input').addEventListener('input', () => { $('persona-preset').value = Object.keys(PERSONAS).find(k => PERSONAS[k] === $('system-prompt-input').value.trim()) || 'custom'; });
  $('toggle-key-vis').addEventListener('click', () => {
    const i = $('api-key-input'), show = i.type === 'password';
    i.type = show ? 'text' : 'password';
    $('eye-icon').setAttribute('data-lucide', show ? 'eye-off' : 'eye');
    refreshIcons();
  });
  $('model-select').addEventListener('change', () => { const v = $('model-select').value; if (v !== 'custom') $('custom-model-input').value = v; else $('custom-model-input').focus(); });

  $('new-chat-btn').addEventListener('click', () => createNewChat(true));
  document.querySelectorAll('[data-export]').forEach(b => b.addEventListener('click', () => exportCurrentChat(b.dataset.export)));
  $('menu-btn').addEventListener('click', toggleLeftSidebar);
  $('sidebar-collapse-btn').addEventListener('click', () => { state.sidebarCollapsed = !state.sidebarCollapsed; ls.set('aurelia_sidebar', state.sidebarCollapsed ? '1' : '0'); applySidebarCollapse(); });
  $('sidebar-close').addEventListener('click', closeAllDrawers);
  $('mobile-backdrop').addEventListener('click', closeAllDrawers);
  $('brain-toggle-btn').addEventListener('click', () => toggleBrainDrawer());
  $('brain-close').addEventListener('click', () => toggleBrainDrawer(false));
  document.querySelectorAll('[data-brain-tab]').forEach(b => b.addEventListener('click', () => switchBrainTab(b.dataset.brainTab)));
  $('header-speed-select').addEventListener('change', (e) => changeSpeedMode(e.target.value));

  $('send-btn').addEventListener('click', () => sendMessage());
  $('stop-btn').addEventListener('click', stopGeneration);
  $('attach-btn').addEventListener('click', () => $('image-file-input').click());
  $('image-file-input').addEventListener('change', (e) => { processImageFile(e.target.files?.[0]); e.target.value = ''; });
  $('attachment-clear').addEventListener('click', clearAttachment);
  $('mic-btn').addEventListener('click', toggleVoiceInput);
  const input = $('user-input');
  input.addEventListener('input', () => autoResizeTextarea(input));
  input.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); sendMessage(); } });
  $('jump-latest-btn').addEventListener('click', () => scrollToBottom(true));
  $('messages-container').addEventListener('scroll', handleContainerScroll, { passive: true });

  $('add-memory-btn').addEventListener('click', () => addCoreMemory());
  $('new-memory-input').addEventListener('keydown', (e) => { if (e.key === 'Enter') addCoreMemory(); });
  $('clear-memories-btn').addEventListener('click', clearAllMemories);
  $('toggle-auto-memory').addEventListener('change', () => saveIntegrations());
  $('webhook-save').addEventListener('click', () => saveIntegrations(true));
  $('webhook-ping').addEventListener('click', testWebhook);
  $('copy-sdk').addEventListener('click', async () => showToast((await copyText('AureliaSDK.ask("Summarize Q4 metrics");\nAureliaSDK.addMemory("VIP client");\nAureliaSDK.setSpeedMode("balanced");\nAureliaSDK.newSession();')) ? 'SDK snippet copied' : 'Unable to copy'));

  $('canvas-toggle-btn').addEventListener('click', () => toggleCanvasWorkspace());
  $('canvas-close').addEventListener('click', () => toggleCanvasWorkspace(false));
  $('canvas-tab-doc').addEventListener('click', () => switchCanvasMode('doc'));
  $('canvas-tab-sketch').addEventListener('click', () => switchCanvasMode('sketch'));
  $('canvas-doc-title').addEventListener('input', saveCanvasDraft);
  $('canvas-doc-editor').addEventListener('input', () => { saveCanvasDraft(); updateCanvasStats(); });
  $('canvas-pull').addEventListener('click', pullLastResponseToCanvas);
  $('canvas-copy').addEventListener('click', copyCanvasDraft);
  $('canvas-download').addEventListener('click', downloadCanvasDraft);
  $('canvas-clear').addEventListener('click', clearCanvasDraft);
  $('canvas-send').addEventListener('click', sendCanvasDraftToAurelia);
  $('sketch-tool-pen').addEventListener('click', () => setSketchTool('pen'));
  $('sketch-tool-eraser').addEventListener('click', () => setSketchTool('eraser'));
  $('sketch-undo').addEventListener('click', undoSketch);
  $('sketch-clear').addEventListener('click', clearSketchCanvas);
  $('sketch-download').addEventListener('click', downloadSketch);
  $('sketch-attach').addEventListener('click', attachSketchToPrompt);

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (isModalOpen('dialog-modal')) hideModal('dialog-modal');
      else if (isModalOpen('settings-modal')) closeSettings();
      else if (mobileOverlayOpen()) closeAllDrawers();
    }
  });
  window.addEventListener('resize', () => {
    const d = $('brain-drawer');
    if (window.innerWidth >= 1280) { d.classList.remove('translate-x-full'); setBackdrop(false); }
    else { d.classList.remove('hidden'); if (!mobileOverlayOpen()) d.classList.add('translate-x-full'); }
    applySidebarCollapse();
    if (window.innerWidth >= 1024 && !$('left-sidebar').classList.contains('-translate-x-full')) setBackdrop(false);
    if (state.canvasOpen && state.canvasMode === 'sketch') resizeSketchCanvas();
  });
}

function initAurelia() {
  configureMarkdown();
  loadPersistentState();
  bindEvents();
  $('toggle-auto-memory').checked = Boolean(state.integrations.autoMemory);
  $('webhook-url-input').value = state.integrations.webhookUrl || '';
  applySidebarCollapse();
  syncCanvasDocUI();
  initSketchpad(); setSketchTool('pen'); switchCanvasMode('doc'); switchBrainTab('plugins'); renderPlugins();
  renderSidebar(); renderMessages(); renderMemoryNodes(); resetPipeline();
  $('cognitive-log-output').textContent = `Aurelia ready.\nModel: ${state.model} | Mode: ${SPEED_MODES[state.speedMode].label} | Window: ${state.maxContextTurns} turns`;
  updateTelemetryHUD(); prewarmGeminiConnection(); refreshIcons();
  if (window.innerWidth < 1280) $('brain-drawer').classList.add('translate-x-full'); else $('brain-drawer').classList.add('hidden');
  if (!hasKey()) setTimeout(openSettings, 450);
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initAurelia); else initAurelia();
</script>
</body>
</html>
