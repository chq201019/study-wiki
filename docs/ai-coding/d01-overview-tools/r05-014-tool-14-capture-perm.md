---
title: "opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界"
description: "核验 opencode 在抓包/串口命令审批与沙箱上的事实与边界，并映射到 BLE GATT/GAP 连接与通知调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界

「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」不假设读者已记住手册细节，因此把对象「opencode（BLE GATT/GAP 连接与通知场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-014）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `opencode`，通过标准为「核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2367 示例：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（示例单价折算 USD 0.001066）。

## 事实速查与参数表：opencode 抓包/串口命令审批与沙…（D01-new-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（BLE GATT/GAP 连接与通知场景） · 记录 D01-new-014 |
| 主题焦点 | 核验 opencode 在抓包/串口命令审批与沙箱上的事实与边界，并映射到 BLE GATT/GAP 连接与通知调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16） · 记录 D01-new-014 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D01-new-014 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D01-new-014 |
| 主验证命令 | `opencode` · 记录 D01-new-014 |
| 验收指标 | 核验 opencode 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-014 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D01-new-014 |

## 故障现象与参数对照：opencode 抓包/串口命令审批与沙箱核…（D01-new-014）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D01-new-014） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2367 示例：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（示例单价折算 USD 0.001066） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-014 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-new-014）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D01-new-014）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费。（D01-new-014）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。（D01-new-014）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（D01-new-014）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制。（D01-new-014）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型。（D01-new-014）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider、permission 与…`（D01-new-014）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。（D01-new-014）
- **事实 9：** 补充能力与网络调试映射：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则。；本页角度抓包/串口命令审批与沙箱，场景 BLE GATT/GAP 连接与通知（D01-new-014）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D01-new-014）

## 场景拆解与适用边界：opencode 抓包/串口命令审批与沙…（D01-new-014）

页面 D01-new-014 面向需要交付结果的读者：核心是 opencode（BLE GATT/GAP 连接与通知场景） 的抓包/串口命令审批与沙箱，参数按 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节核对，种子 2367 示例：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（示例单价折算 USD 0.001066）。（记录 S2367-7336/1） 风险前置检查：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；同时避免会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置…。两项都要写成失败注入或回归用例（补充：见「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」）。（记录 S2367-7336/2）

把以下内容写入 D01-new-014 的复现记录：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F（S2367-7336）。具体到 D01-new-014：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流。工作底稿里应保留这一条：典型故障现象：写特征返回 ATT 0x0D（D01-new-014 / S2367-7336）（补充：见「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」）。

从 BLE GATT/GAP 连接与通知的观测点出发，典型故障现象：notify 不触发或丢包；D01-new-014 的复跑结果记入 S2367-7336。另一条可核验信息：日志样例：W (15320) bt: supervision timeout, reason=0x08；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D01-new-014 / S2367-7336）（补充：见「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」）。本页 D01-new-014 的种子算例（S2367-7336）：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（USD 0.001066）。

团队复用时把本页的检查清单和模板放入 BLE GATT/GAP 连接与通知的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」）。（记录 S2367-7336/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S2367-7336/4）

现场记录要点：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；填写时附上 D01-new-014 与编号 S2367-7336。从 BLE GATT/GAP 连接与通知的观测点出发，连接参数与手机策略不兼容导致监督超时；D01-new-014 的复跑结果记入 S2367-7336。在 D01-new-014 的核查（编号 S2367-7336）中，核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）。示例值核对行（D01-new-014 / S2367-7336）：95 B、CRC16=0x2B8F、-42 dBm、退避 4 s、token 1287/567、费用 USD 0.001066。

对「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」而言（D01-new-014），最省时间的顺序是先核对 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按抓包/串口命令审批与沙箱执行并保留 `opencode` 的原始输出。（记录 S2367-7336/5） 本页 S2367-7336 复算样例：0x2B8F（CRC16）、95 B 载荷、-42 dBm、4 s、1287/567 token、USD 0.001066，记录于 D01-new-014。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 BLE GATT/GAP 连接与通知故障先读本页清单避免重复踩坑（补充：见「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」）。（记录 S2367-7336/6）

把以下内容写入 D01-new-014 的复现记录：只读/写操作权限分级并测试拒绝越界（S2367-7336）。从风险控制角度，核对官方文档、版本与价格/许可字段；在 D01-new-014 中把它写成失败注入或回归用例（S2367-7336）。现场记录要点：用网络调试任务验证命令与输出；填写时附上 D01-new-014 与编号 S2367-7336。

## 关键要点（8 条）（D01-new-014）

1. **范围与完成定义。** 处理「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」时先固定完成定义：以 `opencode` 复跑并满足「核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 opencode（BLE GATT/GAP 连接与通知场景），不顺手修改无关模块。记录 D01-new-014：对象 opencode（BLE GATT/GAP 连接与通知场景），方法抓包/串口命令审批与沙箱，验收命令 `opencode`。
2. **输入证据与上下文。** 把 opencode 文档的适用版本、章节与本地 `opencode` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-14-capture-perm，来源锚点 opencode 文档，算例/预算种子 2367 示例：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（示例单价折算 USD 0.001066）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2367 示例：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（示例单价折算 USD 0.001066） 仅用于说明计算口径。核验口径 D01-new-014：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-new-014：先执行 `opencode` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-new-014）：核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-new-014）：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-new-014）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `opencode` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-new-014）：下次重跑 `opencode`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-new-014）

以下命令按 BLE GATT/GAP 连接与通知与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-014）（补充：见「opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界」）。

```bash
opencode
opencode run "任务"
opencode auth login
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
# 证据保存与校验：种子 2367 示例：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（示例单价折算 USD 0.001066）
sha256sum evidence_D01-new-014.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-014）

```json
{
  "tool": "opencode",
  "version": "2026-12 当前稳定版",
  "aspect": "抓包/串口命令审批与沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent…",
  "data_terms": "会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。",
  "limit": "支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制。"
}
```

## 检查维度对照（D01-new-014）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「opencode 抓包/串口命令审批与沙箱核对表…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「opencode 抓包/串口命令审批与沙箱核对表…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「opencode 抓包/串口命令审批与沙箱核对表…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「opencode 抓包/串口命令审批与沙箱核对表…」核对：核验 opencode 官方价格/版本/许可/数据条款… | 是否满足「核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `opencode` 输出/日志 | 通过 / 需复核（D01-new-014） |
| 检查维度 5 | 「opencode 抓包/串口命令审批与沙箱核对表…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `opencode` 输出/日志 | 通过 / 需复核（D01-new-014） |

## 预算、重试与时间口径（D01-new-014）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1287 token / 输出约 567 token | 按示例单价折算 USD 0.001066；种子 2367 示例：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（示例单价折算 USD 0.001066） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -42 dBm，帧长 95 B，CRC16=0x2B8F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-014 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D01-new-014）

- **误区 1：** 把「permission 可按 edit/bash/webfetch 设 ask/allow/deny…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-014）。纠正：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（记录 D01-new-014）。
- **误区 2：** 未核对版本与来源就引用参数：opencode 文档的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D01-new-014）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D01-new-014）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存…，必须保留失败输出与 diff（D01-new-014）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-014）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2367 示例：帧长 95 B、CRC16=0x2B8F、RSSI -42 dBm、退避 4 s、输入约 1287 token/输出约 567 token（示例单价折算 USD 0.001066） 仅作口径说明，上板需仪器与环境记录（D01-new-014）。纠正：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…（记录 D01-new-014）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-014）。纠正：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（记录 D01-new-014）。

## 验收检查清单（D01-new-014）

- [ ] 核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-014）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-014）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-014）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-014）
- [ ] 命令可复制复跑并记录退出码（D01-new-014）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-014）
- [ ] 已保存 `opencode` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-014）
- [ ] 已核对 opencode 文档的适用版本/章节并标注来源（D01-new-014）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-014）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-014）

## 相关页面（D01-new-014）

- 配套深化页：[r05-deepen-014-tool-14-capture-perm-team-seat.md](r05-deepen-014-tool-14-capture-perm-team-seat.md)
- 同模块关联：[r05-012-tool-12-handoff.md](r05-012-tool-12-handoff.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与核验日期（D01-new-014）

以下来源用于「opencode 抓包/串口命令审批与沙箱核对表：版本…」 口径核对（记录 D01-new-014），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-014）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-014）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-014）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-014）

---

**上一篇**：[Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制](./r05-013-tool-13-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络/](./r05-015-tool-15-mcp-perm.md)
