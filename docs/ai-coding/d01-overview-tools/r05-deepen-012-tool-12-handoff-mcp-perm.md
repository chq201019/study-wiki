---
title: "深化：Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕 Aider 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 GNSS/NFC/ESP-NOW 外设联调调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-012-tool-12-handoff.md"
fact_card: true
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aider 仓库 · https://github.com/Aider-AI/aider · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP 工具权限与数据外发

「深化：Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「Aider（GNSS/NFC/ESP-NOW 外设联调场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-012）。本页按 MCP 工具权限与数据外发组织：验收命令为 `pipx install aider-chat`，通过标准为「核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795）。

## 工程锚点表：深化：Aider 在 Wi-Fi/BLE…（D01-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Aider（GNSS/NFC/ESP-NOW 外设联调场景） · 记录 D01-deepen-012 |
| 主题焦点 | MCP 工具权限与数据外发：围绕 Aider 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 GNSS/NFC/ESP-NOW 外设联调调试 · 记录 D01-deepen-012 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D01-deepen-012 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D01-deepen-012 |
| 主验证命令 | `pipx install aider-chat` · 记录 D01-deepen-012 |
| 验收指标 | 核验 Aider 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-012 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D01-deepen-012 |

## 关键字段与命令速查表：深化：Aider 在 Wi-Fi/BLE…（D01-deepen-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D01-deepen-012） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-012 的版本、链接与复查周期 |

## 本页事实清单（D01-deepen-012）

- **事实 1：** 工具身份：Aider 属于终端结对编程 CLI，厂商 Aider，适用版本 2026-12 当前版本（D01-deepen-012）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic/Gemini/本地模型，按 provider 每百万…（D01-deepen-012）
- **事实 3：** 许可事实：Apache-2.0 开源（Aider-AI/aider 仓库为准）。（D01-deepen-012）
- **事实 4：** 数据条款：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。（D01-deepen-012）
- **事实 5：** 上下文限制：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens 与自动摘要控制。（D01-deepen-012）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Python 环境）；任意终端；与 git 深度集成，每次修改自动形成提交。（D01-deepen-012）
- **事实 7：** 命令示例：`pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；/ask 只问答不改文件…`（D01-deepen-012）
- **事实 8：** 权限与沙箱：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。（D01-deepen-012）
- **事实 9：** 补充能力与网络调试映射：--read-only 只读文件、--watch-files 监听、/lint 与 --auto-test 在提交前跑测试；配置存于 .aider.conf.yml 与…；本页角度 MCP 工具权限与数据外发，场景 GNSS/NFC/ESP-NOW 外设联调（D01-deepen-012）
- **事实 10：** 官方来源：Aider 文档 https://aider.chat/docs/；核验日期 2026-12-16（D01-deepen-012）

## 场景拆解与工程边界：深化：Aider 在 Wi-Fi/BLE…（D01-deepen-012）

本页 D01-deepen-012 的讨论边界限定在 Aider（GNSS/NFC/ESP-NOW 外设联调场景）：不做无关 refactor，只围绕 MCP 工具权限与数据外发收集可验证证据，种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795）。（记录 S2186-8719/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Aider 文档的版本与访问日期。（记录 S2186-8719/2）

把以下内容写入 D01-deepen-012 的复现记录：典型故障现象：NFC 手机读不到标签（S2186-8719）。复核 D01-deepen-012 时逐字确认：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A（S2186-8719）。现场记录要点：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…；填写时附上 D01-deepen-012 与编号 S2186-8719。

从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线；D01-deepen-012 的复跑结果记入 S2186-8719。从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，把工具默认权限当最小授权，未审查外发与记录；D01-deepen-012 的复跑结果记入 S2186-8719。示例值核对行（D01-deepen-012 / S2186-8719）：34 B、CRC16=0x216A、-81 dBm、退避 2 s、token 1106/386、费用 USD 0.000795（补充：见「深化：Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP 工具权限与数据外发」）。

每条结论都对应 Aider 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D01-deepen-012）（补充：见「深化：Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP 工具权限与数据外发」）。（记录 S2186-8719/3） 完成后把本页 D01-deepen-012 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2186-8719/4）

在 D01-deepen-012 的核查（编号 S2186-8719）中，规则文件/配置与当前版本字段一致。从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，抓包/日志输出脱敏且不含 token 或密码；D01-deepen-012 的复跑结果记入 S2186-8719。在 D01-deepen-012 的核查（编号 S2186-8719）中，按最小权限配置规则/沙箱并测试越界。示例值核对行（D01-deepen-012 / S2186-8719）：34 B、CRC16=0x216A、-81 dBm、退避 2 s、token 1106/386、费用 USD 0.000795（补充：见「深化：Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP 工具权限与数据外发」）。

页面 D01-deepen-012 面向需要交付结果的读者：核心是 Aider（GNSS/NFC/ESP-NOW 外设联调场景） 的 MCP 工具权限与数据外发，参数按 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 核对，种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795）。（记录 S2186-8719/5） 对 D01-deepen-012 的预算口径（S2186-8719）：输入 1106 token、输出 386 token、折算 USD 0.000795；伴随 0x216A/34 B/-81 dBm/2 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP 工具权限与数据外发」）。（记录 S2186-8719/6）

复核清单第 D01-deepen-012 项：工具身份：Aider 属于终端结对编程 CLI，厂商 Aider，适用版本 2026-12 当前版本（D01-deepen-012）（编号 S2186-8719）。从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，许可事实：Apache-2.0 开源（Aider-AI/aider 仓库为准）。（D01-deepen-012）；D01-deepen-012 的复跑结果记入 S2186-8719。本页证据要求写明：上下文限制：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens 与自动摘要控制。（D01-deepen-012），并据此记录 S2186-8719。

## 关键结论与口径（8 条）（D01-deepen-012）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `pipx install aider-chat` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-deepen-012：对象 Aider（GNSS/NFC/ESP-NOW 外设联调场景），方法 MCP 工具权限与数据外发，验收命令 `pipx install aider-chat`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-12-handoff-mcp-perm，来源锚点 Aider 文档，算例/预算种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795）。
3. **事实参数与口径。** 引用官方来源 Aider 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D01-deepen-012：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-deepen-012：先执行 `pipx install aider-chat` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-deepen-012）：核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-deepen-012）：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…；次级风险本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795） 记录。边界记录（D01-deepen-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-deepen-012）：下次重跑 `pipx install aider-chat`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-deepen-012）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-012）（补充：见「深化：Aider 在 Wi-Fi/BLE/MQTT 项目中的团队交接与知识沉淀要点——MCP 工具权限与数据外发」）。

```bash
pipx install aider-chat
aider --model anthropic/claude-sonnet-4
/add file.py
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
i2cdetect -y 1
# 证据保存与校验：种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795）
sha256sum evidence_D01-deepen-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-012）

```json
{
  "tool": "Aider",
  "version": "2026-12 当前版本",
  "aspect": "MCP 工具权限与数据外发",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持…",
  "data_terms": "本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。",
  "limit": "以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens…"
}
```

## 核对、判定与证据矩阵（D01-deepen-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Aider 在 Wi-Fi/BLE/MQTT…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：Aider 在 Wi-Fi/BLE/MQTT…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：Aider 在 Wi-Fi/BLE/MQTT…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：Aider 在 Wi-Fi/BLE/MQTT…」核对：核验 Aider 官方价格/版本/许可/数据条款… | 是否满足「核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `pipx install aider-chat` 输出/日志 | 通过 / 需复核（D01-deepen-012） |
| 检查维度 5 | 「深化：Aider 在 Wi-Fi/BLE/MQTT…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `pipx install aider-chat` 输出/日志 | 通过 / 需复核（D01-deepen-012） |

## 时间窗口与预算（D01-deepen-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1106 token / 输出约 386 token | 按示例单价折算 USD 0.000795；种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -81 dBm，帧长 34 B，CRC16=0x216A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D01-deepen-012）

- **误区 1：** 把「默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-012）。纠正：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。（记录 D01-deepen-012）。
- **误区 2：** 未核对版本与来源就引用参数：Aider 文档的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D01-deepen-012）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D01-deepen-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由…，必须保留失败输出与 diff（D01-deepen-012）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2186 示例：帧长 34 B、CRC16=0x216A、RSSI -81 dBm、退避 2 s、输入约 1106 token/输出约 386 token（示例单价折算 USD 0.000795） 仅作口径说明，上板需仪器与环境记录（D01-deepen-012）。纠正：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…（记录 D01-deepen-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-012）。纠正：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。（记录 D01-deepen-012）。

## 验收检查清单（D01-deepen-012）

- [ ] 核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-012）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-012）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-012）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-012）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-012）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-012）
- [ ] 已保存 `pipx install aider-chat` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-012）
- [ ] 已核对 Aider 文档的适用版本/章节并标注来源（D01-deepen-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-012）

## 相关页面（D01-deepen-012）

- 基础页：[r05-012-tool-12-handoff.md](r05-012-tool-12-handoff.md)
- 同模块关联：[r05-deepen-026-tool-26-capture-perm-team-seat.md](r05-deepen-026-tool-26-capture-perm-team-seat.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-deepen-012）

以下来源用于「深化：Aider 在 Wi-Fi/BLE/MQTT 项目中的…」 口径核对（记录 D01-deepen-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-012）
- Aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-012）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-012）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-012）

---

**上一篇**：[Kilo Code 选型速查：自动化脚本与批处理与协议调试工作流——抓包/串口命令审批与沙](./r05-deepen-011-tool-11-automation-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Continue 事实卡：网络出口、代理与离线回退的价格、许可、权限与限制——模型路由、上](./r05-deepen-013-tool-13-egress-offline-routing-context.md)
