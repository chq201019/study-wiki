---
title: "深化：Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收」补充串口 AT 模组与 UART 日志排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-093-core-dump-at-uart.md"
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收——自动化脚本与批处理

「深化：Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-093）。本页按 Core Dump 与回溯分析组织：验收命令为 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「深化：Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收——自动化脚本与批处理」）。」，核验日期 2026-12-16；算例口径种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951）。

## 事实与参数锚点：深化：Core Dump 与回溯分析…（D05-deepen-093）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D05-deepen-093 |
| 主题焦点 | 自动化脚本与批处理：围绕「Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收」补充串口 AT 模组与 UART 日志排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-093 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D05-deepen-093 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D05-deepen-093 |
| 主验证命令 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` · 记录 D05-deepen-093 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-deepen-093 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D05-deepen-093 |

## 关键字段与命令速查表：深化：Core Dump 与回溯分析：串口…（D05-deepen-093）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D05-deepen-093） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-093 的版本、链接与复查周期 |

## 可核验事实清单（D05-deepen-093）

- **事实 1：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D05-deepen-093）
- **事实 2：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-deepen-093）
- **事实 3：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D05-deepen-093）
- **事实 4：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-deepen-093）
- **事实 5：** +IPD,<len>:<data> 为接收数据前缀，必须按 <len> 读取后续字节，不能按行读取（payload 可能含 CR/LF）。（D05-deepen-093）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-093）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-deepen-093）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-093）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-deepen-093）
- **事实 10：** 种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951）（D05-deepen-093）

## 工程边界与上下文：深化：Core Dump 与回溯分析…（D05-deepen-093）

本页 D05-deepen-093 的讨论边界限定在串口 AT 模组与 UART 日志排错：不做无关 refactor，只围绕 Core Dump 与回溯分析收集可验证证据，种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951）。（记录 S4106-8683/1） 关键参数包括 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，寄存器/协议字段涉及 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S4106-8683/2）

围绕 D05-deepen-093，日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK；该条对应记录编号 S4106-8683。记录 D05-deepen-093 的关键前提：波特率不匹配或 TX/RX 未交叉/未共地；对应 S4106-8683 的证据文件。将 SSID/密码中的引号、逗号、反斜杠未转义列为 D05-deepen-093 的必填证据（编号 S4106-8683）。

从风险控制角度，用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单；在 D05-deepen-093 中把它写成失败注入或回归用例（S4106-8683）。在串口 AT 模组与 UART 日志排错任务里，确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯，随后用 D05-deepen-093/S4106-8683 的记录对照预期。本页 D05-deepen-093 的种子算例（S4106-8683）：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（USD 0.000951）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-AT 文档的版本与访问日期（补充：见「深化：Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收——自动化脚本与批处理」）。（记录 S4106-8683/3） 本页算例/预算口径：种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4106-8683/4）

把以下内容写入 D05-deepen-093 的复现记录：修复后用同一压力用例回归并确认不再产生新的 coredump（S4106-8683）。把上述事实落到串口 AT 模组与 UART 日志排错场景：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-deepen-093），最终以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 输出复核（D05-deepen-093 / S4106-8683）。现场核对项（D05-deepen-093）：TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-deepen-093），同时保留 S4106-8683 的原始输出。本页 S4106-8683 复算样例：0xD0EA（CRC16）、34 B 载荷、-76 dBm、2 s、1626/386 token、USD 0.000951，记录于 D05-deepen-093。

把「深化：Core Dump 与回溯分析：串口 AT 模组与 UART…」当作一次可复跑的小工程（D05-deepen-093）：对象串口 AT 模组与 UART 日志排错，关键约束 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，并用 Core Dump 与回溯分析固定变量。（记录 S4106-8683/5） 编号 S4106-8683（D05-deepen-093）的算例条件：CRC16=0xD0EA，帧长 34 B，信号 -76 dBm，重试退避 2 s，预算 1626+386 token（USD 0.000951）。验收以「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「深化：Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收——自动化脚本与批处理」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收——自动化脚本与批处理」）。（记录 S4106-8683/6）

在 D05-deepen-093 的证据表中补一行：ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-093）（编号 S4106-8683）。面向串口 AT 模组与 UART 日志排错，Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-093）；若偏差超阈值，按 D05-deepen-093 的步骤回退（S4106-8683）。具体到 D05-deepen-093：种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951）（D05-deepen-093）。

## 操作要点（8 条）（D05-deepen-093）

1. **范围与完成定义。** 「深化：Core Dump 与回溯分析：串口 AT 模组与 UART…」的第一约束是边界：对象串口 AT 模组与 UART 日志排错，方法 Core Dump 与回溯分析，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-093：对象串口 AT 模组与 UART 日志排错，方法 Core Dump 与回溯分析，验收命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 core-dump-at-uart-automation，来源锚点 ESP-AT 文档，算例/预算种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951）。
3. **事实参数与口径。** 引用官方来源 ESP-AT 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-093：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-093：先执行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-093）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-093）：波特率不匹配或 TX/RX 未交叉/未共地；次级风险 AT 命令未以 CRLF 结尾或发送过快未等响应。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951） 记录。边界记录（D05-deepen-093）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-093）：下次重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-deepen-093）

以下命令按串口 AT 模组与 UART 日志排错与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-093）（补充：见「深化：Core Dump 与回溯分析：串口 AT 模组与 UART 日志排错场景的操作与验收——自动化脚本与批处理」）。

```bash
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
AT+CWMODE=1
AT+CWJAP="lab-ap","pass1234"
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951）
sha256sum evidence_D05-deepen-093.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-093）

```text
# 观测点：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量
# 假设 1：波特率不匹配或 TX/RX 未交叉/未共地
# 假设 2：AT 命令未以 CRLF 结尾或发送过快未等响应
# 预期日志样例：AT+CWMODE=1 OK
# 注入/回退：把波特率改为 9600 观察乱码 → 采集证据 → 恢复环境
# 判定：上电 2 s 内 AT 返回 OK
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 风险与证据矩阵（D05-deepen-093）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Core Dump 与回溯分析：串口 AT…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「深化：Core Dump 与回溯分析：串口 AT…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「深化：Core Dump 与回溯分析：串口 AT…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「深化：Core Dump 与回溯分析：串口 AT…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-deepen-093） |
| 检查维度 5 | 「深化：Core Dump 与回溯分析：串口 AT…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-deepen-093） |

## token/重试预算表（D05-deepen-093）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1626 token / 输出约 386 token | 按示例单价折算 USD 0.000951；种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 34 B，CRC16=0xD0EA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-093 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-deepen-093）

- **误区 1：** 把「波特率不匹配或 TX/RX 未交叉/未共地」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-093）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-deepen-093）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D05-deepen-093）。纠正：SSID/密码中的引号、逗号、反斜杠未转义（记录 D05-deepen-093）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 命令未以 CRLF 结尾或发送过快未等响应，必须保留失败输出与 diff（D05-deepen-093）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-deepen-093）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4106 示例：帧长 34 B、CRC16=0xD0EA、RSSI -76 dBm、退避 2 s、输入约 1626 token/输出约 386 token（示例单价折算 USD 0.000951） 仅作口径说明，上板需仪器与环境记录（D05-deepen-093）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D05-deepen-093）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-093）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-deepen-093）。

## 交付前自查（D05-deepen-093）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-deepen-093）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-deepen-093）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-deepen-093）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-deepen-093）
- [ ] 上电 2 s 内 AT 返回 OK（D05-deepen-093）
- [ ] AT+GMR 返回版本信息（D05-deepen-093）
- [ ] 已保存 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出、退出码与版本/日期（2026-12-16…（D05-deepen-093）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D05-deepen-093）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-093）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-093）

## 关联阅读（D05-deepen-093）

- 基础页：[r05-093-core-dump-at-uart.md](r05-093-core-dump-at-uart.md)
- 同模块关联：[r05-deepen-035-hypothesis-loop-coap-thread-egress-offline.md](r05-deepen-035-hypothesis-loop-coap-thread-egress-offline.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-093）

以下来源用于「深化：Core Dump 与回溯分析：串口 AT 模组与…」 口径核对（记录 D05-deepen-093），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-093）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-093）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-093）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-093）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-093）

---

**上一篇**：[串口 AT 模组与 UART 日志排错：日志分级与断点调试排错手册——弱网与并发压测](./r05-deepen-092-logs-breakpoints-at-uart-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位](./r05-deepen-094-git-bisect-at-uart-handoff.md)
