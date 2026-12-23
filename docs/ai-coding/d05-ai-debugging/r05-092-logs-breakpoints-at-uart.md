---
title: "串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册"
description: "串口 AT 模组与 UART 日志排错场景下的日志分级与断点调试：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册

「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-092）。本页按日志分级与断点调试组织：验收命令为 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，通过标准为「在状态入口/出口、错误分支与超时点加结构化日志（键=值）（补充：见「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」）。」，核验日期 2026-12-16；算例口径种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786）。

## 场景事实卡：串口 AT 模组与 UART 日志排错…（D05-new-092）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D05-new-092 |
| 主题焦点 | 串口 AT 模组与 UART 日志排错场景下的日志分级与断点调试：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-092 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D05-new-092 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D05-new-092 |
| 主验证命令 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` · 记录 D05-new-092 |
| 验收指标 | 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。· 记录 D05-new-092 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D05-new-092 |

## 协议字段与现象速查：串口 AT 模组与 UART 日志排错…（D05-new-092）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D05-new-092） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-092 的版本、链接与复查周期 |

## 事实与参数记录（D05-new-092）

- **事实 1：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D05-new-092）
- **事实 2：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-092）
- **事实 3：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D05-new-092）
- **事实 4：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-092）
- **事实 5：** +IPD,<len>:<data> 为接收数据前缀，必须按 <len> 读取后续字节，不能按行读取（payload 可能含 CR/LF）。（D05-new-092）
- **事实 6：** 日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-new-092）
- **事实 7：** 日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-new-092）
- **事实 8：** 断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-new-092）
- **事实 9：** gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace。（D05-new-092）
- **事实 10：** 种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786）（D05-new-092）

## 场景拆解与工程边界：串口 AT 模组与 UART 日志排错…（D05-new-092）

「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」（D05-new-092）不假设读者记住手册细节，先把串口 AT 模组与 UART 日志排错的寄存器/协议字段与日志分级与断点调试的观测点放到同一证据目录。（记录 S3996-9205/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-AT 文档的版本与访问日期。（记录 S3996-9205/2）

在 D05-new-092 的核查（编号 S3996-9205）中，波特率不匹配或 TX/RX 未交叉/未共地。现场记录要点：SSID/密码中的引号、逗号、反斜杠未转义；填写时附上 D05-new-092 与编号 S3996-9205。记录 D05-new-092 的关键前提：在状态入口/出口、错误分支与超时点加结构化日志（键=值）；对应 S3996-9205 的证据文件。

面向串口 AT 模组与 UART 日志排错的交叉验证：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希，与 S3996-9205 对应的日志/抓包时间窗一并归档（D05-new-092）。从串口 AT 模组与 UART 日志排错的观测点出发，把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异；D05-new-092 的复跑结果记入 S3996-9205。示例值核对行（D05-new-092 / S3996-9205）：44 B、CRC16=0x86DC、-76 dBm、退避 2 s、token 1516/276、费用 USD 0.000786。

风险前置检查：波特率不匹配或 TX/RX 未交叉/未共地；同时避免 AT 命令未以 CRLF 结尾或发送过快未等响应（补充：见「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」）。两项都要写成失败注入或回归用例（补充：见「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」）。（记录 S3996-9205/3） 本页 D05-new-092 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3996-9205/4）

围绕 D05-new-092，ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-092）；该条对应记录编号 S3996-9205。另一条可核验信息：TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK（补充：见「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」）。（D05-new-092）；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D05-new-092 / S3996-9205）（补充：见「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」）。工作底稿里应保留这一条：日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG（补充：见「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」）。（D05-new-092）（D05-new-092 / S3996-9205）。记录 D05-new-092/S3996-9205 的示例参数：44 B 帧、0x86DC 校验、-76 dBm、2 s 退避、1516/276 token（USD 0.000786）。

页面 D05-new-092 面向需要交付结果的读者：核心是串口 AT 模组与 UART 日志排错的日志分级与断点调试，参数按 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 核对，种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786）。（记录 S3996-9205/5） 本页 D05-new-092 的种子算例（S3996-9205）：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（USD 0.000786）。最终交付包含：证据包、命令记录、种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786） 的预算说明、风险清单与验收签字。（记录 S3996-9205/6）

复核清单第 D05-new-092 项：断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-new-092）（编号 S3996-9205）。结合串口 AT 模组与 UART 日志排错的现场条件，种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786）（D05-new-092）；在 D05-new-092 中以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 复验并登记 S3996-9205。围绕 D05-new-092，AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE；该条对应记录编号 S3996-9205。

## 关键结论与口径（8 条）（D05-new-092）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-092：对象串口 AT 模组与 UART 日志排错，方法日志分级与断点调试，验收命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 logs-breakpoints-at-uart，来源锚点 ESP-AT 文档，算例/预算种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786）。
3. **事实参数与口径。** 引用官方来源 ESP-AT 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-092：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-092：先执行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-092）：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-092）：波特率不匹配或 TX/RX 未交叉/未共地；次级风险 AT 命令未以 CRLF 结尾或发送过快未等响应。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-092）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-092）：下次重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D05-new-092）

以下命令按串口 AT 模组与 UART 日志排错与日志分级与断点调试的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-092）（补充：见「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册」）。

```bash
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
AT+CWMODE=1
AT+CWJAP="lab-ap","pass1234"
# 日志分级与断点调试 记录：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786）
sha256sum evidence_D05-new-092.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-092）

```text
# 观测点：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量
# 假设 1：波特率不匹配或 TX/RX 未交叉/未共地
# 假设 2：AT 命令未以 CRLF 结尾或发送过快未等响应
# 预期日志样例：AT+CWMODE=1 OK
# 注入/回退：把波特率改为 9600 观察乱码 → 采集证据 → 恢复环境
# 判定：上电 2 s 内 AT 返回 OK
# 方法要点：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。
```

## 核对、判定与证据矩阵（D05-new-092）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「串口 AT 模组与 UART 日志排错…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「串口 AT 模组与 UART 日志排错…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「串口 AT 模组与 UART 日志排错…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「串口 AT 模组与 UART 日志排错…」核对：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。| 是否满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-092） |
| 检查维度 5 | 「串口 AT 模组与 UART 日志排错…」核对：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。| 是否满足「编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-092） |

## 预算、重试与时间口径（D05-new-092）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1516 token / 输出约 276 token | 按示例单价折算 USD 0.000786；种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 44 B，CRC16=0x86DC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-092 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-new-092）

- **误区 1：** 把「波特率不匹配或 TX/RX 未交叉/未共地」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-092）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-092）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D05-new-092）。纠正：SSID/密码中的引号、逗号、反斜杠未转义（记录 D05-new-092）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 命令未以 CRLF 结尾或发送过快未等响应，必须保留失败输出与 diff（D05-new-092）。纠正：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联（记录 D05-new-092）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3996 示例：帧长 44 B、CRC16=0x86DC、RSSI -76 dBm、退避 2 s、输入约 1516 token/输出约 276 token（示例单价折算 USD 0.000786） 仅作口径说明，上板需仪器与环境记录（D05-new-092）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D05-new-092）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-092）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-092）。

## 签字前检查（D05-new-092）

- [ ] 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。（D05-new-092）
- [ ] 编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。（D05-new-092）
- [ ] 用 idf.py monitor / gdb-multiarch / J-Link RTT 实时查看，必要时设置条件断点。（D05-new-092）
- [ ] 把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异。（D05-new-092）
- [ ] 上电 2 s 内 AT 返回 OK（D05-new-092）
- [ ] AT+GMR 返回版本信息（D05-new-092）
- [ ] 已保存 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-092）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D05-new-092）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-092）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-092）

## 关联阅读（D05-new-092）

- 配套深化页：[r05-deepen-092-logs-breakpoints-at-uart-weaknet-stress.md](r05-deepen-092-logs-breakpoints-at-uart-weaknet-stress.md)
- 同模块关联：[r05-018-fault-inject-ble-gatt.md](r05-018-fault-inject-ble-gatt.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-092）

以下来源用于「串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手…」 口径核对（记录 D05-new-092），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-092）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-092）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-092）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-092）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-092）

---

**上一篇**：[串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战](./r05-091-min-repro-at-uart.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收](./r05-093-core-dump-at-uart.md)
