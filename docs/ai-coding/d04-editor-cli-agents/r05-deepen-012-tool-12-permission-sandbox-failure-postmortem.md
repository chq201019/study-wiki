---
title: "深化：权限审批与网络沙箱手册：Aider × GNSS/NFC/ESP-NOW 外设联调——失败案例复盘"
description: "失败案例复盘：围绕「权限审批与网络沙箱手册：Aider × GNSS/NFC/ESP-NOW 外设联调」补充 GNSS/NFC/ESP-NOW 外设联调失败回退、跨工具同任务差异与团队策略审计（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r05-012-tool-12-permission-sandbox.md"
fact_card: true
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aider 仓库 · https://github.com/Aider-AI/aider · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与网络沙箱手册：Aider × GNSS/NFC/ESP-NOW 外设联调——失败案例复盘

「深化：权限审批与网络沙箱手册：Aider × GNSS/NFC/ESP-NOW 外设联调——失败案例复盘」不假设读者已记住手册细节，因此把对象「Aider（GNSS/NFC/ESP-NOW 外设联调场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-deepen-012）。本页按失败案例复盘组织：验收命令为 `pipx install aider-chat`，通过标准为「核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104）。

## 对象、参数与验收锚点：深化：权限审批与网络沙箱手册：Aider…（D04-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Aider（GNSS/NFC/ESP-NOW 外设联调场景） · 记录 D04-deepen-012 |
| 主题焦点 | 失败案例复盘：围绕「权限审批与网络沙箱手册：Aider × GNSS/NFC/ESP-NOW 外设联调」补充 GNSS/NFC/ESP-NOW 外设联调失败回退、跨工具同任务差异与团队策略审计 · 记录 D04-deepen-012 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D04-deepen-012 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D04-deepen-012 |
| 主验证命令 | `pipx install aider-chat` · 记录 D04-deepen-012 |
| 验收指标 | 核验 Aider 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-deepen-012 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D04-deepen-012 |

## 协议参数与错误码速查：深化：权限审批与网络沙箱手册：Aider ×…（D04-deepen-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D04-deepen-012） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-deepen-012 的版本、链接与复查周期 |

## 10 条具体事实（D04-deepen-012）

- **事实 1：** 工具身份：Aider 属于终端结对编程 CLI，厂商 Aider，适用版本 2026-12 当前版本（D04-deepen-012）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic/Gemini/本地模型，按 provider 每百万…（D04-deepen-012）
- **事实 3：** 许可事实：Apache-2.0 开源（Aider-AI/aider 仓库为准）。（D04-deepen-012）
- **事实 4：** 数据条款：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。（D04-deepen-012）
- **事实 5：** 上下文限制：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens 与自动摘要控制。（D04-deepen-012）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Python 环境）；任意终端；与 git 深度集成，每次修改自动形成提交。（D04-deepen-012）
- **事实 7：** 命令示例：`pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；/ask 只问答不改文件…`（D04-deepen-012）
- **事实 8：** 权限与沙箱：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。（D04-deepen-012）
- **事实 9：** 补充能力与网络调试映射：--read-only 只读文件、--watch-files 监听、/lint 与 --auto-test 在提交前跑测试；配置存于 .aider.conf.yml 与…；本页角度失败案例复盘，场景 GNSS/NFC/ESP-NOW 外设联调（D04-deepen-012）
- **事实 10：** 官方来源：Aider 文档 https://aider.chat/docs/；核验日期 2026-12-16（D04-deepen-012）

## 场景拆解与适用边界：深化：权限审批与网络沙箱手册：Aider…（D04-deepen-012）

「深化：权限审批与网络沙箱手册：Aider × GNSS/NFC/ESP-NOW 外设联调——失败案例复盘」是 D04-deepen-012 的核心记录：对象 Aider（GNSS/NFC/ESP-NOW 外设联调场景），方法失败案例复盘，所有数值均标注来源/测试条件，种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104）。（记录 S5213-7286/1） 若日志或抓包与预期不符，先复核 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 与版本信息，再调整假设（D04-deepen-012）。（记录 S5213-7286/2）

工作底稿里应保留这一条：平台与模型：macOS、Linux、Windows（Python 环境）；任意终端；与 git 深度集成，每次修改自动形成提交。（D04-deepen-012）（D04-deepen-012 / S5213-7286）。将权限与沙箱：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。（D04-deepen-012） 列为 D04-deepen-012 的必填证据（编号 S5213-7286）。现场记录要点：官方来源：Aider 文档 https://aider.chat/docs/；核验日期 2026-12-16（D04-deepen-012）；填写时附上 D04-deepen-012 与编号 S5213-7286。

针对失败案例复盘的落地：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道；把 D04-deepen-012 的判定结果写入 S5213-7286。面向 GNSS/NFC/ESP-NOW 外设联调，GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现；若偏差超阈值，按 D04-deepen-012 的步骤回退（S5213-7286）。本页 D04-deepen-012 的种子算例（S5213-7286）：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（USD 0.00104）。

如果 Aider 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S5213-7286/3） 记录 D04-deepen-012 的下一步：按 `pipx install aider-chat` 复跑并保存输出；若仍失败，把默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always… 写成最小反例。（记录 S5213-7286/4）

复核清单第 D04-deepen-012 项：典型故障现象：GNSS 无定位/坐标跳变（编号 S5213-7286）。从风险控制角度，典型故障现象：NFC 手机读不到标签；在 D04-deepen-012 中把它写成失败注入或回归用例（S5213-7286）。现场核对项（D04-deepen-012）：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A，同时保留 S5213-7286 的原始输出。编号 S5213-7286（D04-deepen-012）的算例条件：CRC16=0x094D，帧长 61 B，信号 -83 dBm，重试退避 8 s，预算 1333+533 token（USD 0.00104）。

页面 D04-deepen-012 面向需要交付结果的读者：核心是 Aider（GNSS/NFC/ESP-NOW 外设联调场景） 的失败案例复盘，参数按 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 核对，种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104）。（记录 S5213-7286/5） 本页 D04-deepen-012 的种子算例（S5213-7286）：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（USD 0.00104）。最终交付包含：证据包、命令记录、种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104） 的预算说明、风险清单与验收签字。（记录 S5213-7286/6）

检查 D04-deepen-012 时不要漏掉：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…；把它对应到编号 S5213-7286 的命令输出。面向 GNSS/NFC/ESP-NOW 外设联调的交叉验证：GNSS 天线无源/有源馈电不匹配或室内遮挡，与 S5213-7286 对应的日志/抓包时间窗一并归档（D04-deepen-012）。对 D04-deepen-012 的验收而言，核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）；核对通过后登记 S5213-7286。

## 交付要点（8 条）（D04-deepen-012）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `pipx install aider-chat` 的退出码/摘要，再决定是否修改配置或代码。记录 D04-deepen-012：对象 Aider（GNSS/NFC/ESP-NOW 外设联调场景），方法失败案例复盘，验收命令 `pipx install aider-chat`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-12-permission-sandbox-failure-postmortem，来源锚点 Aider 文档，算例/预算种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104） 仅用于说明计算口径。核验口径 D04-deepen-012：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-deepen-012：先执行 `pipx install aider-chat` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-deepen-012）：核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…；次级风险：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。两者都应写成反例/失败注入并加入回归集。反例记录（D04-deepen-012）：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…；次级风险本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D04-deepen-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `pipx install aider-chat` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D04-deepen-012）：下次重跑 `pipx install aider-chat`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D04-deepen-012）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D04-deepen-012）。

```bash
pipx install aider-chat
aider --model anthropic/claude-sonnet-4
/add file.py
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
i2cdetect -y 1
# 证据保存与校验：种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104）
sha256sum evidence_D04-deepen-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-deepen-012）

```json
{
  "tool": "Aider",
  "version": "2026-12 当前版本",
  "aspect": "权限审批与网络沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持…",
  "data_terms": "本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。",
  "limit": "以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens…"
}
```

## 检查维度对照（D04-deepen-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：权限审批与网络沙箱手册：Aider ×…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：权限审批与网络沙箱手册：Aider ×…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：权限审批与网络沙箱手册：Aider ×…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：权限审批与网络沙箱手册：Aider ×…」核对：核验 Aider 官方价格/版本/许可/数据条款… | 是否满足「核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `pipx install aider-chat` 输出/日志 | 通过 / 需复核（D04-deepen-012） |
| 检查维度 5 | 「深化：权限审批与网络沙箱手册：Aider ×…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `pipx install aider-chat` 输出/日志 | 通过 / 需复核（D04-deepen-012） |

## token/重试预算表（D04-deepen-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1333 token / 输出约 533 token | 按示例单价折算 USD 0.00104；种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -83 dBm，帧长 61 B，CRC16=0x094D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-deepen-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D04-deepen-012）

- **误区 1：** 把「默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-deepen-012）。纠正：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。（记录 D04-deepen-012）。
- **误区 2：** 未核对版本与来源就引用参数：Aider 文档的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D04-deepen-012）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D04-deepen-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由…，必须保留失败输出与 diff（D04-deepen-012）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-deepen-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5213 示例：帧长 61 B、CRC16=0x094D、RSSI -83 dBm、退避 8 s、输入约 1333 token/输出约 533 token（示例单价折算 USD 0.00104） 仅作口径说明，上板需仪器与环境记录（D04-deepen-012）。纠正：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…（记录 D04-deepen-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-deepen-012）。纠正：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。（记录 D04-deepen-012）。

## 放行检查（D04-deepen-012）

- [ ] 核验 Aider 官方价格/版本/许可/数据条款（2026-12-16）（D04-deepen-012）
- [ ] 规则文件/配置与当前版本字段一致（D04-deepen-012）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-deepen-012）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-deepen-012）
- [ ] 命令可复制复跑并记录退出码（D04-deepen-012）
- [ ] 团队席位/预算/退出迁移有记录（D04-deepen-012）
- [ ] 已保存 `pipx install aider-chat` 的原始输出、退出码与版本/日期（2026-12-16）（D04-deepen-012）
- [ ] 已核对 Aider 文档的适用版本/章节并标注来源（D04-deepen-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-deepen-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-deepen-012）

## 延伸阅读（D04-deepen-012）

- 基础页：[r05-012-tool-12-permission-sandbox.md](r05-012-tool-12-permission-sandbox.md)
- 同模块关联：[r05-deepen-007-tool-07-permission-sandbox-routing-context.md](r05-deepen-007-tool-07-permission-sandbox-routing-context.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与访问日期（D04-deepen-012）

以下来源用于「深化：权限审批与网络沙箱手册：Aider × GNSS/NFC…」 口径核对（记录 D04-deepen-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）
- Aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）

---

**上一篇**：[Kilo Code 配置与规则文件：串口 AT 模组与 UART 日志排错项目落地——跨工](./r05-deepen-011-tool-11-config-rule-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Continue 配置实录：非交互批量与多文件补丁（BLE GATT）——弱网与并发压测](./r05-deepen-013-tool-13-noninteractive-multifile-weaknet-stress.md)
