---
title: "在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的Hooks 门禁与失败阻断"
description: "围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的Hooks 门禁与失败阻断：在提交/保存/工具调用前后挂接 hooks，拦截密钥泄露、抓包明文凭据、未脱敏日志与越界文件，结合 GNSS/NFC/ESP-NOW…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "avante.nvim · https://github.com/yetone/avante.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CodeCompanion.nvim · https://github.com/olimorris/codecompanion.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的Hooks 门禁与失败阻断

「在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的Hooks 门禁与失败阻断」不假设读者已记住手册细节，因此把对象「Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC…」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-024）。本页按 Hooks 门禁与失败阻断组织：验收命令为 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`，通过标准为「核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可…」，核验日期 2026-12-16；算例口径种子 6364 示例：帧长 12 B、CRC16=0x2C1C、RSSI -79 dBm、退避 16 s、输入约 1084 token/输出约 244 token（示例单价折算 USD 0.000618）。

## 事实与参数锚点：在GNSS/NFC/ESP-NOW…（D04-new-024）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC… · 记录 D04-new-024 |
| 主题焦点 | 围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的Hooks 门禁与失败阻断：在提交/保存/工具调用前后挂接 hooks，拦截密钥泄露、抓包明文凭据、未脱敏日志与越界文件… · 记录 D04-new-024 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D04-new-024 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D04-new-024 |
| 主验证命令 | `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` · 记录 D04-new-024 |
| 验收指标 | 核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可… · 记录 D04-new-024 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D04-new-024 |

## 协议参数与错误码速查：在GNSS/NFC/ESP-NOW…（D04-new-024）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D04-new-024） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6364 示例：帧长 12 B、CRC16=0x2C1C、RSSI -79 dBm、退避 16 s、输入约 1084 token/输出约 244 token（示例单价折算 USD 0.000618） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-024 的版本、链接与复查周期 |

## 数据与来源事实（D04-new-024）

- **事实 1：** 工具身份：Neovim AI 插件（avante.nvim / CodeCompanion） 属于Neovim 编辑器的 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前稳定提交（D04-new-024）
- **事实 2：** 计费事实：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。（D04-new-024）
- **事实 3：** 许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅。（D04-new-024）
- **事实 4：** 数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。（D04-new-024）
- **事实 5：** 上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒。（D04-new-024）
- **事实 6：** 平台与模型：Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider。（D04-new-024）
- **事实 7：** 命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D04-new-024）
- **事实 8：** 权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。（D04-new-024）
- **事实 9：** 补充能力与网络调试映射：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理。；本页角度 Hooks 门禁与失败阻断，场景 GNSS/NFC/ESP-NOW 外设联调（D04-new-024）
- **事实 10：** 官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D04-new-024）

## 问题背景与适用边界：在GNSS/NFC/ESP-NOW…（D04-new-024）

D04-new-024 记录的对象为 Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC…，主验证命令 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`；本文用 Hooks 门禁与失败阻断组织事实、操作与反例，种子 6364 示例：帧长 12 B、CRC16=0x2C1C、RSSI -79 dBm、退避 16 s、输入约 1084 token/输出约 244 token（示例单价折算 USD 0.000618）。（记录 S6364-0184/1） 执行顺序采用单变量：先记录基线 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S6364-0184/2）

工作底稿里应保留这一条：官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D04-new-024）（D04-new-024 / S6364-0184）。现场核对项（D04-new-024）：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t，同时保留 S6364-0184 的原始输出。检查 D04-new-024 时不要漏掉：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端；把它对应到编号 S6364-0184 的命令输出。

面向 GNSS/NFC/ESP-NOW 外设联调，典型故障现象：GNSS 无定位/坐标跳变；若偏差超阈值，按 D04-new-024 的步骤回退（S6364-0184）。把上述事实落到 GNSS/NFC/ESP-NOW 外设联调场景：典型故障现象：NFC 手机读不到标签，最终以 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 输出复核（D04-new-024 / S6364-0184）。对 D04-new-024 的预算口径（S6364-0184）：输入 1084 token、输出 244 token、折算 USD 0.000618；伴随 0x2C1C/12 B/-79 dBm/16 s 的复算参数。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的Hooks 门禁与失败阻断」）。（记录 S6364-0184/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D04-new-024 记录不得只留结论。（记录 S6364-0184/4）

现场核对项（D04-new-024）：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A，同时保留 S6364-0184 的原始输出。从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录；D04-new-024 的复跑结果记入 S6364-0184。围绕 D04-new-024，GNSS 天线无源/有源馈电不匹配或室内遮挡；该条对应记录编号 S6364-0184。编号 S6364-0184（D04-new-024）的算例条件：CRC16=0x2C1C，帧长 12 B，信号 -79 dBm，重试退避 16 s，预算 1084+244 token（USD 0.000618）。

对「在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.nvim…」而言（D04-new-024），最省时间的顺序是先核对 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，再按 Hooks 门禁与失败阻断执行并保留 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 的原始输出。（记录 S6364-0184/5） 编号 S6364-0184（D04-new-024）的算例条件：CRC16=0x2C1C，帧长 12 B，信号 -79 dBm，重试退避 16 s，预算 1084+244 token（USD 0.000618）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的Hooks 门禁与失败阻断」）。（记录 S6364-0184/6）

对 D04-new-024 的验收而言，核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可/数据条款（2026-12-16）；核对通过后登记 S6364-0184。在执行记录中补充：只读/写操作权限分级并测试拒绝越界，并由 D04-new-024 的验收清单核对（S6364-0184）。具体到 D04-new-024：核对官方文档、版本与价格/许可字段。

## 落地步骤要点（8 条）（D04-new-024）

1. **范围与完成定义。** 「在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.nvim…」的第一约束是边界：对象 Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC…，方法 Hooks 门禁与失败阻断，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-024：对象 Neovim AI 插件（avante.nvim / CodeCompanion）（GNSS/NFC…，方法 Hooks 门禁与失败阻断，验收命令 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`。
2. **输入证据与上下文。** 把 avante.nvim 的适用版本、章节与本地 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-24-hooks-gates，来源锚点 avante.nvim，算例/预算种子 6364 示例：帧长 12 B、CRC16=0x2C1C、RSSI -79 dBm、退避 16 s、输入约 1084 token/输出约 244 token（示例单价折算 USD 0.000618）。
3. **事实参数与口径。** 参数与寄存器以 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 为准，写清单位、位宽与条件（如 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…）；涉及写 1 清除/只读位需回读确认。核验口径 D04-new-024：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D04-new-024：先执行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-024）：核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可…；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D04-new-024）：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；次级风险插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D04-new-024）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-024）：下次重跑 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit`，更新来源日期与遗留项清单。

## 可执行示例与模板（D04-new-024）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与 Hooks 门禁与失败阻断的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-024）。

```bash
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
CodeCompanion：:CodeCompanionChat、:CodeCompanionActions
配置用 init.lua。
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
i2cdetect -y 1
# 证据保存与校验：种子 6364 示例：帧长 12 B、CRC16=0x2C1C、RSSI -79 dBm、退避 16 s、输入约 1084 token/输出约 244 token（示例单价折算 USD 0.000618）
sha256sum evidence_D04-new-024.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-024）

```json
{
  "tool": "Neovim AI 插件（avante.nvim / CodeCompanion）",
  "version": "2026-12 社区当前稳定提交",
  "aspect": "Hooks 门禁与失败阻断",
  "price_reviewed_at": "2026-12-16",
  "permission": "编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。",
  "data_terms": "插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。",
  "limit": "上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒。"
}
```

## 判定矩阵与证据（D04-new-024）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「在GNSS/NFC/ESP-NOW…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「在GNSS/NFC/ESP-NOW…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「在GNSS/NFC/ESP-NOW…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「在GNSS/NFC/ESP-NOW…」核对：核验 Neovim AI 插件（avante.nvim /… | 是否满足「核验 Neovim AI 插件（avante.nvim / CodeCompanion… | 命令 `avante.nvim：:AvanteAsk、:AvanteChat… | 通过 / 需复核（D04-new-024） |
| 检查维度 5 | 「在GNSS/NFC/ESP-NOW…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `avante.nvim：:AvanteAsk、:AvanteChat… | 通过 / 需复核（D04-new-024） |

## 预算与权限边界表（D04-new-024）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1084 token / 输出约 244 token | 按示例单价折算 USD 0.000618；种子 6364 示例：帧长 12 B、CRC16=0x2C1C、RSSI -79 dBm、退避 16 s、输入约 1084 token/输出约 244 token（示例单价折算 USD 0.000618） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -79 dBm，帧长 12 B，CRC16=0x2C1C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-024 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D04-new-024）

- **误区 1：** 把「编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-024）。纠正：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。（记录 D04-new-024）。
- **误区 2：** 未核对版本与来源就引用参数：avante.nvim 的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D04-new-024）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D04-new-024）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖插件将请求发往用户配置的 provider；Neovim 本身不做云端存储…，必须保留失败输出与 diff（D04-new-024）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-024）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6364 示例：帧长 12 B、CRC16=0x2C1C、RSSI -79 dBm、退避 16 s、输入约 1084 token/输出约 244 token（示例单价折算 USD 0.000618） 仅作口径说明，上板需仪器与环境记录（D04-new-024）。纠正：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。（记录 D04-new-024）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-024）。纠正：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。（记录 D04-new-024）。

## 核对清单（D04-new-024）

- [ ] 核验 Neovim AI 插件（avante.nvim / CodeCompanion） 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-024）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-024）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-024）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-024）
- [ ] 命令可复制复跑并记录退出码（D04-new-024）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-024）
- [ ] 已保存 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-024）
- [ ] 已核对 avante.nvim 的适用版本/章节并标注来源（D04-new-024）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-024）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-024）

## 关联阅读（D04-new-024）

- 同模块关联：[r05-020-tool-20-team-cost-exit.md](r05-020-tool-20-team-cost-exit.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与核验日期（D04-new-024）

以下来源用于「在GNSS/NFC/ESP-NOW 外设联调调试中核验…」 口径核对（记录 D04-new-024），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-024）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-024）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-024）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-024）

---

**上一篇**：[Zed 配置实录：非交互批量与多文件补丁（AT/UART）](./r05-023-tool-23-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Emacs AI（gptel / Aidermacs） 团队策略、成本与退出迁移拆分与验收：BL](./r05-025-tool-25-team-cost-exit.md)
