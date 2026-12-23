---
title: "面向联网固件团队的 Roo Code 弱网与并发压测核对"
description: "核验 Roo Code 在弱网与并发压测上的事实与边界，并映射到串口 AT 模组与 UART 日志排错调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向联网固件团队的 Roo Code 弱网与并发压测核对

「面向联网固件团队的 Roo Code 弱网与并发压测核对」不假设读者已记住手册细节，因此把对象「Roo Code（串口 AT 模组与 UART 日志排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-010）。本页按弱网与并发压测组织：验收命令为 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）`，通过标准为「核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485）。

## 输入与约束锚点：面向联网固件团队的 Roo Code…（D01-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（串口 AT 模组与 UART 日志排错场景） · 记录 D01-new-010 |
| 主题焦点 | 核验 Roo Code 在弱网与并发压测上的事实与边界，并映射到串口 AT 模组与 UART 日志排错调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16） · 记录 D01-new-010 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D01-new-010 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D01-new-010 |
| 主验证命令 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` · 记录 D01-new-010 |
| 验收指标 | 核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-010 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D01-new-010 |

## 参数、时序与日志速查：面向联网固件团队的 Roo Code…（D01-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D01-new-010） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-010 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-new-010）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D01-new-010）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务。（D01-new-010）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。（D01-new-010）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（D01-new-010）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩。（D01-new-010）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider。（D01-new-010）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则。`（D01-new-010）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。（D01-new-010）
- **事实 9：** 补充能力与网络调试映射：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚。；本页角度弱网与并发压测，场景串口 AT 模组与 UART 日志排错（D01-new-010）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D01-new-010）

## 工程场景与边界条件：面向联网固件团队的 Roo Code…（D01-new-010）

围绕「面向联网固件团队的 Roo Code 弱网与并发压测核对」（记录 D01-new-010），工程对象是 Roo Code（串口 AT 模组与 UART 日志排错场景），本轮用弱网与并发压测把现象、证据与验收拆成可复跑步骤，种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485）。（记录 S1979-8500/1） 把正常与异常现象都转为可判定条目，并保存到串口 AT 模组与 UART 日志排错的证据目录；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…。（记录 S1979-8500/2）

检查 D01-new-010 时不要漏掉：只读/写操作权限分级并测试拒绝越界；把它对应到编号 S1979-8500 的命令输出。本页证据要求写明：核对官方文档、版本与价格/许可字段，并据此记录 S1979-8500。将用网络调试任务验证命令与输出列为 D01-new-010 的必填证据（编号 S1979-8500）。

面向串口 AT 模组与 UART 日志排错，工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D01-new-010）；若偏差超阈值，按 D01-new-010 的步骤回退（S1979-8500）。另一条可核验信息：许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。（D01-new-010）；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D01-new-010 / S1979-8500）（补充：见「面向联网固件团队的 Roo Code 弱网与并发压测核对」）。示例值核对行（D01-new-010 / S1979-8500）：67 B、CRC16=0xBB4B、-94 dBm、退避 16 s、token 899/179、费用 USD 0.000485。

每条结论都对应 Roo Code 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D01-new-010）。（记录 S1979-8500/3） 验收以「核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S1979-8500/4）

检查 D01-new-010 时不要漏掉：上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩。（D01-new-010）；把它对应到编号 S1979-8500 的命令输出。把上述事实落到串口 AT 模组与 UART 日志排错场景：命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则。`（D01-new-010），最终以 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 输出复核（D01-new-010 / S1979-8500）。现场记录要点：补充能力与网络调试映射：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚。；本页角度弱网与并发压测，场景串口 AT 模组与 UART 日志排错（D01-new-010）；填写时附上 D01-new-010 与编号 S1979-8500。本页 S1979-8500 复算样例：0xBB4B（CRC16）、67 B 载荷、-94 dBm、16 s、899/179 token、USD 0.000485，记录于 D01-new-010。

D01-new-010 把「面向联网固件团队的 Roo Code 弱网与并发压测核对」当作可验证工程：对象 Roo Code（串口 AT 模组与 UART 日志排错场景），方法弱网与并发压测，预算口径种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485）。（记录 S1979-8500/5） 对 D01-new-010 的预算口径（S1979-8500）：输入 899 token、输出 179 token、折算 USD 0.000485；伴随 0xBB4B/67 B/-94 dBm/16 s 的复算参数。本页 D01-new-010 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S1979-8500/6）

具体到 D01-new-010：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节。执行弱网与并发压测时注意：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入；最终由 D01-new-010 的清单核验（S1979-8500）。现场核对项（D01-new-010）：典型故障现象：AT 无响应/乱码，同时保留 S1979-8500 的原始输出。

## 落地步骤要点（8 条）（D01-new-010）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-new-010：对象 Roo Code（串口 AT 模组与 UART 日志排错场景），方法弱网与并发压测，验收命令 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）`。
2. **输入证据与上下文。** 把 Roo Code 文档的适用版本、章节与本地 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-10-weaknet-stress，来源锚点 Roo Code 文档，算例/预算种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-new-010：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-new-010：先执行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-new-010）：核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-new-010）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485） 记录。边界记录（D01-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-new-010）：下次重跑 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D01-new-010）

以下命令按串口 AT 模组与 UART 日志排错与弱网与并发压测的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-010）（补充：见「面向联网固件团队的 Roo Code 弱网与并发压测核对」）。

```bash
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
命令面板 Roo Code: New Task
.roo/rules 存放规则。
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
# 证据保存与校验：种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485）
sha256sum evidence_D01-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-010）

```json
{
  "tool": "Roo Code",
  "version": "2026-12 当前版本",
  "aspect": "弱网与并发压测",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。",
  "data_terms": "请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。",
  "limit": "上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩。"
}
```

## 记录与判定表（D01-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向联网固件团队的 Roo Code…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「面向联网固件团队的 Roo Code…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「面向联网固件团队的 Roo Code…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「面向联网固件团队的 Roo Code…」核对：核验 Roo Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator… | 通过 / 需复核（D01-new-010） |
| 检查维度 5 | 「面向联网固件团队的 Roo Code…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator… | 通过 / 需复核（D01-new-010） |

## 时间窗口与预算（D01-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 899 token / 输出约 179 token | 按示例单价折算 USD 0.000485；种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -94 dBm，帧长 67 B，CRC16=0xBB4B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D01-new-010）

- **误区 1：** 把「默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-010）。纠正：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（记录 D01-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：Roo Code 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D01-new-010）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D01-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求直连所配置 provider；扩展不训练用户代码，但 provider…，必须保留失败输出与 diff（D01-new-010）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1979 示例：帧长 67 B、CRC16=0xBB4B、RSSI -94 dBm、退避 16 s、输入约 899 token/输出约 179 token（示例单价折算 USD 0.000485） 仅作口径说明，上板需仪器与环境记录（D01-new-010）。纠正：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写…（记录 D01-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-010）。纠正：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（记录 D01-new-010）。

## 签字前检查（D01-new-010）

- [ ] 核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-010）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-010）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-010）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-010）
- [ ] 命令可复制复跑并记录退出码（D01-new-010）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-010）
- [ ] 已保存 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-010）
- [ ] 已核对 Roo Code 文档的适用版本/章节并标注来源（D01-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-010）

## 关联阅读（D01-new-010）

- 配套深化页：[r05-deepen-010-tool-10-weaknet-stress-egress-offline.md](r05-deepen-010-tool-10-weaknet-stress-egress-offline.md)
- 同模块关联：[r05-030-tool-30-audit-license.md](r05-030-tool-30-audit-license.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与核验日期（D01-new-010）

以下来源用于「面向联网固件团队的 Roo Code 弱网与并发压测核对」 口径核对（记录 D01-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-010）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-010）
- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-010）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-010）

---

**上一篇**：[Cline 失败案例复盘评估：从官方来源到无线项目验收](./r05-009-tool-09-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 选型速查：自动化脚本与批处理与协议调试工作流](./r05-011-tool-11-automation.md)
