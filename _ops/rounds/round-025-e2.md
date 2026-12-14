# 第 25 轮 E2 交付说明：BLE Mesh 三页 + 软件首页入口

## 1. 文件清单

| 文件 | 类型 | 行数（gate 口径） | 说明 |
| --- | --- | --- | --- |
| `docs/software/ble-mesh/index.mdx` | 新建栏目首页 | 72 | 不写 id，`sidebar_position: 0` |
| `docs/software/ble-mesh/01-provisioning.mdx` | 新建正文 | 402 | `id: 01-provisioning` |
| `docs/software/ble-mesh/02-models.mdx` | 新建正文 | 370 | `id: 02-models` |
| `docs/software/index.mdx` | 修改 | 92 | Q-software-index：智能家居专线扩为「智能家居与无线组网专线」，加 BLE Mesh 入口 |

三页的 frontmatter 都有 title / sidebar_position / description；两个正文页 id 与文件名一致；index.mdx 不写 id。正文无半角 `~`、无 TODO/占位、无 `<!-- -->`，admonition 全部是 `:::tip[标题]` / `:::warning[标题]`。

## 2. 页面指标

| 页面 | 目标行数 | 实际 | mermaid | 表格 | 带语言代码块 | 参考资料 URL | description |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ble-mesh/index.mdx` | 50～80 | 72 | 1 | 2 | 0 | 4 | 81 字 |
| `ble-mesh/01-provisioning.mdx` | 300～420 | 402 | 2 | 13 | 9 | 8 | 102 字 |
| `ble-mesh/02-models.mdx` | 300～420 | 370 | 2 | 19 | 7 | 7 | 108 字 |

两个正文页都满足 strict：≥250 行、≥1 mermaid、≥1 表格、≥2 段带语言代码、≥2 条参考资料、description 40～120 字。

## 3. 内容覆盖

### 01-provisioning（配网与角色）

- provisioning 与 configuration 两阶段的区别，各自交什么。
- 五步配网：Beacon → Invite/Capabilities → Public Key → Authentication → Data，附 sequenceDiagram 与 PDU 类型表（`0x00`～`0x09`）。
- PB-ADV 与 PB-GATT：AD 类型 `0x29`、Mesh Provisioning Service `0x1827`、配网后的 Mesh Proxy Service `0x1828`，以及手机为什么基本只走 PB-GATT。
- 四种 OOB（Output/Input/Static/No）与安全性；SIG Erratum 16350 把低熵 OOB 重新归类为不安全；Input OOB 60 秒超时。
- NetKey/AppKey/DeviceKey 三层密钥、Key Refresh 三阶段、IV Index 32 位与 96 小时最小间隔。
- 配网数据 25 字节（NetKey 16 + Key Index 2 + Flags 1 + IV Index 4 + Unicast Address 2）。
- 地址区间（unicast/virtual/group/fixed group/all-nodes）、元素地址连续分配、虚拟地址 14 位哈希。
- 24 位序列号、RPL、按发送频率算的耗尽时间表、TTL 字段取值。
- Relay/Proxy/Friend/LPN 四种角色与 Relay 转发三条件、友谊建立时序。
- ESP-IDF 节点与配网器代码骨架、Kconfig 最小集、配置客户端 AppKey/绑定/订阅代码、meshctl 说明。
- 配网失败排查表 9 行、自检清单 8 条、常见坑 8 行。

### 02-models（模型与网关）

- Node → Element → Model → State 层次与元素地址连续性；SIG 16 位 / 厂商 32 位模型 ID；1/2/3 字节 opcode。
- Composition Data 字段表 + ESP-IDF FAQ 的 28 字节样例逐字节拆解 + Python 解析脚本与实跑输出。
- 更正样例注释：`Features=0x0003` 按规范位定义是 Relay + Proxy，不是 Relay + Friend。
- 模型四种分法（Server/Client、SIG/Vendor、Foundation/Model Spec、Base/Extending）与状态绑定。
- 常用 SIG 模型 ID 表（Configuration/Health/OnOff/Level/Transition/Sensor/Scene/Scheduler/Lightness/CTL/HSL）。
- Generic OnOff 四个 opcode 与载荷、TID 去重、Transition Time/Delay。
- 发布状态字段、Publish Period 编码（6 位步数 + 2 位步长）、Retransmit 3+5 位（50 ms 步长）、随机延时。
- 订阅列表、组控示例（10 盏灯分 2 组）、单播/组/虚拟的取舍。
- Scene 场景号与 Scene Register、Scheduler 16 个调度项与本地时间依赖。
- Sensor 描述符/数据/节奏、Property ID 由 SIG 分配。
- 厂商模型 32 位 ID 与 3 字节 opcode，ESP-IDF `ESP_BLE_MESH_VENDOR_MODEL` 代码骨架。
- 网关三种形态、MQTT 主题表、Python 转发骨架、网关四件事与「不要跑两个 Provisioner」。
- 调试工具表、8 行现象排查表、自检清单 8 条、常见坑 8 行。

### Q-software-index

`docs/software/index.mdx` 只改两处：

1. `:::tip[智能家居专线]` → `:::tip[智能家居与无线组网专线]`，在 Matter/Thread 之后加一句 BLE Mesh 与 `[BLE Mesh](./ble-mesh/)` 入口。
2. `## 下一步` 在 Matter 那条之后加「几十上百个灯或传感器要组网、又不想拉专用网关 → [BLE Mesh](./ble-mesh/)」。

未动 mermaid、学习路径表、三条主线表与其它段落。

## 4. sidebars.ts 请复核步插入

父栏目：`softwareSidebar`。插入位置：**容器末尾**，即当前「Matter 与 Thread（3 篇）」分类之后、`softwareSidebar` 的 `],` 之前（当前 `sidebars.ts` 第 147 行之后、第 148 行之前）。标题：`BLE Mesh（3 篇）`。

```ts
    {
      type: 'category',
      label: 'BLE Mesh（3 篇）',
      collapsed: true,
      link: {type: 'doc', id: 'software/ble-mesh/index'},
      items: [
        'software/ble-mesh/index',
        'software/ble-mesh/01-provisioning',
        'software/ble-mesh/02-models',
      ],
    },
```

注意：`round-025.json` 的 `sidebar_notes` 写「Matter 与 Thread 之后、嵌入式 Rust 之前」，但当前顺序是 Rust（第 106 行）→ DSP（117）→ 软件架构（128）→ Matter（139），两个锚点无法同时满足。本交付说明以「Matter 之后、数组末尾」为准；插入后请复跑 `check_sidebar.js` 与 `npm run build`。

## 5. 本机验证（全部 exit 0）

只含本线 4 个任务的临时 round（`%TEMP%\r25-e2.json`，未入库）：

- `node _ops/pipeline.mjs gate --round ... --strict` → 4 页，错误 0，告警 0。
- `node _ops/pipeline.mjs sources --round ...` → 12 个去重 URL 全部 200，失败 0/12。
- `node scripts/check_sidebar.js` → `sidebars.ts OK`（未插 BLE Mesh 分类时通过）。
- `python scripts/check_docid.py` → 所有 id 与文件名一致。
- `python scripts/check_jsx_safe.py` 指定 4 页 → 4 个文件正文无 JSX 风险的 `<`。
- `python scripts/check_links.py` → 全部有效（退出码 0）。
- `python scripts/check_mdx_all.py` → 745 文件，0 问题。
- `python scripts/check_frontmatter.py` → 745 文件，0 问题。
- `npm run build` → `[SUCCESS]`，postbuild 正常；`build/**/index.html` = **747**，docs 目录 `.mdx` = **745**（742 + 3），与验收「742 → 745、index.html ≥ 747」一致。
- 三个新路由均产出：`build/docs/software/ble-mesh/index.html`、`.../01-provisioning/index.html`、`.../02-models/index.html`；关键词命中：index 的 `BLE Mesh` 11 处、01 的 `PB-ADV` 13 处 / `0x1827` 8 处、02 的 `Composition Data` 18 处 / `0x8202` 2 处。

## 6. 来源

12 个去重 URL（全部 200）：

1. Bluetooth SIG Mesh Protocol 1.1.1 HTML（§3.4.2 地址、§3.4.4 序列号/TTL、§4.2.1 Composition Data、§4.2.3 发布状态、§5.4.2 五步配网、Table 5.14 PDU、Table 5.47 配网数据、§8.5/§8.7 样例）。
2. Bluetooth SIG Assigned Numbers（Mesh Model IDs、Mesh Opcodes、Provisioning PDU Types）。
3. Bluetooth SIG Mesh Model Specification 1.1。
4. ESP-IDF v6.1 ESP-BLE-MESH 总览。
5. ESP-IDF v6.1 ESP-BLE-MESH Terminology。
6. ESP-IDF v6.1 ESP-BLE-MESH FAQ。
7. Zephyr Bluetooth Mesh Profile。
8. Zephyr Bluetooth Mesh Provisioning。
9. Zephyr `assigned_numbers.h`。
10. Zephyr `access.h`。
11. Silicon Labs Bluetooth LE and Mesh API Reference Manual。
12. BlueZ `meshctl(1)` man page。

## 7. 说明与边界

- 未改 `sidebars.ts`、未改 `round-025.json`、未删页、未改 V/E1 页面。
- 正文里的 4 段 Python（地址分类/元素地址、序列号耗尽、Composition Data 解析、Publish Period 编码）均为本机 Python 3.11 实跑后粘贴的输出；C 代码是按 ESP-IDF v6.1.1 官方 `onoff_server`、`provisioner`、`vendor_server` 例子裁剪的骨架，本机没有 ESP-IDF 工具链，未编译，正文也没有写「实测」。
- `Features=0x0003` 的注释纠正是按 Mesh Protocol §4.2.1 的位定义与 Zephyr/Nordic 的位序说明做的；ESP-IDF FAQ 那段样例的注释本身写的是 Relay + Friend。
- 已知全站问题（本步不修）：`docusaurus.config.ts` 只开 `markdown.mermaid`，未注册 `@docusaurus/theme-mermaid`，mermaid 在产物里不渲染；三页的关键结论都有表格/文字版本，不依赖图也能读。
- 发布抽检建议关键词：`/docs/software/ble-mesh/` 用 `BLE Mesh`；`.../01-provisioning` 用 `PB-ADV` 或 `0x1827`；`.../02-models` 用 `Composition Data` 或 `0x8202`。
