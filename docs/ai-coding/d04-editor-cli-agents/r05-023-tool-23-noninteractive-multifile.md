---
title: "Zed 配置实录：非交互批量与多文件补丁（AT/UART）"
description: "围绕 Zed 的非交互批量与多文件补丁：CI/脚本中无交互运行代理，批量修复网络配置、生成抓包分析报告与多文件补丁，结合串口 AT 模组与 UART 日志排错调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Zed 文档 · https://zed.dev/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Zed 定价 · https://zed.dev/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Zed 配置实录：非交互批量与多文件补丁（AT/UART）

「Zed 配置实录：非交互批量与多文件补丁（AT/UART）」不假设读者已记住手册细节，因此把对象「Zed（串口 AT 模组与 UART 日志排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-023）。本页按非交互批量与多文件补丁组织：验收命令为 `Ctrl+Cmd+? 打开命令面板`，通过标准为「核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472）。

## 事实与参数锚点：Zed 配置实录：非交互批量与多文件补丁…（D04-new-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Zed（串口 AT 模组与 UART 日志排错场景） · 记录 D04-new-023 |
| 主题焦点 | 围绕 Zed 的非交互批量与多文件补丁：CI/脚本中无交互运行代理，批量修复网络配置、生成抓包分析报告与多文件补丁，结合串口 AT 模组与 UART 日志排错调试给出命令、权限边界、失败回退与可复现验证 · 记录 D04-new-023 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D04-new-023 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D04-new-023 |
| 主验证命令 | `Ctrl+Cmd+? 打开命令面板` · 记录 D04-new-023 |
| 验收指标 | 核验 Zed 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-023 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D04-new-023 |

## 参数、时序与日志速查：Zed 配置实录：非交互批量与多文件补丁…（D04-new-023）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D04-new-023） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-023 的版本、链接与复查周期 |

## 可核验事实清单（D04-new-023）

- **事实 1：** 工具身份：Zed 属于高性能协作编辑器 + AI 代理，厂商 Zed Industries，适用版本 2026-12 当前稳定版（D04-new-023）
- **事实 2：** 计费事实：编辑器免费开源（GPL-3.0/AGPL 等以仓库为准）；Zed Pro 约 20 美元/月、Business 按席位，AI 用量按 token/额度计，以官网为准。（D04-new-023）
- **事实 3：** 许可事实：编辑器核心开源（GPL-3.0/AGPL-3.0 等，zed-industries/zed 仓库为准）；AI 服务为商业订阅。（D04-new-023）
- **事实 4：** 数据条款：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed 托管时受隐私条款约束，可选零留存端点。（D04-new-023）
- **事实 5：** 上下文限制：上下文来自项目文件、@ 引用、编辑缓冲与终端；Agent 面板支持多模型切换，受模型窗口限制。（D04-new-023）
- **事实 6：** 平台与模型：macOS、Linux（Windows 支持持续完善）；支持 Anthropic、OpenAI、Google、Ollama 与 OpenAI 兼容端点。（D04-new-023）
- **事实 7：** 命令示例：`Ctrl+Cmd+? 打开命令面板；Agent 面板用 Cmd+?；项目规则存于 .rules 或 .zed/settings.json；zed . 打开目录。`（D04-new-023）
- **事实 8：** 权限与沙箱：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。（D04-new-023）
- **事实 9：** 补充能力与网络调试映射：支持 Edit Prediction、Agent Panel、上下文服务器（/file、/terminal、/diagnostics）与 MCP；可配置不同 profile 的模型。；本页角度非交互批量与多文件补丁，场景串口 AT 模组与 UART 日志排错（D04-new-023）
- **事实 10：** 官方来源：Zed 文档 https://zed.dev/docs/；核验日期 2026-12-16（D04-new-023）

## 场景说明与限制条件：Zed 配置实录：非交互批量与多文件补丁…（D04-new-023）

对「Zed 配置实录：非交互批量与多文件补丁（AT/UART）」而言（D04-new-023），最省时间的顺序是先核对 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按非交互批量与多文件补丁执行并保留 `Ctrl+Cmd+? 打开命令面板` 的原始输出。（记录 S6267-7303/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S6267-7303/2）

现场核对项（D04-new-023）：平台与模型：macOS、Linux（Windows 支持持续完善）；支持 Anthropic、OpenAI、Google、Ollama 与 OpenAI 兼容端点。（D04-new-023），同时保留 S6267-7303 的原始输出。工作底稿里应保留这一条：权限与沙箱：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。（D04-new-023）（D04-new-023 / S6267-7303）。检查 D04-new-023 时不要漏掉：官方来源：Zed 文档 https://zed.dev/docs/；核验日期 2026-12-16（D04-new-023）；把它对应到编号 S6267-7303 的命令输出。

从风险控制角度，UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节；在 D04-new-023 中把它写成失败注入或回归用例（S6267-7303）。把上述事实落到串口 AT 模组与 UART 日志排错场景：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入，最终以 `Ctrl+Cmd+? 打开命令面板` 输出复核（D04-new-023 / S6267-7303）。本页 S6267-7303 复算样例：0x100B（CRC16）、35 B 载荷、-92 dBm、4 s、987/147 token、USD 0.000472，记录于 D04-new-023（补充：见「Zed 配置实录：非交互批量与多文件补丁（AT/UART）」）。

若日志或抓包与预期不符，先复核 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 与版本信息，再调整假设（D04-new-023）（补充：见「Zed 配置实录：非交互批量与多文件补丁（AT/UART）」）。（记录 S6267-7303/3） 本页 D04-new-023 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S6267-7303/4）

在 D04-new-023 的核查（编号 S6267-7303）中，典型故障现象：AT 无响应/乱码。结合非交互批量与多文件补丁，典型故障现象：AT+CIPSEND 后无 SEND OK；若与预期不符，按 S6267-7303 回到原始证据定位（D04-new-023）。复核 D04-new-023 时逐字确认：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK（S6267-7303）。本页 S6267-7303 复算样例：0x100B（CRC16）、35 B 载荷、-92 dBm、4 s、987/147 token、USD 0.000472，记录于 D04-new-023（补充：见「Zed 配置实录：非交互批量与多文件补丁（AT/UART）」）。

D04-new-023 把「Zed 配置实录：非交互批量与多文件补丁（AT/UART）」当作可验证工程：对象 Zed（串口 AT 模组与 UART 日志排错场景），方法非交互批量与多文件补丁，预算口径种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472）。（记录 S6267-7303/5） 对 D04-new-023 的预算口径（S6267-7303）：输入 987 token、输出 147 token、折算 USD 0.000472；伴随 0x100B/35 B/-92 dBm/4 s 的复算参数。完成后把本页 D04-new-023 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6267-7303/6）

具体到 D04-new-023：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。面向串口 AT 模组与 UART 日志排错的交叉验证：波特率不匹配或 TX/RX 未交叉/未共地，与 S6267-7303 对应的日志/抓包时间窗一并归档（D04-new-023）。本页证据要求写明：核验 Zed 官方价格/版本/许可/数据条款（2026-12-16），并据此记录 S6267-7303。

## 方法要点（8 条）（D04-new-023）

1. **范围与完成定义。** 「Zed 配置实录：非交互批量与多文件补丁（AT/UART）」的第一约束是边界：对象 Zed（串口 AT 模组与 UART 日志排错场景），方法非交互批量与多文件补丁，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-023：对象 Zed（串口 AT 模组与 UART 日志排错场景），方法非交互批量与多文件补丁，验收命令 `Ctrl+Cmd+? 打开命令面板`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-23-noninteractive-multifile，来源锚点 Zed 文档，算例/预算种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472） 仅用于说明计算口径。核验口径 D04-new-023：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-new-023：先执行 `Ctrl+Cmd+? 打开命令面板` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-023）：核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。；次级风险：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…。两者都应写成反例/失败注入并加入回归集。反例记录（D04-new-023）：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。；次级风险支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472） 记录。边界记录（D04-new-023）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-023）：下次重跑 `Ctrl+Cmd+? 打开命令面板`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D04-new-023）

以下命令按串口 AT 模组与 UART 日志排错与非交互批量与多文件补丁的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-023）。

```bash
Ctrl+Cmd+? 打开命令面板
Agent 面板用 Cmd+?
项目规则存于 .rules 或 .zed/settings.json
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
# 证据保存与校验：种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472）
sha256sum evidence_D04-new-023.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-023）

```json
{
  "tool": "Zed",
  "version": "2026-12 当前稳定版",
  "aspect": "非交互批量与多文件补丁",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。",
  "data_terms": "支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed 托管时受隐私条款约束，可选零留存端点。",
  "limit": "上下文来自项目文件、@ 引用、编辑缓冲与终端；Agent 面板支持多模型切换，受模型窗口限制。"
}
```

## 判定矩阵与证据（D04-new-023）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Zed 配置实录：非交互批量与多文件补丁（AT…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「Zed 配置实录：非交互批量与多文件补丁（AT…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「Zed 配置实录：非交互批量与多文件补丁（AT…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「Zed 配置实录：非交互批量与多文件补丁（AT…」核对：核验 Zed 官方价格/版本/许可/数据条款（2026-12-16） | 是否满足「核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `Ctrl+Cmd+? 打开命令面板` 输出/日志 | 通过 / 需复核（D04-new-023） |
| 检查维度 5 | 「Zed 配置实录：非交互批量与多文件补丁（AT…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `Ctrl+Cmd+? 打开命令面板` 输出/日志 | 通过 / 需复核（D04-new-023） |

## 成本与时间口径（D04-new-023）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 987 token / 输出约 147 token | 按示例单价折算 USD 0.000472；种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 35 B，CRC16=0x100B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-023 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D04-new-023）

- **误区 1：** 把「Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-023）。纠正：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…（记录 D04-new-023）。
- **误区 2：** 未核对版本与来源就引用参数：Zed 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D04-new-023）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D04-new-023）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连…，必须保留失败输出与 diff（D04-new-023）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-023）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6267 示例：帧长 35 B、CRC16=0x100B、RSSI -92 dBm、退避 4 s、输入约 987 token/输出约 147 token（示例单价折算 USD 0.000472） 仅作口径说明，上板需仪器与环境记录（D04-new-023）。纠正：Agent 写文件与运行终端命令默认请求批准；可配置工具权限、允许命令与项目规则；协作编辑有独立权限模型。（记录 D04-new-023）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-023）。纠正：支持 BYO API key 或 Zed 托管模型；使用自带 key 时数据直连 provider，Zed…（记录 D04-new-023）。

## 放行检查（D04-new-023）

- [ ] 核验 Zed 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-023）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-023）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-023）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-023）
- [ ] 命令可复制复跑并记录退出码（D04-new-023）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-023）
- [ ] 已保存 `Ctrl+Cmd+? 打开命令面板` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-023）
- [ ] 已核对 Zed 文档的适用版本/章节并标注来源（D04-new-023）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-023）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-023）

## 相关条目（D04-new-023）

- 同模块关联：[r05-017-tool-17-permission-sandbox.md](r05-017-tool-17-permission-sandbox.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 引用来源与核验（D04-new-023）

以下来源用于「Zed 配置实录：非交互批量与多文件补丁（AT/UART）」 口径核对（记录 D04-new-023），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Zed 文档：[https://zed.dev/docs/](https://zed.dev/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-023）
- Zed 定价：[https://zed.dev/pricing](https://zed.dev/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-023）
- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-023）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-023）

---

**上一篇**：[权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 R](./r05-022-tool-22-permission-sandbox.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.](./r05-024-tool-24-hooks-gates.md)
