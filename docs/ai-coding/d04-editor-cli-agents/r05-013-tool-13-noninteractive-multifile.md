---
title: "Continue 配置实录：非交互批量与多文件补丁（BLE GATT）"
description: "围绕 Continue 的非交互批量与多文件补丁：CI/脚本中无交互运行代理，批量修复网络配置、生成抓包分析报告与多文件补丁，结合 BLE GATT/GAP 连接与通知调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Continue 配置实录：非交互批量与多文件补丁（BLE GATT）

「Continue 配置实录：非交互批量与多文件补丁（BLE GATT）」不假设读者已记住手册细节，因此把对象「Continue（BLE GATT/GAP 连接与通知场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-013）。本页按非交互批量与多文件补丁组织：验收命令为 `侧栏打开 Continue`，通过标准为「核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589）。

## 对象、参数与验收锚点：Continue 配置实录…（D04-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（BLE GATT/GAP 连接与通知场景） · 记录 D04-new-013 |
| 主题焦点 | 围绕 Continue 的非交互批量与多文件补丁：CI/脚本中无交互运行代理，批量修复网络配置、生成抓包分析报告与多文件补丁，结合 BLE GATT/GAP 连接与通知调试给出命令、权限边界、失败回退与可复现验证 · 记录 D04-new-013 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D04-new-013 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D04-new-013 |
| 主验证命令 | `侧栏打开 Continue` · 记录 D04-new-013 |
| 验收指标 | 核验 Continue 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-013 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D04-new-013 |

## 故障现象与参数对照：Continue 配置实录：非交互批量与多文…（D04-new-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D04-new-013） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-013 的版本、链接与复查周期 |

## 数据与来源事实（D04-new-013）

- **事实 1：** 工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D04-new-013）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。（D04-new-013）
- **事实 3：** 许可事实：Apache-2.0 开源（continuedev/continue 仓库为准）。（D04-new-013）
- **事实 4：** 数据条款：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。（D04-new-013）
- **事实 5：** 上下文限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度。（D04-new-013）
- **事实 6：** 平台与模型：VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI 兼容端点）。（D04-new-013）
- **事实 7：** 命令示例：`侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/。`（D04-new-013）
- **事实 8：** 权限与沙箱：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。（D04-new-013）
- **事实 9：** 补充能力与网络调试映射：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）。；本页角度非交互批量与多文件补丁，场景 BLE GATT/GAP 连接与通知（D04-new-013）
- **事实 10：** 官方来源：Continue 文档 https://docs.continue.dev/；核验日期 2026-12-16（D04-new-013）

## 场景拆解与工程边界：Continue 配置实录…（D04-new-013）

「Continue 配置实录：非交互批量与多文件补丁（BLE GATT）」（D04-new-013）不假设读者记住手册细节，先把 Continue（BLE GATT/GAP 连接与通知场景） 的寄存器/协议字段与非交互批量与多文件补丁的观测点放到同一证据目录。（记录 S5297-8601/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S5297-8601/2）

在 D04-new-013 的证据表中补一行：抓包/日志输出脱敏且不含 token 或密码（编号 S5297-8601）。对 D04-new-013 而言，按最小权限配置规则/沙箱并测试越界，这是后续判定与回归的依据（S5297-8601）。具体到 D04-new-013：工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D04-new-013）。

从风险控制角度，计费事实：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。（D04-new-013）；在 D04-new-013 中把它写成失败注入或回归用例（S5297-8601）。面向 BLE GATT/GAP 连接与通知，数据条款：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。（D04-new-013）；若偏差超阈值，按 D04-new-013 的步骤回退（S5297-8601）（补充：见「Continue 配置实录：非交互批量与多文件补丁（BLE GATT）」）。本页 S5297-8601 复算样例：0xF761（CRC16）、25 B 载荷、-57 dBm、4 s、1417/137 token、USD 0.000589，记录于 D04-new-013。

每条结论都对应 Continue 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D04-new-013）（补充：见「Continue 配置实录：非交互批量与多文件补丁（BLE GATT）」）。（记录 S5297-8601/3） 记录 D04-new-013 的下一步：按 `侧栏打开 Continue` 复跑并保存输出；若仍失败，把 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的… 写成最小反例。（记录 S5297-8601/4）

在 D04-new-013 的核查（编号 S5297-8601）中，平台与模型：VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI 兼容端点）。（D04-new-013）。面向 BLE GATT/GAP 连接与通知，权限与沙箱：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。（D04-new-013）；若偏差超阈值，按 D04-new-013 的步骤回退（S5297-8601）（补充：见「Continue 配置实录：非交互批量与多文件补丁（BLE GATT）」）。围绕 D04-new-013，官方来源：Continue 文档 https://docs.continue.dev/；核验日期 2026-12-16（D04-new-013）；该条对应记录编号 S5297-8601。示例值核对行（D04-new-013 / S5297-8601）：25 B、CRC16=0xF761、-57 dBm、退避 4 s、token 1417/137、费用 USD 0.000589。

D04-new-013 把「Continue 配置实录：非交互批量与多文件补丁（BLE GATT）」当作可验证工程：对象 Continue（BLE GATT/GAP 连接与通知场景），方法非交互批量与多文件补丁，预算口径种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589）。（记录 S5297-8601/5） 本页 D04-new-013 的种子算例（S5297-8601）：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（USD 0.000589）。本页算例/预算口径：种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5297-8601/6）

复核清单第 D04-new-013 项：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F（编号 S5297-8601）。面向 BLE GATT/GAP 连接与通知的交叉验证：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流，与 S5297-8601 对应的日志/抓包时间窗一并归档（D04-new-013）。记录 D04-new-013 的关键前提：典型故障现象：写特征返回 ATT 0x0D；对应 S5297-8601 的证据文件。

## 落地步骤要点（8 条）（D04-new-013）

1. **范围与完成定义。** 「Continue 配置实录：非交互批量与多文件补丁（BLE GATT）」的第一约束是边界：对象 Continue（BLE GATT/GAP 连接与通知场景），方法非交互批量与多文件补丁，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-013：对象 Continue（BLE GATT/GAP 连接与通知场景），方法非交互批量与多文件补丁，验收命令 `侧栏打开 Continue`。
2. **输入证据与上下文。** 把 Continue 文档的适用版本、章节与本地 `侧栏打开 Continue` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-13-noninteractive-multifile，来源锚点 Continue 文档，算例/预算种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589） 仅用于说明计算口径。核验口径 D04-new-013：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D04-new-013：先执行 `侧栏打开 Continue` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-013）：核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D04-new-013）：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的…；次级风险配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589） 记录。边界记录（D04-new-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-013）：下次重跑 `侧栏打开 Continue`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D04-new-013）

以下命令按 BLE GATT/GAP 连接与通知与非交互批量与多文件补丁的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-013）。

```bash
侧栏打开 Continue
Ctrl+L 加入选中代码到上下文
Ctrl+I 内联编辑
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
# 证据保存与校验：种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589）
sha256sum evidence_D04-new-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-013）

```json
{
  "tool": "Continue",
  "version": "2026-12 当前版本",
  "aspect": "非交互批量与多文件补丁",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。",
  "data_terms": "配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。",
  "limit": "支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度。"
}
```

## 证据与判定表（D04-new-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Continue 配置实录：非交互批量与多文件补丁…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「Continue 配置实录：非交互批量与多文件补丁…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「Continue 配置实录：非交互批量与多文件补丁…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「Continue 配置实录：非交互批量与多文件补丁…」核对：核验 Continue 官方价格/版本/许可/数据条款… | 是否满足「核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `侧栏打开 Continue` 输出/日志 | 通过 / 需复核（D04-new-013） |
| 检查维度 5 | 「Continue 配置实录：非交互批量与多文件补丁…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `侧栏打开 Continue` 输出/日志 | 通过 / 需复核（D04-new-013） |

## 预算、重试与时间口径（D04-new-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1417 token / 输出约 137 token | 按示例单价折算 USD 0.000589；种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 25 B，CRC16=0xF761 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D04-new-013）

- **误区 1：** 把「Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-013）。纠正：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub…（记录 D04-new-013）。
- **误区 2：** 未核对版本与来源就引用参数：Continue 文档的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D04-new-013）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D04-new-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点…，必须保留失败输出与 diff（D04-new-013）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5297 示例：帧长 25 B、CRC16=0xF761、RSSI -57 dBm、退避 4 s、输入约 1417 token/输出约 137 token（示例单价折算 USD 0.000589） 仅作口径说明，上板需仪器与环境记录（D04-new-013）。纠正：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的…（记录 D04-new-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-013）。纠正：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub…（记录 D04-new-013）。

## 验收核对表（D04-new-013）

- [ ] 核验 Continue 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-013）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-013）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-013）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-013）
- [ ] 命令可复制复跑并记录退出码（D04-new-013）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-013）
- [ ] 已保存 `侧栏打开 Continue` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-013）
- [ ] 已核对 Continue 文档的适用版本/章节并标注来源（D04-new-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-013）

## 相关页面（D04-new-013）

- 配套深化页：[r05-deepen-013-tool-13-noninteractive-multifile-weaknet-stress.md](r05-deepen-013-tool-13-noninteractive-multifile-weaknet-stress.md)
- 同模块关联：[r05-011-tool-11-config-rule.md](r05-011-tool-11-config-rule.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 引用来源与核验（D04-new-013）

以下来源用于「Continue 配置实录：非交互批量与多文件补丁（BLE…」 口径核对（记录 D04-new-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-013）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-013）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-013）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-013）

---

**上一篇**：[权限审批与网络沙箱手册：Aider × GNSS/NFC/ESP-NOW 外设联调](./r05-012-tool-12-permission-sandbox.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁](./r05-014-tool-14-hooks-gates.md)
