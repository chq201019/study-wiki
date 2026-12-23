---
title: "Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地"
description: "围绕 Claude Code 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合 BLE GATT/GAP 连接与通知调试给出命令、权限边界…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地

「Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地」不假设读者已记住手册细节，因此把对象「Claude Code（BLE GATT/GAP 连接与通知场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-001）。本页按配置与规则文件组织：验收命令为 `claude --version`，通过标准为「核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991）。

## 场景事实卡：Claude Code 配置与规则文件…（D04-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（BLE GATT/GAP 连接与通知场景） · 记录 D04-new-001 |
| 主题焦点 | 围绕 Claude Code 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合 BLE GATT… · 记录 D04-new-001 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D04-new-001 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D04-new-001 |
| 主验证命令 | `claude --version` · 记录 D04-new-001 |
| 验收指标 | 核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-001 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D04-new-001 |

## 协议字段与现象速查：Claude Code 配置与规则文件…（D04-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D04-new-001） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-001 的版本、链接与复查周期 |

## 数据与来源事实（D04-new-001）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D04-new-001）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token 分别计费…（D04-new-001）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源。（D04-new-001）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。（D04-new-001）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。（D04-new-001）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D04-new-001）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact 压缩上下文。`（D04-new-001）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D04-new-001）
- **事实 9：** 补充能力与网络调试映射：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；本页角度配置与规则文件，场景 BLE GATT/GAP 连接与通知（D04-new-001）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D04-new-001）

## 场景说明与限制条件：Claude Code 配置与规则文件…（D04-new-001）

「Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地」是 D04-new-001 的核心记录：对象 Claude Code（BLE GATT/GAP 连接与通知场景），方法配置与规则文件，所有数值均标注来源/测试条件，种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991）。（记录 S4133-3987/1） 执行顺序采用单变量：先记录基线 `claude --version`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S4133-3987/2）

记录 D04-new-001 的关键前提：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；对应 S4133-3987 的证据文件。现场记录要点：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；填写时附上 D04-new-001 与编号 S4133-3987。现场核对项（D04-new-001）：典型故障现象：连接后约 30 s 断开，同时保留 S4133-3987 的原始输出。

针对配置与规则文件的落地：典型故障现象：写特征返回 ATT 0x0D；把 D04-new-001 的判定结果写入 S4133-3987。面向 BLE GATT/GAP 连接与通知的交叉验证：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms，与 S4133-3987 对应的日志/抓包时间窗一并归档（D04-new-001）。记录 D04-new-001/S4133-3987 的示例参数：61 B 帧、0xA695 校验、-48 dBm、8 s 退避、1653/413 token（USD 0.000991）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Claude Code 文档的版本与访问日期（补充：见「Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地」）。（记录 S4133-3987/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D04-new-001 记录不得只留结论。（记录 S4133-3987/4）

对 D04-new-001 的验收而言，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；核对通过后登记 S4133-3987。针对配置与规则文件的落地：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms…；把 D04-new-001 的判定结果写入 S4133-3987。记录 D04-new-001 的关键前提：把工具默认权限当最小授权，未审查外发与记录；对应 S4133-3987 的证据文件。本页 S4133-3987 复算样例：0xA695（CRC16）、61 B 载荷、-48 dBm、8 s、1653/413 token、USD 0.000991，记录于 D04-new-001。

页面 D04-new-001 面向需要交付结果的读者：核心是 Claude Code（BLE GATT/GAP 连接与通知场景） 的配置与规则文件，参数按 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节核对，种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991）。（记录 S4133-3987/5） 本页 D04-new-001 的种子算例（S4133-3987）：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（USD 0.000991）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 BLE GATT/GAP 连接与通知故障先读本页清单避免重复踩坑（补充：见「Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地」）。（记录 S4133-3987/6）

工作底稿里应保留这一条：规则文件/配置与当前版本字段一致（D04-new-001 / S4133-3987）（补充：见「Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地」）。另一条可核验信息：抓包/日志输出脱敏且不含 token 或密码；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D04-new-001 / S4133-3987）。把以下内容写入 D04-new-001 的复现记录：按最小权限配置规则/沙箱并测试越界（S4133-3987）。

## 核心操作要点（8 条）（D04-new-001）

1. **范围与完成定义。** 「Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地」的第一约束是边界：对象 Claude Code（BLE GATT/GAP 连接与通知场景），方法配置与规则文件，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-001：对象 Claude Code（BLE GATT/GAP 连接与通知场景），方法配置与规则文件，验收命令 `claude --version`。
2. **输入证据与上下文。** 把 Claude Code 文档的适用版本、章节与本地 `claude --version` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-01-config-rule，来源锚点 Claude Code 文档，算例/预算种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991） 仅用于说明计算口径。核验口径 D04-new-001：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-new-001：先执行 `claude --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `claude --version` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D04-new-001）：核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；次级风险：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial…。两者都应写成反例/失败注入并加入回归集。反例记录（D04-new-001）：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；次级风险订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D04-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D04-new-001）：下次重跑 `claude --version`，更新来源日期与遗留项清单。

## 可执行示例与模板（D04-new-001）

以下命令按 BLE GATT/GAP 连接与通知与配置与规则文件的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-001）（补充：见「Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地」）。

```bash
claude --version
claude -p "任务"
claude --permission-mode plan
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
# 证据保存与校验：种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991）
sha256sum evidence_D04-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-001）

```json
{
  "tool": "Claude Code",
  "version": "2026-12 当前稳定 CLI 与模型系列",
  "aspect": "配置与规则文件",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则…",
  "data_terms": "订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA…",
  "limit": "上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。"
}
```

## 风险与证据矩阵（D04-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Claude Code 配置与规则文件：BLE…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「Claude Code 配置与规则文件：BLE…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「Claude Code 配置与规则文件：BLE…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「Claude Code 配置与规则文件：BLE…」核对：核验 Claude Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `claude --version` 输出/日志 | 通过 / 需复核（D04-new-001） |
| 检查维度 5 | 「Claude Code 配置与规则文件：BLE…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `claude --version` 输出/日志 | 通过 / 需复核（D04-new-001） |

## 预算与权限边界表（D04-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1653 token / 输出约 413 token | 按示例单价折算 USD 0.000991；种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 61 B，CRC16=0xA695 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D04-new-001）

- **误区 1：** 把「默认逐次询问工具调用；--permission-mode plan 只读规划…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-001）。纠正：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms…（记录 D04-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：Claude Code 文档的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D04-new-001）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D04-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖订阅与 API 的留存/训练规则依 Anthropic Privacy…，必须保留失败输出与 diff（D04-new-001）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4133 示例：帧长 61 B、CRC16=0xA695、RSSI -48 dBm、退避 8 s、输入约 1653 token/输出约 413 token（示例单价折算 USD 0.000991） 仅作口径说明，上板需仪器与环境记录（D04-new-001）。纠正：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…（记录 D04-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-001）。纠正：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms…（记录 D04-new-001）。

## 签字前检查（D04-new-001）

- [ ] 核验 Claude Code 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-001）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-001）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-001）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-001）
- [ ] 命令可复制复跑并记录退出码（D04-new-001）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-001）
- [ ] 已保存 `claude --version` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-001）
- [ ] 已核对 Claude Code 文档的适用版本/章节并标注来源（D04-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-001）

## 相关页面（D04-new-001）

- 配套深化页：[r05-deepen-001-tool-01-config-rule-weaknet-stress.md](r05-deepen-001-tool-01-config-rule-weaknet-stress.md)
- 同模块关联：[r05-024-tool-24-hooks-gates.md](r05-024-tool-24-hooks-gates.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与访问日期（D04-new-001）

以下来源用于「Claude Code 配置与规则文件：BLE GATT/GAP…」 口径核对（记录 D04-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）

---

**上一篇**：[JetBrains Junie 配置实录：非交互批量与多文件补丁实战（Buck 电源树）](./r04-deepen-103-tool-21-noninteractive-multifile-hooks-fault.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Mat](./r05-002-tool-02-permission-sandbox.md)
