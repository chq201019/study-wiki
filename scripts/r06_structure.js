/**
 * 第 2 层 R06 站点结构辅助（无线 / 网络 / 协议）（供 sidebars.ts、docusaurus.config.ts、首页导航生成器与校验脚本共用）
 *
 * 设计原则：
 * 1. 只扫描真实存在的文档文件，目录/文档缺失时返回空数组，绝不报错。
 * 2. 所有 doc id 由文件相对路径实时推导，不硬编码数量、不硬编码随机文件名。
 * 3. 与 R01/R02（scripts/r01_structure.js、scripts/r02_structure.js）共存，R01/R02 入口保持原样，
 *    R06 入口单独挂接；只做导航挂接，不读写正文、不改九科目录。
 */
const fs = require('fs');
const path = require('path');

const DOCS_DIR = process.env.STUDY_DOCS_DIR || path.join(__dirname, '..', 'docs');
const DOC_EXT_RE = /\.(md|mdx)$/i;

const R06_BATCH_LABELS = {
  'HW-01': '开发板 RTOS 硬件资源与中断控制器/SysTick/核间通信入门',
  'HW-02': 'RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/唤醒/时钟源',
  'HW-03': '中断优先级与嵌套硬件：优先级分组/抢占/子优先级/延迟抖动/向量表',
  'HW-04': '多核/多主硬件：ESP 双核/RP2040·2350/nRF53 双核/STM32H7 M7+M4/共享内存',
  'HW-05': '并发下外设共享与 DMA/总线仲裁/缓存一致性/内存屏障/双缓冲',
  'HW-06': '实时系统电源管理与看门狗：低功耗唤醒延迟/独立与窗口看门狗/电源域',
  'HW-07': '实时控制引脚/中断/定时器硬件分配：电机控制/编码器/ADC 触发/PWM 同步',
  'HW-08': '调试与 trace 硬件：SWO/ETM/ITM/DWT/逻辑分析仪/RTOS 感知调试',
  'HW-09': '实时系统 PCB/EMC/时钟/热设计：晶振稳定度/抖动/复位看门狗电路',
  'HW-10': '实时故障排查案例：优先级反转/中断饿死/栈溢出/HardFault/看门狗复位/核间死锁',
  'SW-01': 'C/C++/Python RTOS 编程入门：任务/队列/信号量/互斥量/事件组/软件定时器',
  'SW-02': 'Rust 并发与 RTOS：线程/Arc/Mutex/Embassy/RTIC/FreeRTOS-rust/Send/Sync',
  'SW-03': 'RTOS 内核与调度：任务状态/优先级/抢占/时间片/就绪队列/Idle/Tickless',
  'SW-04': '同步与通信：队列/信号量/互斥量/优先级继承/事件组/任务通知/死锁',
  'SW-05': '内存与栈：堆管理/栈溢出/MPU/内存池/静态分配/可重入/临界区',
  'SW-06': '多任务实时设计：周期任务/状态机/看门狗/低功耗/时间片与抖动',
  'SW-07': 'RTOS 测试/调试/性能：追踪/SystemView/Tracealyzer/cyclictest/WCET/负载',
  'SW-08': '协议栈并发：LwIP/MQTT/CAN/Modbus 在 RTOS 中的线程安全与队列',
  'SW-09': '上位机/GUI 与仿真：Python 仿真/可视化/日志/CLI/模型',
  'CR-01': 'l0–l7 既有八级课程 RTOS/并发/调度专题深化',
  'CR-02': '课程总览与 RTOS/并发/调度能力地图深化',
  'CR-03': 'l0–l7 RTOS/并发/调度导学与衔接',
  'CR-04': '嵌入式全栈学习路线之 RTOS 与实时系统阶段',
  'CR-05': '硬件设计路线之中断/时钟/看门狗/低功耗阶段',
  'CR-06': 'Rust 系统与嵌入式路线之并发/async/RTOS',
  'CR-07': 'Linux 驱动路线之实时调度/PREEMPT_RT/中断线程化',
  'CR-08': 'AI 硬件与边缘 AI 路线之实时采集与调度',
  'CR-09': 'RTOS 项目实战与故障排查路线',
  'CR-10': '量产认证、面试与 RTOS 能力地图',
  'CH-01': 'STM32 全系 FreeRTOS/Azure RTOS/ThreadX 与 NVIC/SysTick/RCC/PWR',
  'CH-02': 'ESP 家族 FreeRTOS SMP/双核/任务看门狗/esp_timer/中断分配',
  'CH-03': 'RP2040/RP2350 双核 FIFO/spinlock/SDK FreeRTOS SMP/alarm',
  'CH-04': 'nRF52/53/54 Zephyr RTOS/PPI/IPC/网络核/低功耗定时',
  'CH-05': 'AVR/8051/MSP430 FreeRTOS 移植/中断优先级/看门狗/时钟',
  'CH-06': 'RISC-V 与国产 MCU RTOS/中断控制器/定时器差异',
  'CH-07': 'Linux SoC PREEMPT_RT/调度/中断亲和/看门狗/时钟源',
  'RF-01': '速查表入口与 RTOS/并发/调度主题入口',
  'RF-02': '引脚/中断/定时器映射与探针接线总览',
  'RF-03': '调试探针与仪器接线：SWD/JTAG/SWO/ETM/逻辑分析仪/示波器',
  'RF-04': '跨型号 RTOS API 与移植指南：FreeRTOS/Zephyr/Embassy/RTIC/RT-Thread',
  'RF-05': 'RTOS 与并发错误码/故障索引：HardFault/栈溢出/看门狗/优先级反转',
  'RF-06': 'RTOS 寄存器/中断优先级/时钟树/看门狗/DMA 寄存器与手册章节',
  'RF-07': 'RTOS 时序与数据手册阅读：tick/中断延迟/上下文切换/WCET/看门狗超时',
  'RF-08': '跨平台 RTOS 差异/勘误与验证清单',
  'QS-01': 'ESP-IDF FreeRTOS 首例：任务/队列/互斥量/事件组/看门狗',
  'QS-02': 'Arduino/PlatformIO FreeRTOS 首例：任务/队列/定时器',
  'QS-03': 'STM32CubeMX+CubeIDE FreeRTOS 首例：任务/队列/优先级',
  'QS-04': 'RP2040 FreeRTOS 首例：双核任务/队列/定时器',
  'QS-05': 'nRF Connect SDK/Zephyr 线程首例：k_thread/队列/RTT',
  'QS-06': 'Linux 开发板实时首例：chrt/taskset/PREEMPT_RT/cyclictest',
  'QS-07': 'RTOS 首例排错：任务不运行/栈溢出/看门狗复位/优先级反转',
};

const R06_COLUMN_TITLES = {
  hardware: '硬件开发',
  software: '软件编程',
  course: '完整教程',
  chips: '其他芯片',
  reference: '速查表',
  quickstart: '快速上手',
};

const R06_RUST_TOPICS = [
  ['r06-labs', 'X-01 综合实验课（R06）'],
  ['r06-errors', 'X-02 错误图鉴（R06）'],
  ['r06-api', 'X-03 API 深挖（R06）'],
  ['r06-exercises', 'X-04 习题讲解（R06）'],
  ['r06-toolchain', 'X-05 版本与工具链（R06）'],
];

const AI_MODULES = [
  ['d01', 'D01 总览与工具选型'],
  ['d02', 'D02 上下文与提示工程'],
  ['d03', 'D03 规格驱动开发'],
  ['d04', 'D04 编辑器与 CLI 代理实战'],
  ['d05', 'D05 AI 辅助调试'],
  ['d06', 'D06 AI 辅助测试'],
  ['d07', 'D07 AI 辅助代码审查'],
  ['d08', 'D08 AI 辅助重构与迁移'],
  ['d09', 'D09 MCP / 工具调用 / Agent / Skills'],
  ['d10', 'D10 知识库与 RAG'],
  ['d11', 'D11 本地与云端模型选型'],
  ['d12', 'D12 成本与配额管理'],
  ['d13', 'D13 安全、隐私与合规许可'],
  ['d14', 'D14 幻觉与事实核验'],
  ['d15', 'D15 嵌入式与硬件开发场景'],
  ['d16', 'D16 团队流程与治理'],
  ['d17', 'D17 实测案例库'],
  ['d18', 'D18 清单与模板库'],
  ['d19', 'D19 评测与持续改进'],
  ['d20', 'D20 维护与误区'],
];

const PLATFORMS = [
  ['esp32', 'ESP32 家族'],
  ['stm32', 'STM32 各系列'],
  ['rp2040-rp2350', 'RP2040 / RP2350'],
  ['nrf', 'nRF52 / 53 / 54'],
  ['avr', 'AVR / ATmega'],
  ['mcs51', '8051 / STC'],
  ['msp430', 'MSP430'],
  ['linux-sbc', 'Linux 开发板'],
  ['cross-platform', '跨平台 / 移植 / 工具链 / 错误码'],
];

function isDocFile(name) {
  return DOC_EXT_RE.test(name) && !name.startsWith('.');
}

function toDocId(absFile) {
  return path.relative(DOCS_DIR, absFile).replace(/\\/g, '/').replace(DOC_EXT_RE, '');
}

function docExists(relNoExt) {
  const abs = path.join(DOCS_DIR, relNoExt);
  return fs.existsSync(abs + '.md') || fs.existsSync(abs + '.mdx');
}

function listDocIds(dirRel, opts = {}) {
  const absDir = path.join(DOCS_DIR, dirRel);
  if (!fs.existsSync(absDir) || !fs.statSync(absDir).isDirectory()) return [];
  const out = [];
  const walk = (dir) => {
    const entries = fs.readdirSync(dir, {withFileTypes: true});
    const files = [];
    const dirs = [];
    for (const e of entries) {
      if (e.name.startsWith('.') || e.name.startsWith('_')) continue;
      if (e.isDirectory()) dirs.push(e.name);
      else if (e.isFile() && isDocFile(e.name)) files.push(e.name);
    }
    files.sort((a, b) => a.localeCompare(b, 'en', {numeric: true}));
    for (const f of files) out.push(toDocId(path.join(dir, f)));
    dirs.sort((a, b) => a.localeCompare(b, 'en', {numeric: true}));
    for (const d of dirs) walk(path.join(dir, d));
  };
  walk(absDir);
  if (opts.indexStays && out.length > 1) {
    const idx = out.findIndex((id) => id.endsWith('/index') || id === `${dirRel}/index`);
    if (idx >= 0) {
      const [id] = out.splice(idx, 1);
      return [id, ...out];
    }
  }
  return out;
}

function naturalSort(a, b) {
  return a.localeCompare(b, 'en', {numeric: true});
}

/** 解析 r06-* 目录名 -> {batch, label, type: 'new'|'deepen', dir} */
function parseR06DirName(dirName) {
  const m = /^r06-(hw|sw|cr|ch|rf|qs)-?(\d+)(.*)$/i.exec(dirName);
  if (!m) return null;
  const prefix = m[1].toUpperCase();
  const num = String(parseInt(m[2], 10)).padStart(2, '0');
  const batch = `${prefix}-${num}`;
  const rest = m[3] || '';
  const type = /^-deepen(?:$|[-_])/i.test(rest) ? 'deepen' : 'new';
  return {
    batch,
    label: R06_BATCH_LABELS[batch] || dirName,
    type,
    dir: dirName,
  };
}

/** 扫描某栏目全部 r06-* 目录（按子批次编号 + 新增/深化排序） */
function listR06ColumnDirs(column) {
  const colDir = path.join(DOCS_DIR, column);
  if (!fs.existsSync(colDir)) return [];
  const dirs = fs
    .readdirSync(colDir, {withFileTypes: true})
    .filter((e) => e.isDirectory() && e.name.startsWith('r06-'))
    .map((e) => e.name);
  const parsed = [];
  for (const d of dirs) {
    const meta = parseR06DirName(d);
    if (!meta) continue;
    const ids = listDocIds(`${column}/${d}`);
    if (!ids.length) continue;
    parsed.push({
      ...meta,
      ids,
      count: ids.length,
      relDir: `${column}/${d}`,
      firstId: ids[0],
    });
  }
  parsed.sort((a, b) => {
    const ba = parseInt(a.batch.split('-')[1], 10);
    const bb = parseInt(b.batch.split('-')[1], 10);
    if (ba !== bb) return ba - bb;
    const ta = a.type === 'new' ? 0 : 1;
    const tb = b.type === 'new' ? 0 : 1;
    if (ta !== tb) return ta - tb;
    return naturalSort(a.dir, b.dir);
  });
  return parsed;
}

/** R06 六栏目侧栏分组（与 R01/R02 侧栏共存，不触碰既有条目） */
function buildR06ColumnSidebar(column) {
  const title = R06_COLUMN_TITLES[column];
  if (!title) return [];
  const dirs = listR06ColumnDirs(column);
  if (!dirs.length) return [];
  const total = dirs.reduce((s, d) => s + d.count, 0);
  const children = dirs.map((d) => {
    const typeLabel = d.type === 'deepen' ? '独立深化页' : '新增';
    return {
      type: 'category',
      label: `${d.batch} ${d.label} · ${typeLabel}（${d.count} 篇）`,
      collapsed: true,
      items: d.ids,
    };
  });
  return [
    {
      type: 'category',
      label: `R06 新增与深化 · ${title}（${total} 篇，原位深化保留原 URL）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** R06 Rust 专题 X-01–X-05 侧栏（章节内 r06-* 已由章节动态扫描包含） */
function buildR06RustTopicItems() {
  const root = 'software/rust';
  const children = [];
  let total = 0;
  for (const [slug, title] of R06_RUST_TOPICS) {
    const ids = listDocIds(`${root}/${slug}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${slug}/index`);
    const sections = ids.filter((id) => id !== indexId);
    total += sections.length;
    const item = {
      type: 'category',
      label: `${title}（${sections.length} 节）`,
      collapsed: true,
      items: ids,
    };
    if (indexId) item.link = {type: 'doc', id: indexId};
    children.push(item);
  }
  if (!children.length) return [];
  return [
    {
      type: 'category',
      label: `专题 X-01–X-05 · R06 新增（${total} 节）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** 平台速查表：9 平台组 R01+R02+R03+R04+R06 分列计数，挂在 referenceSidebar */
function buildPlatformCheatsheetItemsR06() {
  const root = 'cheatsheets/platforms';
  const absRoot = path.join(DOCS_DIR, root);
  if (!fs.existsSync(absRoot)) return [];
  const known = new Map(PLATFORMS.map(([slug, label], i) => [slug, {label, i}]));
  const present = fs
    .readdirSync(absRoot, {withFileTypes: true})
    .filter((e) => e.isDirectory())
    .map((e) => e.name);
  const sorted = present.slice().sort((a, b) => {
    const ia = known.has(a) ? known.get(a).i : 9999;
    const ib = known.has(b) ? known.get(b).i : 9999;
    if (ia !== ib) return ia - ib;
    return naturalSort(a, b);
  });
  const children = [];
  let totalSheets = 0;
  let totalR04 = 0;
  let totalR05 = 0;
  let totalR06 = 0;
  for (const dirName of sorted) {
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const sheets = ids.filter((id) => id !== indexId);
    const r01 = sheets.filter((id) => /\/r01-/.test(id)).length;
    const r02 = sheets.filter((id) => /\/r02-/.test(id)).length;
    const r03 = sheets.filter((id) => /\/r03-/.test(id)).length;
    const r04 = sheets.filter((id) => /\/r04-/.test(id)).length;
    const r05 = sheets.filter((id) => /\/r05-/.test(id)).length;
    const r06 = sheets.filter((id) => /\/r06-/.test(id)).length;
    totalSheets += sheets.length;
    totalR04 += r04;
    totalR05 += r05;
    totalR06 += r06;
    const label = known.has(dirName) ? known.get(dirName).label : dirName;
    const suffix = r01 || r02 || r03 || r04 || r05 || r06
      ? `R01 ${r01} · R02 ${r02} · R03 ${r03} · R04 ${r04} · R05 ${r05} · R06 ${r06} · 共 ${sheets.length} 张`
      : `${sheets.length} 张`;
    const item = {
      type: 'category',
      label: `${label}（${suffix}）`,
      collapsed: true,
      items: ids,
    };
    if (indexId) item.link = {type: 'doc', id: indexId};
    children.push(item);
  }
  const indexId = docExists(`${root}/index`) ? `${root}/index` : null;
  if (!children.length && !indexId) return [];
  const top = {
    type: 'category',
    label: `多平台硬件速查表（R01+R02+R03+R04+R05+R06 · 共 ${totalSheets} 张，其中 R06 ${totalR06} 张）`,
    collapsed: true,
    items: children,
  };
  if (indexId) top.link = {type: 'doc', id: indexId};
  return [top];
}

function firstDocOfDir(dirRel) {
  const ids = listDocIds(dirRel);
  return ids.length ? ids[0] : null;
}

function routeOfDocId(docId) {
  if (!docId) return null;
  if (docId.endsWith('/index')) return `/docs/${docId.slice(0, -'/index'.length)}/`;
  return `/docs/${docId}`;
}

/** R06 reference 主题入口（RTOS/并发/调度 + 9 平台速查入口），使用 link 不重复占用 doc id */
function buildR06ReferenceNav() {
  const refDirs = listR06ColumnDirs('reference');
  const items = [];
  for (const d of refDirs) {
    if (d.type !== 'new') continue;
    const route = routeOfDocId(d.firstId);
    if (!route) continue;
    items.push({type: 'link', label: `${d.batch} ${d.label}`, href: route});
  }
  if (docExists('cheatsheets/platforms/index')) {
    items.push({type: 'link', label: '多平台硬件速查表总索引（R01+R02+R03+R04+R05+R06）', href: '/docs/cheatsheets/platforms/'});
  }
  for (const [slug, label] of PLATFORMS) {
    if (docExists(`cheatsheets/platforms/${slug}/index`)) {
      items.push({type: 'link', label: `R06 平台速查 · ${label}`, href: `/docs/cheatsheets/platforms/${slug}/`});
    }
  }
  if (!items.length) return [];
  return [
    {
      type: 'category',
      label: 'R06 RTOS/并发/调度主题入口',
      collapsed: true,
      items,
    },
  ];
}

const _aiR06Cache = new Map();
function isAiR06Doc(docId) {
  if (!docId) return false;
  if (/\/r06-/.test(docId)) return true;
  if (_aiR06Cache.has(docId)) return _aiR06Cache.get(docId);
  const abs = path.join(DOCS_DIR, docId);
  const file = fs.existsSync(abs + '.mdx') ? abs + '.mdx' : fs.existsSync(abs + '.md') ? abs + '.md' : null;
  let hit = false;
  if (file) {
    try {
      const head = fs.readFileSync(file, 'utf8').slice(0, 12000);
      hit = /^deepened_in_r06:\s*第2层R06\s*$/m.test(head) || /^round:\s*['"]?R06['"]?\s*$/m.test(head) || /round\/r06/.test(head);
    } catch (e) {
      hit = false;
    }
  }
  _aiR06Cache.set(docId, hit);
  return hit;
}

/** AI 辅助开发侧栏（兼容 R01/R02/R06 新增/原位补强；动态统计每模块 R01/R02/R06 页数） */
function buildAiSidebarR06() {
  const root = 'ai-coding';
  const absRoot = path.join(DOCS_DIR, root);
  if (!fs.existsSync(absRoot)) return [];
  const entries = fs.readdirSync(absRoot, {withFileTypes: true});
  const existingTop = ['index', 'prompting', 'workflow', 'pitfalls']
    .map((name) => `${root}/${name}`)
    .filter((id) => docExists(id));
  const moduleDirs = entries
    .filter((e) => e.isDirectory() && /^d\d{2}(-|$)/i.test(e.name))
    .map((e) => e.name)
    .sort(naturalSort);
  const moduleLabel = new Map(AI_MODULES.map(([prefix, label]) => [prefix.toLowerCase(), label]));
  const seenTop = new Set(existingTop);
  const moduleItems = [];
  let modulePages = 0;
  let r06Pages = 0;
  for (const dirName of moduleDirs) {
    const prefix = dirName.slice(0, 3).toLowerCase();
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const pages = ids.filter((id) => id !== indexId);
    const r06 = pages.filter((id) => isAiR06Doc(id));
    modulePages += pages.length;
    r06Pages += r06.length;
    const label = moduleLabel.get(prefix) || dirName;
    const r06Note = r06.length ? ` · R06 ${r06.length}` : '';
    const item = {
      type: 'category',
      label: `${label}（${pages.length} 页${r06Note}）`,
      collapsed: true,
      items: ids,
    };
    if (indexId) item.link = {type: 'doc', id: indexId};
    moduleItems.push(item);
  }
  const extraTop = entries
    .filter((e) => e.isFile() && isDocFile(e.name))
    .map((e) => toDocId(path.join(absRoot, e.name)))
    .filter((id) => !seenTop.has(id))
    .sort(naturalSort);
  const extraR06 = extraTop.filter((id) => isAiR06Doc(id));
  const result = [];
  if (docExists(`${root}/index`)) result.push(`${root}/index`);
  const coreItems = existingTop.filter((id) => id !== `${root}/index`);
  if (coreItems.length) {
    const coreR06 = coreItems.filter((id) => isAiR06Doc(id)).length;
    result.push({
      type: 'category',
      label: `既有核心篇（保留 URL${coreR06 ? ` · 含 R06 原位补强 ${coreR06} 页` : ''}）`,
      collapsed: false,
      items: coreItems,
    });
  }
  if (extraTop.length) {
    result.push({
      type: 'category',
      label: `${extraR06.length ? 'R06/R05/R04/R03/R02/R01' : 'R03/R02/R01'} 新增总览与专题（${extraTop.length} 页）`,
      collapsed: true,
      items: extraTop,
    });
  }
  if (moduleItems.length) {
    result.push({
      type: 'category',
      label: `AI 辅助开发模块 D01–D20（${modulePages} 页${r06Pages ? ` · 含 R06 ${r06Pages} 页` : ''}）`,
      collapsed: true,
      items: moduleItems,
    });
  }
  return result;
}

function countAiR06Pages() {
  const root = path.join(DOCS_DIR, 'ai-coding');
  if (!fs.existsSync(root)) return 0;
  const ids = [];
  const walk = (dir) => {
    for (const e of fs.readdirSync(dir, {withFileTypes: true})) {
      if (e.name.startsWith('.') || e.name.startsWith('_')) continue;
      if (e.isDirectory()) walk(path.join(dir, e.name));
      else if (e.isFile() && isDocFile(e.name)) ids.push(toDocId(path.join(dir, e.name)));
    }
  };
  walk(root);
  return ids.filter((id) => isAiR06Doc(id)).length;
}

module.exports = {
  DOCS_DIR,
  R06_BATCH_LABELS,
  R06_RUST_TOPICS,
  PLATFORMS,
  docExists,
  listDocIds,
  listR06ColumnDirs,
  buildR06ColumnSidebar,
  buildR06RustTopicItems,
  buildPlatformCheatsheetItemsR06,
  buildR06ReferenceNav,
  buildAiSidebarR06,
  countAiR06Pages,
  firstDocOfDir,
  routeOfDocId,
};
