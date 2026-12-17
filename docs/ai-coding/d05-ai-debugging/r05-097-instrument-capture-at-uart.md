---
title: "串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战"
description: "串口 AT 模组与 UART 日志排错 场景下的抓包与仪器协作取证：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r05", "AI 辅助调试", "新写", "AI辅助调试", "at-uart", "topic/uart"]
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

# 串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战

「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-097）。 本页按 抓包与仪器协作取证 组织：验收命令为 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，通过标准为「确定观测点与触发条件，固定信道/波特率/采样率（补充：见「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战」）。」，核验日期 2026-12-16；算例口径 种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517）。

## 工程锚点表：串口 AT 模组与 UART…（D05-new-097）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D05-new-097 |
| 主题焦点 | 串口 AT 模组与 UART 日志排错 场景下的抓包与仪器协作取证：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-097 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D05-new-097 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D05-new-097 |
| 主验证命令 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` · 记录 D05-new-097 |
| 验收指标 | 确定观测点与触发条件，固定信道/波特率/采样率。 · 记录 D05-new-097 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D05-new-097 |

## 现场速查卡：串口 AT 模组与 UART…（D05-new-097）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D05-new-097） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-097 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-097）

- **事实 1：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D05-new-097）
- **事实 2：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-097）
- **事实 3：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D05-new-097）
- **事实 4：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-097）
- **事实 5：** +IPD,<len>:<data> 为接收数据前缀，必须按 <len> 读取后续字节，不能按行读取（payload 可能含 CR/LF）。（D05-new-097）
- **事实 6：** 抓包点覆盖空口、以太网/回环与串口三处，时间基准统一到同一主机或 NTP。（D05-new-097）
- **事实 7：** Wi-Fi 空口需 monitor mode 固定信道；BLE 用 sniffer 跟随连接；以太网用镜像口或 tcpdump -i any。（D05-new-097）
- **事实 8：** 逻辑分析仪用于 SPI/UART/I2C 时序与片选帧边界，示波器用于电源纹波与射频使能时序。（D05-new-097）
- **事实 9：** 抓包过滤器先宽后窄：先不过滤抓 100 包确认流量存在，再加 host/port/display filter。（D05-new-097）
- **事实 10：** 种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517）（D05-new-097）

## 问题背景与适用边界：串口 AT 模组与 UART…（D05-new-097）

页面 D05-new-097 以 串口 AT 模组与 UART 日志排错 为中心，不做范围外改动；主线 抓包与仪器协作取证，种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517）（补充：见「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战」）。（记录 S4481-6894/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-AT 文档 的版本与访问日期。（记录 S4481-6894/2）

围绕 D05-new-097，ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-097）；该条对应记录编号 S4481-6894。 工作底稿里应保留这一条：TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-097）（D05-new-097 / S4481-6894）。 在 D05-new-097 的证据表中补一行：抓包点覆盖空口、以太网/回环与串口三处，时间基准统一到同一主机或 NTP。（D05-new-097）（编号 S4481-6894）。

针对 抓包与仪器协作取证 的落地：Wi-Fi 空口需 monitor mode 固定信道；BLE 用 sniffer 跟随连接；以太网用镜像口或 tcpdump -i any（补充：见「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战」）。（D05-new-097）；把 D05-new-097 的判定结果写入 S4481-6894。 面向 串口 AT 模组与 UART 日志排错，抓包过滤器先宽后窄：先不过滤抓 100 包确认流量存在，再加 host/port/display filter。（D05-new-097）；若偏差超阈值，按 D05-new-097 的步骤回退（S4481-6894）。 对 D05-new-097 的预算口径（S4481-6894）：输入 601 token、输出 281 token、折算 USD 0.000517；伴随 0x1331/49 B/-66 dBm/2 s 的复算参数。

每条结论都对应 ESP-AT 文档 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-new-097）（补充：见「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战」）。（记录 S4481-6894/3） 本页算例/预算口径：种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4481-6894/4）

把以下内容写入 D05-new-097 的复现记录：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节（S4481-6894）。 结合 串口 AT 模组与 UART 日志排错 的现场条件，UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入；在 D05-new-097 中以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 复验并登记 S4481-6894。 现场核对项（D05-new-097）：典型故障现象：AT 无响应/乱码，同时保留 S4481-6894 的原始输出。 示例值核对行（D05-new-097 / S4481-6894）：49 B、CRC16=0x1331、-66 dBm、退避 2 s、token 601/281、费用 USD 0.000517。

页面 D05-new-097 以 串口 AT 模组与 UART 日志排错 为中心，不做范围外改动；主线 抓包与仪器协作取证，种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517）（补充：见「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战」）。（记录 S4481-6894/5） 编号 S4481-6894（D05-new-097）的算例条件：CRC16=0x1331，帧长 49 B，信号 -66 dBm，重试退避 2 s，预算 601+281 token（USD 0.000517）。 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 串口 AT 模组与 UART 日志排错 故障先读本页清单避免重复踩坑（补充：见「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战」）。（记录 S4481-6894/6）

在 D05-new-097 的证据表中补一行：典型故障现象：AT+CIPSEND 后无 SEND OK（编号 S4481-6894）。 从风险控制角度，日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK；在 D05-new-097 中把它写成失败注入或回归用例（S4481-6894）。 将 波特率不匹配或 TX/RX 未交叉/未共地 列为 D05-new-097 的必填证据（编号 S4481-6894）。

## 实践要点速览（8 条）（D05-new-097）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的退出码/摘要，再决定是否修改配置或代码。 记录 D05-new-097：对象 串口 AT 模组与 UART 日志排错，方法 抓包与仪器协作取证，验收命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-AT 文档，噪声日志先裁剪并保留行号。 本页输入标识 instrument-capture-at-uart，来源锚点 ESP-AT 文档，算例/预算 种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517） 仅用于说明计算口径。 核验口径 D05-new-097：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D05-new-097：先执行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D05-new-097）：确定观测点与触发条件，固定信道/波特率/采样率。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D05-new-097）：波特率不匹配或 TX/RX 未交叉/未共地；次级风险 AT 命令未以 CRLF 结尾或发送过快未等响应。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D05-new-097）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D05-new-097）：下次重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-new-097）

以下命令按 串口 AT 模组与 UART 日志排错 与 抓包与仪器协作取证 的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-097）（补充：见「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战」）。

```bash
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
AT+CWMODE=1
AT+CWJAP="lab-ap","pass1234"
# 抓包与仪器协作取证 记录：确定观测点与触发条件，固定信道/波特率/采样率。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517）
sha256sum evidence_D05-new-097.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-097）

```text
# 观测点：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量
# 假设 1：波特率不匹配或 TX/RX 未交叉/未共地
# 假设 2：AT 命令未以 CRLF 结尾或发送过快未等响应
# 预期日志样例：AT+CWMODE=1 OK
# 注入/回退：把波特率改为 9600 观察乱码 → 采集证据 → 恢复环境
# 判定：上电 2 s 内 AT 返回 OK
# 方法要点：确定观测点与触发条件，固定信道/波特率/采样率。；先验证抓包可见性，再执行故障激励并保存原始文件。
```

## 记录与判定表（D05-new-097）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「串口 AT 模组与 UART 日志排错的抓包与仪器协…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「串口 AT 模组与 UART 日志排错的抓包与仪器协…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「串口 AT 模组与 UART 日志排错的抓包与仪器协…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「串口 AT 模组与 UART 日志排错的抓包与仪器协…」核对：确定观测点与触发条件，固定信道/波特率/采样率。 | 是否满足「确定观测点与触发条件，固定信道/波特率/采样率。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-097） |
| 检查维度 5 | 「串口 AT 模组与 UART 日志排错的抓包与仪器协…」核对：先验证抓包可见性，再执行故障激励并保存原始文件。 | 是否满足「先验证抓包可见性，再执行故障激励并保存原始文件。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-097） |

## 成本与时间口径（D05-new-097）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 601 token / 输出约 281 token | 按示例单价折算 USD 0.000517；种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 49 B，CRC16=0x1331 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-097 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-new-097）

- **误区 1：** 把「波特率不匹配或 TX/RX 未交叉/未共地」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-097）。 纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-097）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档 的适用版本/章节需与 串口 AT 模组与 UART 日志排错 匹配（D05-new-097）。 纠正：SSID/密码中的引号、逗号、反斜杠未转义（记录 D05-new-097）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 命令未以 CRLF 结尾或发送过快未等响应，必须保留失败输出与 diff（D05-new-097）。 纠正：抓包未开 monitor/选错接口；示波器地线过长引入噪声；大文件未裁剪导致无法复查（记录 D05-new-097）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4481 示例：帧长 49 B、CRC16=0x1331、RSSI -66 dBm、退避 2 s、输入约 601 token/输出约 281 token（示例单价折算 USD 0.000517） 仅作口径说明，上板需仪器与环境记录（D05-new-097）。 纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D05-new-097）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-097）。 纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-097）。

## 交付前自查（D05-new-097）

- [ ] 确定观测点与触发条件，固定信道/波特率/采样率。（D05-new-097）
- [ ] 先验证抓包可见性，再执行故障激励并保存原始文件。（D05-new-097）
- [ ] 用 tshark/逻辑分析仪解码，导出关键字段与时间线。（D05-new-097）
- [ ] 证据与日志对齐，标注时间偏差与丢包/截断情况。（D05-new-097）
- [ ] 上电 2 s 内 AT 返回 OK（D05-new-097）
- [ ] AT+GMR 返回版本信息（D05-new-097）
- [ ] 已保存 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-097）
- [ ] 已核对 ESP-AT 文档 的适用版本/章节并标注来源（D05-new-097）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-097）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-097）

## 关联页面（D05-new-097）

- R05 配套深化页：[r05-deepen-097-instrument-capture-at-uart-mcp-perm.md](r05-deepen-097-instrument-capture-at-uart-mcp-perm.md)
- R05 原位补强原页：[r02-004-uart-timestamps.md](r02-004-uart-timestamps.md)
- 同模块关联：[r05-033-core-dump-coap-thread.md](r05-033-core-dump-coap-thread.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-097）

以下来源用于「串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI…」R05 口径核对（记录 D05-new-097），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-097）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-097）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-097）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-097）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-097）
