---
title: "深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘"
description: "失败案例复盘：围绕「串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战」补充串口 AT 模组与 UART 日志排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-091-min-repro-at-uart.md"
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘

「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-091）。本页按最小可复现构建组织：验收命令为 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」）。」，核验日期 2026-12-16；算例口径种子 3912 示例：帧长 80 B、CRC16=0x98C8、RSSI -47 dBm、退避 4 s、输入约 1432 token/输出约 192 token（示例单价折算 USD 0.00066）。

## 本页信息卡：深化：串口 AT 模组与 UART…（D05-deepen-091）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D05-deepen-091 |
| 主题焦点 | 失败案例复盘：围绕「串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战」补充串口 AT 模组与 UART 日志排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-091 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D05-deepen-091 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D05-deepen-091 |
| 主验证命令 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` · 记录 D05-deepen-091 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。· 记录 D05-deepen-091 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D05-deepen-091 |

## 故障现象与参数对照：深化：串口 AT 模组与 UART…（D05-deepen-091）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D05-deepen-091） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3912 示例：帧长 80 B、CRC16=0x98C8、RSSI -47 dBm、退避 4 s、输入约 1432 token/输出约 192 token（示例单价折算 USD 0.00066） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-091 的版本、链接与复查周期 |

## 可核验事实（10 条）（D05-deepen-091）

- **事实 1：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D05-deepen-091）
- **事实 2：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-deepen-091）
- **事实 3：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D05-deepen-091）
- **事实 4：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-deepen-091）
- **事实 5：** +IPD,<len>:<data> 为接收数据前缀，必须按 <len> 读取后续字节，不能按行读取（payload 可能含 CR/LF）。（D05-deepen-091）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-deepen-091）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-deepen-091）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-091）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-deepen-091）
- **事实 10：** 种子 3912 示例：帧长 80 B、CRC16=0x98C8、RSSI -47 dBm、退避 4 s、输入约 1432 token/输出约 192 token（示例单价折算 USD 0.00066）（D05-deepen-091）

## 对象拆解与边界：深化：串口 AT 模组与 UART…（D05-deepen-091）

对「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」而言（D05-deepen-091），最省时间的顺序是先核对 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按最小可复现构建执行并保留 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出。（记录 S3912-5114/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S3912-5114/2）

现场核对项（D05-deepen-091）：波特率不匹配或 TX/RX 未交叉/未共地，同时保留 S3912-5114 的原始输出。工作底稿里应保留这一条：SSID/密码中的引号、逗号、反斜杠未转义（D05-deepen-091 / S3912-5114）。把以下内容写入 D05-deepen-091 的复现记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（S3912-5114）。

从风险控制角度，写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包；在 D05-deepen-091 中把它写成失败注入或回归用例（S3912-5114）。面向串口 AT 模组与 UART 日志排错的交叉验证：把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录，与 S3912-5114 对应的日志/抓包时间窗一并归档（D05-deepen-091）。记录 D05-deepen-091/S3912-5114 的示例参数：80 B 帧、0x98C8 校验、-47 dBm、4 s 退避、1432/192 token（USD 0.00066）。

执行顺序采用单变量：先记录基线 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」）。（记录 S3912-5114/3） 验收以「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」）。（记录 S3912-5114/4）

复核 D05-deepen-091 时逐字确认：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-deepen-091）（S3912-5114）。另一条可核验信息：TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK（补充：见「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」）。（D05-deepen-091）；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D05-deepen-091 / S3912-5114）（补充：见「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」）。对 D05-deepen-091 而言，最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-deepen-091），这是后续判定与回归的依据（S3912-5114）。对 D05-deepen-091 的预算口径（S3912-5114）：输入 1432 token、输出 192 token、折算 USD 0.00066；伴随 0x98C8/80 B/-47 dBm/4 s 的复算参数。

「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」（D05-deepen-091）不假设读者记住手册细节，先把串口 AT 模组与 UART 日志排错的寄存器/协议字段与最小可复现构建的观测点放到同一证据目录。（记录 S3912-5114/5） 本页 S3912-5114 复算样例：0x98C8（CRC16）、80 B 载荷、-47 dBm、4 s、1432/192 token、USD 0.00066，记录于 D05-deepen-091。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」）。（记录 S3912-5114/6）

本页证据要求写明：一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-091），并据此记录 S3912-5114。结合串口 AT 模组与 UART 日志排错的现场条件，种子 3912 示例：帧长 80 B、CRC16=0x98C8、RSSI -47 dBm、退避 4 s、输入约 1432 token/输出约 192 token（示例单价折算 USD 0.00066）（D05-deepen-091）；在 D05-deepen-091 中以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 复验并登记 S3912-5114。复核清单第 D05-deepen-091 项：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE（编号 S3912-5114）。

## 关键结论与口径（8 条）（D05-deepen-091）

1. **范围与完成定义。** 「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」的第一约束是边界：对象串口 AT 模组与 UART 日志排错，方法最小可复现构建，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-091：对象串口 AT 模组与 UART 日志排错，方法最小可复现构建，验收命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`。
2. **输入证据与上下文。** 把 ESP-AT 文档的适用版本、章节与本地 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 min-repro-at-uart-failure-postmortem，来源锚点 ESP-AT 文档，算例/预算种子 3912 示例：帧长 80 B、CRC16=0x98C8、RSSI -47 dBm、退避 4 s、输入约 1432 token/输出约 192 token（示例单价折算 USD 0.00066）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-091：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-091：先执行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-091）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：波特率不匹配或 TX/RX 未交叉/未共地；次级风险：AT 命令未以 CRLF 结尾或发送过快未等响应。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-091）：波特率不匹配或 TX/RX 未交叉/未共地；次级风险 AT 命令未以 CRLF 结尾或发送过快未等响应。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-091）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-091）：下次重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-deepen-091）

以下命令按串口 AT 模组与 UART 日志排错与最小可复现构建的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-091）（补充：见「深化：串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘」）。

```bash
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
AT+CWMODE=1
AT+CWJAP="lab-ap","pass1234"
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3912 示例：帧长 80 B、CRC16=0x98C8、RSSI -47 dBm、退避 4 s、输入约 1432 token/输出约 192 token（示例单价折算 USD 0.00066）
sha256sum evidence_D05-deepen-091.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-091）

```text
# 观测点：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量
# 假设 1：波特率不匹配或 TX/RX 未交叉/未共地
# 假设 2：AT 命令未以 CRLF 结尾或发送过快未等响应
# 预期日志样例：AT+CWMODE=1 OK
# 注入/回退：把波特率改为 9600 观察乱码 → 采集证据 → 恢复环境
# 判定：上电 2 s 内 AT 返回 OK
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 风险与证据矩阵（D05-deepen-091）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：串口 AT 模组与 UART…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「深化：串口 AT 模组与 UART…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「深化：串口 AT 模组与 UART…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「深化：串口 AT 模组与 UART…」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。| 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-deepen-091） |
| 检查维度 5 | 「深化：串口 AT 模组与 UART…」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-deepen-091） |

## 预算、重试与时间口径（D05-deepen-091）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1432 token / 输出约 192 token | 按示例单价折算 USD 0.00066；种子 3912 示例：帧长 80 B、CRC16=0x98C8、RSSI -47 dBm、退避 4 s、输入约 1432 token/输出约 192 token（示例单价折算 USD 0.00066） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 80 B，CRC16=0x98C8 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-091 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-deepen-091）

- **误区 1：** 把「波特率不匹配或 TX/RX 未交叉/未共地」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-091）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-deepen-091）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D05-deepen-091）。纠正：SSID/密码中的引号、逗号、反斜杠未转义（记录 D05-deepen-091）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 命令未以 CRLF 结尾或发送过快未等响应，必须保留失败输出与 diff（D05-deepen-091）。纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-deepen-091）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3912 示例：帧长 80 B、CRC16=0x98C8、RSSI -47 dBm、退避 4 s、输入约 1432 token/输出约 192 token（示例单价折算 USD 0.00066） 仅作口径说明，上板需仪器与环境记录（D05-deepen-091）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D05-deepen-091）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-091）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-deepen-091）。

## 核对清单（D05-deepen-091）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-deepen-091）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-deepen-091）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-deepen-091）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-deepen-091）
- [ ] 上电 2 s 内 AT 返回 OK（D05-deepen-091）
- [ ] AT+GMR 返回版本信息（D05-deepen-091）
- [ ] 已保存 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出、退出码与版本/日期（2026-12-16…（D05-deepen-091）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D05-deepen-091）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-091）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-091）

## 相关条目（D05-deepen-091）

- 基础页：[r05-091-min-repro-at-uart.md](r05-091-min-repro-at-uart.md)
- 同模块关联：[r05-deepen-029-register-diff-mqtt-tls-upgrade-regression.md](r05-deepen-029-register-diff-mqtt-tls-upgrade-regression.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-091）

以下来源用于「深化：串口 AT 模组与 UART 日志排错的最小可复现构建…」 口径核对（记录 D05-deepen-091），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-091）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-091）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-091）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-091）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-091）

---

**上一篇**：[面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照](./r05-deepen-090-fix-regression-ota-update-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册——弱网与并发压测](./r05-deepen-092-logs-breakpoints-at-uart-weaknet-stress.md)
