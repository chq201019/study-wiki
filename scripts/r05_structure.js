/**
 * 第 2 层 R05 站点结构辅助（无线 / 网络 / 协议）（供 sidebars.ts、docusaurus.config.ts、首页导航生成器与校验脚本共用）
 *
 * 设计原则：
 * 1. 只扫描真实存在的文档文件，目录/文档缺失时返回空数组，绝不报错。
 * 2. 所有 doc id 由文件相对路径实时推导，不硬编码数量、不硬编码随机文件名。
 * 3. 与 R01/R02（scripts/r01_structure.js、scripts/r02_structure.js）共存，R01/R02 入口保持原样，
 *    R05 入口单独挂接；只做导航挂接，不读写正文、不改九科目录。
 */
const fs = require('fs');
const path = require('path');

const DOCS_DIR = process.env.STUDY_DOCS_DIR || path.join(__dirname, '..', 'docs');
const DOC_EXT_RE = /\.(md|mdx)$/i;

const R05_BATCH_LABELS = {
  'HW-01': '开发板无线/网络接口与排针/天线布局入门',
  'HW-02': 'RF 基础与天线：2.4GHz/Sub-GHz/净空/50Ω/驻波/回波损耗',
  'HW-03': 'Wi-Fi 硬件：2.4/5GHz/PA-LNA/供电去耦/射频前端/共存屏蔽',
  'HW-04': 'BLE/Thread/Zigbee/802.15.4 硬件：2.4GHz SoC/匹配/晶振/低功耗',
  'HW-05': '以太网硬件：PHY/MAC/RMII/MII/网络变压器/RJ45/PoE/ESD',
  'HW-06': '蜂窝/GNSS/LoRa/NFC 硬件：4G/5G/SIM/GNSS/LoRa/NFC 线圈',
  'HW-07': '无线/网络 EMC/认证与测试：传导/辐射/杂散/CE/FCC/SRRC/屏蔽',
  'HW-08': '网络接口与保护：RJ45 隔离/PoE/USB-Ethernet/RS485/防雷/隔离电源',
  'HW-09': '无线网络部署与测量：频谱仪/网分/Smith 圆图/场强/吞吐/延迟/功耗',
  'HW-10': '调试与排错案例：Wi-Fi/BLE/以太网/LoRa/GNSS/NFC 故障',
  'SW-01': 'C/C++/Python 网络编程入门：socket/TCP/UDP/HTTP/MQTT/WebSocket',
  'SW-02': 'Rust 网络/无线与 embedded-networking：std::net/tokio/mqtt/smoltcp',
  'SW-03': 'TCP/IP 与网络协议栈：分层/IP/TCP/UDP/DHCP/ARP/DNS/MTU/NAT',
  'SW-04': '应用层协议：HTTP/REST/MQTT/CoAP/WebSocket/TLS/JSON/CBOR/Protobuf',
  'SW-05': '无线协议栈与配网：Wi-Fi/BLE GATT/Thread/Matter/Zigbee/LoRaWAN/OTA',
  'SW-06': '嵌入式网络并发与 RTOS：LwIP/多任务 socket/事件循环/重连退避/低功耗',
  'SW-07': '测试/调试/性能：Wireshark/tcpdump/iperf/弱网/压力/功耗/CI mock',
  'SW-08': '安全与云平台：TLS 双向认证/安全启动/密钥/MQTT TLS/云 IoT/设备影子',
  'SW-09': '网关/上位机/GUI：串口/Modbus/BLE 到 Wi-Fi/MQTT 网关/Web 配置/OTA',
  'CR-01': 'l0–l7 既有八级课程无线/网络/协议专题深化',
  'CR-02': '课程总览与无线/网络/协议能力地图深化',
  'CR-03': 'l0–l7 无线/网络/协议导学与衔接',
  'CR-04': '嵌入式全栈学习路线之无线/网络/协议阶段',
  'CR-05': '硬件设计路线之 RF/天线/EMC/认证阶段',
  'CR-06': 'Rust 系统与嵌入式路线之网络/协议/异步',
  'CR-07': 'Linux 驱动路线之 Wi-Fi/BLE/网络协议栈子系统',
  'CR-08': 'AI 硬件与边缘 AI 路线之联网采集/边缘推理回传',
  'CR-09': '项目实战与故障排查路线：配网/断连/入网/延迟/抓包/证书',
  'CR-10': '量产认证、面试与能力地图：无线认证/网络安全/协议面试',
  'CH-01': 'STM32 全系 ETH/USB/SPI 外接 Wi-Fi/BLE/LoRa/CAN/LwIP',
  'CH-02': 'ESP 家族 Wi-Fi/BLE/802.15.4/Thread/Zigbee/ESP-NOW/配网/OTA',
  'CH-03': 'RP2040/RP2350 Pico W CYW43439/SPI 网络模组/lwIP/MQTT',
  'CH-04': 'nRF52/53/54 BLE/Thread/Zigbee/802.15.4/Radio/网络核/NFC',
  'CH-05': 'AVR/8051/MSP430 UART/SPI 外接 Wi-Fi/BLE/LoRa/NRF24/Modbus',
  'CH-06': 'RISC-V 与国产 MCU Wi-Fi/BLE/以太网/蜂窝 SoC/协议栈对比',
  'CH-07': 'Linux SoC Wi-Fi/BLE 模组驱动/wpa_supplicant/BlueZ/以太网/4G/防火墙',
  'RF-01': '速查表入口与无线/网络主题入口',
  'RF-02': '引脚映射与无线模块/网络接口接线引脚总览',
  'RF-03': '模块接线：Wi-Fi/BLE/LoRa/NFC/GNSS/以太网 PHY/RJ45/PoE',
  'RF-04': '跨型号无线/网络 API 与移植指南',
  'RF-05': '网络/无线错误码与故障索引',
  'RF-06': '寄存器/射频校准/协议栈配置/端口/AT 指令与手册章节',
  'RF-07': '时序与数据手册阅读：SPI/PHY/RF/天线匹配/以太网链路/BLE 连接间隔',
  'RF-08': '跨平台差异/勘误/无线与网络验证清单',
  'QS-01': 'ESP-IDF 无线首例：Wi-Fi STA/AP/BLE/ESP-NOW/HTTP/MQTT/OTA',
  'QS-02': 'Arduino/PlatformIO/Mixly：Wi-Fi/BLE/MQTT/HTTP 首例与库配置',
  'QS-03': 'STM32 + Wi-Fi/以太网模组首例：LwIP/AT/HTTP/MQTT',
  'QS-04': 'RP2040/Pico W：Wi-Fi/BLE/MQTT 首例与 MicroPython 网络',
  'QS-05': 'nRF Connect SDK：BLE/Thread 首例与 RTT 日志',
  'QS-06': 'Linux 开发板：Wi-Fi/BLE/4G/以太网/wpa_supplicant/BlueZ/iptables/抓包',
  'QS-07': '联网首例排错：配网/认证/证书/DNS/防火墙/AP 隔离/断线重连',
};

const R05_COLUMN_TITLES = {
  hardware: '硬件开发',
  software: '软件编程',
  course: '完整教程',
  chips: '其他芯片',
  reference: '速查表',
  quickstart: '快速上手',
};

const R05_RUST_TOPICS = [
  ['r05-labs', 'X-01 综合实验课（R05）'],
  ['r05-errors', 'X-02 错误图鉴（R05）'],
  ['r05-api', 'X-03 API 深挖（R05）'],
  ['r05-exercises', 'X-04 习题讲解（R05）'],
  ['r05-toolchain', 'X-05 版本与工具链（R05）'],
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

/** 解析 r05-* 目录名 -> {batch, label, type: 'new'|'deepen', dir} */
function parseR05DirName(dirName) {
  const m = /^r05-(hw|sw|cr|ch|rf|qs)-?(\d+)(.*)$/i.exec(dirName);
  if (!m) return null;
  const prefix = m[1].toUpperCase();
  const num = String(parseInt(m[2], 10)).padStart(2, '0');
  const batch = `${prefix}-${num}`;
  const rest = m[3] || '';
  const type = /^-deepen(?:$|[-_])/i.test(rest) ? 'deepen' : 'new';
  return {
    batch,
    label: R05_BATCH_LABELS[batch] || dirName,
    type,
    dir: dirName,
  };
}

/** 扫描某栏目全部 r05-* 目录（按子批次编号 + 新增/深化排序） */
function listR05ColumnDirs(column) {
  const colDir = path.join(DOCS_DIR, column);
  if (!fs.existsSync(colDir)) return [];
  const dirs = fs
    .readdirSync(colDir, {withFileTypes: true})
    .filter((e) => e.isDirectory() && e.name.startsWith('r05-'))
    .map((e) => e.name);
  const parsed = [];
  for (const d of dirs) {
    const meta = parseR05DirName(d);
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

/** R05 六栏目侧栏分组（与 R01/R02 侧栏共存，不触碰既有条目） */
function buildR05ColumnSidebar(column) {
  const title = R05_COLUMN_TITLES[column];
  if (!title) return [];
  const dirs = listR05ColumnDirs(column);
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
      label: `R05 新增与深化 · ${title}（${total} 篇，原位深化保留原 URL）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** R05 Rust 专题 X-01–X-05 侧栏（章节内 r05-* 已由章节动态扫描包含） */
function buildR05RustTopicItems() {
  const root = 'software/rust';
  const children = [];
  let total = 0;
  for (const [slug, title] of R05_RUST_TOPICS) {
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
      label: `专题 X-01–X-05 · R05 新增（${total} 节）`,
      collapsed: true,
      items: children,
    },
  ];
}

/** 平台速查表：9 平台组 R01+R02+R03+R04+R05 分列计数，挂在 referenceSidebar */
function buildPlatformCheatsheetItemsR05() {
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
    totalSheets += sheets.length;
    totalR04 += r04;
    totalR05 += r05;
    const label = known.has(dirName) ? known.get(dirName).label : dirName;
    const suffix = r01 || r02 || r03 || r04 || r05
      ? `R01 ${r01} · R02 ${r02} · R03 ${r03} · R04 ${r04} · R05 ${r05} · 共 ${sheets.length} 张`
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
    label: `多平台硬件速查表（R01+R02+R03+R04+R05 · 共 ${totalSheets} 张，其中 R05 ${totalR05} 张）`,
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

/** R05 reference 主题入口（通信总线 I2C/SPI/UART/CAN + 9 平台速查入口），使用 link 不重复占用 doc id */
function buildR05ReferenceNav() {
  const refDirs = listR05ColumnDirs('reference');
  const items = [];
  for (const d of refDirs) {
    if (d.type !== 'new') continue;
    const route = routeOfDocId(d.firstId);
    if (!route) continue;
    items.push({type: 'link', label: `${d.batch} ${d.label}`, href: route});
  }
  if (docExists('cheatsheets/platforms/index')) {
    items.push({type: 'link', label: '多平台硬件速查表总索引（R01+R02+R03+R04+R05）', href: '/docs/cheatsheets/platforms/'});
  }
  for (const [slug, label] of PLATFORMS) {
    if (docExists(`cheatsheets/platforms/${slug}/index`)) {
      items.push({type: 'link', label: `R05 平台速查 · ${label}`, href: `/docs/cheatsheets/platforms/${slug}/`});
    }
  }
  if (!items.length) return [];
  return [
    {
      type: 'category',
      label: 'R05 无线/网络/协议主题入口',
      collapsed: true,
      items,
    },
  ];
}

const _aiR05Cache = new Map();
function isAiR05Doc(docId) {
  if (!docId) return false;
  if (/\/r05-/.test(docId)) return true;
  if (_aiR05Cache.has(docId)) return _aiR05Cache.get(docId);
  const abs = path.join(DOCS_DIR, docId);
  const file = fs.existsSync(abs + '.mdx') ? abs + '.mdx' : fs.existsSync(abs + '.md') ? abs + '.md' : null;
  let hit = false;
  if (file) {
    try {
      const head = fs.readFileSync(file, 'utf8').slice(0, 12000);
      hit = /^deepened_in_r05:\s*第2层R05\s*$/m.test(head) || /^round:\s*['"]?R05['"]?\s*$/m.test(head) || /round\/r05/.test(head);
    } catch (e) {
      hit = false;
    }
  }
  _aiR05Cache.set(docId, hit);
  return hit;
}

/** AI 辅助开发侧栏（兼容 R01/R02/R05 新增/原位补强；动态统计每模块 R01/R02/R05 页数） */
function buildAiSidebarR05() {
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
  let r05Pages = 0;
  for (const dirName of moduleDirs) {
    const prefix = dirName.slice(0, 3).toLowerCase();
    const ids = listDocIds(`${root}/${dirName}`, {indexStays: true});
    if (!ids.length) continue;
    const indexId = ids.find((id) => id === `${root}/${dirName}/index`);
    const pages = ids.filter((id) => id !== indexId);
    const r05 = pages.filter((id) => isAiR05Doc(id));
    modulePages += pages.length;
    r05Pages += r05.length;
    const label = moduleLabel.get(prefix) || dirName;
    const r05Note = r05.length ? ` · R05 ${r05.length}` : '';
    const item = {
      type: 'category',
      label: `${label}（${pages.length} 页${r05Note}）`,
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
  const extraR05 = extraTop.filter((id) => isAiR05Doc(id));
  const result = [];
  if (docExists(`${root}/index`)) result.push(`${root}/index`);
  const coreItems = existingTop.filter((id) => id !== `${root}/index`);
  if (coreItems.length) {
    const coreR05 = coreItems.filter((id) => isAiR05Doc(id)).length;
    result.push({
      type: 'category',
      label: `既有核心篇（保留 URL${coreR05 ? ` · 含 R05 原位补强 ${coreR05} 页` : ''}）`,
      collapsed: false,
      items: coreItems,
    });
  }
  if (extraTop.length) {
    result.push({
      type: 'category',
      label: `${extraR05.length ? 'R05/R03/R02/R01' : 'R03/R02/R01'} 新增总览与专题（${extraTop.length} 页）`,
      collapsed: true,
      items: extraTop,
    });
  }
  if (moduleItems.length) {
    result.push({
      type: 'category',
      label: `AI 辅助开发模块 D01–D20（${modulePages} 页${r05Pages ? ` · 含 R05 ${r05Pages} 页` : ''}）`,
      collapsed: true,
      items: moduleItems,
    });
  }
  return result;
}

function countAiR05Pages() {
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
  return ids.filter((id) => isAiR05Doc(id)).length;
}

module.exports = {
  DOCS_DIR,
  R05_BATCH_LABELS,
  R05_RUST_TOPICS,
  PLATFORMS,
  docExists,
  listDocIds,
  listR05ColumnDirs,
  buildR05ColumnSidebar,
  buildR05RustTopicItems,
  buildPlatformCheatsheetItemsR05,
  buildR05ReferenceNav,
  buildAiSidebarR05,
  countAiR05Pages,
  firstDocOfDir,
  routeOfDocId,
};
