---
title: "MCP 抓包工具设计：AT/UART R05 实战"
description: "把 tcpdump/tshark 封装成 MCP 工具：参数校验、超时、输出裁剪与脱敏；结合 串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART /…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r05", "MCP/工具调用/Agent/Skills", "新写", "at-uart", "topic/uart"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MCP 抓包工具设计：AT/UART R05 实战

「MCP 抓包工具设计：AT/UART R05 实战」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-new-001）。 本页按 MCP 抓包工具设计 组织：验收命令为 `tshark -r cap.pcap -q -z io,stat,1`，通过标准为「参数白名单与超时生效」，核验日期 2026-12-16；算例口径 种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543）。

## 输入与约束锚点：MCP 抓包工具设计：AT/UART…（D09-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D09-new-001 |
| 主题焦点 | 把 tcpdump/tshark 封装成 MCP 工具：参数校验、超时、输出裁剪与脱敏；结合 串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT… · 记录 D09-new-001 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D09-new-001 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D09-new-001 |
| 主验证命令 | `tshark -r cap.pcap -q -z io,stat,1` · 记录 D09-new-001 |
| 验收指标 | 参数白名单与超时生效 · 记录 D09-new-001 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D09-new-001 |

## 现场速查卡：MCP 抓包工具设计：AT/UART R05…（D09-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D09-new-001） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-new-001 的版本、链接与复查周期 |

## 事实与参数记录（D09-new-001）

- **事实 1：** 工具 schema 显式限制接口名/过滤表达式/时长/文件大小，禁止任意 shell 拼接。（D09-new-001）
- **事实 2：** 抓包工具返回摘要（包数、重传、错误、关键字段）与 pcap 路径，不返回整段万行日志。（D09-new-001）
- **事实 3：** 必须设置最大时长（如 30 s）与最大包数（如 5000），超时自动停止并返回部分结果。（D09-new-001）
- **事实 4：** 抓包内容可能含凭据，返回给模型前脱敏并标注不可信数据边界。（D09-new-001）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D09-new-001）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D09-new-001）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D09-new-001）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D09-new-001）
- **事实 9：** 把 tcpdump/tshark 封装成 MCP 工具：参数校验、超时、输出裁剪与脱敏：本页采用 串口 AT 模组与 UART 日志排错 作为落地对象，示例值均标注条件（D09-new-001）
- **事实 10：** 种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543）（D09-new-001）

## 场景拆解与工程边界：MCP 抓包工具设计：AT/UART…（D09-new-001）

阅读「MCP 抓包工具设计：AT/UART R05 实战」（D09-new-001）前先确认 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按 MCP 抓包工具设计 收集证据并运行 `tshark -r cap.pcap -q -z io,stat,1`。（记录 S9178-2905/1） 如果 ESP-AT 文档 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S9178-2905/2）

现场核对项（D09-new-001）：抓包内容可能含凭据，返回给模型前脱敏并标注不可信数据边界。（D09-new-001），同时保留 S9178-2905 的原始输出。 在 D09-new-001 的证据表中补一行：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D09-new-001）（编号 S9178-2905）。 对 D09-new-001 而言，TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D09-new-001），这是后续判定与回归的依据（S9178-2905）。

面向 串口 AT 模组与 UART 日志排错，把 tcpdump/tshark 封装成 MCP 工具：参数校验、超时、输出裁剪与脱敏：本页采用 串口 AT 模组与 UART 日志排错 作为落地对象，示例值均标注条件（D09-new-001）；若偏差超阈值，按 D09-new-001 的步骤回退（S9178-2905）。 从风险控制角度，UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节；在 D09-new-001 中把它写成失败注入或回归用例（S9178-2905）。 本页 S9178-2905 复算样例：0xD3BA（CRC16）、66 B 载荷、-88 dBm、8 s、1098/178 token、USD 0.000543，记录于 D09-new-001。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「MCP 抓包工具设计：AT/UART R05 实战」）。（记录 S9178-2905/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 串口 AT 模组与 UART 日志排错 故障先读本页清单避免重复踩坑。（记录 S9178-2905/4）

本页证据要求写明：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入，并据此记录 S9178-2905。 从 串口 AT 模组与 UART 日志排错 的观测点出发，典型故障现象：AT 无响应/乱码；D09-new-001 的复跑结果记入 S9178-2905。 对 D09-new-001 的验收而言，典型故障现象：AT+CIPSEND 后无 SEND OK；核对通过后登记 S9178-2905。 记录 D09-new-001/S9178-2905 的示例参数：66 B 帧、0xD3BA 校验、-88 dBm、8 s 退避、1098/178 token（USD 0.000543）。

D09-new-001 记录的对象为 串口 AT 模组与 UART 日志排错，主验证命令 `tshark -r cap.pcap -q -z io,stat,1`；本文用 MCP 抓包工具设计 组织事实、操作与反例，种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543）。（记录 S9178-2905/5） 编号 S9178-2905（D09-new-001）的算例条件：CRC16=0xD3BA，帧长 66 B，信号 -88 dBm，重试退避 8 s，预算 1098+178 token（USD 0.000543）。 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「MCP 抓包工具设计：AT/UART R05 实战」）。（记录 S9178-2905/6）

复核 D09-new-001 时逐字确认：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK（S9178-2905）。 另一条可核验信息：把含凭据的 payload 原文返回模型；它决定 串口 AT 模组与 UART 日志排错 的排错顺序与回退点（D09-new-001 / S9178-2905）。 在 D09-new-001 的证据表中补一行：定义 MCP tool schema（interface, filter, duration_s, max_packets）（编号 S9178-2905）。

## 实践要点速览（8 条）（D09-new-001）

1. **范围与完成定义。** 「MCP 抓包工具设计：AT/UART R05 实战」的第一约束是边界：对象 串口 AT 模组与 UART 日志排错，方法 MCP 抓包工具设计，禁止把示例值当实测，任何范围外优化另立任务。 记录 D09-new-001：对象 串口 AT 模组与 UART 日志排错，方法 MCP 抓包工具设计，验收命令 `tshark -r cap.pcap -q -z io,stat,1`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 mcp-tcpdump-tool，来源锚点 ESP-AT 文档，算例/预算 种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543） 仅用于说明计算口径。 核验口径 D09-new-001：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D09-new-001：先执行 `tshark -r cap.pcap -q -z io,stat,1` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D09-new-001）：参数白名单与超时生效；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D09-new-001）：过滤参数命令注入；次级风险 无限抓包占用磁盘/会话。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D09-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tshark -r cap.pcap -q -z io,stat,1` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D09-new-001）：下次重跑 `tshark -r cap.pcap -q -z io,stat,1`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D09-new-001）

以下命令按 串口 AT 模组与 UART 日志排错 与 MCP 抓包工具设计 的路径改写后执行，输出与版本需保存到证据目录（记录 D09-new-001）（补充：见「MCP 抓包工具设计：AT/UART R05 实战」）。

```bash
tshark -r cap.pcap -q -z io,stat,1
tshark -r cap.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number
tcpdump -i eth0 -c 100 -w cap.pcap
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543）
sha256sum evidence_D09-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-new-001）

```json
{
  "topic": "mcp-tcpdump-tool",
  "domain": "at-uart",
  "steps": [
    "定义 MCP tool schema（interface, filter, duration_s, max_packets）。",
    "实现白名单参数校验与超时终止。"
  ],
  "checks": [
    "参数白名单与超时生效",
    "输出摘要 <4 KB 且可定位",
    "脱敏检查 0 命中"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D09-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MCP 抓包工具设计：AT/UART R05 实战」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「MCP 抓包工具设计：AT/UART R05 实战」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「MCP 抓包工具设计：AT/UART R05 实战」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「MCP 抓包工具设计：AT/UART R05 实战」核对：参数白名单与超时生效 | 是否满足「参数白名单与超时生效」 | 命令 `tshark -r cap.pcap -q -z io,stat,1` 输出/日志 | 通过 / 需复核（D09-new-001） |
| 检查维度 5 | 「MCP 抓包工具设计：AT/UART R05 实战」核对：输出摘要 <4 KB 且可定位 | 是否满足「输出摘要 <4 KB 且可定位」 | 命令 `tshark -r cap.pcap -q -z io,stat,1` 输出/日志 | 通过 / 需复核（D09-new-001） |

## 成本与时间口径（D09-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1098 token / 输出约 178 token | 按示例单价折算 USD 0.000543；种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 66 B，CRC16=0xD3BA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D09-new-001）

- **误区 1：** 把「过滤参数命令注入」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-new-001）。 纠正：无限抓包占用磁盘/会话（记录 D09-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档 的适用版本/章节需与 串口 AT 模组与 UART 日志排错 匹配（D09-new-001）。 纠正：把含凭据的 payload 原文返回模型（记录 D09-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 无限抓包占用磁盘/会话，必须保留失败输出与 diff（D09-new-001）。 纠正：大输出撑爆上下文（记录 D09-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9178 示例：帧长 66 B、CRC16=0xD3BA、RSSI -88 dBm、退避 8 s、输入约 1098 token/输出约 178 token（示例单价折算 USD 0.000543） 仅作口径说明，上板需仪器与环境记录（D09-new-001）。 纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D09-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-new-001）。 纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D09-new-001）。

## 签字前检查（D09-new-001）

- [ ] 参数白名单与超时生效（D09-new-001）
- [ ] 输出摘要 <4 KB 且可定位（D09-new-001）
- [ ] 脱敏检查 0 命中（D09-new-001）
- [ ] 错误有结构化返回码（D09-new-001）
- [ ] 上电 2 s 内 AT 返回 OK（D09-new-001）
- [ ] AT+GMR 返回版本信息（D09-new-001）
- [ ] 已保存 `tshark -r cap.pcap -q -z io,stat,1` 的原始输出、退出码与版本/日期（2026-12-16）（D09-new-001）
- [ ] 已核对 ESP-AT 文档 的适用版本/章节并标注来源（D09-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-new-001）

## 相关页面（D09-new-001）

- R05 配套深化页：[r05-deepen-001-mcp-tcpdump-tool-weaknet-stress.md](r05-deepen-001-mcp-tcpdump-tool-weaknet-stress.md)
- R05 原位补强原页：[r01-003-permissions-tools.md](r01-003-permissions-tools.md)
- 同模块关联：[r05-006-mcp-log-analyzer.md](r05-006-mcp-log-analyzer.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 来源与口径核对（D09-new-001）

以下来源用于「MCP 抓包工具设计：AT/UART R05 实战」R05 口径核对（记录 D09-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）
