#!/usr/bin/env node
/**
 * study-wiki 长期扩充流水线 CLI（零依赖）
 * 用法见 _ops/PIPELINE.md
 */
import fs from 'node:fs';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DOCS = path.join(ROOT, 'docs');
const OPS = path.join(ROOT, '_ops');
const STATE_PATH = path.join(OPS, 'wiki_state.json');
const BASE_URL = 'https://study.chennet.dpdns.org';

const DEFAULT_BACKLOG = [
  {
    slug: 'hardware/display',
    title: '显示与人机交互（LVGL）',
    priority: 1,
    why: '站内没有显示/LVGL 内容，而这是 ESP32/STM32 项目最常见的下一步；包含移植、缓冲、性能三条主线。',
    sources: ['https://docs.lvgl.io/', 'https://github.com/lvgl/lvgl', 'https://docs.espressif.com/projects/esp-idf/'],
  },
  {
    slug: 'hardware/motor',
    title: '电机控制（FOC / 无刷电机）',
    priority: 2,
    why: '已有直流电机与编码器页，但缺 FOC 的坐标变换、电流环、SVPWM 与参数辨识。',
    sources: ['https://www.st.com/en/motor-drivers/stm32-motor-control.html', 'https://odriverobotics.com/shop'],
  },
  {
    slug: 'software/testing',
    title: '测试与 CI（单元测试、HIL、流水线）',
    priority: 3,
    why: '工程化板块缺「怎么证明代码是对的」：Unity/CMock、覆盖率、GitHub Actions、硬件在环。',
    sources: ['https://throwtheswitch.org/unity', 'https://docs.github.com/actions'],
  },
  {
    slug: 'hardware/storage',
    title: '存储与文件系统（LittleFS / FAT / 磨损均衡）',
    priority: 4,
    why: '现有 storage 页偏概念，缺掉电一致性、磨损均衡、SPI Flash 实测方法。',
    sources: ['https://github.com/littlefs-project/littlefs', 'https://elm-chan.org/fsw/ff/00index_e.html'],
  },
  {
    slug: 'software/security',
    title: '嵌入式安全（安全启动、Flash 加密、密钥）',
    priority: 5,
    why: '量产板块没有安全章节，ESP32/STM32 的安全启动与调试口保护是高频问题。',
    sources: ['https://docs.espressif.com/projects/esp-idf/en/latest/esp32/security/secure-boot-v2.html'],
  },
  {
    slug: 'hardware/usb',
    title: 'USB 设备与主机（CDC/HID/MSC）',
    priority: 6,
    why: '站内多处提到 USB-CDC，但没有枚举、描述符、端点与故障排查的系统讲解。',
    sources: ['https://www.usb.org/documents', 'https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/usb_device.html'],
  },
  {
    slug: 'software/ml-on-mcu',
    title: 'MCU 上的机器学习（TFLite Micro / CMSIS-NN）',
    priority: 7,
    why: '端侧推理是热点，但需要讲清内存、量化与算子支持边界。',
    sources: ['https://ai.google.dev/edge/litert/microcontrollers/overview', 'https://github.com/ARM-software/CMSIS-NN'],
  },
];

/* ------------------------------ 基础工具 ------------------------------ */

const rel = (p) => path.relative(ROOT, p).replace(/\\/g, '/');
const abs = (p) => path.join(ROOT, p.replace(/\//g, path.sep));

// 一个任务可以只改一页（path），也可以批量处理多页（paths）
function taskPaths(t) {
  const list = Array.isArray(t.paths) && t.paths.length ? t.paths : t.path ? [t.path] : [];
  return list.filter((p) => typeof p === 'string' && p.endsWith('.mdx'));
}

function walk(dir, out = []) {
  for (const entry of fs.readdirSync(dir, {withFileTypes: true})) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full, out);
    else if (entry.name.endsWith('.mdx')) out.push(full);
  }
  return out;
}

function readState() {
  if (!fs.existsSync(STATE_PATH)) return {schema: 1, round: 0, pages: {}, backlog: DEFAULT_BACKLOG, rounds: []};
  const s = JSON.parse(fs.readFileSync(STATE_PATH, 'utf8'));
  s.pages ||= {};
  if (!Array.isArray(s.backlog)) s.backlog = DEFAULT_BACKLOG;
  s.rounds ||= [];
  return s;
}

function saveState(state) {
  state.updated_at = new Date().toISOString();
  fs.writeFileSync(STATE_PATH, JSON.stringify(state, null, 2) + '\n', 'utf8');
}

function parseFrontmatter(text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if (!m) return {data: {}, body: text, has: false};
  const data = {};
  for (const line of m[1].split(/\r?\n/)) {
    const mm = line.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (!mm) continue;
    let v = mm[2].trim();
    if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) v = v.slice(1, -1);
    data[mm[1]] = v;
  }
  return {data, body: text.slice(m[0].length), has: true};
}

function stripInlineCode(line) {
  return line.replace(/`[^`]*`/g, '');
}

function countCjk(s) {
  return (s.match(/[\u4e00-\u9fff]/g) || []).length;
}

/* ------------------------------ 单页分析 ------------------------------ */

function analyze(file, opts = {}) {
  const strict = !!opts.strict;
  const lane = opts.lane || null;
  const text = fs.readFileSync(file, 'utf8');
  const {data, body} = parseFrontmatter(text);
  const lines = text.split(/\r?\n/);
  const fmEnd = text.length - body.length > 0 ? lines.length - body.split(/\r?\n/).length : 0;
  const errors = [];
  const warnings = [];
  const stats = {lines: 0, mermaid: 0, tables: 0, codeLangs: 0, refs: 0, h1: 0, descLen: 0};

  if (!text.startsWith('---')) errors.push('缺少 frontmatter');
  if (!data.title) errors.push('frontmatter 缺 title');
  const base = path.basename(file, '.mdx');
  if (data.id && data.id !== base) errors.push(`frontmatter id (${data.id}) 与文件名 (${base}) 不一致`);

  // 逐行扫描，区分正文与代码围栏
  let inFence = false;
  let fenceStart = 0;
  let fenceLang = '';
  const prose = [];
  const fences = [];
  for (let i = fmEnd; i < lines.length; i++) {
    const line = lines[i];
    const m = line.match(/^```([A-Za-z0-9_+-]*)\s*$/);
    if (m) {
      if (!inFence) {
        inFence = true;
        fenceStart = i + 1;
        fenceLang = m[1].trim();
        fences.push({start: fenceStart, lang: fenceLang});
        if (fenceLang) stats.codeLangs++;
        if (fenceLang === 'mermaid') stats.mermaid++;
      } else {
        inFence = false;
        if (!fenceLang) warnings.push(`L${fenceStart}: 代码块缺语言标记`);
        fenceLang = '';
      }
      continue;
    }
    if (!inFence) prose.push({n: i + 1, text: line});
  }
  if (inFence) errors.push(`L${fenceStart}: 代码围栏未闭合`);
  stats.lines = lines.slice(fmEnd).filter((l) => l.trim() !== '').length;

  // H1 / 标题层级
  let prevLevel = 1;
  for (const {n, text: line} of prose) {
    const h = line.match(/^(#{1,6})\s+(.*)$/);
    if (!h) continue;
    const level = h[1].length;
    if (level === 1) {
      stats.h1++;
      if (stats.h1 > 1) errors.push(`L${n}: 出现第 ${stats.h1} 个 H1`);
    } else {
      if (level > prevLevel + 1) warnings.push(`L${n}: 标题从 H${prevLevel} 跳到 H${level}`);
      prevLevel = level;
    }
  }
  if (stats.h1 === 0) errors.push('没有 H1');

  // 表格
  for (let i = 0; i < prose.length - 1; i++) {
    if (/^\|.*\|$/.test(prose[i].text) && /^\|[\s:|-]+\|$/.test(prose[i + 1].text)) stats.tables++;
  }

  const proseText = prose.map((p) => p.text).join('\n');

  // 半角波浪线（正文）
  for (const {n, text: line} of prose) {
    const clean = stripInlineCode(line);
    if (clean.includes('~')) warnings.push(`L${n}: 正文出现半角 ~（应为 ～）`);
  }

  // 占位词
  const todoRe = /\bTODO\b|\bFIXME\b|\bTBD\b|待补充|待完善/;
  for (const {n, text: line} of prose) {
    if (todoRe.test(stripInlineCode(line))) warnings.push(`L${n}: 疑似占位/TODO`);
  }

  // MDX 不支持 <https://...> 自动链接，会被当成 JSX 解析
  for (const {n, text: line} of prose) {
    if (/<https?:\/\/[^>\s]+>/.test(line)) errors.push(`L${n}: 使用 <URL> 自动链接，MDX 会解析失败，请改成 [URL](URL)`);
  }

  // 站内链接
  const linkRe = /(!?)\[[^\]]*\]\(([^)]+)\)/g;
  for (const {n, text: line} of prose) {
    let m;
    while ((m = linkRe.exec(line))) {
      if (m[1] === '!') continue;
      const target = m[2].trim().replace(/^<|>$/g, '').split(/\s+/)[0];
      if (!target || /^(https?:|mailto:|tel:|#)/i.test(target)) continue;
      const cleanTarget = target.split('#')[0].split('?')[0].replace(/\/+$/, '');
      if (/(^|\/)index(\.mdx?)?$/.test(cleanTarget)) {
        errors.push(`L${n}: 链接到 index 文档请用目录路径（./ 或 ../栏目/），不要写 ${target}`);
        continue;
      }
      if (!resolveLink(target, file)) errors.push(`L${n}: 站内链接不存在 ${target}`);
    }
  }

  // 参考资料 URL
  const refs = collectRefs(prose);
  stats.refs = refs.length;

  // description
  if (data.description) {
    stats.descLen = data.description.length;
    if (data.description.length < 40) warnings.push(`description 偏短（${data.description.length} 字）`);
    if (data.description.length > 160) warnings.push(`description 偏长（${data.description.length} 字）`);
  } else {
    warnings.push('frontmatter 缺 description');
  }

  // 严格模式（新页/扩充页）
  if (strict) {
    const isNew = lane === 'E2';
    if (isNew && !data.id) errors.push('新页 frontmatter 必须有显式 id（否则侧边栏可能解析不到）');
    const minLines = lane === 'E1' ? 200 : 250;
    if (lane === 'E1' || isNew) {
      if (stats.lines < minLines) errors.push(`篇幅不足：${stats.lines} 行（要求 ≥ ${minLines}）`);
      if (stats.mermaid < 1) errors.push('缺少 mermaid 图');
      if (stats.tables < 1) errors.push('缺少表格');
      if (stats.codeLangs < 2) errors.push(`代码块带语言标记的不足 2 段（当前 ${stats.codeLangs}）`);
      if (stats.refs < 2) errors.push(`参考资料不足 2 条 URL（当前 ${stats.refs}）`);
      if (data.description && (data.description.length < 40 || data.description.length > 120))
        errors.push(`description 需 40～120 字（当前 ${data.description.length}）`);
    } else if (lane === 'V') {
      if (stats.refs < 1) errors.push('校验页缺少可访问的参考资料 URL');
    }
    for (const w of warnings.slice()) {
      if (/正文出现半角 ~|疑似占位\/TODO/.test(w)) {
        errors.push(w);
        warnings.splice(warnings.indexOf(w), 1);
      }
    }
  }

  return {path: rel(file), errors, warnings, stats, data};
}

function resolveLink(target, fromFile) {
  let t = target.split('#')[0].split('?')[0].trim();
  if (!t) return true;
  try {
    t = decodeURIComponent(t);
  } catch {}
  if (!t) return true;
  if (/^(https?:|mailto:|tel:)/i.test(t)) return true;
  if (t.startsWith('#')) return true;

  const candidates = [];
  if (t.startsWith('/')) {
    const clean = t.replace(/^\/+/, '');
    if (/^(img|assets|files|uploads)\//.test(clean)) return true;
    if (clean.startsWith('docs/')) addCandidates(candidates, path.join(DOCS, clean.slice(5)));
    else addCandidates(candidates, path.join(DOCS, clean));
  } else {
    addCandidates(candidates, path.resolve(path.dirname(fromFile), t));
  }
  return candidates.some((c) => fs.existsSync(c) && fs.statSync(c).isFile());
}

function addCandidates(out, p) {
  if (!p) return;
  p = p.replace(/[\\/]+$/, '');
  if (/\.(png|jpe?g|gif|svg|webp|pdf|zip|gz|tar)$/i.test(p)) return;
  out.push(p, p + '.mdx', p + '.md', path.join(p, 'index.mdx'));
}

function collectRefs(prose) {
  let start = -1;
  for (let i = 0; i < prose.length; i++) {
    if (/^##\s*(参考资料|参考链接|参考资料与延伸)/.test(prose[i].text)) start = i;
  }
  const urls = new Set();
  if (start >= 0) {
    for (let i = start + 1; i < prose.length; i++) {
      const m = prose[i].text.match(/https?:\/\/[^\s)>\]]+/g);
      if (m) m.forEach((u) => urls.add(u.replace(/[.,;]+$/, '')));
    }
  } else {
    const all = prose.map((p) => p.text).join('\n').match(/https?:\/\/[^\s)>\]]+/g) || [];
    // 没有参考资料小节时，用全文 URL 兜底（严格模式仍会提示）
    all.forEach((u) => urls.add(u.replace(/[.,;]+$/, '')));
  }
  return [...urls];
}

function claimScore(text) {
  const re = /\d+(?:\.\d+)?\s*(?:V|mV|mA|µA|μA|A|W|mW|MHz|kHz|Hz|ns|µs|μs|ms|KB|MB|GB|°C|℃|位|字节|%|ppm)/g;
  return (text.match(re) || []).length;
}

/* ------------------------------ 台账 ------------------------------ */

function seedState() {
  const state = readState();
  const files = walk(DOCS);
  let added = 0;
  for (const file of files) {
    const r = rel(file);
    const text = fs.readFileSync(file, 'utf8');
    const {data} = parseFrontmatter(text);
    const a = analyze(file);
    const prev = state.pages[r] || {};
    if (!state.pages[r]) added++;
    state.pages[r] = {
      title: data.title || prev.title || path.basename(file, '.mdx'),
      section: path.dirname(r).replace(/^docs\//, ''),
      lines: a.stats.lines,
      status: prev.status || 'baseline',
      lane: prev.lane || null,
      round: prev.round || 0,
      claim_score: claimScore(text),
      desc_len: a.stats.descLen,
      issues: a.warnings.slice(0, 8),
      claims_checked: prev.claims_checked || 0,
      fixes: prev.fixes || 0,
      sources: prev.sources || [],
      last_verified: prev.last_verified || null,
      last_edited: prev.last_edited || null,
      notes: prev.notes || '',
    };
  }
  // 删除已不存在的页
  for (const r of Object.keys(state.pages)) if (!fs.existsSync(abs(r))) delete state.pages[r];
  if (!Array.isArray(state.backlog)) state.backlog = DEFAULT_BACKLOG;
  saveState(state);
  console.log(`seed: ${files.length} 页（新增 ${added}），backlog ${state.backlog.length} 项`);
}

function statusCmd() {
  const state = readState();
  const pages = Object.values(state.pages);
  const byStatus = {};
  for (const p of pages) byStatus[p.status] = (byStatus[p.status] || 0) + 1;
  const byLane = {};
  for (const p of pages) if (p.lane) byLane[p.lane] = (byLane[p.lane] || 0) + 1;
  console.log(`页面总数：${pages.length}`);
  console.log('状态：' + Object.entries(byStatus).map(([k, v]) => `${k}=${v}`).join('  '));
  console.log('已处理线路：' + (Object.entries(byLane).map(([k, v]) => `${k}=${v}`).join('  ') || '无'));
  console.log('最近回合：');
  for (const r of state.rounds.slice(-5)) console.log(`  #${r.round} ${r.started_at || ''} tasks=${r.tasks} deployed=${!!r.deployed} commit=${r.commit || '-'}`);
  console.log('backlog：');
  for (const b of [...state.backlog].sort((x, y) => x.priority - y.priority).slice(0, 8))
    console.log(`  p${b.priority} ${b.slug} — ${b.title}`);
  const todo = pages.filter((p) => p.issues && p.issues.some((i) => /占位|TODO/.test(i)));
  console.log(`含 TODO/占位的页：${todo.length}`);
}

function selectCmd(lane, count) {
  const state = readState();
  const pages = Object.entries(state.pages).map(([p, v]) => ({path: p, ...v}));
  let picked = [];
  if (lane === 'E2') {
    picked = [...state.backlog]
      .sort((a, b) => a.priority - b.priority)
      .slice(0, count)
      .map((b) => ({lane: 'E2', path: b.slug, title: b.title, priority: b.priority, reason: b.why, sources: b.sources}));
  } else if (lane === 'V') {
    picked = pages
      .filter((p) => !/\/index\.mdx$/.test(p.path))
      .filter((p) => p.status !== 'verified')
      .map((p) => ({
        path: p.path,
        title: p.title,
        lines: p.lines,
        score: (p.claim_score || 0) + (p.issues || []).some((i) => /占位|TODO/.test(i) ? 6 : 0),
        reason: `断言密度 ${p.claim_score || 0}，状态 ${p.status}`,
      }))
      .sort((a, b) => b.score - a.score)
      .slice(0, count);
  } else {
    picked = pages
      .filter((p) => !/\/index\.mdx$/.test(p.path))
      .filter((p) => !/分页版/.test(p.title || ''))
      .filter((p) => p.lines >= 30 && p.lines <= 240)
      .map((p) => ({
        path: p.path,
        title: p.title,
        lines: p.lines,
        score: 300 - p.lines + ((p.issues || []).some((i) => /占位|TODO/.test(i)) ? 40 : 0),
        reason: `仅 ${p.lines} 行`,
      }))
      .sort((a, b) => b.score - a.score)
      .slice(0, count);
  }
  console.log(JSON.stringify(picked, null, 2));
}

/* ------------------------------ 门禁 ------------------------------ */

function loadRound(file) {
  const p = path.isAbsolute(file) ? file : abs(file);
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function changedDocs() {
  const env = {...process.env};
  delete env.GIT_CONFIG_COUNT;
  delete env.GIT_CONFIG_VALUE_0;
  const out = spawnSync('git', ['status', '--porcelain'], {cwd: ROOT, encoding: 'utf8', env}).stdout || '';
  const files = new Set();
  for (const line of out.split(/\r?\n/)) {
    if (!line.trim()) continue;
    let p = line.slice(3).trim();
    if (p.includes(' -> ')) p = p.split(' -> ')[1];
    if (p.startsWith('docs/') && p.endsWith('.mdx') && fs.existsSync(abs(p))) files.add(p);
  }
  return [...files];
}

function gateCmd(argv) {
  let files = [];
  let strict = false;
  let roundFile = null;
  let changed = false;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--page') files.push(argv[++i]);
    else if (argv[i] === '--strict') strict = true;
    else if (argv[i] === '--round') roundFile = argv[++i];
    else if (argv[i] === '--changed') changed = true;
  }
  let tasks = [];
  if (roundFile) {
    const round = loadRound(roundFile);
    tasks = round.tasks || [];
    files = tasks.flatMap(taskPaths);
    strict = true;
  }
  if (changed) files = changedDocs();
  files = [...new Set(files)];
  if (!files.length) {
    console.log('gate: 没有需要检查的文件');
    return 0;
  }
  let errs = 0;
  let warns = 0;
  for (const f of files) {
    if (!fs.existsSync(abs(f))) {
      console.log(`\n${f}\n  ✗ 文件不存在`);
      errs++;
      continue;
    }
    const task = tasks.find((t) => taskPaths(t).includes(f));
    const a = analyze(abs(f), {strict: strict && (!task || task.strict !== false), lane: task?.lane || null});
    if (a.errors.length || a.warnings.length) {
      console.log(`\n${a.path}  (${a.stats.lines} 行)`);
      for (const e of a.errors) {
        console.log(`  ✗ ${e}`);
        errs++;
      }
      for (const w of a.warnings.slice(0, 12)) {
        console.log(`  ! ${w}`);
        warns++;
      }
    }
  }
  console.log(`\ngate: ${files.length} 页，错误 ${errs}，告警 ${warns}`);
  return errs ? 1 : 0;
}

/* ------------------------------ 来源验链 ------------------------------ */

async function sourcesCmd(argv) {
  let roundFile = null;
  const pages = [];
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--round') roundFile = argv[++i];
    else if (argv[i] === '--page') pages.push(argv[++i]);
  }
  if (roundFile) {
    const round = loadRound(roundFile);
    for (const t of round.tasks || []) pages.push(...taskPaths(t));
  }
  const urls = new Set();
  for (const p of pages) {
    if (!fs.existsSync(abs(p))) continue;
    const text = fs.readFileSync(abs(p), 'utf8');
    const {body} = parseFrontmatter(text);
    const matches = body.match(/https?:\/\/[^\s)>\]]+/g) || [];
    matches.forEach((u) => urls.add(u.replace(/[.,;]+$/, '')));
  }
  const list = [...urls];
  console.log(`sources: ${pages.length} 页，${list.length} 个 URL`);
  const results = [];
  const queue = [...list];
  const workers = Array.from({length: 6}, async () => {
    while (queue.length) {
      const url = queue.shift();
      results.push({url, status: await checkUrl(url)});
    }
  });
  await Promise.all(workers);
  const bad = results.filter((r) => r.status === 'ERR' || (typeof r.status === 'number' && r.status >= 400));
  for (const r of results.sort((a, b) => String(a.url).localeCompare(String(b.url)))) {
    const ok = r.status === 'OK' || (typeof r.status === 'number' && r.status < 400);
    console.log(`  ${ok ? '✓' : '✗'} ${r.status}  ${r.url}`);
  }
  console.log(`sources: 失败 ${bad.length} / ${results.length}`);
  return bad.length ? 1 : 0;
}

async function checkUrl(url) {
  const headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',
    accept: 'text/html,application/xhtml+xml,application/pdf,*/*;q=0.8',
  };
  // 先 HEAD；失败或 4xx 再 GET。GitHub 等站点会拒绝 HEAD 或空 UA，属于误报。
  for (const method of ['HEAD', 'GET']) {
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), 20000);
    try {
      const r = await fetch(url, {method, redirect: 'follow', signal: ctrl.signal, headers});
      if (method === 'HEAD' && (r.status === 403 || r.status === 405 || r.status === 501 || r.status < 400)) {
        if (r.status < 400) return r.status;
        continue;
      }
      if (method === 'HEAD' && r.status >= 400) continue;
      if (method === 'GET' && r.status >= 400) return curlStatus(url);
      return typeof r.status === 'number' ? r.status : 'ERR';
    } catch {
      if (method === 'GET') return curlStatus(url);
    } finally {
      clearTimeout(timer);
    }
  }
  return curlStatus(url);
}

// Node 的 fetch 在部分网络环境下连 GitHub 会直接 reset（浏览器/curl 正常），
// 用系统 curl 做最后兜底，避免把可达链接误报成失败。
function curlStatus(url) {
  const r = spawnSync(
    'curl',
    ['-L', '-s', '-o', process.platform === 'win32' ? 'NUL' : '/dev/null', '-w', '%{http_code}', '--max-time', '25', '-A', 'Mozilla/5.0', url],
    {encoding: 'utf8'},
  );
  const code = Number.parseInt((r.stdout || '').trim(), 10);
  return Number.isFinite(code) && code > 0 ? code : 'ERR';
}

/* ------------------------------ 构建 / 发布 ------------------------------ */

function cleanEnv() {
  const env = {...process.env};
  delete env.GIT_CONFIG_COUNT;
  delete env.GIT_CONFIG_VALUE_0;
  return env;
}

function run(cmd, args, opts = {}) {
  const env = {...cleanEnv(), ...(opts.env || {})};
  // git 在 Windows 上不要走 shell，否则带空格的 -m 消息会被拆成多个 pathspec
  const useShell = opts.shell ?? (process.platform === 'win32' && cmd !== 'git');
  console.log(`\n$ ${cmd} ${args.join(' ')}`);
  const r = spawnSync(cmd, args, {cwd: ROOT, stdio: 'inherit', env, shell: useShell});
  return r.status ?? 1;
}

function buildCmd() {
  return run('npm', ['run', 'build']);
}

function publishCmd(argv) {
  let roundFile = null;
  let message = '';
  let skipBuild = false;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--round') roundFile = argv[++i];
    else if (argv[i] === '--message') message = argv[++i];
    else if (argv[i] === '--skip-build') skipBuild = true;
  }
  if (!roundFile) {
    console.error('publish 需要 --round _ops/rounds/round-NNN.json');
    return 2;
  }
  const round = loadRound(roundFile);
  const tasks = (round.tasks || []).flatMap((t) => taskPaths(t).map((p) => ({...t, path: p})));
  console.log(`== 发布第 ${round.round} 轮：${tasks.length} 个页面 ==`);

  // 1) 严格门禁
  let rc = gateCmd(['--round', roundFile]);
  if (rc) {
    console.error('门禁未通过，停止发布');
    return rc;
  }

  // 2) 构建
  if (!skipBuild) {
    rc = buildCmd();
    if (rc) {
      console.error('构建失败，停止发布');
      return rc;
    }
  }

  // 3) Git 提交与推送
  const add = run('git', ['add', 'docs', 'sidebars.ts', 'docusaurus.config.ts', 'src', 'static', 'i18n', '_ops', 'package.json', 'package-lock.json']);
  if (add) return add;
  const status = spawnSync('git', ['status', '--porcelain'], {cwd: ROOT, encoding: 'utf8', env: cleanEnv()});
  if (status.stdout.trim()) {
    const commitMsg = message || `第 ${round.round} 轮：扩充与校验`;
    rc = run('git', ['commit', '-m', commitMsg]);
    if (rc) return rc;
  }
  rc = run('git', ['push', 'origin', 'main']);
  if (rc) {
    console.error('GitHub 推送失败；内容已提交，修复后只需重新 push');
    return rc;
  }

  // 4) 服务器发布
  const urls = liveUrls(tasks);
  rc = run('python', ['_ops/deploy.py', '--urls', urls.join(',')]);
  if (rc) {
    console.error('服务器发布失败；构建与推送已完成，修复后重跑 publish --skip-build 即可');
    return rc;
  }

  // 5) 回写台账并提交
  const state = readState();
  state.round = Math.max(state.round || 0, round.round);
  for (const t of tasks) {
    const p = state.pages[t.path];
    if (p) {
      p.status = t.lane === 'V' ? 'verified' : t.lane === 'E1' ? 'expanded' : t.lane === 'Q' ? 'polished' : 'created';
      p.lane = t.lane;
      p.round = round.round;
      p.last_edited = today();
      if (t.lane === 'V') p.last_verified = today();
    }
  }
  const roundEntry = {
    round: round.round,
    started_at: round.started_at || null,
    closed_at: new Date().toISOString(),
    tasks: tasks.length,
    deployed: true,
    commit: spawnSync('git', ['rev-parse', '--short', 'HEAD'], {cwd: ROOT, encoding: 'utf8', env: cleanEnv()}).stdout.trim(),
    live: urls,
  };
  const existing = state.rounds.find((x) => x.round === round.round);
  if (existing) Object.assign(existing, roundEntry);
  else state.rounds.push(roundEntry);
  saveState(state);
  run('git', ['add', '_ops/wiki_state.json']);
  if (spawnSync('git', ['status', '--porcelain'], {cwd: ROOT, encoding: 'utf8', env: cleanEnv()}).stdout.trim()) {
    run('git', ['commit', '-m', `台账：第 ${round.round} 轮发布记录`]);
    run('git', ['push', 'origin', 'main']);
  }
  console.log(`\n发布完成：第 ${round.round} 轮，${tasks.length} 页`);
  return 0;
}

function liveUrls(tasks) {
  const urls = [];
  for (const t of tasks) {
    let p = t.path.replace(/^docs\//, '').replace(/\.mdx$/, '');
    if (p === 'index') p = '';
    else if (p.endsWith('/index')) p = p.slice(0, -6);
    urls.push(p ? `/docs/${p}` : '/docs/');
  }
  return [...new Set(urls)];
}

/* ------------------------------ 回写台账 ------------------------------ */

function recordCmd(argv) {
  let roundFile = null;
  let resultFile = null;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--round') roundFile = argv[++i];
    else if (argv[i] === '--result') resultFile = argv[++i];
  }
  if (!roundFile) {
    console.error('record 需要 --round');
    return 2;
  }
  const round = loadRound(roundFile);
  const result = resultFile && fs.existsSync(abs(resultFile)) ? JSON.parse(fs.readFileSync(abs(resultFile), 'utf8')) : {tasks: []};
  const state = readState();
  state.round = Math.max(state.round || 0, round.round);
  let updated = 0;
  for (const t of round.tasks || []) {
    for (const fp of taskPaths(t)) {
      const r = (result.tasks || []).find((x) => x.path === fp) || {};
      const p = state.pages[fp];
      if (!p) continue;
      p.title = r.title || p.title;
      p.lines = r.lines || p.lines;
      p.lane = t.lane;
      p.round = round.round;
      p.status = r.status || (t.lane === 'V' ? 'verified' : t.lane === 'E1' ? 'expanded' : t.lane === 'Q' ? 'polished' : 'created');
      p.claims_checked = (p.claims_checked || 0) + (r.claims_checked || 0);
      p.fixes = (p.fixes || 0) + (Array.isArray(r.fixes) ? r.fixes.length : r.fixes || 0);
      if (Array.isArray(r.sources) && r.sources.length) {
        const seen = new Set((p.sources || []).map((s) => s.url));
        for (const s of r.sources) if (s.url && !seen.has(s.url)) (p.sources ||= []).push(s);
      }
      p.last_edited = today();
      if (t.lane === 'V') p.last_verified = today();
      p.issues = [];
      if (r.summary) p.notes = r.summary;
      p.source_count = (p.sources || []).length;
      updated++;
    }
  }
  if (!state.rounds.some((x) => x.round === round.round)) {
    state.rounds.push({
      round: round.round,
      started_at: round.started_at || null,
      closed_at: null,
      tasks: (round.tasks || []).reduce((a, t) => a + taskPaths(t).length, 0),
      deployed: false,
      commit: null,
    });
  }
  saveState(state);
  console.log(`record: 更新 ${updated} 页，台账 ${Object.keys(state.pages).length} 页`);
  return 0;
}

function today() {
  return new Date().toISOString().slice(0, 10);
}

/* ------------------------------ 入口 ------------------------------ */

const [cmd, ...rest] = process.argv.slice(2);
let code = 0;
try {
  switch (cmd) {
    case 'seed':
      seedState();
      break;
    case 'status':
      statusCmd();
      break;
    case 'select': {
      const lane = argValue(rest, '--lane') || 'E1';
      const count = Number(argValue(rest, '--count') || 5);
      selectCmd(lane, count);
      break;
    }
    case 'gate':
      code = gateCmd(rest);
      break;
    case 'sources':
      code = await sourcesCmd(rest);
      break;
    case 'build':
      code = buildCmd();
      break;
    case 'publish':
      code = publishCmd(rest);
      break;
    case 'record':
      code = recordCmd(rest);
      break;
    default:
      console.log('用法：node _ops/pipeline.mjs <seed|status|select|gate|sources|build|publish|record>');
      code = 2;
  }
} catch (e) {
  console.error(e.stack || e.message);
  code = 1;
}
process.exit(code);

function argValue(argv, name) {
  const i = argv.indexOf(name);
  return i >= 0 ? argv[i + 1] : null;
}
