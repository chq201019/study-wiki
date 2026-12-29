// 站点侧栏结构：由实际存在的 docs/ 目录生成，避免引用已删除的轮次/学科/快速上手内容。
const fs = require('fs');
const path = require('path');

const DOCS_DIR = path.join(__dirname, '..', 'docs');

function readTitle(abs) {
  try {
    const text = fs.readFileSync(abs, 'utf8');
    const m = /^---\r?\n([\s\S]*?)\r?\n---/.exec(text);
    if (!m) return '';
    const tm = /^title:\s*(.*)$/m.exec(m[1]);
    if (!tm) return '';
    let v = tm[1].trim();
    if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) v = v.slice(1, -1);
    return v;
  } catch {
    return '';
  }
}

function readPosition(abs) {
  try {
    const text = fs.readFileSync(abs, 'utf8');
    const m = /^---\r?\n([\s\S]*?)\r?\n---/.exec(text);
    if (!m) return 99999;
    const pm = /^sidebar_position:\s*([0-9.]+)/m.exec(m[1]);
    return pm ? Number(pm[1]) : 99999;
  } catch {
    return 99999;
  }
}

function existsRel(rel) {
  return fs.existsSync(path.join(DOCS_DIR, rel + '.md')) || fs.existsSync(path.join(DOCS_DIR, rel + '.mdx'));
}

// 目录下的直属文档 id，按 sidebar_position 再按文件名排序；index 可单独控制。
function docsInDir(rel, {includeIndex = false} = {}) {
  const absDir = path.join(DOCS_DIR, rel);
  if (!fs.existsSync(absDir)) return [];
  const entries = fs.readdirSync(absDir, {withFileTypes: true}).filter((e) => e.isFile() && /\.(md|mdx)$/.test(e.name) && !e.name.startsWith('_'));
  entries.sort((a, b) => {
    const pa = readPosition(path.join(absDir, a.name));
    const pb = readPosition(path.join(absDir, b.name));
    if (pa !== pb) return pa - pb;
    return a.name.localeCompare(b.name, 'zh-Hans-CN', {numeric: true});
  });
  const out = [];
  for (const e of entries) {
    const stem = e.name.replace(/\.(md|mdx)$/, '');
    if (stem === 'index' && !includeIndex) continue;
    out.push(rel + '/' + stem);
  }
  return out;
}

function dirTitle(rel, fallback) {
  for (const name of ['index.md', 'index.mdx']) {
    const p = path.join(DOCS_DIR, rel, name);
    if (fs.existsSync(p)) {
      const t = readTitle(p);
      if (t) return t;
    }
  }
  return fallback || rel.split('/').pop();
}

function dirCategory(rel, label, {collapsed = true} = {}) {
  const hasIndex = existsRel(rel + '/index');
  const items = docsInDir(rel, {includeIndex: false});
  const cat = {
    type: 'category',
    label: label || dirTitle(rel),
    collapsed,
    items,
  };
  if (hasIndex) cat.link = {type: 'doc', id: rel + '/index'};
  return cat;
}

function listCategory(rel, label) {
  const items = docsInDir(rel, {includeIndex: false});
  return {type: 'category', label, collapsed: true, items};
}

function linkItem(label, href) {
  return {type: 'link', label, href};
}

// ---------- 软件 ----------
const PYTHON_SIDEBAR = [
  {type: 'doc', id: 'software/python/index', label: 'Python 主线'},
  listCategory('software/python', 'Python 主线章节'),
  dirCategory('software/python-basics', 'Python 零基础完整教程'),
  linkItem('返回软件编程总览', '/docs/software/'),
];

const C_SIDEBAR = [
  {type: 'doc', id: 'software/c/index', label: 'C 语言主线'},
  listCategory('software/c', 'C 语言主线章节'),
  dirCategory('software/c-basics', 'C 语言零基础完整教程'),
  linkItem('返回软件编程总览', '/docs/software/'),
];

const CPP_SIDEBAR = [
  {type: 'doc', id: 'software/cpp/index', label: 'C++ 主线'},
  listCategory('software/cpp', 'C++ 主线章节'),
  dirCategory('software/cpp-basics', 'C++ 零基础完整教程'),
  linkItem('返回软件编程总览', '/docs/software/'),
];

const RUST_CHAPTERS = [
  'c01-install-cargo', 'c02-syntax', 'c03-ownership-move', 'c04-borrowing-references',
  'c05-lifetimes', 'c06-structs-enums-patterns', 'c07-traits-generics', 'c08-collections-iterators',
  'c09-smart-pointers', 'c10-error-handling', 'c11-modules-crates', 'c12-testing-quality',
  'c13-concurrency', 'c14-async', 'c15-macros-metaprogramming', 'c16-unsafe-ffi',
  'c17-no-std-embedded', 'c18-embassy-async-embedded', 'c19-embedded-drivers-hal',
  'c20-network-systems', 'c21-testing-debug-perf', 'c22-projects', 'c23-cross-platform-deploy',
  'c24-review-migration',
];
const RUST_TOPICS = [
  ['r08-labs', 'X-01 综合实验课'],
  ['r08-errors', 'X-02 错误图鉴'],
  ['r08-api', 'X-03 API 深挖'],
  ['r08-exercises', 'X-04 习题讲解'],
  ['r08-toolchain', 'X-05 版本与工具链'],
];
const RUST_SIDEBAR = [
  {type: 'doc', id: 'software/rust/index', label: 'Rust 教程总入口'},
  {type: 'category', label: 'C01–C24 章节', collapsed: true, items: RUST_CHAPTERS.map((c) => 'software/rust/' + c + '/index')},
  {type: 'category', label: 'X-01–X-05 专题', collapsed: true, items: RUST_TOPICS.map(([d]) => 'software/rust/' + d + '/index')},
  linkItem('返回软件编程总览', '/docs/software/'),
];

const SOFTWARE_SIDEBAR = [
  {type: 'doc', id: 'software/index', label: '软件编程总览'},
  {type: 'category', label: '四门语言主线', collapsed: false, items: [
    linkItem('Python 主线', '/docs/software/python/'),
    linkItem('C 语言主线', '/docs/software/c/'),
    linkItem('C++ 主线', '/docs/software/cpp/'),
    linkItem('Rust 教程专栏（24 章 + 5 专题）', '/docs/software/rust/'),
  ]},
  dirCategory('software/algorithms', '算法与数据结构'),
  dirCategory('software/systems', '系统与网络编程'),
  dirCategory('software/testing', '嵌入式测试'),
  dirCategory('software/security', '嵌入式安全'),
  dirCategory('software/edge-ai', '边缘 AI'),
  dirCategory('software/rust-embedded', '嵌入式 Rust'),
  dirCategory('software/mcu-dsp', '嵌入式 DSP'),
  dirCategory('software/architecture', '嵌入式软件架构'),
  dirCategory('software/matter-thread', 'Matter 与 Thread'),
  dirCategory('software/ble-mesh', 'BLE Mesh'),
  {type: 'category', label: '模块实战（4 篇）', collapsed: true, items: [
    'software/iot-protocols', 'software/data-logging', 'software/pid-control', 'software/line-following',
  ]},
  {type: 'category', label: '语言零基础教程', collapsed: true, items: [
    linkItem('Python 零基础', '/docs/software/python-basics/'),
    linkItem('C 语言零基础', '/docs/software/c-basics/'),
    linkItem('C++ 零基础', '/docs/software/cpp-basics/'),
  ]},
];

// ---------- 硬件 ----------
const HW_THEMES = [
  ['power', '电源与功耗'], ['pcb', 'PCB 与 EMC'], ['rf', '射频与天线'], ['sensors', '传感器与执行器'],
  ['manufacturing', '量产与可靠性'], ['fieldbus', '工业现场总线'], ['measurement', '测量与仪器'],
  ['thermal', '热设计与散热'], ['bms', '电池管理与 BMS'], ['canopen-lin', 'CAN 上层协议'],
  ['ethernet', '以太网硬件'], ['gnss', '定位与 GNSS'], ['debug-trace', '调试与追踪'],
  ['automotive-power', '车载电源'], ['audio-codec', '音频编解码器'], ['isolated-power', '隔离电源'],
  ['emc-testing', 'EMC 测试'], ['nfc', 'NFC 与 RFID'], ['bldc-esc', '无刷电机'], ['stepper', '步进电机'],
  ['analog-frontend', '模拟前端'], ['motor', '电机控制（FOC）'], ['display', '显示与人机交互'],
  ['storage', '存储与文件系统'], ['usb', 'USB 设备与主机'],
];

const BOARD_CAT = {
  type: 'category',
  label: '开发板图鉴（每块板子一页）',
  collapsed: true,
  link: {type: 'doc', id: 'hardware/boards/index'},
  items: [
    dirCategory('hardware/boards/esp', 'ESP32 开发板'),
    dirCategory('hardware/boards/stm', 'STM32 开发板'),
    dirCategory('hardware/boards/mcu', 'MCU 开发板（RP2040 / nRF / AVR / 8051 / MSP430 / 国产）'),
    dirCategory('hardware/boards/linux', 'Linux 开发板（树莓派 / RK / 全志）'),
  ],
};

const HARDWARE_SIDEBAR = [
  {type: 'doc', id: 'hardware/index', label: '硬件开发总览'},
  {type: 'category', label: '三大主线', collapsed: false, items: [
    linkItem('ESP 系列（ESP32 零基础）', '/docs/hardware/esp/'),
    linkItem('STM 系列（STM32 零基础）', '/docs/hardware/stm/'),
    linkItem('Linux 系列（嵌入式 Linux）', '/docs/hardware/linux/'),
  ]},
  BOARD_CAT,
  ...HW_THEMES.map(([dir, label]) => dirCategory('hardware/' + dir, label)),
  {type: 'category', label: '模块实战与专题（15 篇）', collapsed: true, items: docsInDir('hardware', {includeIndex: false})},
];

const ESP_SIDEBAR = [
  {type: 'doc', id: 'hardware/esp/index', label: 'ESP 系列总览'},
  dirCategory('hardware/esp-basics', 'ESP32 零基础完整教程（38 节）'),
  linkItem('ESP 开发板图鉴', '/docs/hardware/boards/esp/'),
  linkItem('ESP 引脚映射', '/docs/reference/pinout/'),
  linkItem('返回硬件开发总览', '/docs/hardware/'),
];

const STM_SIDEBAR = [
  {type: 'doc', id: 'hardware/stm/index', label: 'STM 系列总览'},
  dirCategory('hardware/stm-basics', 'STM32 零基础完整教程（21 节）'),
  linkItem('STM32 深讲专栏（chips/stm32）', '/docs/chips/stm32/'),
  linkItem('STM32 开发板图鉴', '/docs/hardware/boards/stm/'),
  linkItem('STM32 引脚映射', '/docs/reference/pinout/'),
  linkItem('返回硬件开发总览', '/docs/hardware/'),
];

const LINUX_SIDEBAR = [
  {type: 'doc', id: 'hardware/linux/index', label: '嵌入式 Linux 导读'},
  dirCategory('hardware/linux-basics', 'Linux 零基础完整教程（21 节）'),
  listCategory('hardware/linux', 'Linux 深入章节'),
  linkItem('Linux 开发板图鉴', '/docs/hardware/boards/linux/'),
  linkItem('Linux 开发板引脚映射', '/docs/reference/pinout/'),
  linkItem('返回硬件开发总览', '/docs/hardware/'),
];

// ---------- 完整教程 / 其他芯片 ----------
const COURSE_SIDEBAR = [
  {type: 'doc', id: 'course/index', label: '完整教程总览'},
  dirCategory('course/l0-basics', 'L0 预备知识'),
  dirCategory('course/l1-hardware', 'L1 硬件与最小系统'),
  dirCategory('course/l2-programming-model', 'L2 编程模型'),
  dirCategory('course/l3-arduino', 'L3 Arduino 快速通道'),
  dirCategory('course/l4-peripherals', 'L4 外设深度'),
  dirCategory('course/l5-wireless', 'L5 无线与网络'),
  dirCategory('course/l6-system', 'L6 系统能力'),
  {type: 'category', label: 'L7 工程化', collapsed: true, link: {type: 'doc', id: 'course/l7-engineering/index'}, items: [
    ...docsInDir('course/l7-engineering', {includeIndex: false}),
    dirCategory('course/l7-engineering/projects', '实战项目（5 个）'),
  ]},
];

const OTHERS_SIDEBAR = [
  {type: 'doc', id: 'chips/index', label: '其他主流芯片地图'},
  dirCategory('chips/stm32', 'STM32 深讲（导读、外设与进阶）'),
  dirCategory('chips/others', '其他芯片（经典 MCU 与国产/特色芯片）'),
];

// ---------- 速查表 ----------
const PINOUT_SUBS = [
  dirCategory('reference/pinout/esp', 'ESP32 家族（10 块）'),
  dirCategory('reference/pinout/stm', 'STM32 系列（8 块）'),
  dirCategory('reference/pinout/mcu', 'MCU 与其他芯片（10 块）'),
  dirCategory('reference/pinout/linux', 'Linux 开发板（8 块）'),
];
const REFERENCE_SIDEBAR = [
  {type: 'doc', id: 'reference/index', label: '速查表总览'},
  {type: 'category', label: '引脚映射（多平台）', collapsed: false, link: {type: 'doc', id: 'reference/pinout/index'}, items: PINOUT_SUBS},
  {type: 'doc', id: 'reference/error-codes', label: '错误码速查（多平台）'},
  {type: 'doc', id: 'reference/module-wiring', label: '常用模块接线速查（多平台）'},
  {type: 'doc', id: 'reference/api-map', label: '跨平台 API 对照'},
  {type: 'doc', id: 'reference/porting', label: '跨型号 / 跨平台移植指南'},
  {type: 'doc', id: 'reference/libraries', label: '库与版本清单（多平台）'},
  {type: 'doc', id: 'reference/examples', label: '参考示例库（多平台）'},
  {type: 'doc', id: 'reference/debug-symptoms', label: '现场排障速查（复位/通信/电源）'},
];

const AI_SIDEBAR = [
  {type: 'doc', id: 'ai-coding/index', label: 'AI 辅助开发总览'},
  {type: 'doc', id: 'ai-coding/prompting', label: '任务书模板与常用提示词'},
  {type: 'doc', id: 'ai-coding/workflow', label: '开发流程与实战示例'},
  {type: 'doc', id: 'ai-coding/pitfalls', label: '验收清单与排错'},
  {type: 'doc', id: 'ai-coding/review', label: '只读 Code Review'},
  {type: 'doc', id: 'ai-coding/evaluation', label: '评测与回归'},
  {type: 'doc', id: 'ai-coding/migration', label: '迁移与批量重构'},
];

const rawSidebars = {
  softwareSidebar: SOFTWARE_SIDEBAR,
  pythonSidebar: PYTHON_SIDEBAR,
  cSidebar: C_SIDEBAR,
  cppSidebar: CPP_SIDEBAR,
  rustTutorialSidebar: RUST_SIDEBAR,
  hardwareSidebar: HARDWARE_SIDEBAR,
  espSidebar: ESP_SIDEBAR,
  stmSidebar: STM_SIDEBAR,
  linuxSidebar: LINUX_SIDEBAR,
  courseSidebar: COURSE_SIDEBAR,
  othersSidebar: OTHERS_SIDEBAR,
  referenceSidebar: REFERENCE_SIDEBAR,
  aiSidebar: AI_SIDEBAR,
};

// 清理重复（同一 sidebar 内重复的文档/分类），并丢弃不存在的文档。
function normalizeItems(items, seen) {
  const out = [];
  for (const it of items || []) {
    if (typeof it === 'string') {
      if (!existsRel(it) || seen.has(it)) continue;
      seen.add(it);
      out.push(it);
      continue;
    }
    if (!it || typeof it !== 'object') continue;
    if (it.type === 'doc') {
      if (!existsRel(it.id) || seen.has(it.id)) continue;
      seen.add(it.id);
      out.push(it);
    } else if (it.type === 'link') {
      out.push(it);
    } else if (it.type === 'category') {
      const copy = {...it};
      if (copy.link && copy.link.type === 'doc') {
        if (!existsRel(copy.link.id)) copy.link = undefined;
        else seen.add(copy.link.id);
      }
      const seenCat = new Set(seen);
      copy.items = normalizeItems(copy.items || [], seenCat);
      for (const id of seenCat) seen.add(id);
      if (copy.link || copy.items.length) out.push(copy);
    }
  }
  return out;
}

const sidebars = Object.fromEntries(
  Object.entries(rawSidebars).map(([id, items]) => {
    const seen = new Set();
    return [id, normalizeItems(items, seen)];
  }),
);

module.exports = sidebars;
