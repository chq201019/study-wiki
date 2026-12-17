/**
 * 第 2 层 R08 站点结构辅助（存储 / 文件系统 / OTA）（供 sidebars.ts、docusaurus.config.ts、首页导航生成器与校验脚本共用）
 *
 * 设计原则：
 * 1. 只扫描真实存在的文档文件，目录/文档缺失时返回空数组，绝不报错。
 * 2. 所有 doc id 由文件相对路径实时推导，不硬编码数量、不硬编码随机文件名。
 * 3. 与 R01–R06（scripts/r01..r06_structure.js）共存，R01–R06 入口保持原样，
 *    R08 入口单独挂接；只做导航挂接，不读写正文、不改九科目录。
 */
const fs = require('fs');
const path = require('path');

const DOCS_DIR = process.env.STUDY_DOCS_DIR || path.join(__dirname, '..', 'docs');
const DOC_EXT_RE = /\.(md|mdx)$/i;

const R08_BATCH_LABELS = {
  'CH-01': 'STM32 全系：LTDC/DCMI/SAI/I2S/SPI 屏、DMA2D、FMC/SDRAM、SDMMC 与按系列实际外设建表',
  'CH-02': 'ESP 家族：SPI/I2C 屏、I2S、LCD 接口、DVP 摄像头、PDM 麦克风、ESP-DL/AI 指令与 PSRAM 带宽',
  'CH-03': 'RP2040/RP2350：PIO 驱动 DVI/SPI 屏、I2S/PWM 音频、摄像头扩展、Pico 板级外设与 SDK/MicroPython',
  'CH-04': 'nRF52/53/54：I2S、PDM、SAADC 音频、SPI 屏、低功耗显示/音频、边缘 AI 扩展与 SDK 命令',
  'CH-05': 'AVR/8051/MSP430：SPI/I2C 小屏、PWM 音频、ADC 麦克风、显示驱动、低资源图形与寄存器差异',
  'CH-06': 'RISC-V 与国产 MCU：GD32/CH32/HC32/BL602/BL808 等 LCD/摄像头/音频/AI 外设与替代对照，按实际支持集建表',
  'CH-07': 'Linux SoC（RK3568/RK3588/全志）：DRM/KMS、MIPI DSI/CSI、V4L2、ALSA、NPU/GPU/VPU、设备树与显示音频摄像头子系统',
  'CR-01': 'l0–l7 既有八级课程显示/音频/摄像头/边缘 AI 专题深化：每级 35 篇，补实验、知识地图、卡点与验收标准',
  'CR-02': '课程总览与能力地图深化：显示/音频/摄像头/边缘 AI 能力自评、先修关系与学习时长',
  'CR-03': 'l0–l7 导学与衔接（新写）：每级 5 篇，前置知识、术语表、第一周计划与验收题',
  'CR-04': '嵌入式全栈学习路线之显示/音频/视觉/AI 阶段：点屏→触摸→录音→摄像头→推理部署',
  'CR-05': '硬件设计路线之显示/音频/摄像头接口/EMC 阶段：DSI/CSI/I2S/背光/功放/排线/屏蔽',
  'CR-06': 'Rust 系统与嵌入式路线之图形/音频/视觉/AI 项目：embedded-graphics、音频、推理绑定',
  'CR-07': 'Linux 驱动路线之 DRM/KMS/ALSA/V4L2/IIO/媒体子系统：V4L2、ALSA SoC、DRM、GStreamer',
  'CR-08': 'AI 硬件与边缘 AI 路线之模型部署与优化：量化、算子、内存带宽、NPU 调度、延迟与功耗',
  'CR-09': '项目实战与故障排查路线：花屏、触摸漂移、底噪/爆音、摄像头花屏、帧率/推理慢',
  'CR-10': '量产认证、面试与能力地图：显示/音频/摄像头/边缘 AI 面试题与认证',
  'HW-01': '开发板显示/音频/摄像头接口与排针入门：SPI/I2C/DSI/LVDS/RGB/MIPI CSI/DVP/I2S/PDM/模拟音频/USB 摄像头',
  'HW-02': '显示接口硬件：SPI TFT/OLED、I2C OLED、RGB 并口、MIPI DSI、LVDS/eDP、背光升压、触摸与排线',
  'HW-03': '音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪',
  'HW-04': '摄像头硬件：DVP 并口、MIPI CSI-2、镜头/马达、FPC 排线与阻抗、电源多路、MCLK、I2C 配置、补光与 IR-CUT',
  'HW-05': '显示/音频/摄像头供电与背光/散热：LED 背光升压/恒流/PWM 调光、屏供电时序、功放供电、散热与温升',
  'HW-06': '边缘 AI 硬件：NPU/GPU/DSP、内存带宽/LPDDR、摄像头+推理供电、散热、USB/PCIe 加速、模型存储与启动',
  'HW-07': 'EMC/信号完整性与接口保护：高速差分 MIPI/LVDS/USB、排线屏蔽、ESD、音频地回路、显示辐射与摄像头时钟干扰',
  'HW-08': '显示/音频/视觉模块接线与测试：屏/触摸/功放/麦克风/摄像头模组接线、电平转换、上电测试与信号测量',
  'HW-09': '图像/音频质量与测试仪器：示波器/逻辑分析仪/屏幕测试仪、噪声/THD、色彩/亮度、帧率/延迟、音频回环',
  'HW-10': '故障排查案例：白屏/花屏、触摸无响应、无声音/爆音/底噪、摄像头不识别/花屏、帧率低、设备过热',
  'QS-01': 'ESP-IDF：SPI/I2C 屏、LVGL、I2S、摄像头、ESP-DL/AI 首例与串口验证',
  'QS-02': 'Arduino/PlatformIO：TFT/OLED、I2S 音频、摄像头、TinyML 首例与库配置',
  'QS-03': 'STM32CubeIDE：SPI 屏/触摸、I2S/SAI、DCMI 摄像头、DMA2D 首例',
  'QS-04': 'RP2040 SDK/MicroPython：SPI 屏、Pico DVI、I2S/PWM 音频、摄像头首例',
  'QS-05': 'nRF Connect SDK：I2S/PDM、SPI 屏、低功耗音频首例与 RTT 日志',
  'QS-06': 'Linux 开发板：DRM/KMS/DSI、V4L2/USB 摄像头、ALSA、GStreamer/OpenCV 首例',
  'QS-07': '显示/音频/摄像头/边缘 AI 首例排错：白屏、花屏、触摸、爆音、摄像头识别、帧率/推理慢',
  'RF-01': '速查表入口与显示/音频/摄像头/边缘 AI 主题入口：9 平台索引说明、表型导航、与 C 分支平台速查表对应',
  'RF-02': '引脚映射与显示/音频/摄像头/DSI/CSI/I2S 接口总览：SPI/I2C 屏、触摸、I2S/PDM、CSI/DVP、背光/功放使能',
  'RF-03': '模块接线：SPI/I2C 屏、触摸、I2S 麦/功放、摄像头模组、补光、USB 摄像头、排线与电平',
  'RF-04': '跨型号显示/音频/摄像头/AI API 与移植指南：LVGL/ALSA/V4L2/TFLite/厂商 SDK 对照、迁移检查表',
  'RF-05': '显示/音频/摄像头/推理错误码与故障索引：白屏/花屏、触摸无响应、无声音/底噪、摄像头错误、模型加载/推理失败',
  'RF-06': '寄存器/时钟/DSI/CSI/I2S/LVGL/驱动配置/手册章节索引，按平台实际外设支持建表',
  'RF-07': '时序与数据手册阅读：SPI 屏刷新、DSI/I2S/CSI 时序、上电时序、背光/功放使能、MIPI 速率与占用',
  'RF-08': '跨平台差异/勘误/显示音频视觉与 AI 验证清单：errata、跨平台差异、帧率/延迟/音质/识别率验证清单',
  'SW-01': 'C/C++/Python 显示/音频/摄像头编程入门：SPI 屏/LVGL、I2S/ALSA、V4L2/OpenCV、Python 图像/音频',
  'SW-02': 'Rust 显示/音频/摄像头与 embedded-graphics/embedded-hal traits 入门：类型安全驱动、帧缓冲与 DMA',
  'SW-03': '显示驱动与图形：SPI/I2C 屏驱动、帧缓冲、DMA 刷新、LVGL 移植/双缓冲、字体/图片、触摸校准与性能',
  'SW-04': '音频驱动与处理：I2S/PDM、DMA 循环缓冲、Codec 配置、音量/均衡/滤波、采样率转换、录音/回放、啸叫与底噪',
  'SW-05': '摄像头驱动与图像管线：DVP/MIPI CSI、V4L2、曝光/白平衡/增益、JPEG/RAW、帧缓冲、DMA 与低延迟',
  'SW-06': '边缘 AI 推理：TFLite Micro/ONNX Runtime/NCNN、量化 int8/int4、算子/内存、模型转换、预处理、后处理/NMS 与性能剖析',
  'SW-07': '测试/调试/性能：显示帧率/延迟、音频回环/THD、摄像头帧丢弃、AI 推理耗时/内存、逻辑分析仪与 CI 仿真',
  'SW-08': 'RTOS/网络与多媒体：显示/音频/摄像头任务与 DMA、双核分配、音视频流、MQTT/WebRTC 入门与低功耗',
  'SW-09': '上位机/GUI/数据工具：图像/音频采集上位机、Qt/Web 预览、标注/数据集管理、模型部署工具、日志与波形',
};

const R08_COLUMN_TITLES = {
  hardware: '硬件开发',
  software: '软件编程',
  course: '完整教程',
  chips: '其他芯片',
  reference: '速查表',
  quickstart: '快速上手',
};

const R08_RUST_TOPICS = [
  ['r08-labs', 'X-01 综合实验课（R08）'],
  ['r08-errors', 'X-02 错误图鉴（R08）'],
  ['r08-api', 'X-03 API 深挖（R08）'],
  ['r08-exercises', 'X-04 习题讲解（R08）'],
  ['r08-toolchain', 'X-05 版本与工具链（R08）'],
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

function naturalSort(a, b) {
  return a.localeCompare(b, 'en', {numeric: true});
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

/** 解析 r08-* 目录名 -> {batch, label, type: 'new'|'deepen', dir} */
function parseR08DirName(dirName) {
  const m = /^r08-(hw|sw|cr|ch|rf|qs)-?(\d+)(.*)$/i.exec(dirName);
  if (!m) return null;
  const prefix = m[1].toUpperCase();
  const num = String(parseInt(m[2], 10)).padStart(2, '0');
  const batch = `${prefix}-${num}`;
  const rest = m[3] || '';
  const type = /^-deepen(?:$|[-_])/i.test(rest) ? 'deepen' : 'new';
  return {
    batch,
    label: R08_BATCH_LABELS[batch] || dirName,
    type,
    dir: dirName,
  };
}

/** 扫描某栏目全部 r08-* 目录（按子批次编号 + 新增/深化排序） */
function listR08ColumnDirs(column) {
  const colDir = path.join(DOCS_DIR, column);
  if (!fs.existsSync(colDir)) return [];
  const dirs = fs
    .readdirSync(colDir, {withFileTypes: true})
    .filter((e) => e.isDirectory() && e.name.startsWith('r08-'))
    .map((e) => e.name);
  const parsed = [];
  for (const d of dirs) {
    const meta = parseR08DirName(d);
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

/** R08 六栏目侧栏分组（与 R01–R06 侧栏共存，不触碰既有条目） */
function buildR08ColumnSidebar(column) {
  const title = R08_COLUMN_TITLES[column];
  if (!title) return [];
  const dirs = listR08ColumnDirs(column);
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
      label: `R08 新增与深化 · ${title}（${total} 篇，原位深化保留原 URL）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** R08 Rust 专题 X-01–X-05 侧栏（章节内 r08-* 已由章节动态扫描包含） */
function buildR08RustTopicItems() {
  const root = 'software/rust';
  const children = [];
  let total = 0;
  for (const [slug, title] of R08_RUST_TOPICS) {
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
      label: `专题 X-01–X-05 · R08 新增（${total} 节）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** 平台速查表：9 平台组 R01–R08 分列计数，挂在 referenceSidebar */
function buildPlatformCheatsheetItemsR08() {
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
  let totalR08 = 0;
  for (const dirName of sorted) {
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const sheets = ids.filter((id) => id !== indexId);
    const counts = {};
    for (let n = 1; n <= 8; n++) {
      const rk = `r0${n}`;
      counts[rk] = sheets.filter((id) => new RegExp(`/${rk}-`).test(id)).length;
    }
    totalSheets += sheets.length;
    totalR08 += counts.r08;
    const label = known.has(dirName) ? known.get(dirName).label : dirName;
    const suffix = Object.values(counts).some((n) => n > 0)
      ? `R01 ${counts.r01} · R02 ${counts.r02} · R03 ${counts.r03} · R04 ${counts.r04} · R05 ${counts.r05} · R06 ${counts.r06} · R07 ${counts.r07} · R08 ${counts.r08} · 共 ${sheets.length} 张`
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
    label: `多平台硬件速查表（R01+R02+R03+R04+R05+R06+R07+R08 · 共 ${totalSheets} 张，其中 R08 ${totalR08} 张）`,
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

/** R08 reference 主题入口（存储/文件系统/OTA + 9 平台速查入口），使用 link 不重复占用 doc id */
function buildR08ReferenceNav() {
  const refDirs = listR08ColumnDirs('reference');
  const items = [];
  for (const d of refDirs) {
    if (d.type !== 'new') continue;
    const route = routeOfDocId(d.firstId);
    if (!route) continue;
    items.push({type: 'link', label: `${d.batch} ${d.label}`, href: route});
  }
  if (docExists('cheatsheets/platforms/index')) {
    items.push({type: 'link', label: '多平台硬件速查表总索引（R01+R02+R03+R04+R05+R06+R07+R08）', href: '/docs/cheatsheets/platforms/'});
  }
  for (const [slug, label] of PLATFORMS) {
    if (docExists(`cheatsheets/platforms/${slug}/index`)) {
      items.push({type: 'link', label: `R08 平台速查 · ${label}`, href: `/docs/cheatsheets/platforms/${slug}/`});
    }
  }
  if (!items.length) return [];
  return [
    {
      type: 'category',
      label: 'R08 显示/音频/摄像头/边缘 AI 主题入口',
      collapsed: true,
      items,
    },
  ];
}

const _aiR08Cache = new Map();
function isAiR08Doc(docId) {
  if (!docId) return false;
  if (/(^|\/)r08-/.test(docId)) return true;
  if (_aiR08Cache.has(docId)) return _aiR08Cache.get(docId);
  const abs = path.join(DOCS_DIR, docId);
  const file = fs.existsSync(abs + '.mdx') ? abs + '.mdx' : fs.existsSync(abs + '.md') ? abs + '.md' : null;
  let hit = false;
  if (file) {
    try {
      const head = fs.readFileSync(file, 'utf8').slice(0, 12000);
      hit = /^deepened_in_r08:\s*第2层R08\s*$/m.test(head)
        || /^round:\s*['"]?R08['"]?\s*$/m.test(head)
        || /round\/r08/.test(head)
        || /第\s*2\s*层\s*R08/.test(head);
    } catch (e) {
      hit = false;
    }
  }
  _aiR08Cache.set(docId, hit);
  return hit;
}

/** AI 辅助开发侧栏（兼容 R01–R08 新增/原位补强；动态统计每模块 R08 页数） */
function buildAiSidebarR08() {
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
  let r08Pages = 0;
  for (const dirName of moduleDirs) {
    const prefix = dirName.slice(0, 3).toLowerCase();
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const pages = ids.filter((id) => id !== indexId);
    const r08 = pages.filter((id) => isAiR08Doc(id));
    modulePages += pages.length;
    r08Pages += r08.length;
    const label = moduleLabel.get(prefix) || dirName;
    const r08Note = r08.length ? ` · R08 ${r08.length}` : '';
    const item = {
      type: 'category',
      label: `${label}（${pages.length} 页${r08Note}）`,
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
  const extraR08 = extraTop.filter((id) => isAiR08Doc(id));
  const result = [];
  if (docExists(`${root}/index`)) result.push(`${root}/index`);
  const coreItems = existingTop.filter((id) => id !== `${root}/index`);
  if (coreItems.length) {
    const coreR08 = coreItems.filter((id) => isAiR08Doc(id)).length;
    result.push({
      type: 'category',
      label: `既有核心篇（保留 URL${coreR08 ? ` · 含 R08 原位补强 ${coreR08} 页` : ''}）`,
      collapsed: false,
      items: coreItems,
    });
  }
  if (extraTop.length) {
    result.push({
      type: 'category',
      label: `${extraR08.length ? 'R08/R06/R05/R04/R03/R02/R01' : 'R06/R05/R04/R03/R02/R01'} 新增总览与专题（${extraTop.length} 页）`,
      collapsed: true,
      items: extraTop,
    });
  }
  if (moduleItems.length) {
    result.push({
      type: 'category',
      label: `AI 辅助开发模块 D01–D20（${modulePages} 页${r08Pages ? ` · 含 R08 ${r08Pages} 页` : ''}）`,
      collapsed: true,
      items: moduleItems,
    });
  }
  return result;
}

function countAiR08Pages() {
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
  return ids.filter((id) => isAiR08Doc(id)).length;
}

module.exports = {
  DOCS_DIR,
  R08_BATCH_LABELS,
  R08_RUST_TOPICS,
  PLATFORMS,
  docExists,
  listDocIds,
  listR08ColumnDirs,
  buildR08ColumnSidebar,
  buildR08RustTopicItems,
  buildPlatformCheatsheetItemsR08,
  buildR08ReferenceNav,
  buildAiSidebarR08,
  countAiR08Pages,
  firstDocOfDir,
  routeOfDocId,
};
