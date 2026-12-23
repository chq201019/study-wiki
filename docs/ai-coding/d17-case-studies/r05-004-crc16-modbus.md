---
title: "Modbus RTU CRC16 帧校验主机模型"
description: "主机模型实测案例 crc16-modbus：工业网络 / 串口协议 CRC；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "crc16-modbus · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "crc16-modbus"
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Modbus RTU CRC16 帧校验主机模型

「Modbus RTU CRC16 帧校验主机模型」不假设读者已记住手册细节，因此把对象「crc16-modbus 主机模型实验（串口 AT 模组与 UART 日志排错）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-004）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7568 示例：帧长 16 B、CRC16=0x8090、RSSI -73 dBm、退避 8 s、输入约 888 token/输出约 488 token（示例单价折算 USD 0.000852）。

## 工程锚点表：Modbus RTU CRC16…（D17-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | crc16-modbus 主机模型实验（串口 AT 模组与 UART 日志排错） · 记录 D17-new-004 |
| 主题焦点 | 主机模型实测案例 crc16-modbus：工业网络 / 串口协议 CRC；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-004 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D17-new-004 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D17-new-004 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-004 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-004 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D17-new-004 |

## 故障现象与参数对照：Modbus RTU CRC16…（D17-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D17-new-004） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7568 示例：帧长 16 B、CRC16=0x8090、RSSI -73 dBm、退避 8 s、输入约 888 token/输出约 488 token（示例单价折算 USD 0.000852） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-004 的版本、链接与复查周期 |

## 事实与参数记录（D17-new-004）

- **事实 1：** 实测对象：crc16-modbus「Modbus RTU CRC16 帧校验主机模型」，领域工业网络 / 串口协议 CRC，记录 D17-new-004
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `crc16-modbus` 目录运行
- **事实 4：** diff 事实：+6/-6 行（hunks=4），涉及源码/测试共 31 行
- **事实 5：** 测试事实：修复前 0/4（rc=1），修复后 4/4（rc=0），尾行 PASS 4/4
- **事实 6：** 耗时事实：修复前 38.48 ms，修复后 38.58 ms，合计 77.06 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 88 token、输出估算 62 token，折算 USD 0.000101（示例单价口径）
- **事实 8：** 缺陷与修复：首版初值用 0x0000 且输出按大端排列，Modbus RTU 标准要求初值 0xFFFF、反射多项式 0xA001、低字节先发。修复：初值 0xFFFF、逐字节异或后右移 8 次（LSB 为 1 时异或 0xA001），返回 [CRC低字节, CRC高字节]。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-004）
- **事实 10：** 来源与复现：RFC 7252 CoAP 等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/crc16-modbus`，核验日期 2026-12-16（记录 D17-new-004）

## 工程场景与边界条件：Modbus RTU CRC16…（D17-new-004）

D17-new-004 把「Modbus RTU CRC16 帧校验主机模型」当作可验证工程：对象 crc16-modbus 主机模型实验（串口 AT 模组与 UART 日志排错），方法网络调试证据链，预算口径种子 7568 示例：帧长 16 B、CRC16=0x8090、RSSI -73 dBm、退避 8 s、输入约 888 token/输出约 488 token（示例单价折算 USD 0.000852）。（记录 S7568-6476/1） 团队复用时把本页的检查清单和模板放入串口 AT 模组与 UART 日志排错的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S7568-6476/2）

复核 D17-new-004 时逐字确认：测试事实：修复前 0/4（rc=1），修复后 4/4（rc=0），尾行 PASS 4/4（S7568-6476）。对 D17-new-004 的验收而言，费用口径：输入估算 88 token、输出估算 62 token，折算 USD 0.000101（示例单价口径）；核对通过后登记 S7568-6476。检查 D17-new-004 时不要漏掉：验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-004）；把它对应到编号 S7568-6476 的命令输出。

另一条可核验信息：来源与复现：RFC 7252 CoAP 等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/crc16-modbus`，核验日期 2026-12-16（记录 D17-new-004）；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D17-new-004 / S7568-6476）。在执行记录中补充：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE，并由 D17-new-004 的验收清单核对（S7568-6476）。编号 S7568-6476（D17-new-004）的算例条件：CRC16=0x8090，帧长 16 B，信号 -73 dBm，重试退避 8 s，预算 888+488 token（USD 0.000852）。

每条结论都对应 RFC 7252 CoAP 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D17-new-004）（补充：见「Modbus RTU CRC16 帧校验主机模型」）。（记录 S7568-6476/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S7568-6476/4）

本页证据要求写明：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量，并据此记录 S7568-6476。把上述事实落到串口 AT 模组与 UART 日志排错场景：典型故障现象：AT+CWJAP 返回 ERROR，最终以 `python3 test_impl.py` 输出复核（D17-new-004 / S7568-6476）。在 D17-new-004 的证据表中补一行：日志样例：AT+CWMODE=1 OK（编号 S7568-6476）。本页 S7568-6476 复算样例：0x8090（CRC16）、16 B 载荷、-73 dBm、8 s、888/488 token、USD 0.000852，记录于 D17-new-004。

页面 D17-new-004 面向需要交付结果的读者：核心是 crc16-modbus 主机模型实验（串口 AT 模组与 UART 日志排错） 的网络调试证据链，参数按 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 核对，种子 7568 示例：帧长 16 B、CRC16=0x8090、RSSI -73 dBm、退避 8 s、输入约 888 token/输出约 488 token（示例单价折算 USD 0.000852）。（记录 S7568-6476/5） 记录 D17-new-004/S7568-6476 的示例参数：16 B 帧、0x8090 校验、-73 dBm、8 s 退避、888/488 token（USD 0.000852）。完成后把本页 D17-new-004 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7568-6476/6）

在 D17-new-004 的证据表中补一行：日志样例：AT+CIPSEND=5 OK > hello SEND OK（编号 S7568-6476）。从串口 AT 模组与 UART 日志排错的观测点出发，把主机模型实测结果冒充开发板上板实测；D17-new-004 的复跑结果记入 S7568-6476。对 D17-new-004 的验收而言，示例值/测试计数与服务端记录不一致；核对通过后登记 S7568-6476。

## 落地步骤要点（8 条）（D17-new-004）

1. **范围与完成定义。** 「Modbus RTU CRC16 帧校验主机模型」的第一约束是边界：对象 crc16-modbus 主机模型实验（串口 AT 模组与 UART 日志排错），方法网络调试证据链，禁止把示例值当实测，任何范围外优化另立任务。记录 D17-new-004：对象 crc16-modbus 主机模型实验（串口 AT 模组与 UART 日志排错），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 RFC 7252 CoAP 的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 crc16-modbus，来源锚点 RFC 7252 CoAP，算例/预算种子 7568 示例：帧长 16 B、CRC16=0x8090、RSSI -73 dBm、退避 8 s、输入约 888 token/输出约 488 token（示例单价折算 USD 0.000852）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。核验口径 D17-new-004：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D17-new-004：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖修复前测试确实失败（rc≠0）且原因与缺陷描述一致与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D17-new-004）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D17-new-004）：首版初值用 0x0000 且输出按大端排列，Modbus RTU 标准要求初值 0xFFFF、反射多项式…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D17-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D17-new-004）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-004）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | Modbus RTU CRC16 帧校验主机模型；领域工业网络 / 串口协议 CRC；记录 D17-new-004 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 6 行、删除 6 行（hunks=4）；涉及源码/测试合计 31 行 |
| 测试结果 | 修复前 0/4 通过（rc=1）；修复后 4/4 通过（rc=0）；尾行 `PASS 4/4` |
| 耗时（墙钟） | 修复前 38.48 ms；修复后 38.58 ms；合计 77.06 ms（本机实测） |
| Token/费用口径 | 输入估算 88 token、输出估算 62 token，按示例单价折算 USD 0.000101；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版初值用 0x0000 且输出按大端排列，Modbus RTU 标准要求初值 0xFFFF、反射多项式 0xA001、低字节先发。修复：初值 0xFFFF、逐字节异或后右移 8 次（LSB 为 1 时异或 0xA001），返回 [CRC低字节, CRC高字节]。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-004） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/crc16-modbus`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-004）

```text
PASS 0/4
```

### 修复后输出尾行（D17-new-004）

```text
PASS 4/4
```

### 关键代码与 diff 摘要（D17-new-004）

```diff
--- before

+++ after

@@ -1,10 +1,10 @@

 def run(data):
-    crc = 0x0000
+    crc = 0xFFFF
     for b in data:
-        crc ^= b << 8
+        crc ^= b
         for _ in range(8):
-            if crc & 0x8000:
-                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
+            if crc & 1:
+                crc = (crc >> 1) ^ 0xA001
             else:
-                crc = (crc << 1) & 0xFFFF
```

## 典型失败与修正（D17-new-004）

- **误区 1：** 把「首版初值用 0x0000 且输出按大端排列，Modbus RTU 标准要求初值 0xFFFF、反射多项式…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-004）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D17-new-004）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-004）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7568 示例：帧长 16 B、CRC16=0x8090、RSSI -73 dBm、退避 8 s、输入约 888 token/输出约 488 token（示例单价折算 USD 0.000852） 仅作口径说明，上板需仪器与环境记录（D17-new-004）。纠正：首版初值用 0x0000 且输出按大端排列，Modbus RTU 标准要求初值 0xFFFF、反射多项式 0xA001…（记录 D17-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-004）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-004）。

## 签字前检查（D17-new-004）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-004）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-004）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-004）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-004）
- [ ] 明确标注 host-model 非开发板实测（D17-new-004）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-004）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-004）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D17-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-004）

## 相关页面（D17-new-004）

- 配套深化页：[r05-deepen-004-slip-frame-escape.md](r05-deepen-004-slip-frame-escape.md)
- 同模块关联：[r05-009-ndef-uri.md](r05-009-ndef-uri.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与访问日期（D17-new-004）

以下来源用于「Modbus RTU CRC16 帧校验主机模型」 口径核对（记录 D17-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-004）
- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-004）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-004）

---

**上一篇**：[BLE 链路层 CRC24 计算主机模型](./r05-003-ble-crc24.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[IPv4 首部 Internet 校验和主机模型](./r05-005-ipv4-checksum.md)
