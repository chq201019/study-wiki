---
title: "GitHub Copilot 团队策略、成本与退出迁移拆分与验收：AT/UART案例"
description: "围绕 GitHub Copilot 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合串口 AT 模组与 UART 日志排错调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot 团队策略、成本与退出迁移拆分与验收：AT/UART案例

「GitHub Copilot 团队策略、成本与退出迁移拆分与验收：AT/UART案例」不假设读者已记住手册细节，因此把对象「GitHub Copilot（串口 AT 模组与 UART 日志排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-005）。本页按团队策略、成本与退出迁移组织：验收命令为 `VS Code 中 Ctrl+Alt+I 打开 Chat`，通过标准为「核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 4521 示例：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（示例单价折算 USD 0.000577）。

## 场景事实卡：GitHub Copilot 团队策略…（D04-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot（串口 AT 模组与 UART 日志排错场景） · 记录 D04-new-005 |
| 主题焦点 | 围绕 GitHub Copilot 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合串口 AT 模组与 UART 日志排错调试给出命令、权限边界… · 记录 D04-new-005 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D04-new-005 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D04-new-005 |
| 主验证命令 | `VS Code 中 Ctrl+Alt+I 打开 Chat` · 记录 D04-new-005 |
| 验收指标 | 核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-005 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D04-new-005 |

## 寄存器与命令速查：GitHub Copilot 团队策略…（D04-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D04-new-005） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4521 示例：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（示例单价折算 USD 0.000577） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-005 的版本、链接与复查周期 |

## 可核验事实（10 条）（D04-new-005）

- **事实 1：** 工具身份：GitHub Copilot 属于IDE 编码助手 / 订阅服务，厂商 GitHub / Microsoft，适用版本 2026-12 当前订阅与插件版本（D04-new-005）
- **事实 2：** 计费事实：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元/用户/月、Enterprise 约 39 美元/用户/月…（D04-new-005）
- **事实 3：** 许可事实：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。（D04-new-005）
- **事实 4：** 数据条款：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置。（D04-new-005）
- **事实 5：** 上下文限制：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用。（D04-new-005）
- **事实 6：** 平台与模型：VS Code、Visual Studio、JetBrains、Neovim、Xcode、GitHub Web；模型含 OpenAI、Anthropic、Google 等可选系列…（D04-new-005）
- **事实 7：** 命令示例：`VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于…`（D04-new-005）
- **事实 8：** 权限与沙箱：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。（D04-new-005）
- **事实 9：** 补充能力与网络调试映射：GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于…；本页角度团队策略、成本与退出迁移，场景串口 AT 模组与 UART 日志排错（D04-new-005）
- **事实 10：** 官方来源：GitHub Copilot 文档 https://docs.github.com/en/copilot；核验日期 2026-12-16（D04-new-005）

## 场景说明与限制条件：GitHub Copilot 团队策略…（D04-new-005）

本页 D04-new-005 处理「GitHub Copilot 团队策略、成本与退出迁移拆分与验收：AT/UART案例」，对象锁定为 GitHub Copilot（串口 AT 模组与 UART 日志排错场景），方法以团队策略、成本与退出迁移为主线，先固定种子 4521 示例：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（示例单价折算 USD 0.000577）。（记录 S4521-5868/1） 执行顺序采用单变量：先记录基线 `VS Code 中 Ctrl+Alt+I 打开 Chat`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S4521-5868/2）

具体到 D04-new-005：只读/写操作权限分级并测试拒绝越界。工作底稿里应保留这一条：核对官方文档、版本与价格/许可字段（D04-new-005 / S4521-5868）。在 D04-new-005 的核查（编号 S4521-5868）中，用网络调试任务验证命令与输出。

针对团队策略、成本与退出迁移的落地：工具身份：GitHub Copilot 属于IDE 编码助手 / 订阅服务，厂商 GitHub / Microsoft，适用版本 2026-12 当前订阅与插件版本（D04-new-005）；把 D04-new-005 的判定结果写入 S4521-5868。执行团队策略、成本与退出迁移时注意：许可事实：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。（D04-new-005）；最终由 D04-new-005 的清单核验（S4521-5868）。本页 D04-new-005 的种子算例（S4521-5868）：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（USD 0.000577）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 GitHub Copilot 文档的版本与访问日期。（记录 S4521-5868/3） 记录 D04-new-005 的下一步：按 `VS Code 中 Ctrl+Alt+I 打开 Chat` 复跑并保存输出；若仍失败，把企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat… 写成最小反例。（记录 S4521-5868/4）

将上下文限制：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用。（D04-new-005） 列为 D04-new-005 的必填证据（编号 S4521-5868）。面向串口 AT 模组与 UART 日志排错，命令示例：`VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于…`（D04-new-005）；若偏差超阈值，按 D04-new-005 的步骤回退（S4521-5868）。复核 D04-new-005 时逐字确认：补充能力与网络调试映射：GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于…；本页角度团队策略、成本与退出迁移，场景串口 AT 模组与 UART 日志排错（D04-new-005）（S4521-5868）。示例值核对行（D04-new-005 / S4521-5868）：89 B、CRC16=0x16D9、-51 dBm、退避 2 s、token 641/321、费用 USD 0.000577。

页面 D04-new-005 以 GitHub Copilot（串口 AT 模组与 UART 日志排错场景） 为中心，不做范围外改动；主线团队策略、成本与退出迁移，种子 4521 示例：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（示例单价折算 USD 0.000577）。（记录 S4521-5868/5） 编号 S4521-5868（D04-new-005）的算例条件：CRC16=0x16D9，帧长 89 B，信号 -51 dBm，重试退避 2 s，预算 641+321 token（USD 0.000577）。验收以「核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S4521-5868/6）

在 D04-new-005 的核查（编号 S4521-5868）中，UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节。面向串口 AT 模组与 UART 日志排错的交叉验证：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入，与 S4521-5868 对应的日志/抓包时间窗一并归档（D04-new-005）。检查 D04-new-005 时不要漏掉：典型故障现象：AT 无响应/乱码；把它对应到编号 S4521-5868 的命令输出。

## 交付要点（8 条）（D04-new-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `VS Code 中 Ctrl+Alt+I 打开 Chat` 的退出码/摘要，再决定是否修改配置或代码。记录 D04-new-005：对象 GitHub Copilot（串口 AT 模组与 UART 日志排错场景），方法团队策略、成本与退出迁移，验收命令 `VS Code 中 Ctrl+Alt+I 打开 Chat`。
2. **输入证据与上下文。** 把 GitHub Copilot 文档的适用版本、章节与本地 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-05-team-cost-exit，来源锚点 GitHub Copilot 文档，算例/预算种子 4521 示例：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（示例单价折算 USD 0.000577）。
3. **事实参数与口径。** 引用官方来源 GitHub Copilot 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D04-new-005：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D04-new-005：先执行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D04-new-005）：核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…；次级风险：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…。两者都应写成反例/失败注入并加入回归集。反例记录（D04-new-005）：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…；次级风险代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D04-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-005）：下次重跑 `VS Code 中 Ctrl+Alt+I 打开 Chat`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D04-new-005）

以下命令按串口 AT 模组与 UART 日志排错与团队策略、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-005）。

```bash
VS Code 中 Ctrl+Alt+I 打开 Chat
Ctrl+I 内联 Chat
Copilot CLI 使用 gh copilot suggest/explain
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
# 证据保存与校验：种子 4521 示例：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（示例单价折算 USD 0.000577）
sha256sum evidence_D04-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-005）

```json
{
  "tool": "GitHub Copilot",
  "version": "2026-12 当前订阅与插件版本",
  "aspect": "团队策略、成本与退出迁移",
  "price_reviewed_at": "2026-12-16",
  "permission": "企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。",
  "data_terms": "代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制…",
  "limit": "补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用…"
}
```

## 记录与判定表（D04-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「GitHub Copilot 团队策略…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「GitHub Copilot 团队策略…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「GitHub Copilot 团队策略…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「GitHub Copilot 团队策略…」核对：核验 GitHub Copilot 官方价格/版本/许可/数据条款… | 是否满足「核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16… | 命令 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出/日志 | 通过 / 需复核（D04-new-005） |
| 检查维度 5 | 「GitHub Copilot 团队策略…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出/日志 | 通过 / 需复核（D04-new-005） |

## 预算、重试与时间口径（D04-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 641 token / 输出约 321 token | 按示例单价折算 USD 0.000577；种子 4521 示例：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（示例单价折算 USD 0.000577） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -51 dBm，帧长 89 B，CRC16=0x16D9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D04-new-005）

- **误区 1：** 把「企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-005）。纠正：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…（记录 D04-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：GitHub Copilot 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D04-new-005）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D04-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖代码片段与提示按 GitHub Copilot 信任中心条款处理…，必须保留失败输出与 diff（D04-new-005）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4521 示例：帧长 89 B、CRC16=0x16D9、RSSI -51 dBm、退避 2 s、输入约 641 token/输出约 321 token（示例单价折算 USD 0.000577） 仅作口径说明，上板需仪器与环境记录（D04-new-005）。纠正：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…（记录 D04-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-005）。纠正：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…（记录 D04-new-005）。

## 核对清单（D04-new-005）

- [ ] 核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-005）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-005）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-005）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-005）
- [ ] 命令可复制复跑并记录退出码（D04-new-005）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-005）
- [ ] 已保存 `VS Code 中 Ctrl+Alt+I 打开 Chat` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-005）
- [ ] 已核对 GitHub Copilot 文档的适用版本/章节并标注来源（D04-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-005）

## 相关页面（D04-new-005）

- 配套深化页：[r05-deepen-005-tool-05-team-cost-exit-capture-perm.md](r05-deepen-005-tool-05-team-cost-exit-capture-perm.md)
- 同模块关联：[r05-012-tool-12-permission-sandbox.md](r05-012-tool-12-permission-sandbox.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与访问日期（D04-new-005）

以下来源用于「GitHub Copilot 团队策略、成本与退出迁移拆分与验收…」 口径核对（记录 D04-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-005）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-005）
- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-005）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-005）

---

**上一篇**：[在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁](./r05-004-tool-04-hooks-gates.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调](./r05-006-tool-06-config-rule.md)
