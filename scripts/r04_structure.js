/**
 * 第 2 层 R04 站点结构辅助（模拟 / 电源 / 电机 / 电池）（供 sidebars.ts、docusaurus.config.ts、首页导航生成器与校验脚本共用）
 *
 * 设计原则：
 * 1. 只扫描真实存在的文档文件，目录/文档缺失时返回空数组，绝不报错。
 * 2. 所有 doc id 由文件相对路径实时推导，不硬编码数量、不硬编码随机文件名。
 * 3. 与 R01/R02（scripts/r01_structure.js、scripts/r02_structure.js）共存，R01/R02 入口保持原样，
 *    R04 入口单独挂接；只做导航挂接，不读写正文、不改九科目录。
 */
const fs = require('fs');
const path = require('path');

const DOCS_DIR = process.env.STUDY_DOCS_DIR || path.join(__dirname, '..', 'docs');
const DOC_EXT_RE = /\.(md|mdx)$/i;

const R04_BATCH_LABELS = {
  'HW-01': '开发板模拟/电源接口与排针入门',
  'HW-02': '电源基础：LDO/Buck/Boost/Buck-Boost/纹波/电源树/去耦/保护',
  'HW-03': '电池与 BMS：锂电/磷酸铁锂/充电 IC/保护板/电量计/均衡',
  'HW-04': 'ADC/DAC 与模拟前端：基准源/分压/运放/滤波/校准/精度',
  'HW-05': '电机与执行器：有刷/BLDC/步进/H 桥/栅极驱动/编码器/继电器',
  'HW-06': '传感器模拟测量：电桥/热电偶/RTD/4–20mA/霍尔/隔离/EMI',
  'HW-07': '电源与电机保护及 EMC：TVS/浪涌/过流过压/急停/布局/散热',
  'HW-08': '电源与电机测试测量：万用表/示波器/电子负载/电流探头/效率',
  'HW-09': '系统热设计与电池/电机结构：散热/热阻/电池仓/机械负载/载流',
  'HW-10': '电源/电机/电池调试与排错案例',
  'SW-01': 'C/C++/Python 模拟与电机编程入门',
  'SW-02': 'Rust 模拟/PWM/电机控制与 embedded-hal adc/pwm',
  'SW-03': 'ADC 采样与信号处理：过采样/滤波/校准/DMA/混叠',
  'SW-04': 'PWM/电机控制算法：死区/PID/编码器测速/SVPWM/FOC 入门',
  'SW-05': '电源管理与电池算法：库仑计数/OCV/充电状态机/均衡/软启动',
  'SW-06': '实时控制与 RTOS 并发：控制周期/ISR/定时器/DMA/看门狗',
  'SW-07': '测试/标定/性能：ADC 线性与噪声/PWM 死区/电机台架/电池循环',
  'SW-08': '协议栈/安全与电源：CAN/Modbus 驱动器/过流过温保护/失效保护',
  'SW-09': '上位机/GUI 与数据管道：实时曲线/PID 整定/日志/InfluxDB/MQTT',
  'CR-01': 'l0–l7 既有八级课程模拟/电源/电机/电池专题深化',
  'CR-02': '课程总览与模拟/电源/电机能力地图深化',
  'CR-03': 'l0–l7 模拟/电源/电机专题导学与衔接',
  'CR-04': '嵌入式全栈学习路线之模拟/电源/电机阶段',
  'CR-05': '硬件设计路线之电源/驱动/热/EMC 阶段',
  'CR-06': 'Rust 系统与嵌入式路线之 ADC/PWM/电机控制',
  'CR-07': 'Linux 驱动路线之 ADC/PWM/IIO/hwmon/电源管理',
  'CR-08': 'AI 硬件与边缘 AI 路线之模拟采集与电机控制',
  'CR-09': '电源/电机/电池项目实战与故障排查路线',
  'CR-10': '量产认证、面试与电源电机电池能力地图',
  'CH-01': 'STM32 全系 ADC/DAC/OPAMP/COMP/TIM/HRTIM/电机与电源管理',
  'CH-02': 'ESP 家族 ADC/DAC/LEDC/MCPWM/PCNT/温度/电源域与低功耗',
  'CH-03': 'RP2040/RP2350 ADC/PWM/温度传感器/电源管理与时钟',
  'CH-04': 'nRF52/53/54 SAADC/PWM/PPI/TIMER/NFCT/电源调节器',
  'CH-05': 'AVR/8051/MSP430 ADC/PWM/定时器/比较器/基准/低功耗',
  'CH-06': 'RISC-V 与国产 MCU 模拟/PWM/OPAMP/电源管理差异',
  'CH-07': 'Linux SoC ADC/IIO/PWM/thermal/regulator/电源域与设备树',
  'RF-01': '速查表入口与模拟/电源/电机主题导航',
  'RF-02': '引脚映射与 ADC/PWM/电源/电机驱动引脚总览',
  'RF-03': '模块接线：分压/运放/电机驱动/编码器/电池充电/继电器/电子负载',
  'RF-04': '跨型号 ADC/PWM/电源管理 API 与移植指南',
  'RF-05': '错误码与故障索引：ADC/PWM/电机/充电/过温/短路保护',
  'RF-06': '寄存器/基准/时钟/电源树/电机定时器寄存器与手册章节索引',
  'RF-07': '时序与数据手册阅读：ADC/PWM 死区/上电软启动/相电流采样',
  'RF-08': '跨平台差异/勘误/电源与电机验证清单',
  'QS-01': 'ESP-IDF 模拟/PWM 首例：ADC oneshot/连续、DAC、LEDC、MCPWM、DMA',
  'QS-02': 'Arduino/PlatformIO/Mixly：analogRead/analogWrite/PWM/电机驱动',
  'QS-03': 'STM32CubeIDE：ADC/DAC/PWM/定时器/运放/基准源首例',
  'QS-04': 'RP2040 SDK/MicroPython：ADC/PWM/电机小例与电源温度读取',
  'QS-05': 'nRF Connect SDK：SAADC/PWM/PPI/低功耗采样与 RTT 输出',
  'QS-06': 'Linux 开发板：IIO ADC/PWM/thermal/regulator/hwmon/电机 HAT',
  'QS-07': '模拟/PWM/电机首例排错',
};

const R04_COLUMN_TITLES = {
  hardware: '硬件开发',
  software: '软件编程',
  course: '完整教程',
  chips: '其他芯片',
  reference: '速查表',
  quickstart: '快速上手',
};

const R04_RUST_TOPICS = [
  ['r04-labs', 'X-01 综合实验课（R04）'],
  ['r04-errors', 'X-02 错误图鉴（R04）'],
  ['r04-api', 'X-03 API 深挖（R04）'],
  ['r04-exercises', 'X-04 习题讲解（R04）'],
  ['r04-toolchain', 'X-05 版本与工具链（R04）'],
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

/** 解析 r04-* 目录名 -> {batch, label, type: 'new'|'deepen', dir} */
function parseR04DirName(dirName) {
  const m = /^r04-(hw|sw|cr|ch|rf|qs)-?(\d+)(.*)$/i.exec(dirName);
  if (!m) return null;
  const prefix = m[1].toUpperCase();
  const num = String(parseInt(m[2], 10)).padStart(2, '0');
  const batch = `${prefix}-${num}`;
  const rest = m[3] || '';
  const type = /^-deepen(?:$|[-_])/i.test(rest) ? 'deepen' : 'new';
  return {
    batch,
    label: R04_BATCH_LABELS[batch] || dirName,
    type,
    dir: dirName,
  };
}

/** 扫描某栏目全部 r04-* 目录（按子批次编号 + 新增/深化排序） */
function listR04ColumnDirs(column) {
  const colDir = path.join(DOCS_DIR, column);
  if (!fs.existsSync(colDir)) return [];
  const dirs = fs
    .readdirSync(colDir, {withFileTypes: true})
    .filter((e) => e.isDirectory() && e.name.startsWith('r04-'))
    .map((e) => e.name);
  const parsed = [];
  for (const d of dirs) {
    const meta = parseR04DirName(d);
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

/** R04 六栏目侧栏分组（与 R01/R02 侧栏共存，不触碰既有条目） */
function buildR04ColumnSidebar(column) {
  const title = R04_COLUMN_TITLES[column];
  if (!title) return [];
  const dirs = listR04ColumnDirs(column);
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
      label: `R04 新增与深化 · ${title}（${total} 篇，原位深化保留原 URL）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** R04 Rust 专题 X-01–X-05 侧栏（章节内 r04-* 已由章节动态扫描包含） */
function buildR04RustTopicItems() {
  const root = 'software/rust';
  const children = [];
  let total = 0;
  for (const [slug, title] of R04_RUST_TOPICS) {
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
      label: `专题 X-01–X-05 · R04 新增（${total} 节）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** 平台速查表：9 平台组 R01+R02+R04 分列计数，挂在 referenceSidebar */
function buildPlatformCheatsheetItemsR04() {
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
  for (const dirName of sorted) {
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const sheets = ids.filter((id) => id !== indexId);
    const r01 = sheets.filter((id) => /\/r01-/.test(id)).length;
    const r02 = sheets.filter((id) => /\/r02-/.test(id)).length;
    const r03 = sheets.filter((id) => /\/r03-/.test(id)).length;
    const r04 = sheets.filter((id) => /\/r04-/.test(id)).length;
    totalSheets += sheets.length;
    totalR04 += r04;
    const label = known.has(dirName) ? known.get(dirName).label : dirName;
    const suffix = r01 || r02 || r03 || r04
      ? `R01 ${r01} · R02 ${r02} · R03 ${r03} · R04 ${r04} · 共 ${sheets.length} 张`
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
    label: `多平台硬件速查表（R01+R02+R03+R04 · 共 ${totalSheets} 张，其中 R04 ${totalR04} 张）`,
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

/** R04 reference 主题入口（通信总线 I2C/SPI/UART/CAN + 9 平台速查入口），使用 link 不重复占用 doc id */
function buildR04ReferenceNav() {
  const refDirs = listR04ColumnDirs('reference');
  const items = [];
  for (const d of refDirs) {
    if (d.type !== 'new') continue;
    const route = routeOfDocId(d.firstId);
    if (!route) continue;
    items.push({type: 'link', label: `${d.batch} ${d.label}`, href: route});
  }
  if (docExists('cheatsheets/platforms/index')) {
    items.push({type: 'link', label: '多平台硬件速查表总索引（R01+R02+R03+R04）', href: '/docs/cheatsheets/platforms/'});
  }
  for (const [slug, label] of PLATFORMS) {
    if (docExists(`cheatsheets/platforms/${slug}/index`)) {
      items.push({type: 'link', label: `R04 平台速查 · ${label}`, href: `/docs/cheatsheets/platforms/${slug}/`});
    }
  }
  if (!items.length) return [];
  return [
    {
      type: 'category',
      label: 'R04 模拟/电源/电机/电池主题入口',
      collapsed: true,
      items,
    },
  ];
}

const _aiR04Cache = new Map();
function isAiR04Doc(docId) {
  if (!docId) return false;
  if (/\/r04-/.test(docId)) return true;
  if (_aiR04Cache.has(docId)) return _aiR04Cache.get(docId);
  const abs = path.join(DOCS_DIR, docId);
  const file = fs.existsSync(abs + '.mdx') ? abs + '.mdx' : fs.existsSync(abs + '.md') ? abs + '.md' : null;
  let hit = false;
  if (file) {
    try {
      const head = fs.readFileSync(file, 'utf8').slice(0, 12000);
      hit = /^deepened_in_r04:\s*第2层R04\s*$/m.test(head) || /^round:\s*['"]?R04['"]?\s*$/m.test(head) || /round\/r04/.test(head);
    } catch (e) {
      hit = false;
    }
  }
  _aiR04Cache.set(docId, hit);
  return hit;
}

/** AI 辅助开发侧栏（兼容 R01/R02/R04 新增/原位补强；动态统计每模块 R01/R02/R04 页数） */
function buildAiSidebarR04() {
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
  let r04Pages = 0;
  for (const dirName of moduleDirs) {
    const prefix = dirName.slice(0, 3).toLowerCase();
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const pages = ids.filter((id) => id !== indexId);
    const r04 = pages.filter((id) => isAiR04Doc(id));
    modulePages += pages.length;
    r04Pages += r04.length;
    const label = moduleLabel.get(prefix) || dirName;
    const r04Note = r04.length ? ` · R04 ${r04.length}` : '';
    const item = {
      type: 'category',
      label: `${label}（${pages.length} 页${r04Note}）`,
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
  const extraR04 = extraTop.filter((id) => isAiR04Doc(id));
  const result = [];
  if (docExists(`${root}/index`)) result.push(`${root}/index`);
  const coreItems = existingTop.filter((id) => id !== `${root}/index`);
  if (coreItems.length) {
    const coreR04 = coreItems.filter((id) => isAiR04Doc(id)).length;
    result.push({
      type: 'category',
      label: `既有核心篇（保留 URL${coreR04 ? ` · 含 R04 原位补强 ${coreR04} 页` : ''}）`,
      collapsed: false,
      items: coreItems,
    });
  }
  if (extraTop.length) {
    result.push({
      type: 'category',
      label: `${extraR04.length ? 'R04/R03/R02/R01' : 'R03/R02/R01'} 新增总览与专题（${extraTop.length} 页）`,
      collapsed: true,
      items: extraTop,
    });
  }
  if (moduleItems.length) {
    result.push({
      type: 'category',
      label: `AI 辅助开发模块 D01–D20（${modulePages} 页${r04Pages ? ` · 含 R04 ${r04Pages} 页` : ''}）`,
      collapsed: true,
      items: moduleItems,
    });
  }
  return result;
}

function countAiR04Pages() {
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
  return ids.filter((id) => isAiR04Doc(id)).length;
}

module.exports = {
  DOCS_DIR,
  R04_BATCH_LABELS,
  R04_RUST_TOPICS,
  PLATFORMS,
  docExists,
  listDocIds,
  listR04ColumnDirs,
  buildR04ColumnSidebar,
  buildR04RustTopicItems,
  buildPlatformCheatsheetItemsR04,
  buildR04ReferenceNav,
  buildAiSidebarR04,
  countAiR04Pages,
  firstDocOfDir,
  routeOfDocId,
};
