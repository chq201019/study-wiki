---
title: "ESP-AT 响应/URC/错误码解析主机模型"
description: "主机模型实测案例 at-response：无线/网络 / AT 指令；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r05", "实测案例库", "新写", "实测案例", "host-model", "at-uart", "topic/uart"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "at-response · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "at-response"
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ESP-AT 响应/URC/错误码解析主机模型

「ESP-AT 响应/URC/错误码解析主机模型」不假设读者已记住手册细节，因此把对象「at-response 主机模型实验（串口 AT 模组与 UART 日志排错）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-012）。 本页按 网络调试证据链 组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径 种子 8344 示例：帧长 72 B、CRC16=0x6118、RSSI -79 dBm、退避 16 s、输入约 1664 token/输出约 304 token（示例单价折算 USD 0.000864）。

## 事实与参数锚点：ESP-AT 响应/URC…（D17-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | at-response 主机模型实验（串口 AT 模组与 UART 日志排错） · 记录 D17-new-012 |
| 主题焦点 | 主机模型实测案例 at-response：无线/网络 / AT 指令；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-012 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D17-new-012 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D17-new-012 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-012 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-012 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D17-new-012 |

## 协议字段与现象速查：ESP-AT 响应/URC/错误码解析主机模…（D17-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D17-new-012） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8344 示例：帧长 72 B、CRC16=0x6118、RSSI -79 dBm、退避 16 s、输入约 1664 token/输出约 304 token（示例单价折算 USD 0.000864） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-012 的版本、链接与复查周期 |

## 事实与参数记录（D17-new-012）

- **事实 1：** 实测对象：at-response「ESP-AT 响应/URC/错误码解析主机模型」，领域 无线/网络 / AT 指令，记录 D17-new-012
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `at-response` 目录运行
- **事实 4：** diff 事实：+21/-5 行（hunks=1），涉及源码/测试共 43 行
- **事实 5：** 测试事实：修复前 3/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6
- **事实 6：** 耗时事实：修复前 38.42 ms，修复后 44.2 ms，合计 82.62 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 56 token、输出估算 198 token，折算 USD 0.000254（示例单价口径）
- **事实 8：** 缺陷与修复：首版只做子串判断 "OK" in text，不区分回声、URC 与 +CMS ERROR，+CMS ERROR: 601 因不含 OK 被归为 ERROR 但信息丢失，URC 全部混在正文。 修复：按行解析：去 CR、去首行命令回声，末行 OK/ERROR/+CME ERROR/+CMS ERROR 决定状态，其余行按是否以 + 或 WIFI 开头分到 urcs，错误行也保留到 urcs。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-012）
- **事实 10：** 来源与复现：ESP-AT 文档 等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/at-response`，核验日期 2026-12-16（记录 D17-new-012）

## 场景说明与限制条件：ESP-AT 响应/URC…（D17-new-012）

本页 D17-new-012 处理「ESP-AT 响应/URC/错误码解析主机模型」，对象锁定为 at-response 主机模型实验（串口 AT 模组与 UART 日志排错），方法以 网络调试证据链 为主线，先固定 种子 8344 示例：帧长 72 B、CRC16=0x6118、RSSI -79 dBm、退避 16 s、输入约 1664 token/输出约 304 token（示例单价折算 USD 0.000864）。（记录 S8344-4173/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S8344-4173/2）

在 D17-new-012 的核查（编号 S8344-4173）中，耗时事实：修复前 38.42 ms，修复后 44.2 ms，合计 82.62 ms（本机墙钟）。 在 D17-new-012 的证据表中补一行：缺陷与修复：首版只做子串判断 "OK" in text，不区分回声、URC 与 +CMS ERROR，+CMS ERROR: 601 因不含 OK 被归为 ERROR 但信息丢失，URC 全部混在正文。 修复：按行解析：去 CR、去首行命令回声，末行 OK/ERROR/+CME ERROR/+CMS ERROR 决定状态，其余行按是否以 + 或 WIFI 开头分到 urcs，错误行也保留到 urcs（编号 S8344-4173）。 在 D17-new-012 的证据表中补一行：来源与复现：ESP-AT 文档 等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/at-response`，核验日期 2026-12-16（记录 D17-new-012）（编号 S8344-4173）。

面向 串口 AT 模组与 UART 日志排错 的交叉验证：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节，与 S8344-4173 对应的日志/抓包时间窗一并归档（D17-new-012）。 从风险控制角度，UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入；在 D17-new-012 中把它写成失败注入或回归用例（S8344-4173）。 编号 S8344-4173（D17-new-012）的算例条件：CRC16=0x6118，帧长 72 B，信号 -79 dBm，重试退避 16 s，预算 1664+304 token（USD 0.000864）。

把正常与异常现象都转为可判定条目，并保存到 串口 AT 模组与 UART 日志排错 的证据目录；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…（补充：见「ESP-AT 响应/URC/错误码解析主机模型」）。（记录 S8344-4173/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 串口 AT 模组与 UART 日志排错 故障先读本页清单避免重复踩坑。（记录 S8344-4173/4）

现场记录要点：典型故障现象：AT 无响应/乱码；填写时附上 D17-new-012 与编号 S8344-4173。 面向 串口 AT 模组与 UART 日志排错，典型故障现象：AT+CIPSEND 后无 SEND OK；若偏差超阈值，按 D17-new-012 的步骤回退（S8344-4173）。 现场记录要点：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK；填写时附上 D17-new-012 与编号 S8344-4173。 本页 S8344-4173 复算样例：0x6118（CRC16）、72 B 载荷、-79 dBm、16 s、1664/304 token、USD 0.000864，记录于 D17-new-012。

「ESP-AT 响应/URC/错误码解析主机模型」（D17-new-012）不假设读者记住手册细节，先把 at-response 主机模型实验（串口 AT 模组与 UART 日志排错） 的寄存器/协议字段与 网络调试证据链 的观测点放到同一证据目录。（记录 S8344-4173/5） 示例值核对行（D17-new-012 / S8344-4173）：72 B、CRC16=0x6118、-79 dBm、退避 16 s、token 1664/304、费用 USD 0.000864。 验收以「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「ESP-AT 响应/URC/错误码解析主机模型」）。（记录 S8344-4173/6）

在 D17-new-012 的证据表中补一行：首版只做子串判断 "OK" in text，不区分回声、URC 与 +CMS ERROR，+CMS ERROR: 601 因不含 OK 被归为 ERROR 但信息丢失，URC 全部混在正文（编号 S8344-4173）。 另一条可核验信息：只保留成功日志而丢失失败与修复证据；它决定 串口 AT 模组与 UART 日志排错 的排错顺序与回退点（D17-new-012 / S8344-4173）。 现场核对项（D17-new-012）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致，同时保留 S8344-4173 的原始输出。

## 关键要点（8 条）（D17-new-012）

1. **范围与完成定义。** 处理「ESP-AT 响应/URC/错误码解析主机模型」时先固定完成定义：以 `python3 test_impl.py` 复跑并满足「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，改动范围限定在 at-response 主机模型实验（串口 AT 模组与 UART 日志排错），不顺手修改无关模块。 记录 D17-new-012：对象 at-response 主机模型实验（串口 AT 模组与 UART 日志排错），方法 网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 ESP-AT 文档 的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 at-response，来源锚点 ESP-AT 文档，算例/预算 种子 8344 示例：帧长 72 B、CRC16=0x6118、RSSI -79 dBm、退避 16 s、输入约 1664 token/输出约 304 token（示例单价折算 USD 0.000864）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。 核验口径 D17-new-012：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D17-new-012：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D17-new-012）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：首版只做子串判断 "OK" in text，不区分回声、URC 与 +CMS ERROR，+CMS ERROR:…；次级风险：把主机模型实测结果冒充开发板上板实测。两者都应写成反例/失败注入并加入回归集。 反例记录（D17-new-012）：首版只做子串判断 "OK" in text，不区分回声、URC 与 +CMS ERROR，+CMS ERROR:…；次级风险 把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D17-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D17-new-012）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-012）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | ESP-AT 响应/URC/错误码解析主机模型；领域 无线/网络 / AT 指令；记录 D17-new-012 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 21 行、删除 5 行（hunks=1）；涉及源码/测试合计 43 行 |
| 测试结果 | 修复前 3/6 通过（rc=1）；修复后 6/6 通过（rc=0）；尾行 `PASS 6/6` |
| 耗时（墙钟） | 修复前 38.42 ms；修复后 44.2 ms；合计 82.62 ms（本机实测） |
| Token/费用口径 | 输入估算 56 token、输出估算 198 token，按示例单价折算 USD 0.000254；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。 |
| 失败与修复过程 | 失败：首版只做子串判断 "OK" in text，不区分回声、URC 与 +CMS ERROR，+CMS ERROR: 601 因不含 OK 被归为 ERROR 但信息丢失，URC 全部混在正文。 修复：按行解析：去 CR、去首行命令回声，末行 OK/ERROR/+CME ERROR/+CMS ERROR 决定状态，其余行按是否以 + 或 WIFI 开头分到 urcs，错误行也保留到 urcs。 |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-012） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/at-response`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-012）

```text
PASS 3/6
```

### 修复后输出尾行（D17-new-012）

```text
PASS 6/6
```

### 关键代码与 diff 摘要（D17-new-012）

```diff
--- before

+++ after

@@ -1,6 +1,22 @@

 def run(text):
-    if "OK" in text:
-        return ("OK", [], [])
-    if "ERROR" in text:
-        return ("ERROR", [], [])
-    return ("NO_RESPONSE", [], [])
+    lines = [x.strip() for x in text.replace("\r", "\n").split("\n") if x.strip()]
+    if not lines:
+        return ("NO_RESPONSE", [], [])
+    if len(lines) > 1 and lines[0].startswith("AT"):
+        lines = lines[1:]
+    last = lines[-1] if lines else ""
+    urcs, payload = [], []
```

## 失败样例与纠正（D17-new-012）

- **误区 1：** 把「首版只做子串判断 "OK" in text，不区分回声、URC 与 +CMS ERROR，+CMS…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-012）。 纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档 的适用版本/章节需与 串口 AT 模组与 UART 日志排错 匹配（D17-new-012）。 纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-012）。 纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8344 示例：帧长 72 B、CRC16=0x6118、RSSI -79 dBm、退避 16 s、输入约 1664 token/输出约 304 token（示例单价折算 USD 0.000864） 仅作口径说明，上板需仪器与环境记录（D17-new-012）。 纠正：首版只做子串判断 "OK" in text，不区分回声、URC 与 +CMS ERROR，+CMS ERROR: 601 因不含…（记录 D17-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-012）。 纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-012）。

## 放行检查（D17-new-012）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-012）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-012）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-012）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-012）
- [ ] 明确标注 host-model 非开发板实测（D17-new-012）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-012）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-012）
- [ ] 已核对 ESP-AT 文档 的适用版本/章节并标注来源（D17-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-012）

## 延伸阅读（D17-new-012）

- R05 原位补强原页：[r01-004-nrf52-ble.md](r01-004-nrf52-ble.md)
- 同模块关联：[r05-008-nmea-checksum.md](r05-008-nmea-checksum.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 引用来源与核验（D17-new-012）

以下来源用于「ESP-AT 响应/URC/错误码解析主机模型」R05 口径核对（记录 D17-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-012）
