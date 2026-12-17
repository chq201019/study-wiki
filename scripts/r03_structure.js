/**
 * 第 2 层 R03 站点结构辅助（供 sidebars.ts、docusaurus.config.ts、首页导航生成器与校验脚本共用）
 *
 * 设计原则：
 * 1. 只扫描真实存在的文档文件，目录/文档缺失时返回空数组，绝不报错。
 * 2. 所有 doc id 由文件相对路径实时推导，不硬编码数量、不硬编码随机文件名。
 * 3. 与 R01/R02（scripts/r01_structure.js、scripts/r02_structure.js）共存，R01/R02 入口保持原样，
 *    R03 入口单独挂接；只做导航挂接，不读写正文、不改九科目录。
 */
const fs = require('fs');
const path = require('path');

const DOCS_DIR = path.join(__dirname, '..', 'docs');
const DOC_EXT_RE = /\.(md|mdx)$/i;

const R03_BATCH_LABELS = {
  'HW-01': '开发板总线接口与排针/复用入门',
  'HW-02': 'I2C 硬件基础：开漏/上拉/波特率/地址/仲裁',
  'HW-03': 'SPI 硬件基础：四线/三线/CPOL/CPHA/QSPI',
  'HW-04': 'UART 硬件基础：TTL/RS232/RS485/流控/隔离',
  'HW-05': 'CAN/CAN FD 硬件基础：收发器/终端/拓扑/LIN',
  'HW-06': '总线保护与 EMC/布局',
  'HW-07': '总线模块与传感器接线',
  'HW-08': '隔离总线与工业接口',
  'HW-09': '总线一致性测试与生产',
  'HW-10': '总线调试与排错案例',
  'SW-01': 'C/C++/Python 总线编程入门',
  'SW-02': 'Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can',
  'SW-03': 'I2C 驱动与协议',
  'SW-04': 'SPI 驱动与协议',
  'SW-05': 'UART 与串口协议',
  'SW-06': 'CAN/CAN FD 协议栈',
  'SW-07': '总线测试/调试/性能',
  'SW-08': '协议栈与 RTOS 并发',
  'SW-09': '上位机/GUI 与数据管道',
  'CR-01': 'l0–l7 既有八级课程总线专题深化',
  'CR-02': '课程总览与通信总线能力地图深化',
  'CR-03': 'l0–l7 总线专题导学与衔接',
  'CR-04': '嵌入式全栈学习路线之通信总线阶段',
  'CR-05': '硬件设计路线之接口/保护/EMC 阶段',
  'CR-06': 'Rust 系统与嵌入式路线之总线驱动',
  'CR-07': 'Linux 驱动路线之 I2C/SPI/UART/CAN 子系统',
  'CR-08': 'AI 硬件与边缘 AI 路线之传感器总线',
  'CR-09': '项目实战与故障排查路线',
  'CR-10': '量产认证、面试与总线能力地图',
  'CH-01': 'STM32 全系 I2C/SPI/USART/LPUART/FDCAN',
  'CH-02': 'ESP 家族 I2C/SPI/QSPI/UART/TWAI/RS485',
  'CH-03': 'RP2040/RP2350 I2C/SPI/UART/PIO 与 CAN 扩展',
  'CH-04': 'nRF52/53/54 TWIM/TWIS/SPIM/SPIS/UARTE',
  'CH-05': 'AVR/8051/MSP430 USART/SPI/TWI/USI/eUSCI',
  'CH-06': 'RISC-V 与国产 MCU 总线外设差异',
  'CH-07': 'Linux SoC I2C/SPI/UART/CAN 控制器与 pinmux',
  'RF-01': '速查表入口与通信总线主题导航',
  'RF-02': '总线引脚映射/复用/电平/上拉总览',
  'RF-03': '总线模块接线',
  'RF-04': '跨型号总线 API 与寄存器对照/移植指南',
  'RF-05': '总线错误码与故障索引',
  'RF-06': '总线寄存器/时钟/中断/DMA/过滤表',
  'RF-07': '时序图与数据手册阅读',
  'RF-08': '跨平台差异、勘误与总线一致性验证清单',
  'QS-01': 'ESP-IDF 总线首例：i2c_master/spi_master/uart/TWAI',
  'QS-02': 'Arduino/PlatformIO/Mixly：Wire/SPI/Serial/CAN 首例',
  'QS-03': 'STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例',
  'QS-04': 'RP2040 SDK/MicroPython：I2C/SPI/UART 首例',
  'QS-05': 'nRF Connect SDK/Zephyr：I2C/SPI/UART 首例',
  'QS-06': 'Linux 开发板：i2c-tools/spidev/串口/SocketCAN',
  'QS-07': '总线首例排错',
};

const R03_COLUMN_TITLES = {
  hardware: '硬件开发',
  software: '软件编程',
  course: '完整教程',
  chips: '其他芯片',
  reference: '速查表',
  quickstart: '快速上手',
};

const R03_RUST_TOPICS = [
  ['r03-labs', 'X-01 综合实验课（R03）'],
  ['r03-errors', 'X-02 错误图鉴（R03）'],
  ['r03-api', 'X-03 API 深挖（R03）'],
  ['r03-exercises', 'X-04 习题讲解（R03）'],
  ['r03-toolchain', 'X-05 版本与工具链（R03）'],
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

/** 解析 r03-* 目录名 -> {batch, label, type: 'new'|'deepen', dir} */
function parseR03DirName(dirName) {
  const m = /^r03-(hw|sw|cr|ch|rf|qs)-?(\d+)(.*)$/i.exec(dirName);
  if (!m) return null;
  const prefix = m[1].toUpperCase();
  const num = String(parseInt(m[2], 10)).padStart(2, '0');
  const batch = `${prefix}-${num}`;
  const rest = m[3] || '';
  const type = /^-deepen(?:$|[-_])/i.test(rest) ? 'deepen' : 'new';
  return {
    batch,
    label: R03_BATCH_LABELS[batch] || dirName,
    type,
    dir: dirName,
  };
}

/** 扫描某栏目全部 r03-* 目录（按子批次编号 + 新增/深化排序） */
function listR03ColumnDirs(column) {
  const colDir = path.join(DOCS_DIR, column);
  if (!fs.existsSync(colDir)) return [];
  const dirs = fs
    .readdirSync(colDir, {withFileTypes: true})
    .filter((e) => e.isDirectory() && e.name.startsWith('r03-'))
    .map((e) => e.name);
  const parsed = [];
  for (const d of dirs) {
    const meta = parseR03DirName(d);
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

/** R03 六栏目侧栏分组（与 R01/R02 侧栏共存，不触碰既有条目） */
function buildR03ColumnSidebar(column) {
  const title = R03_COLUMN_TITLES[column];
  if (!title) return [];
  const dirs = listR03ColumnDirs(column);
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
      label: `R03 新增与深化 · ${title}（${total} 篇，原位深化保留原 URL）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** R03 Rust 专题 X-01–X-05 侧栏（章节内 r03-* 已由章节动态扫描包含） */
function buildR03RustTopicItems() {
  const root = 'software/rust';
  const children = [];
  let total = 0;
  for (const [slug, title] of R03_RUST_TOPICS) {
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
      label: `专题 X-01–X-05 · R03 新增（${total} 节）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** 平台速查表：9 平台组 R01+R02+R03 分列计数，挂在 referenceSidebar */
function buildPlatformCheatsheetItemsR03() {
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
  let totalR03 = 0;
  for (const dirName of sorted) {
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const sheets = ids.filter((id) => id !== indexId);
    const r01 = sheets.filter((id) => /\/r01-/.test(id)).length;
    const r02 = sheets.filter((id) => /\/r02-/.test(id)).length;
    const r03 = sheets.filter((id) => /\/r03-/.test(id)).length;
    totalSheets += sheets.length;
    totalR03 += r03;
    const label = known.has(dirName) ? known.get(dirName).label : dirName;
    const suffix = r01 || r02 || r03
      ? `R01 ${r01} · R02 ${r02} · R03 ${r03} · 共 ${sheets.length} 张`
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
    label: `多平台硬件速查表（R01+R02+R03 · 共 ${totalSheets} 张，其中 R03 ${totalR03} 张）`,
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

/** R03 reference 主题入口（通信总线 I2C/SPI/UART/CAN + 9 平台速查入口），使用 link 不重复占用 doc id */
function buildR03ReferenceNav() {
  const refDirs = listR03ColumnDirs('reference');
  const items = [];
  for (const d of refDirs) {
    if (d.type !== 'new') continue;
    const route = routeOfDocId(d.firstId);
    if (!route) continue;
    items.push({type: 'link', label: `${d.batch} ${d.label}`, href: route});
  }
  if (docExists('cheatsheets/platforms/index')) {
    items.push({type: 'link', label: '多平台硬件速查表总索引（R01+R02+R03）', href: '/docs/cheatsheets/platforms/'});
  }
  for (const [slug, label] of PLATFORMS) {
    if (docExists(`cheatsheets/platforms/${slug}/index`)) {
      items.push({type: 'link', label: `R03 平台速查 · ${label}`, href: `/docs/cheatsheets/platforms/${slug}/`});
    }
  }
  if (!items.length) return [];
  return [
    {
      type: 'category',
      label: 'R03 通信总线 I2C/SPI/UART/CAN 主题入口',
      collapsed: true,
      items,
    },
  ];
}

const _aiR03Cache = new Map();
function isAiR03Doc(docId) {
  if (!docId) return false;
  if (/\/r03-/.test(docId)) return true;
  if (_aiR03Cache.has(docId)) return _aiR03Cache.get(docId);
  const abs = path.join(DOCS_DIR, docId);
  const file = fs.existsSync(abs + '.mdx') ? abs + '.mdx' : fs.existsSync(abs + '.md') ? abs + '.md' : null;
  let hit = false;
  if (file) {
    try {
      const head = fs.readFileSync(file, 'utf8').slice(0, 2200);
      hit = /^deepened_in_r03:\s*第2层R03\s*$/m.test(head) || /^round:\s*['"]?R03['"]?\s*$/m.test(head) || /round\/r03/.test(head);
    } catch (e) {
      hit = false;
    }
  }
  _aiR03Cache.set(docId, hit);
  return hit;
}

/** AI 辅助开发侧栏（兼容 R01/R02/R03 新增/原位补强；动态统计每模块 R01/R02/R03 页数） */
function buildAiSidebarR03() {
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
  let r03Pages = 0;
  for (const dirName of moduleDirs) {
    const prefix = dirName.slice(0, 3).toLowerCase();
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const pages = ids.filter((id) => id !== indexId);
    const r03 = pages.filter((id) => isAiR03Doc(id));
    modulePages += pages.length;
    r03Pages += r03.length;
    const label = moduleLabel.get(prefix) || dirName;
    const r03Note = r03.length ? ` · R03 ${r03.length}` : '';
    const item = {
      type: 'category',
      label: `${label}（${pages.length} 页${r03Note}）`,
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
  const extraR03 = extraTop.filter((id) => isAiR03Doc(id));
  const result = [];
  if (docExists(`${root}/index`)) result.push(`${root}/index`);
  const coreItems = existingTop.filter((id) => id !== `${root}/index`);
  if (coreItems.length) {
    const coreR03 = coreItems.filter((id) => isAiR03Doc(id)).length;
    result.push({
      type: 'category',
      label: `既有核心篇（保留 URL${coreR03 ? ` · 含 R03 原位补强 ${coreR03} 页` : ''}）`,
      collapsed: false,
      items: coreItems,
    });
  }
  if (extraTop.length) {
    result.push({
      type: 'category',
      label: `${extraR03.length ? 'R03/R02/R01' : 'R02/R01'} 新增总览与专题（${extraTop.length} 页）`,
      collapsed: true,
      items: extraTop,
    });
  }
  if (moduleItems.length) {
    result.push({
      type: 'category',
      label: `AI 辅助开发模块 D01–D20（${modulePages} 页${r03Pages ? ` · 含 R03 ${r03Pages} 页` : ''}）`,
      collapsed: true,
      items: moduleItems,
    });
  }
  return result;
}

function countAiR03Pages() {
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
  return ids.filter((id) => isAiR03Doc(id)).length;
}

module.exports = {
  DOCS_DIR,
  R03_BATCH_LABELS,
  R03_RUST_TOPICS,
  PLATFORMS,
  docExists,
  listDocIds,
  listR03ColumnDirs,
  buildR03ColumnSidebar,
  buildR03RustTopicItems,
  buildPlatformCheatsheetItemsR03,
  buildR03ReferenceNav,
  buildAiSidebarR03,
  countAiR03Pages,
  firstDocOfDir,
  routeOfDocId,
};
