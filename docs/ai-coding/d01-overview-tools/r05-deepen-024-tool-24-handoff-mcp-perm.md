---
title: "深化：面向联网固件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 团队交接与知识沉淀核对——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 GNSS/NFC/ESP-NOW 外设联调调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-024-tool-24-handoff.md"
fact_card: true
sources:
  - "avante.nvim · https://github.com/yetone/avante.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CodeCompanion.nvim · https://github.com/olimorris/codecompanion.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向联网固件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 团队交接与知识沉淀核对——MCP 工具权限与数据外发

「深化：面向联网固件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 团队交接与知识沉淀核对——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC…」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-024）。本页按 MCP 工具权限与数据外发组织：验收命令为 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`，通过标准为「核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可…」，核验日期 2026-12-16；算例口径种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969）。

## 对象、参数与验收锚点：深化：面向联网固件团队的 Neovim…（D01-deepen-024）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC… · 记录 D01-deepen-024 |
| 主题焦点 | MCP 工具权限与数据外发：围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 GNSS/NFC… · 记录 D01-deepen-024 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D01-deepen-024 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D01-deepen-024 |
| 主验证命令 | `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` · 记录 D01-deepen-024 |
| 验收指标 | 核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可… · 记录 D01-deepen-024 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D01-deepen-024 |

## 寄存器与命令速查：深化：面向联网固件团队的 Neovim AI…（D01-deepen-024）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D01-deepen-024） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-024 的版本、链接与复查周期 |

## 事实与参数记录（D01-deepen-024）

- **事实 1：** 工具身份：Neovim AI 插件（avante.nvim / CodeCompanion） 属于Neovim 编辑器的 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前稳定提交（D01-deepen-024）
- **事实 2：** 计费事实：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。（D01-deepen-024）
- **事实 3：** 许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅。（D01-deepen-024）
- **事实 4：** 数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。（D01-deepen-024）
- **事实 5：** 上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒。（D01-deepen-024）
- **事实 6：** 平台与模型：Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider。（D01-deepen-024）
- **事实 7：** 命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D01-deepen-024）
- **事实 8：** 权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。（D01-deepen-024）
- **事实 9：** 补充能力与网络调试映射：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理。；本页角度 MCP 工具权限与数据外发，场景 GNSS/NFC/ESP-NOW 外设联调（D01-deepen-024）
- **事实 10：** 官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D01-deepen-024）

## 场景拆解与工程边界：深化：面向联网固件团队的 Neovim…（D01-deepen-024）

阅读「深化：面向联网固件团队的 Neovim AI 插件（avante.nvim /…」（D01-deepen-024）前先确认 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，再按 MCP 工具权限与数据外发收集证据并运行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`。（记录 S3350-2532/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S3350-2532/2）

复核清单第 D01-deepen-024 项：许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅。（D01-deepen-024）（编号 S3350-2532）。在 D01-deepen-024 的核查（编号 S3350-2532）中，上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒。（D01-deepen-024）。检查 D01-deepen-024 时不要漏掉：命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D01-deepen-024）；把它对应到编号 S3350-2532 的命令输出。

面向 GNSS/NFC/ESP-NOW 外设联调的交叉验证：权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。（D01-deepen-024），与 S3350-2532 对应的日志/抓包时间窗一并归档（D01-deepen-024）。把上述事实落到 GNSS/NFC/ESP-NOW 外设联调场景：官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D01-deepen-024），最终以 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 输出复核（D01-deepen-024 / S3350-2532）。对 D01-deepen-024 的预算口径（S3350-2532）：输入 870 token、输出 590 token、折算 USD 0.000969；伴随 0x7236/118 B/-90 dBm/1 s 的复算参数。

操作时先读 avante.nvim 的版本与章节，再对照本地 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 输出；若结果不符，回到 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 检查配置差异。（记录 S3350-2532/3） 记录 D01-deepen-024 的下一步：按 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 复跑并保存输出；若仍失败，把编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。写成最小反例。（记录 S3350-2532/4）

检查 D01-deepen-024 时不要漏掉：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t；把它对应到编号 S3350-2532 的命令输出。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端；在 D01-deepen-024 中以 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 复验并登记 S3350-2532。把以下内容写入 D01-deepen-024 的复现记录：典型故障现象：NMEA 校验和错误被丢弃（S3350-2532）。记录 D01-deepen-024/S3350-2532 的示例参数：118 B 帧、0x7236 校验、-90 dBm、1 s 退避、870/590 token（USD 0.000969）。

页面 D01-deepen-024 以 Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC… 为中心，不做范围外改动；主线 MCP 工具权限与数据外发，种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969）。（记录 S3350-2532/5） 编号 S3350-2532（D01-deepen-024）的算例条件：CRC16=0x7236，帧长 118 B，信号 -90 dBm，重试退避 1 s，预算 870+590 token（USD 0.000969）。完成后把本页 D01-deepen-024 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S3350-2532/6）

现场记录要点：日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47；填写时附上 D01-deepen-024 与编号 S3350-2532。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，日志样例：E (900) nmea: checksum mismatch got=0x2A expected=0x47；在 D01-deepen-024 中以 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 复验并登记 S3350-2532。记录 D01-deepen-024 的关键前提：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型；对应 S3350-2532 的证据文件。

## 核心操作要点（8 条）（D01-deepen-024）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-deepen-024：对象 Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC…，方法 MCP 工具权限与数据外发，验收命令 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`。
2. **输入证据与上下文。** 把 avante.nvim 的适用版本、章节与本地 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-24-handoff-mcp-perm，来源锚点 avante.nvim，算例/预算种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969） 仅用于说明计算口径。核验口径 D01-deepen-024：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-deepen-024：先执行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-deepen-024）：核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可…；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-deepen-024）：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；次级风险插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969） 记录。边界记录（D01-deepen-024）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-deepen-024）：下次重跑 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`，更新来源日期与遗留项清单。

## 可执行示例与模板（D01-deepen-024）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-024）（补充：见「深化：面向联网固件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 团队交接与知识沉淀核对——MCP 工具权限与数据外发」）。

```bash
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
CodeCompanion：:CodeCompanionChat、:CodeCompanionActions
配置用 init.lua。
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
i2cdetect -y 1
# 证据保存与校验：种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969）
sha256sum evidence_D01-deepen-024.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-024）

```json
{
  "tool": "Neovim AI 插件（avante.nvim / CodeCompanion）",
  "version": "2026-12 社区当前稳定提交",
  "aspect": "MCP 工具权限与数据外发",
  "price_reviewed_at": "2026-12-16",
  "permission": "编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。",
  "data_terms": "插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。",
  "limit": "上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒。"
}
```

## 记录与判定表（D01-deepen-024）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向联网固件团队的 Neovim AI 插件…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：面向联网固件团队的 Neovim AI 插件…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：面向联网固件团队的 Neovim AI 插件…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：面向联网固件团队的 Neovim AI 插件…」核对：核验 Neovim AI 插件（avante.nvim /… | 是否满足「核验 Neovim AI 插件（avante.nvim / CodeCompanion… | 命令 `avante.nvim：:AvanteAsk、:AvanteChat… | 通过 / 需复核（D01-deepen-024） |
| 检查维度 5 | 「深化：面向联网固件团队的 Neovim AI 插件…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `avante.nvim：:AvanteAsk、:AvanteChat… | 通过 / 需复核（D01-deepen-024） |

## 资源与成本口径（D01-deepen-024）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 870 token / 输出约 590 token | 按示例单价折算 USD 0.000969；种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -90 dBm，帧长 118 B，CRC16=0x7236 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-024 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D01-deepen-024）

- **误区 1：** 把「编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-024）。纠正：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。（记录 D01-deepen-024）。
- **误区 2：** 未核对版本与来源就引用参数：avante.nvim 的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D01-deepen-024）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D01-deepen-024）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖插件将请求发往用户配置的 provider；Neovim 本身不做云端存储…，必须保留失败输出与 diff（D01-deepen-024）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-024）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3350 示例：帧长 118 B、CRC16=0x7236、RSSI -90 dBm、退避 1 s、输入约 870 token/输出约 590 token（示例单价折算 USD 0.000969） 仅作口径说明，上板需仪器与环境记录（D01-deepen-024）。纠正：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。（记录 D01-deepen-024）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-024）。纠正：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。（记录 D01-deepen-024）。

## 核对清单（D01-deepen-024）

- [ ] 核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-024）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-024）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-024）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-024）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-024）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-024）
- [ ] 已保存 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-024）
- [ ] 已核对 avante.nvim 的适用版本/章节并标注来源（D01-deepen-024）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-024）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-024）

## 参考与互链（D01-deepen-024）

- 基础页：[r05-024-tool-24-handoff.md](r05-024-tool-24-handoff.md)
- 同模块关联：[r05-deepen-011-tool-11-automation-capture-perm.md](r05-deepen-011-tool-11-automation-capture-perm.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-deepen-024）

以下来源用于「深化：面向联网固件团队的 Neovim AI 插件…」 口径核对（记录 D01-deepen-024），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-024）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-024）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-024）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-024）

---

**上一篇**：[Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱](./r05-deepen-023-tool-23-automation-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退](./r05-deepen-025-tool-25-egress-offline-routing-context.md)
