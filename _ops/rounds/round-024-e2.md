# 第 24 轮 E2 交付说明（Matter 与 Thread）

分支：`kettu/session-c92b70-expand-new-16`，提交：本轮分支 HEAD（本文件随该提交一起入库，5 files）。
未改 `sidebars.ts`、未改 `_ops/rounds/round-024.json`、未删页、未改 V/E1 页面。

## 一、交付页面（行数 = gate 口径：frontmatter 后非空行）

| 页面 | 行数 | 目标 | mermaid | 表格 | 带语言代码块 | 唯一来源 | description |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `docs/software/matter-thread/index.mdx`（不写 id，sidebar_position 0） | 67 | 50～80 | 1 | 2 | 1 | 4 | 70 字 |
| `docs/software/matter-thread/01-thread.mdx`（id: 01-thread） | 356 | 300～420 | 2 | 15 | 10 | 12 | 110 字 |
| `docs/software/matter-thread/02-matter.mdx`（id: 02-matter） | 327 | 300～420 | 3 | 11 | 8 | 9 | 105 字 |

- 三页 id 与文件名一致；index 按站内口径不写 id。
- 正文无半角 `~`、无 TODO/占位、无 `<!-- -->`；admonition 全为 `:::tip[...]` / `:::warning[...]` / `:::danger[...]`。
- 互链：index → `./01-thread`、`./02-matter`、`../../course/l5-wireless/wifi`、`../../course/l5-wireless/ble`、`../../hardware/rf/05-lora`、`../../hardware/esp-basics/`、`../iot-protocols`；01 → `./`、`./02-matter`、`../../course/l5-wireless/ble`（round 文件 required）；02 → `./`、`./01-thread`、`../iot-protocols`（round 文件 required）。

## 二、sidebars.ts 请按此插入（复核步统一改）

**父栏目**：`softwareSidebar`。
**位置**：`嵌入式软件架构（3 篇）` 分类之后、`softwareSidebar` 数组结束之前（即作为最后一个分类）。
**标题**：`Matter 与 Thread（3 篇）`。

```ts
{
  type: 'category',
  label: 'Matter 与 Thread（3 篇）',
  collapsed: true,
  link: {type: 'doc', id: 'software/matter-thread/index'},
  items: [
    'software/matter-thread/index',
    'software/matter-thread/01-thread',
    'software/matter-thread/02-matter',
  ],
},
```

**注意（与 round-024.json 的 sidebar_notes 不一致）**：round 文件写的是「嵌入式软件架构之后、嵌入式 Rust 之前」，但当前 `sidebars.ts` 里 `嵌入式 Rust（3 篇）` 在 `嵌入式软件架构（3 篇）` **之前**（Rust 在第 104 行，架构在第 126 行，架构是最后一个分类）。因此「架构之后、Rust 之前」不存在。本步建议按「架构之后、数组末尾」插入；若复核希望靠近 Rust，也可插在 Rust 之前，但需同时说明位置与 round 文件不同。插入后请复跑 `check_sidebar.js` 与 `npm run build`。

## 三、Q-software-index（docs/software/index.mdx）

1. 在「嵌入式软件架构专线」tip 之后新增 `:::tip[智能家居专线]`：Matter/Thread 一句话定位、入口 `./matter-thread/`、先修课 Wi-Fi/BLE 与 IP 基础。
2. 「## 下一步」在「嵌入式软件架构」之后新增：`- 要做跨品牌智能家居、Wi-Fi 设备太多 → [Matter 与 Thread](./matter-thread/)`。
3. 未动 mermaid、学习路径表与其它段落。

## 四、内容要点（给复核抽查）

### 01-thread（356 行）
- 802.15.4 物理层：2.4 GHz、16 信道（11～26，5 MHz 间隔，2405～2480 MHz）、OQPSK/DSSS、250 kbps、127 字节 PHY 帧、CSMA/CA；表 6-16/6-17 与 §1.3 出处。
- 小帧账：RFC 4944 §4 的 127 → 102（MAC）→ 81（AES-CCM-128）→ IPv6 1280 MTU；6LoWPAN 三层（RFC 4944/6282/6775）。
- 地址：LLA / ML-EID / RLOC / ALOC / GUA 表；多播表；ALOC16 分配表；RLOC16 = Router ID 左移 10 位 + Child ID，附可运行 Python 与实跑输出（0x0401 / 0x5800 / 0xc400 / 0xfbff）。
- 角色：Leader / Mesh Extender（旧称 Router）/ standby ECD（旧称 REED）/ FED / MED / SED；限额 1 / 32 / 511，目标 16～23；CDS、Address Solicit、Link Request、降级重入。
- 入网：PAN ID / XPAN ID / Network Name、active scan、MLE Attach 四步（Parent Request/Response、Child ID Request/Response）、分区与合并。
- 路由：类似 RIP 的距离向量、`router table` 真实输出与列含义、自愈不是毫秒级。
- 边界：OTBR 四项基本功能、NAT64/DHCPv6 PD/Border Agent/PSKc、入口过滤、RCP vs SoC、ESP-IDF 三种模式。
- 安全：Network Key / PSKc / PSKd 表；直接下发 key vs 安全 commissioning；`commissioner`/`joiner` 命令与真实输出。
- 动手：`dataset init new` 到 `state leader`、`ipaddr`、`ping`、ESP-IDF 初始化顺序与 C++ 骨架（`esp_openthread_netif_glue_init()` 返回句柄，已按 v6.1.1 头文件修正）。
- 诊断：8 条命令表、`child table` 输出、sniffer 与解密边界。
- 对比：与 Zigbee 的同与不同、Matter-Zigbee Bridge。
- 坑表 8 行 + 六条验收清单。

### 02-matter（327 行）
- 定位：应用层、基于 IP、Wi-Fi/Thread/Ethernet；管/不管表。
- 七层结构表 + mermaid（Application → Data Model → Interaction Model → Action Framing → Security → Message Framing & Routing → IP Framing & Transport）。
- 数据模型：Node / Endpoint / Device Type / Cluster / Attribute / Command / Event；endpoint 0 Root Node、endpoint 1 灯；属性路径 endpoint 1 → 0x0006 → 0x0000；Cluster 与 Device Type ID 两张表（0x0003/0x0006/0x0008/0x0300/0x0402/0x0406、0x0100/0x0101/0x010C/0x010D/0x0301 等）。
- 交互：read/write/subscribe/invoke 表；min/max interval 语义；`--keepSubscriptions`；通配符 `0xFFFF`/`0xFFFFFFFF`；PASE vs CASE（PASE 只证明 passcode，CASE 后才看 ACL）。
- 配网：BLE 广播、PASE/SPAKE2+、Network Commissioning、NOC/fabric、CASE；五种 pairing 方式；ESP-Matter 默认测试值（node 0x7283、passcode 20202021、disc 3840、手动码 34970112332、QR `MT:Y.K9042C00KA0648G00`）；真实 `ble-thread` 长 dataset 命令与 onoff/level/color 控制命令。
- 多管理员：fabric 隔离、open-commissioning-window（option/timeout/iteration/discriminator）、`--commissioner-name beta`、两个 fabric 各自控制。
- 控制器与生态：发现（`_matter._tcp` / `_matterc._udp`）、SRP、CASE、fabric 管理；角色分工表；本地控制不依赖云。
- ESP-Matter：示例表（light/light_switch/zigbee_bridge/zap_light）、`app_main.cpp`/`app_driver.cpp`/factory/NVS；build/flash/monitor；设备控制台 `matter esp attribute get/set`、`onboardingcodes`、`factoryreset`；C++ 数据模型代码（含回调前置声明）。
- 坑：9 行常见问题表（BLE、CASE/ACL、mDNS 5353 `3000008`、`ESP_ERR_NOT_SUPPORTED`、stack lock、TC-SC-4.9 RIO、OTA 版本、TC-RR-1.1 NVS 48 KB、BLE 释放）；配网失败三层排查。
- 认证：CSA 会员/VID、PAA→PAI→DAC、CD provisional(1)/official(2)、PICS、Test Harness 版本映射（1.4/1.4.2/1.5/1.6）、DCL、Matter over Thread 还需 Thread 产品证书；产物表；认证只保证 PICS 范围内的下限。
- 八条验收清单。

## 五、来源（23 个唯一 URL，sources 全 200）

CSA Matter、ESP-Matter（index/developing/certification/faq）、OpenThread（guides/thread-primer×4/border-router/commissioner/CLI/codelab）、ESP-IDF OpenThread、Matter SDK（home/chip-tool/两个 ID 列表）、ESP32-C6 数据手册、RFC 4944、RFC 6282、Thread Group Thread Benefits。

失败 0 / 23。未使用 CSDN/博客园/知乎/百度百科/内容农场；未写「实测」除非本机真的跑过（RLOC Python 脚本为真实输出；其余引用文档示例的地方均标为示例）。

## 六、本机验证（全部 exit 0）

- `gate --round <E2-only round> --strict`：4 页，错误 0，告警 0。整轮 `round-024.json` 仍会报 V/E1 未写文件，属分支预期。
- `sources`：22 个 URL 全部 200，失败 0。
- 六项固定检查：`check_sidebar` OK；`check_docid` 742 文件 id 一致；`check_jsx_safe` 指定 4 文件 0 处；`check_links` 全部有效；`check_mdx_all` 742 文件 0 问题；`check_frontmatter` 742 文件 0 问题。
- `@mdx-js/mdx` 3.1.1（remark-frontmatter/gfm/math/directive + rehype-katex）编译 4/4 OK。
- `npm run build`：[SUCCESS]，postbuild 正常；docs 739→742；`build/**/index.html = 744`（≥744）；三个新路由均产出（`build/docs/software/matter-thread/index.html`、`.../01-thread/index.html`、`.../02-matter/index.html`），产物关键词命中（01：6LoWPAN/Mesh Extender/RLOC16/边界路由器 83 处；02：Matter/Endpoint/fabric/配网 252 处）。
- `git diff --check` 通过；提交只含 4 个 md/mdx；`git status` 干净。
- 临时 `node_modules` junction 与 `.tmp-mdx-check.mjs` 已删除，主工作区依赖未受损。

## 七、给复核/发布的事实

1. docs 739→742；构建基线 744；新页线上路径 `/docs/software/matter-thread/`、`/docs/software/matter-thread/01-thread`、`/docs/software/matter-thread/02-matter`。
2. `sidebars.ts` 本步未改；插入位置见第二节，注意与 round 文件「Rust 之前」的矛盾。
3. 本步不改 `round-024.json`（避免与 V/E1 分支在同一 JSON 上冲突）；`e2_result` 由复核步按本文件与 `report_step` 回填。
4. 已知全站问题（本步不修）：`docusaurus.config.ts` 只开 `markdown.mermaid`，未注册 `@docusaurus/theme-mermaid`，mermaid 在产物里不渲染；三页关键结论都有表格/文字版本，不依赖图也能读。
5. Q 已按 round 文件并入本步完成，复核时请核对 `docs/software/index.mdx` 的 tip 与「下一步」两条。
