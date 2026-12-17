/**
 * 第 2 层 R07 站点结构辅助（存储 / 文件系统 / OTA）（供 sidebars.ts、docusaurus.config.ts、首页导航生成器与校验脚本共用）
 *
 * 设计原则：
 * 1. 只扫描真实存在的文档文件，目录/文档缺失时返回空数组，绝不报错。
 * 2. 所有 doc id 由文件相对路径实时推导，不硬编码数量、不硬编码随机文件名。
 * 3. 与 R01–R06（scripts/r01..r06_structure.js）共存，R01–R06 入口保持原样，
 *    R07 入口单独挂接；只做导航挂接，不读写正文、不改九科目录。
 */
const fs = require('fs');
const path = require('path');

const DOCS_DIR = process.env.STUDY_DOCS_DIR || path.join(__dirname, '..', 'docs');
const DOC_EXT_RE = /\.(md|mdx)$/i;

const R07_BATCH_LABELS = {
  'HW-01': '开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM、USB Mass Storage 接口、引脚与供电',
  'HW-02': 'Flash 基础：NOR/NAND、SPI/QSPI/OSPI 接线、片选/时钟模式、写保护/状态寄存器、擦除块/页大小、寿命/坏块',
  'HW-03': 'EEPROM/FRAM 与配置存储硬件：I2C/SPI EEPROM 地址、写周期、页写、WP 引脚、电平与上拉、容量与寿命',
  'HW-04': 'SD/TF/eMMC 硬件：SDIO/SPI 模式、上拉/电平、卡检测/写保护、eMMC 供电去耦、信号完整性与走线',
  'HW-05': '文件系统存储介质与掉电保护：电源监控、掉电检测、超级电容/备份电池、写保护开关、flush 策略硬件配合',
  'HW-06': 'OTA 与启动介质硬件：双分区/双 Bank、Flash 启动引脚/BOOT、恢复按键、看门狗、OTA 状态指示、USB DFU/UART 下载',
  'HW-07': '外部存储/USB/网络存储接口：USB OTG/MSC、SD 卡槽、SPI NAND、QSPI RAM、USB 转存储桥、接口 ESD/保护',
  'HW-08': '存储可靠性与 EMC/布局：掉电写坏、文件系统损坏、电容/稳压、热插拔 ESD、EMC/辐射、长线、连接器',
  'HW-09': '存储测试与寿命验证：写入/擦除循环、掉电测试、读写速度、坏块扫描、数据保留、产线烧录/克隆',
  'HW-10': '存储与 OTA 故障排查案例：Flash ID 读不出、JEDEC ID 错、SD 卡不识别、文件系统损坏、OTA 失败重启、eMMC 不稳定',
  'SW-01': 'C/C++/Python 文件与存储编程入门：POSIX 文件 API、stdio/流、二进制格式、Flash 读写驱动、Python 文件/CSV/JSON/固件打包',
  'SW-02': 'Rust 文件/存储与 embedded-storage/flash 入门（与 B 互链不重复）：Read/Write/Erase traits、embedded-fs 概念',
  'SW-03': 'Flash 驱动与文件系统：SPI Flash 驱动、JEDEC ID、擦除/写/读/校验、LittleFS/FATFS/SPIFFS、磨损均衡、坏块',
  'SW-04': '文件系统原理与掉电一致性：日志文件系统/FAT 目录项、原子写、临时文件+rename、fsync、CRC/校验和、断电恢复',
  'SW-05': 'OTA 固件升级：分区表、A/B 双分区、差分/压缩、签名验证、回滚、断点续传、升级状态机、断电保护',
  'SW-06': '存储可靠性与数据完整性：ECC、校验和、冗余副本、日志、写入放大、坏块管理、数据恢复、版本迁移',
  'SW-07': '测试/调试/性能：Flash 吞吐/延迟、文件系统压力/掉电测试、磨损/寿命模拟、逻辑分析仪抓 SPI、CI 存储 mock',
  'SW-08': 'RTOS/网络与存储：RTOS 文件系统、FAT 并发、日志/配置存储、MQTT/HTTP OTA 下载、断网续传、安全启动',
  'SW-09': '上位机/GUI/烧录工具：固件打包/签名工具、串口/USB DFU 上位机、SD 卡镜像制作、GUI 配置导入导出、日志读取',
  'CR-01': 'l0–l7 既有八级课程逐级深化（存储/文件系统/OTA 专题课）',
  'CR-02': '课程总览与能力地图深化：存储/文件系统/OTA 能力自评、先修关系与学习时长',
  'CR-03': 'l0–l7 导学与衔接（新写）：前置知识、术语表、第一周计划、验收题',
  'CR-04': '嵌入式全栈学习路线之存储与 OTA 阶段：Flash→文件系统→掉电保护→双分区→签名升级',
  'CR-05': '硬件设计路线之 Flash/卡槽/电源掉电保护阶段：SPI/QSPI、SD/eMMC、掉电检测、双 Bank 引脚',
  'CR-06': 'Rust 系统与嵌入式路线之文件/存储/OTA：std::fs、嵌入式存储 trait、固件升级项目',
  'CR-07': 'Linux 驱动路线之 MTD/块设备/文件系统/OTA 子系统：MTD/UBI/UBIFS/ext4、A/B 升级、U-Boot',
  'CR-08': 'AI 硬件与边缘 AI 路线之模型存储/固件升级/日志：模型分区、离线更新、日志留存',
  'CR-09': '项目实战与故障排查路线：文件损坏、OTA 失败、掉电重启、坏块、空间不足排查',
  'CR-10': '量产认证、面试与能力地图：存储/OTA/安全启动面试题与产线烧录',
  'CH-01': 'STM32 全系：内部 Flash/EEPROM 模拟、Flash 分区/写保护/选项字节、QSPI/OSPI、SDIO/SDMMC、USB DFU、IAP/OTA、RDP/PCROP',
  'CH-02': 'ESP 家族：SPI Flash/QSPI/OSPI、分区表/OTA/回滚、SPIFFS/LittleFS/FAT、NVS、加密 Flash/安全启动、eFuse',
  'CH-03': 'RP2040/RP2350：XIP Flash、Bootrom/UF2、Flash 写/擦、LittleFS/FAT、OTA/双分区、SD 卡',
  'CH-04': 'nRF52/53/54：NVMC/Flash 页擦写、FDS/Settings、MCUboot/OTA、外部 QSPI、Zephyr 文件系统',
  'CH-05': 'AVR/8051/MSP430：内部 Flash/EEPROM 读写、Bootloader、ISP/IAP、EEPROM 写保护、外部 SPI Flash',
  'CH-06': 'RISC-V 与国产 MCU（GD32/CH32/HC32/BL602/BL808 等）：内部 Flash/外部 QSPI、OTA/分区、Bootloader、文件系统支持与替代对照',
  'CH-07': 'Linux SoC（RK3568/RK3588/全志）：MTD/SPI NOR/NAND、eMMC/SD、UBI/UBIFS/ext4、OTA/A-B 分区、U-Boot 环境、rootfs 升级',
  'RF-01': '速查表入口与存储/文件系统/OTA 主题入口：9 平台索引说明、表型导航、与 C 分支速查表对应',
  'RF-02': '引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护',
  'RF-03': '模块接线：SPI Flash 模块、SD 卡槽、EEPROM、USB 转存储、掉电检测与超级电容',
  'RF-04': '跨型号存储/OTA API 与移植指南：Flash/FS/OTA API 对照、分区表对照、迁移检查表',
  'RF-05': '存储/OTA 错误码与故障索引：Flash ID/擦除失败、SD 错误、FS 损坏、OTA 校验失败、空间不足',
  'RF-06': '寄存器/Flash 命令/分区表/文件系统配置/手册章节索引',
  'RF-07': '时序与数据手册阅读：SPI Flash 指令/时序、SDIO、写周期、擦除时间、掉电时序',
  'RF-08': '跨平台差异/勘误/存储与 OTA 验证清单：errata、跨平台差异、掉电/寿命/升级回滚验证清单',
  'QS-01': 'ESP-IDF：分区表/NVS/SPIFFS/LittleFS/OTA/回滚首例与串口验证',
  'QS-02': 'Arduino/PlatformIO：EEPROM/SPI Flash/LittleFS/OTA 首例与库配置',
  'QS-03': 'STM32CubeIDE：内部 Flash 读写/EEPROM 模拟/外部 QSPI Flash/USB DFU 首例',
  'QS-04': 'RP2040 SDK/MicroPython：Flash/UF2/文件系统/SD 卡首例',
  'QS-05': 'nRF Connect SDK：MCUboot/DFU/设置存储/外部 Flash 首例与 RTT 日志',
  'QS-06': 'Linux 开发板：SD/eMMC/MTD/文件系统挂载/OTA 升级/根分区扩容',
  'QS-07': '存储与 OTA 首例排错：Flash 读 ID 失败、挂载失败、空间不足、OTA 校验失败、掉电重启、坏块与常见报错',
};

const R07_COLUMN_TITLES = {
  hardware: '硬件开发',
  software: '软件编程',
  course: '完整教程',
  chips: '其他芯片',
  reference: '速查表',
  quickstart: '快速上手',
};

const R07_RUST_TOPICS = [
  ['r07-labs', 'X-01 综合实验课（R07）'],
  ['r07-errors', 'X-02 错误图鉴（R07）'],
  ['r07-api', 'X-03 API 深挖（R07）'],
  ['r07-exercises', 'X-04 习题讲解（R07）'],
  ['r07-toolchain', 'X-05 版本与工具链（R07）'],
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

/** 解析 r07-* 目录名 -> {batch, label, type: 'new'|'deepen', dir} */
function parseR07DirName(dirName) {
  const m = /^r07-(hw|sw|cr|ch|rf|qs)-?(\d+)(.*)$/i.exec(dirName);
  if (!m) return null;
  const prefix = m[1].toUpperCase();
  const num = String(parseInt(m[2], 10)).padStart(2, '0');
  const batch = `${prefix}-${num}`;
  const rest = m[3] || '';
  const type = /^-deepen(?:$|[-_])/i.test(rest) ? 'deepen' : 'new';
  return {
    batch,
    label: R07_BATCH_LABELS[batch] || dirName,
    type,
    dir: dirName,
  };
}

/** 扫描某栏目全部 r07-* 目录（按子批次编号 + 新增/深化排序） */
function listR07ColumnDirs(column) {
  const colDir = path.join(DOCS_DIR, column);
  if (!fs.existsSync(colDir)) return [];
  const dirs = fs
    .readdirSync(colDir, {withFileTypes: true})
    .filter((e) => e.isDirectory() && e.name.startsWith('r07-'))
    .map((e) => e.name);
  const parsed = [];
  for (const d of dirs) {
    const meta = parseR07DirName(d);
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

/** R07 六栏目侧栏分组（与 R01–R06 侧栏共存，不触碰既有条目） */
function buildR07ColumnSidebar(column) {
  const title = R07_COLUMN_TITLES[column];
  if (!title) return [];
  const dirs = listR07ColumnDirs(column);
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
      label: `R07 新增与深化 · ${title}（${total} 篇，原位深化保留原 URL）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** R07 Rust 专题 X-01–X-05 侧栏（章节内 r07-* 已由章节动态扫描包含） */
function buildR07RustTopicItems() {
  const root = 'software/rust';
  const children = [];
  let total = 0;
  for (const [slug, title] of R07_RUST_TOPICS) {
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
      label: `专题 X-01–X-05 · R07 新增（${total} 节）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** 平台速查表：9 平台组 R01–R07 分列计数，挂在 referenceSidebar */
function buildPlatformCheatsheetItemsR07() {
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
  let totalR07 = 0;
  for (const dirName of sorted) {
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const sheets = ids.filter((id) => id !== indexId);
    const counts = {};
    for (let n = 1; n <= 7; n++) {
      const rk = `r0${n}`;
      counts[rk] = sheets.filter((id) => new RegExp(`/${rk}-`).test(id)).length;
    }
    totalSheets += sheets.length;
    totalR07 += counts.r07;
    const label = known.has(dirName) ? known.get(dirName).label : dirName;
    const suffix = Object.values(counts).some((n) => n > 0)
      ? `R01 ${counts.r01} · R02 ${counts.r02} · R03 ${counts.r03} · R04 ${counts.r04} · R05 ${counts.r05} · R06 ${counts.r06} · R07 ${counts.r07} · 共 ${sheets.length} 张`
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
    label: `多平台硬件速查表（R01+R02+R03+R04+R05+R06+R07 · 共 ${totalSheets} 张，其中 R07 ${totalR07} 张）`,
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

/** R07 reference 主题入口（存储/文件系统/OTA + 9 平台速查入口），使用 link 不重复占用 doc id */
function buildR07ReferenceNav() {
  const refDirs = listR07ColumnDirs('reference');
  const items = [];
  for (const d of refDirs) {
    if (d.type !== 'new') continue;
    const route = routeOfDocId(d.firstId);
    if (!route) continue;
    items.push({type: 'link', label: `${d.batch} ${d.label}`, href: route});
  }
  if (docExists('cheatsheets/platforms/index')) {
    items.push({type: 'link', label: '多平台硬件速查表总索引（R01+R02+R03+R04+R05+R06+R07）', href: '/docs/cheatsheets/platforms/'});
  }
  for (const [slug, label] of PLATFORMS) {
    if (docExists(`cheatsheets/platforms/${slug}/index`)) {
      items.push({type: 'link', label: `R07 平台速查 · ${label}`, href: `/docs/cheatsheets/platforms/${slug}/`});
    }
  }
  if (!items.length) return [];
  return [
    {
      type: 'category',
      label: 'R07 存储/文件系统/OTA 主题入口',
      collapsed: true,
      items,
    },
  ];
}

const _aiR07Cache = new Map();
function isAiR07Doc(docId) {
  if (!docId) return false;
  if (/(^|\/)r07-/.test(docId)) return true;
  if (_aiR07Cache.has(docId)) return _aiR07Cache.get(docId);
  const abs = path.join(DOCS_DIR, docId);
  const file = fs.existsSync(abs + '.mdx') ? abs + '.mdx' : fs.existsSync(abs + '.md') ? abs + '.md' : null;
  let hit = false;
  if (file) {
    try {
      const head = fs.readFileSync(file, 'utf8').slice(0, 12000);
      hit = /^deepened_in_r07:\s*第2层R07\s*$/m.test(head)
        || /^round:\s*['"]?R07['"]?\s*$/m.test(head)
        || /round\/r07/.test(head)
        || /第\s*2\s*层\s*R07/.test(head);
    } catch (e) {
      hit = false;
    }
  }
  _aiR07Cache.set(docId, hit);
  return hit;
}

/** AI 辅助开发侧栏（兼容 R01–R07 新增/原位补强；动态统计每模块 R07 页数） */
function buildAiSidebarR07() {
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
  let r07Pages = 0;
  for (const dirName of moduleDirs) {
    const prefix = dirName.slice(0, 3).toLowerCase();
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const pages = ids.filter((id) => id !== indexId);
    const r07 = pages.filter((id) => isAiR07Doc(id));
    modulePages += pages.length;
    r07Pages += r07.length;
    const label = moduleLabel.get(prefix) || dirName;
    const r07Note = r07.length ? ` · R07 ${r07.length}` : '';
    const item = {
      type: 'category',
      label: `${label}（${pages.length} 页${r07Note}）`,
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
  const extraR07 = extraTop.filter((id) => isAiR07Doc(id));
  const result = [];
  if (docExists(`${root}/index`)) result.push(`${root}/index`);
  const coreItems = existingTop.filter((id) => id !== `${root}/index`);
  if (coreItems.length) {
    const coreR07 = coreItems.filter((id) => isAiR07Doc(id)).length;
    result.push({
      type: 'category',
      label: `既有核心篇（保留 URL${coreR07 ? ` · 含 R07 原位补强 ${coreR07} 页` : ''}）`,
      collapsed: false,
      items: coreItems,
    });
  }
  if (extraTop.length) {
    result.push({
      type: 'category',
      label: `${extraR07.length ? 'R07/R06/R05/R04/R03/R02/R01' : 'R06/R05/R04/R03/R02/R01'} 新增总览与专题（${extraTop.length} 页）`,
      collapsed: true,
      items: extraTop,
    });
  }
  if (moduleItems.length) {
    result.push({
      type: 'category',
      label: `AI 辅助开发模块 D01–D20（${modulePages} 页${r07Pages ? ` · 含 R07 ${r07Pages} 页` : ''}）`,
      collapsed: true,
      items: moduleItems,
    });
  }
  return result;
}

function countAiR07Pages() {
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
  return ids.filter((id) => isAiR07Doc(id)).length;
}

module.exports = {
  DOCS_DIR,
  R07_BATCH_LABELS,
  R07_RUST_TOPICS,
  PLATFORMS,
  docExists,
  listDocIds,
  listR07ColumnDirs,
  buildR07ColumnSidebar,
  buildR07RustTopicItems,
  buildPlatformCheatsheetItemsR07,
  buildR07ReferenceNav,
  buildAiSidebarR07,
  countAiR07Pages,
  firstDocOfDir,
  routeOfDocId,
};
