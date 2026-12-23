---
title: "权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错"
description: "围绕 Goose 的权限审批与网络沙箱：网络抓包、串口设备、云端 broker 访问与固件烧录的权限白名单、沙箱与审批点，结合串口 AT 模组与 UART 日志排错调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Goose 文档 · https://block.github.io/goose/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Goose 仓库 · https://github.com/block/goose · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错

「权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错」不假设读者已记住手册细节，因此把对象「Goose（串口 AT 模组与 UART 日志排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-017）。本页按权限审批与网络沙箱组织：验收命令为 `goose session`，通过标准为「核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5685 示例：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（示例单价折算 USD 0.000751）。

## 场景事实卡：权限审批与网络沙箱手册：Goose ×…（D04-new-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Goose（串口 AT 模组与 UART 日志排错场景） · 记录 D04-new-017 |
| 主题焦点 | 围绕 Goose 的权限审批与网络沙箱：网络抓包、串口设备、云端 broker 访问与固件烧录的权限白名单、沙箱与审批点，结合串口 AT 模组与 UART 日志排错调试给出命令、权限边界、失败回退与可复现验证 · 记录 D04-new-017 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D04-new-017 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D04-new-017 |
| 主验证命令 | `goose session` · 记录 D04-new-017 |
| 验收指标 | 核验 Goose 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-017 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D04-new-017 |

## 寄存器与命令速查：权限审批与网络沙箱手册：Goose × 串口…（D04-new-017）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D04-new-017） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5685 示例：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（示例单价折算 USD 0.000751） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-017 的版本、链接与复查周期 |

## 10 条具体事实（D04-new-017）

- **事实 1：** 工具身份：Goose 属于本地开源 AI 代理，厂商 Block，适用版本 2026-12 当前稳定版（D04-new-017）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由所选 provider 承担；可接本地 Ollama 实现零 API 账单。（D04-new-017）
- **事实 3：** 许可事实：Apache-2.0 开源（block/goose 仓库为准）。（D04-new-017）
- **事实 4：** 数据条款：本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。（D04-new-017）
- **事实 5：** 上下文限制：会话上下文由对话、扩展工具与文件读取组成；受模型窗口限制，支持 recipe 与子代理拆分任务。（D04-new-017）
- **事实 6：** 平台与模型：macOS、Linux、Windows；桌面应用与 CLI；支持 Anthropic、OpenAI、Google、Ollama、OpenRouter、Bedrock 等。（D04-new-017）
- **事实 7：** 命令示例：`goose session；goose run -t "任务"；goose configure 选择 provider；扩展用 goose mcp 或内置扩展命令。`（D04-new-017）
- **事实 8：** 权限与沙箱：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。（D04-new-017）
- **事实 9：** 补充能力与网络调试映射：使用 Recipe（YAML）封装可复用任务与参数，支持子代理、MCP 扩展与本地模型；适合离线/隐私敏感团队。；本页角度权限审批与网络沙箱，场景串口 AT 模组与 UART 日志排错（D04-new-017）
- **事实 10：** 官方来源：Goose 文档 https://block.github.io/goose/；核验日期 2026-12-16（D04-new-017）

## 场景说明与限制条件：权限审批与网络沙箱手册：Goose ×…（D04-new-017）

阅读「权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错」（D04-new-017）前先确认 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按权限审批与网络沙箱收集证据并运行 `goose session`。（记录 S5685-6552/1） 操作时先读 Goose 文档的版本与章节，再对照本地 `goose session` 输出；若结果不符，回到 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 检查配置差异。（记录 S5685-6552/2）

记录 D04-new-017 的关键前提：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入；对应 S5685-6552 的证据文件。将典型故障现象：AT 无响应/乱码列为 D04-new-017 的必填证据（编号 S5685-6552）。对 D04-new-017 的验收而言，典型故障现象：AT+CIPSEND 后无 SEND OK；核对通过后登记 S5685-6552。

把上述事实落到串口 AT 模组与 UART 日志排错场景：日志样例：AT+CWMODE=1 OK，最终以 `goose session` 输出复核（D04-new-017 / S5685-6552）（补充：见「权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错」）。面向串口 AT 模组与 UART 日志排错，日志样例：AT+CIPSEND=5 OK > hello SEND OK；若偏差超阈值，按 D04-new-017 的步骤回退（S5685-6552）。示例值核对行（D04-new-017 / S5685-6552）：53 B、CRC16=0x67A5、-60 dBm、退避 1 s、token 405/525、费用 USD 0.000751。

团队复用时把本页的检查清单和模板放入串口 AT 模组与 UART 日志排错的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错」）。（记录 S5685-6552/3） 完成后把本页 D04-new-017 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S5685-6552/4）

工作底稿里应保留这一条：本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限（D04-new-017 / S5685-6552）。从串口 AT 模组与 UART 日志排错的观测点出发，把工具默认权限当最小授权，未审查外发与记录；D04-new-017 的复跑结果记入 S5685-6552。复核清单第 D04-new-017 项：规则文件/配置与当前版本字段一致（编号 S5685-6552）。本页 D04-new-017 的种子算例（S5685-6552）：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（USD 0.000751）。

本页 D04-new-017 处理「权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错」，对象锁定为 Goose（串口 AT 模组与 UART 日志排错场景），方法以权限审批与网络沙箱为主线，先固定种子 5685 示例：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（示例单价折算 USD 0.000751）。（记录 S5685-6552/5） 本页 D04-new-017 的种子算例（S5685-6552）：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（USD 0.000751）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错」）。（记录 S5685-6552/6）

对 D04-new-017 的验收而言，抓包/日志输出脱敏且不含 token 或密码；核对通过后登记 S5685-6552。从串口 AT 模组与 UART 日志排错的观测点出发，按最小权限配置规则/沙箱并测试越界；D04-new-017 的复跑结果记入 S5685-6552。对 D04-new-017 的验收而言，工具身份：Goose 属于本地开源 AI 代理，厂商 Block，适用版本 2026-12 当前稳定版（D04-new-017）；核对通过后登记 S5685-6552。

## 实践要点速览（8 条）（D04-new-017）

1. **范围与完成定义。** 「权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错」的第一约束是边界：对象 Goose（串口 AT 模组与 UART 日志排错场景），方法权限审批与网络沙箱，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-017：对象 Goose（串口 AT 模组与 UART 日志排错场景），方法权限审批与网络沙箱，验收命令 `goose session`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Goose 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-17-permission-sandbox，来源锚点 Goose 文档，算例/预算种子 5685 示例：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（示例单价折算 USD 0.000751）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。核验口径 D04-new-017：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D04-new-017：先执行 `goose session` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Goose 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `goose session` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D04-new-017）：核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。；次级风险：本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。两者都应写成反例/失败注入并加入回归集。反例记录（D04-new-017）：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。；次级风险本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5685 示例：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（示例单价折算 USD 0.000751） 记录。边界记录（D04-new-017）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `goose session` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D04-new-017）：下次重跑 `goose session`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D04-new-017）

以下命令按串口 AT 模组与 UART 日志排错与权限审批与网络沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-017）。

```bash
goose session
goose run -t "任务"
goose configure 选择 provider
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
# 证据保存与校验：种子 5685 示例：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（示例单价折算 USD 0.000751）
sha256sum evidence_D04-new-017.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-017）

```json
{
  "tool": "Goose",
  "version": "2026-12 当前稳定版",
  "aspect": "权限审批与网络沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。",
  "data_terms": "本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。",
  "limit": "会话上下文由对话、扩展工具与文件读取组成；受模型窗口限制，支持 recipe 与子代理拆分任务。"
}
```

## 证据与判定表（D04-new-017）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「权限审批与网络沙箱手册：Goose × 串口 AT…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「权限审批与网络沙箱手册：Goose × 串口 AT…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「权限审批与网络沙箱手册：Goose × 串口 AT…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「权限审批与网络沙箱手册：Goose × 串口 AT…」核对：核验 Goose 官方价格/版本/许可/数据条款… | 是否满足「核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `goose session` 输出/日志 | 通过 / 需复核（D04-new-017） |
| 检查维度 5 | 「权限审批与网络沙箱手册：Goose × 串口 AT…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `goose session` 输出/日志 | 通过 / 需复核（D04-new-017） |

## 资源与成本口径（D04-new-017）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 405 token / 输出约 525 token | 按示例单价折算 USD 0.000751；种子 5685 示例：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（示例单价折算 USD 0.000751） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 53 B，CRC16=0x67A5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-017 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D04-new-017）

- **误区 1：** 把「扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-017）。纠正：本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。（记录 D04-new-017）。
- **误区 2：** 未核对版本与来源就引用参数：Goose 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D04-new-017）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D04-new-017）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测…，必须保留失败输出与 diff（D04-new-017）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-017）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5685 示例：帧长 53 B、CRC16=0x67A5、RSSI -60 dBm、退避 1 s、输入约 405 token/输出约 525 token（示例单价折算 USD 0.000751） 仅作口径说明，上板需仪器与环境记录（D04-new-017）。纠正：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。（记录 D04-new-017）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-017）。纠正：本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。（记录 D04-new-017）。

## 放行检查（D04-new-017）

- [ ] 核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-017）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-017）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-017）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-017）
- [ ] 命令可复制复跑并记录退出码（D04-new-017）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-017）
- [ ] 已保存 `goose session` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-017）
- [ ] 已核对 Goose 文档的适用版本/章节并标注来源（D04-new-017）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-017）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-017）

## 延伸阅读（D04-new-017）

- 配套深化页：[r05-deepen-017-tool-17-permission-sandbox-capture-perm.md](r05-deepen-017-tool-17-permission-sandbox-capture-perm.md)
- 同模块关联：[r05-024-tool-24-hooks-gates.md](r05-024-tool-24-hooks-gates.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与核验日期（D04-new-017）

以下来源用于「权限审批与网络沙箱手册：Goose × 串口 AT 模组与…」 口径核对（记录 D04-new-017），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-017）
- Goose 仓库：[https://github.com/block/goose](https://github.com/block/goose)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-017）
- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-017）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-017）

---

**上一篇**：[Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地](./r05-016-tool-16-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）](./r05-018-tool-18-noninteractive-multifile.md)
