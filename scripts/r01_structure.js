/**
 * 第 2 层 R01 站点结构辅助（供 sidebars.ts 与校验脚本共用）
 *
 * 设计原则：
 * 1. 只扫描真实存在的文档文件，目录/文档缺失时返回空数组，绝不报错（并行分支 C/D 未落盘也能安全加载）。
 * 2. 所有 doc id 由文件相对路径实时推导，不硬编码数量、不硬编码随机文件名。
 * 3. 只做导航挂接，不读写正文、不改九科目录。
 */
const fs = require('fs');
const path = require('path');

const DOCS_DIR = path.join(__dirname, '..', 'docs');

const COLUMN_CONFIG = {
  hardware: {
    title: '硬件开发',
    order: [
      'r01-hw01-boards',
      'r01-hw02-min-system',
      'r01-hw03-power',
      'r01-hw04-sensors-measure',
      'r01-hw05-motor-actuator',
      'r01-hw06-comm-interfaces',
      'r01-hw07-rf-antenna',
      'r01-hw08-display-audio-storage',
      'r01-hw09-pcb-dfm-emc',
      'r01-hw10-debug-linux-bringup',
      'hw-01-deepen',
      'hw-02-deepen',
      'hw-03-deepen',
      'hw-04-deepen',
      'hw-05-deepen',
      'hw-06-deepen',
      'hw-07-deepen',
      'hw-08-deepen',
      'hw-09-deepen',
      'hw-10-deepen',
    ],
    labels: {
      'r01-hw01-boards': 'HW-01 开发板图鉴与选型入门',
      'r01-hw02-min-system': 'HW-02 芯片与最小系统认知',
      'r01-hw03-power': 'HW-03 电源、电池、BMS 与上电时序',
      'r01-hw04-sensors-measure': 'HW-04 传感器与测量入门',
      'r01-hw05-motor-actuator': 'HW-05 电机、执行器与驱动入门',
      'r01-hw06-comm-interfaces': 'HW-06 通信接口与总线硬件基础',
      'r01-hw07-rf-antenna': 'HW-07 无线 / RF / 天线 / NFC / GNSS 入门',
      'r01-hw08-display-audio-storage': 'HW-08 显示 / 音频 / 摄像头 / 存储硬件基础',
      'r01-hw09-pcb-dfm-emc': 'HW-09 PCB / 焊接 / DFM / EMC / 热设计',
      'r01-hw10-debug-linux-bringup': 'HW-10 调试与 trace / Linux 首件案例',
      'hw-01-deepen': 'HW-01 独立深化页',
      'hw-02-deepen': 'HW-02 独立深化页',
      'hw-03-deepen': 'HW-03 独立深化页',
      'hw-04-deepen': 'HW-04 独立深化页',
      'hw-05-deepen': 'HW-05 独立深化页',
      'hw-06-deepen': 'HW-06 独立深化页',
      'hw-07-deepen': 'HW-07 独立深化页',
      'hw-08-deepen': 'HW-08 独立深化页',
      'hw-09-deepen': 'HW-09 独立深化页',
      'hw-10-deepen': 'HW-10 独立深化页',
    },
  },
  software: {
    title: '软件编程',
    order: [
      'r01-sw01-c-cpp-python',
      'r01-sw02-rust-basics',
      'r01-sw03-algo-debug',
      'r01-sw04-systems-network',
      'r01-sw05-build-cmake-git',
      'r01-sw06-rtos-driver-arch',
      'r01-sw07-testing-ci-perf',
      'r01-sw08-protocol-security',
      'r01-sw09-gui-iot-data',
      'sw-01-deepen',
      'sw-02-deepen',
      'sw-03-deepen',
      'sw-04-deepen',
      'sw-05-deepen',
      'sw-06-deepen',
      'sw-07-deepen',
      'sw-08-deepen',
      'sw-09-deepen',
    ],
    labels: {
      'r01-sw01-c-cpp-python': 'SW-01 C/C++/Python 基础与工具链入门',
      'r01-sw02-rust-basics': 'SW-02 Rust 基础与 Cargo 工程化',
      'r01-sw03-algo-debug': 'SW-03 算法 / 编码规范与调试入门',
      'r01-sw04-systems-network': 'SW-04 系统与网络编程 / Linux 用户态',
      'r01-sw05-build-cmake-git': 'SW-05 编译链接 / CMake / Git 工程化',
      'r01-sw06-rtos-driver-arch': 'SW-06 RTOS / 并发 / 驱动 / 固件架构',
      'r01-sw07-testing-ci-perf': 'SW-07 测试 / CI / 调试 / 性能 / 可观测性',
      'r01-sw08-protocol-security': 'SW-08 协议栈与安全启动基础',
      'r01-sw09-gui-iot-data': 'SW-09 上位机 / GUI / LVGL / IoT 数据管道',
      'sw-01-deepen': 'SW-01 独立深化页',
      'sw-02-deepen': 'SW-02 独立深化页',
      'sw-03-deepen': 'SW-03 独立深化页',
      'sw-04-deepen': 'SW-04 独立深化页',
      'sw-05-deepen': 'SW-05 独立深化页',
      'sw-06-deepen': 'SW-06 独立深化页',
      'sw-07-deepen': 'SW-07 独立深化页',
      'sw-08-deepen': 'SW-08 独立深化页',
      'sw-09-deepen': 'SW-09 独立深化页',
    },
  },
  course: {
    title: '完整教程',
    order: [
      'r01-cr03-level-guides',
      'r01-cr04-embedded-roadmap',
      'r01-cr05-hardware-roadmap',
      'r01-cr06-rust-roadmap',
      'r01-cr07-linux-driver-roadmap',
      'r01-cr08-edge-ai-roadmap',
      'r01-cr09-projects-troubleshooting',
      'r01-cr10-production-cert-interview',
      'cr-01-deepen',
      'cr-02-deepen',
    ],
    labels: {
      'r01-cr03-level-guides': 'CR-03 l0–l7 导学与衔接',
      'r01-cr04-embedded-roadmap': 'CR-04 嵌入式全栈学习路线',
      'r01-cr05-hardware-roadmap': 'CR-05 硬件设计学习路线',
      'r01-cr06-rust-roadmap': 'CR-06 Rust 系统与嵌入式学习路线',
      'r01-cr07-linux-driver-roadmap': 'CR-07 Linux 驱动学习路线',
      'r01-cr08-edge-ai-roadmap': 'CR-08 AI 硬件与边缘 AI 学习路线',
      'r01-cr09-projects-troubleshooting': 'CR-09 项目实战与故障排查路线',
      'r01-cr10-production-cert-interview': 'CR-10 量产认证、面试与能力地图',
      'cr-01-deepen': 'CR-01 l0–l7 课程逐级深化',
      'cr-02-deepen': 'CR-02 课程总览与能力地图深化',
    },
  },
  chips: {
    title: '其他芯片',
    order: [
      'r01-ch01-stm32',
      'r01-ch02-esp-family',
      'r01-ch03-rp2040-rp2350',
      'r01-ch04-nrf52-53-54',
      'r01-ch05-avr-8051-msp430',
      'r01-ch06-riscv-domestic',
      'r01-ch07-linux-soc',
      'ch-01-deepen',
      'ch-02-deepen',
      'ch-03-deepen',
      'ch-04-deepen',
      'ch-05-deepen',
      'ch-06-deepen',
      'ch-07-deepen',
    ],
    labels: {
      'r01-ch01-stm32': 'CH-01 STM32 全系深度导览',
      'r01-ch02-esp-family': 'CH-02 ESP 家族芯片导览',
      'r01-ch03-rp2040-rp2350': 'CH-03 RP2040 与 RP2350 芯片导览',
      'r01-ch04-nrf52-53-54': 'CH-04 nRF52 / 53 / 54 芯片导览',
      'r01-ch05-avr-8051-msp430': 'CH-05 AVR / 8051 / MSP430 芯片导览',
      'r01-ch06-riscv-domestic': 'CH-06 RISC-V 与国产 MCU 导览',
      'r01-ch07-linux-soc': 'CH-07 Linux SoC 导览',
      'ch-01-deepen': 'CH-01 独立深化页',
      'ch-02-deepen': 'CH-02 独立深化页',
      'ch-03-deepen': 'CH-03 独立深化页',
      'ch-04-deepen': 'CH-04 独立深化页',
      'ch-05-deepen': 'CH-05 独立深化页',
      'ch-06-deepen': 'CH-06 独立深化页',
      'ch-07-deepen': 'CH-07 独立深化页',
    },
  },
  reference: {
    title: '速查表',
    order: [
      'r01-rf01-cheatsheet-index',
      'r01-rf02-pinout-mapping',
      'r01-rf03-module-wiring',
      'r01-rf04-porting-api',
      'r01-rf05-error-codes',
      'r01-rf06-sdk-registers',
      'r01-rf07-datasheet-selection',
      'r01-rf08-errata-verification',
      'rf-01-deepen',
      'rf-02-deepen',
      'rf-03-deepen',
      'rf-04-deepen',
      'rf-05-deepen',
      'rf-06-deepen',
      'rf-07-deepen',
      'rf-08-deepen',
    ],
    labels: {
      'r01-rf01-cheatsheet-index': 'RF-01 速查表入口与平台索引',
      'r01-rf02-pinout-mapping': 'RF-02 引脚映射总览与板级对照',
      'r01-rf03-module-wiring': 'RF-03 模块接线与外设接线',
      'r01-rf04-porting-api': 'RF-04 跨型号移植与 API 对照',
      'r01-rf05-error-codes': 'RF-05 错误码与故障排查索引',
      'r01-rf06-sdk-registers': 'RF-06 库 / 例程 / 寄存器 / 时钟电源树',
      'r01-rf07-datasheet-selection': 'RF-07 时序图 / 数据手册阅读与选型',
      'r01-rf08-errata-verification': 'RF-08 跨平台差异 / 勘误与移植验证',
      'rf-01-deepen': 'RF-01 独立深化页',
      'rf-02-deepen': 'RF-02 独立深化页',
      'rf-03-deepen': 'RF-03 独立深化页',
      'rf-04-deepen': 'RF-04 独立深化页',
      'rf-05-deepen': 'RF-05 独立深化页',
      'rf-06-deepen': 'RF-06 独立深化页',
      'rf-07-deepen': 'RF-07 独立深化页',
      'rf-08-deepen': 'RF-08 独立深化页',
    },
  },
  quickstart: {
    title: '快速上手',
    order: [
      'r01-qs01-esp-idf',
      'r01-qs02-arduino-platformio-mixly',
      'r01-qs03-stm32cube',
      'r01-qs04-rp2040',
      'r01-qs05-nrf-probe-rs',
      'r01-qs06-linux-board-sdk',
      'r01-qs07-first-examples',
      'qs-01-deepen',
      'qs-02-deepen',
      'qs-03-deepen',
      'qs-04-deepen',
      'qs-05-deepen',
      'qs-06-deepen',
      'qs-07-deepen',
    ],
    labels: {
      'r01-qs01-esp-idf': 'QS-01 ESP-IDF 与 ESP32 快速上手',
      'r01-qs02-arduino-platformio-mixly': 'QS-02 Arduino IDE / PlatformIO / Mixly 快速上手',
      'r01-qs03-stm32cube': 'QS-03 STM32CubeIDE / Keil / CubeMX 快速上手',
      'r01-qs04-rp2040': 'QS-04 RP2040 SDK / MicroPython / CircuitPython',
      'r01-qs05-nrf-probe-rs': 'QS-05 nRF Connect SDK / probe-rs / 调试器',
      'r01-qs06-linux-board-sdk': 'QS-06 Linux 开发板 SDK 与驱动安装',
      'r01-qs07-first-examples': 'QS-07 点灯 / 串口 / 下载 / 调试首例与排错',
      'qs-01-deepen': 'QS-01 独立深化页',
      'qs-02-deepen': 'QS-02 独立深化页',
      'qs-03-deepen': 'QS-03 独立深化页',
      'qs-04-deepen': 'QS-04 独立深化页',
      'qs-05-deepen': 'QS-05 独立深化页',
      'qs-06-deepen': 'QS-06 独立深化页',
      'qs-07-deepen': 'QS-07 独立深化页',
    },
  },
};

const RUST_CHAPTERS = [
  ['c01-install-cargo', 'C01 安装与 Cargo'],
  ['c02-syntax', 'C02 基础语法与类型'],
  ['c03-ownership-move', 'C03 所有权与移动'],
  ['c04-borrowing-references', 'C04 借用与引用'],
  ['c05-lifetimes', 'C05 生命周期'],
  ['c06-structs-enums-patterns', 'C06 结构体、枚举与模式匹配'],
  ['c07-traits-generics', 'C07 Trait 与泛型'],
  ['c08-collections-iterators', 'C08 集合与迭代器'],
  ['c09-smart-pointers', 'C09 智能指针'],
  ['c10-error-handling', 'C10 错误处理'],
  ['c11-modules-crates', 'C11 模块与 Crate'],
  ['c12-testing-quality', 'C12 测试与质量'],
  ['c13-concurrency', 'C13 并发编程'],
  ['c14-async', 'C14 异步编程'],
  ['c15-macros-metaprogramming', 'C15 宏与元编程'],
  ['c16-unsafe-ffi', 'C16 Unsafe 与 FFI'],
  ['c17-no-std-embedded', 'C17 no_std 与嵌入式基础'],
  ['c18-embassy-async-embedded', 'C18 Embassy 与异步嵌入式'],
  ['c19-embedded-drivers-hal', 'C19 嵌入式驱动与 HAL'],
  ['c20-network-systems', 'C20 网络与系统编程'],
  ['c21-testing-debug-perf', 'C21 测试、调试与性能'],
  ['c22-projects', 'C22 实战项目'],
  ['c23-cross-platform-deploy', 'C23 跨平台与部署'],
  ['c24-review-migration', 'C24 综合复习与迁移'],
];

const RUST_TOPICS = [
  ['r01-labs', 'X-01 综合实验课'],
  ['r01-errors', 'X-02 错误图鉴'],
  ['r01-api', 'X-03 API 深挖'],
  ['r01-exercises', 'X-04 习题讲解'],
  ['r01-toolchain', 'X-05 版本与工具链'],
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

const DOC_EXT_RE = /\.(md|mdx)$/i;

function isDocFile(name) {
  return DOC_EXT_RE.test(name) && !name.startsWith('.');
}

function docExists(relNoExt) {
  const abs = path.join(DOCS_DIR, relNoExt);
  return fs.existsSync(abs + '.md') || fs.existsSync(abs + '.mdx');
}

function safeDoc(id) {
  return id && docExists(id) ? id : null;
}

function toDocId(absFile) {
  return path.relative(DOCS_DIR, absFile).replace(/\\/g, '/').replace(DOC_EXT_RE, '');
}

/**
 * 递归列出目录下全部文档 doc id：
 * index 优先，其余按文件名自然排序（数字前缀升序）。
 */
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
  if (!opts.indexStays || out.length <= 1) return out;
  const idx = out.findIndex((id) => id.endsWith('/index') || id === `${dirRel}/index`);
  if (idx >= 0) {
    const [id] = out.splice(idx, 1);
    return [id, ...out];
  }
  return out;
}

function naturalSort(a, b) {
  return a.localeCompare(b, 'en', {numeric: true});
}

function buildR01ColumnSidebar(column) {
  const conf = COLUMN_CONFIG[column];
  if (!conf) return [];
  const colDir = path.join(DOCS_DIR, column);
  if (!fs.existsSync(colDir)) return [];
  const present = fs
    .readdirSync(colDir, {withFileTypes: true})
    .filter((e) => e.isDirectory() && (e.name.startsWith('r01-') || e.name.endsWith('-deepen')))
    .map((e) => e.name);
  const orderIndex = new Map(conf.order.map((name, i) => [name, i]));
  const sorted = present.slice().sort((a, b) => {
    const ia = orderIndex.has(a) ? orderIndex.get(a) : 9999;
    const ib = orderIndex.has(b) ? orderIndex.get(b) : 9999;
    if (ia !== ib) return ia - ib;
    return naturalSort(a, b);
  });
  const children = [];
  let total = 0;
  for (const dirName of sorted) {
    const ids = listDocIds(`${column}/${dirName}`);
    if (!ids.length) continue;
    total += ids.length;
    let label = conf.labels[dirName];
    if (!label) label = dirName.replace(/^r01-/, '').replace(/-deepen$/, '（独立深化页）');
    children.push({
      type: 'category',
      label: `${label}（${ids.length} 篇）`,
      collapsed: true,
      items: ids,
    });
  }
  if (!children.length) return [];
  return [
    {
      type: 'category',
      label: `R01 新增与深化 · ${conf.title}（${total} 篇）`,
      collapsed: true,
      items: children,
    },
  ];
}

function buildRustTutorialSidebar() {
  const root = 'software/rust';
  const topIndex = safeDoc(`${root}/index`);
  if (!topIndex) return [];
  const chapterItems = [];
  let chapterCount = 0;
  for (const [slug, title] of RUST_CHAPTERS) {
    const ids = listDocIds(`${root}/${slug}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${slug}/index`);
    const sections = ids.filter((id) => id !== indexId);
    chapterCount += sections.length;
    const item = {
      type: 'category',
      label: `${title}（${sections.length} 节）`,
      collapsed: true,
      items: ids,
    };
    if (indexId) item.link = {type: 'doc', id: indexId};
    chapterItems.push(item);
  }
  const topicItems = [];
  let topicCount = 0;
  for (const [slug, title] of RUST_TOPICS) {
    const ids = listDocIds(`${root}/${slug}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${slug}/index`);
    const sections = ids.filter((id) => id !== indexId);
    topicCount += sections.length;
    const item = {
      type: 'category',
      label: `${title}（${sections.length} 节）`,
      collapsed: true,
      items: ids,
    };
    if (indexId) item.link = {type: 'doc', id: indexId};
    topicItems.push(item);
  }
  const result = [topIndex];
  if (chapterItems.length) {
    result.push({
      type: 'category',
      label: `正式章节 C01–C24（${chapterCount} 节）`,
      collapsed: true,
      items: chapterItems,
    });
  }
  if (topicItems.length) {
    result.push({
      type: 'category',
      label: `专题 X-01–X-05（${topicCount} 节）`,
      collapsed: true,
      items: topicItems,
    });
  }
  return result;
}

function buildAiSidebar() {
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
  for (const dirName of moduleDirs) {
    const prefix = dirName.slice(0, 3).toLowerCase();
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const pages = ids.filter((id) => id !== indexId).length;
    modulePages += pages;
    const label = moduleLabel.get(prefix) || dirName;
    const item = {
      type: 'category',
      label: `${label}（${pages} 页）`,
      collapsed: true,
      items: ids,
    };
    if (indexId) item.link = {type: 'doc', id: indexId};
    moduleItems.push(item);
  }
  // 兼容 D 分支可能直接放在 ai-coding 顶层的新页
  const extraTop = entries
    .filter((e) => e.isFile() && isDocFile(e.name))
    .map((e) => toDocId(path.join(absRoot, e.name)))
    .filter((id) => !seenTop.has(id))
    .sort(naturalSort);
  const result = [];
  if (docExists(`${root}/index`)) result.push(`${root}/index`);
  const coreItems = existingTop.filter((id) => id !== `${root}/index`);
  if (coreItems.length) {
    result.push({
      type: 'category',
      label: '既有核心篇（深化保留 URL）',
      collapsed: false,
      items: coreItems,
    });
  }
  if (extraTop.length) {
    result.push({
      type: 'category',
      label: `R01 新增总览与专题（${extraTop.length} 页）`,
      collapsed: true,
      items: extraTop,
    });
  }
  if (moduleItems.length) {
    result.push({
      type: 'category',
      label: `R01 模块 D01–D20（${modulePages} 页）`,
      collapsed: true,
      items: moduleItems,
    });
  }
  return result;
}

/**
 * 返回指定目录前缀下第一个可用的 doc id（用于导航栏快捷入口在目录尚未落盘时安全跳过）。
 * 例如 firstDocOfPrefix('ai-coding/d01') -> 'ai-coding/d01-overview-tools/r01-001-ai-2026'
 */
function firstDocOfPrefix(dirRelPrefix, preferredBasename) {
  const parent = path.dirname(path.join(DOCS_DIR, dirRelPrefix));
  const prefix = path.basename(dirRelPrefix);
  if (!fs.existsSync(parent)) return null;
  const dirs = fs
    .readdirSync(parent, {withFileTypes: true})
    .filter((e) => e.isDirectory() && (e.name === prefix || e.name.startsWith(prefix + '-')))
    .map((e) => e.name)
    .sort(naturalSort);
  for (const d of dirs) {
    const ids = listDocIds(path.relative(DOCS_DIR, path.join(parent, d)));
    if (!ids.length) continue;
    if (preferredBasename) {
      const hit = ids.find((id) => id.endsWith('/' + preferredBasename));
      if (hit) return hit;
    }
    return ids[0];
  }
  return null;
}

function buildPlatformCheatsheetItems() {
  const root = 'cheatsheets/platforms';
  const absRoot = path.join(DOCS_DIR, root);
  if (!fs.existsSync(absRoot)) return [];
  const present = fs
    .readdirSync(absRoot, {withFileTypes: true})
    .filter((e) => e.isDirectory())
    .map((e) => e.name);
  const known = new Map(PLATFORMS.map(([slug, label], i) => [slug, {label, i}]));
  const sorted = present.slice().sort((a, b) => {
    const ia = known.has(a) ? known.get(a).i : 9999;
    const ib = known.has(b) ? known.get(b).i : 9999;
    if (ia !== ib) return ia - ib;
    return naturalSort(a, b);
  });
  const children = [];
  let total = 0;
  for (const dirName of sorted) {
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const sheets = ids.filter((id) => id !== indexId).length;
    total += sheets;
    const label = known.has(dirName) ? known.get(dirName).label : dirName;
    const item = {
      type: 'category',
      label: `${label}（${sheets} 张）`,
      collapsed: true,
      items: ids,
    };
    if (indexId) item.link = {type: 'doc', id: indexId};
    children.push(item);
  }
  const indexId = safeDoc(`${root}/index`);
  if (!children.length && !indexId) return [];
  const top = {
    type: 'category',
    label: `多平台硬件速查表（R01·${total} 张）`,
    collapsed: true,
    items: children,
  };
  if (indexId) top.link = {type: 'doc', id: indexId};
  return [top];
}

function collectAllSidebarDocIds() {
  // 校验辅助：展开任意 sidebar 配置，收集所有 doc id（含 category.link）
  const ids = [];
  const visit = (item) => {
    if (typeof item === 'string') ids.push(item);
    else if (item && typeof item === 'object') {
      if (item.link && item.link.type === 'doc' && item.link.id) ids.push(item.link.id);
      if (Array.isArray(item.items)) item.items.forEach(visit);
    }
  };
  return ids;
}

module.exports = {
  DOCS_DIR,
  COLUMN_CONFIG,
  RUST_CHAPTERS,
  RUST_TOPICS,
  AI_MODULES,
  PLATFORMS,
  docExists,
  safeDoc,
  listDocIds,
  buildR01ColumnSidebar,
  buildRustTutorialSidebar,
  buildAiSidebar,
  buildPlatformCheatsheetItems,
  firstDocOfPrefix,
  collectAllSidebarDocIds,
};
