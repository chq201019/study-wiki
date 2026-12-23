---
title: "深化：JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕 JetBrains Junie 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务串口 AT 模组与 UART 日志排错调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-022-tool-22-weaknet-stress.md"
fact_card: true
sources:
  - "Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网络出口、代理与离线回退

「深化：JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「JetBrains Junie（串口 AT 模组与 UART 日志排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-022）。本页按网络出口、代理与离线回退组织：验收命令为 `工具窗打开 Junie，输入任务并选择 Plan/Execute`，通过标准为「核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 3156 示例：帧长 44 B、CRC16=0x3A14、RSSI -61 dBm、退避 2 s、输入约 676 token/输出约 396 token（示例单价折算 USD 0.000678）。

## 事实速查与参数表：深化：JetBrains Junie…（D01-deepen-022）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains Junie（串口 AT 模组与 UART 日志排错场景） · 记录 D01-deepen-022 |
| 主题焦点 | 网络出口、代理与离线回退：围绕 JetBrains Junie 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务串口 AT 模组与 UART 日志排错调试 · 记录 D01-deepen-022 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D01-deepen-022 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D01-deepen-022 |
| 主验证命令 | `工具窗打开 Junie，输入任务并选择 Plan/Execute` · 记录 D01-deepen-022 |
| 验收指标 | 核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-022 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D01-deepen-022 |

## 参数、时序与日志速查：深化：JetBrains Junie 事实卡…（D01-deepen-022）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D01-deepen-022） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3156 示例：帧长 44 B、CRC16=0x3A14、RSSI -61 dBm、退避 2 s、输入约 676 token/输出约 396 token（示例单价折算 USD 0.000678） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-022 的版本、链接与复查周期 |

## 数据与来源事实（D01-deepen-022）

- **事实 1：** 工具身份：JetBrains Junie 属于IDE 内编码代理，厂商 JetBrains，适用版本 2026-12 当前版本（D01-deepen-022）
- **事实 2：** 计费事实：包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量；独立配额与超量计费以官网购买页为准。（D01-deepen-022）
- **事实 3：** 许可事实：专有商业软件（JetBrains 条款）。（D01-deepen-022）
- **事实 4：** 数据条款：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择。（D01-deepen-022）
- **事实 5：** 上下文限制：读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制。（D01-deepen-022）
- **事实 6：** 平台与模型：JetBrains 全系 IDE；支持云端模型与部分本地模型配置；提供 Junie CLI（抢先体验，以文档为准）。（D01-deepen-022）
- **事实 7：** 命令示例：`工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为。`（D01-deepen-022）
- **事实 8：** 权限与沙箱：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用。（D01-deepen-022）
- **事实 9：** 补充能力与网络调试映射：支持项目级 Guidelines（.junie/guidelines.md 等）、自定义命令与 MCP；与 IDE 重构/测试运行器深度集成。；本页角度网络出口、代理与离线回退，场景串口 AT 模组与 UART 日志排错（D01-deepen-022）
- **事实 10：** 官方来源：Junie 文档 https://www.jetbrains.com/help/junie/；核验日期 2026-12-16（D01-deepen-022）

## 适用场景与风险边界：深化：JetBrains Junie…（D01-deepen-022）

对「深化：JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网络出口…」而言（D01-deepen-022），最省时间的顺序是先核对 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按网络出口、代理与离线回退执行并保留 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 的原始输出。（记录 S3156-8464/1） 每条结论都对应 Junie 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D01-deepen-022）。（记录 S3156-8464/2）

对 D01-deepen-022 的验收而言，规则文件/配置与当前版本字段一致；核对通过后登记 S3156-8464。本页证据要求写明：抓包/日志输出脱敏且不含 token 或密码，并据此记录 S3156-8464。检查 D01-deepen-022 时不要漏掉：按最小权限配置规则/沙箱并测试越界；把它对应到编号 S3156-8464 的命令输出。

从风险控制角度，用网络调试任务验证命令与输出；在 D01-deepen-022 中把它写成失败注入或回归用例（S3156-8464）。在执行记录中补充：计费事实：包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量；独立配额与超量计费以官网购买页为准。（D01-deepen-022），并由 D01-deepen-022 的验收清单核对（S3156-8464）。对 D01-deepen-022 的预算口径（S3156-8464）：输入 676 token、输出 396 token、折算 USD 0.000678；伴随 0x3A14/44 B/-61 dBm/2 s 的复算参数。

若日志或抓包与预期不符，先复核 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 与版本信息，再调整假设（D01-deepen-022）（补充：见「深化：JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网络出口、代理与离线回退」）。（记录 S3156-8464/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S3156-8464/4）

记录 D01-deepen-022 的关键前提：数据条款：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择。（D01-deepen-022）；对应 S3156-8464 的证据文件。执行网络出口、代理与离线回退时注意：平台与模型：JetBrains 全系 IDE；支持云端模型与部分本地模型配置；提供 Junie CLI（抢先体验，以文档为准）。（D01-deepen-022）；最终由 D01-deepen-022 的清单核验（S3156-8464）。检查 D01-deepen-022 时不要漏掉：权限与沙箱：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用。（D01-deepen-022）；把它对应到编号 S3156-8464 的命令输出。本页 D01-deepen-022 的种子算例（S3156-8464）：帧长 44 B、CRC16=0x3A14、RSSI -61 dBm、退避 2 s、输入约 676 token/输出约 396 token（USD 0.000678）。

面向串口 AT 模组与 UART 日志排错的「深化：JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网络出口…」（D01-deepen-022）：先列网络出口、代理与离线回退的输入/输出与判定阈值，再运行 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 对照结果。（记录 S3156-8464/5） 记录 D01-deepen-022/S3156-8464 的示例参数：44 B 帧、0x3A14 校验、-61 dBm、2 s 退避、676/396 token（USD 0.000678）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网络出口、代理与离线回退」）。（记录 S3156-8464/6）

对 D01-deepen-022 而言，官方来源：Junie 文档 https://www.jetbrains.com/help/junie/；核验日期 2026-12-16（D01-deepen-022），这是后续判定与回归的依据（S3156-8464）。把上述事实落到串口 AT 模组与 UART 日志排错场景：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE，最终以 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 输出复核（D01-deepen-022 / S3156-8464）。复核 D01-deepen-022 时逐字确认：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量（S3156-8464）。

## 实践要点速览（8 条）（D01-deepen-022）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-deepen-022：对象 JetBrains Junie（串口 AT 模组与 UART 日志排错场景），方法网络出口、代理与离线回退，验收命令 `工具窗打开 Junie，输入任务并选择 Plan/Execute`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-22-weaknet-stress-egress-offline，来源锚点 Junie 文档，算例/预算种子 3156 示例：帧长 44 B、CRC16=0x3A14、RSSI -61 dBm、退避 2 s、输入约 676 token/输出约 396 token（示例单价折算 USD 0.000678）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3156 示例：帧长 44 B、CRC16=0x3A14、RSSI -61 dBm、退避 2 s、输入约 676 token/输出约 396 token（示例单价折算 USD 0.000678） 仅用于说明计算口径。核验口径 D01-deepen-022：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-deepen-022：先执行 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-deepen-022）：核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-deepen-022）：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制…；次级风险代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D01-deepen-022）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-deepen-022）：下次重跑 `工具窗打开 Junie，输入任务并选择 Plan/Execute`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D01-deepen-022）

以下命令按串口 AT 模组与 UART 日志排错与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-022）（补充：见「深化：JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）——网络出口、代理与离线回退」）。

```bash
工具窗打开 Junie，输入任务并选择 Plan/Execute
使用 @file 引用上下文
在设置中配置 Junie 的模型与审批行为。
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
# 证据保存与校验：种子 3156 示例：帧长 44 B、CRC16=0x3A14、RSSI -61 dBm、退避 2 s、输入约 676 token/输出约 396 token（示例单价折算 USD 0.000678）
sha256sum evidence_D01-deepen-022.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-022）

```json
{
  "tool": "JetBrains Junie",
  "version": "2026-12 当前版本",
  "aspect": "网络出口、代理与离线回退",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用。",
  "data_terms": "代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择。",
  "limit": "读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制。"
}
```

## 风险与证据矩阵（D01-deepen-022）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：JetBrains Junie 事实卡…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「深化：JetBrains Junie 事实卡…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「深化：JetBrains Junie 事实卡…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「深化：JetBrains Junie 事实卡…」核对：核验 JetBrains Junie 官方价格/版本/许可/数据条款… | 是否满足「核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16… | 命令 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 输出/日志 | 通过 / 需复核（D01-deepen-022） |
| 检查维度 5 | 「深化：JetBrains Junie 事实卡…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 输出/日志 | 通过 / 需复核（D01-deepen-022） |

## 资源与成本口径（D01-deepen-022）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 676 token / 输出约 396 token | 按示例单价折算 USD 0.000678；种子 3156 示例：帧长 44 B、CRC16=0x3A14、RSSI -61 dBm、退避 2 s、输入约 676 token/输出约 396 token（示例单价折算 USD 0.000678） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -61 dBm，帧长 44 B，CRC16=0x3A14 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-022 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D01-deepen-022）

- **误区 1：** 把「默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-022）。纠正：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI…（记录 D01-deepen-022）。
- **误区 2：** 未核对版本与来源就引用参数：Junie 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D01-deepen-022）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D01-deepen-022）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖代码与上下文发往 JetBrains AI 服务或所选 provider…，必须保留失败输出与 diff（D01-deepen-022）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-022）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3156 示例：帧长 44 B、CRC16=0x3A14、RSSI -61 dBm、退避 2 s、输入约 676 token/输出约 396 token（示例单价折算 USD 0.000678） 仅作口径说明，上板需仪器与环境记录（D01-deepen-022）。纠正：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制…（记录 D01-deepen-022）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-022）。纠正：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI…（记录 D01-deepen-022）。

## 签字前检查（D01-deepen-022）

- [ ] 核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-022）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-022）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-022）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-022）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-022）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-022）
- [ ] 已保存 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-022）
- [ ] 已核对 Junie 文档的适用版本/章节并标注来源（D01-deepen-022）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-022）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-022）

## 相关页面（D01-deepen-022）

- 基础页：[r05-022-tool-22-weaknet-stress.md](r05-022-tool-22-weaknet-stress.md)
- 同模块关联：[r05-deepen-005-tool-05-team-seat-cross-tool.md](r05-deepen-005-tool-05-team-seat-cross-tool.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与核验日期（D01-deepen-022）

以下来源用于「深化：JetBrains Junie 事实卡：弱网与并发压测…」 口径核对（记录 D01-deepen-022），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-022）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-022）
- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-022）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-022）

---

**上一篇**：[JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界—](./r05-deepen-021-tool-21-failure-postmortem-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Zed 自动化脚本与批处理评估：从官方来源到无线项目验收——抓包/串口命令审批与沙箱](./r05-deepen-023-tool-23-automation-capture-perm.md)
