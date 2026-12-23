---
title: "面向AT/UART的调试上下文打包与脱敏全流程"
description: "串口 AT 模组与 UART 日志排错场景下的调试上下文打包与脱敏：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 面向AT/UART的调试上下文打包与脱敏全流程

「面向AT/UART的调试上下文打包与脱敏全流程」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-096）。本页按调试上下文打包与脱敏组织：验收命令为 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，通过标准为「按模板整理问题、证据、版本与约束四块内容（补充：见「面向AT/UART的调试上下文打包与脱敏全流程」）。」，核验日期 2026-12-16；算例口径种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372）。

## 工程锚点表：面向AT/UART的调试上下文打包与脱敏…（D05-new-096）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D05-new-096 |
| 主题焦点 | 串口 AT 模组与 UART 日志排错场景下的调试上下文打包与脱敏：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-096 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D05-new-096 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D05-new-096 |
| 主验证命令 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` · 记录 D05-new-096 |
| 验收指标 | 按模板整理问题、证据、版本与约束四块内容。· 记录 D05-new-096 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D05-new-096 |

## 协议参数与错误码速查：面向AT/UART的调试上下文打包与脱敏全流…（D05-new-096）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D05-new-096） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-096 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-096）

- **事实 1：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D05-new-096）
- **事实 2：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-096）
- **事实 3：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D05-new-096）
- **事实 4：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-096）
- **事实 5：** +IPD,<len>:<data> 为接收数据前缀，必须按 <len> 读取后续字节，不能按行读取（payload 可能含 CR/LF）。（D05-new-096）
- **事实 6：** 上下文包包含：问题描述、复现命令、版本/commit、配置、最小日志、抓包摘要、硬件接线图与期望结果。（D05-new-096）
- **事实 7：** 日志先按时间窗与关键字裁剪，单次提交给模型的证据建议 ≤4–8 k token 并标注文件名/行号。（D05-new-096）
- **事实 8：** 提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-new-096）
- **事实 9：** 抓包只提供关键帧摘要（握手、断连、重传、错误码），完整 pcap 仅本地留存。（D05-new-096）
- **事实 10：** 种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372）（D05-new-096）

## 问题背景与适用边界：面向AT/UART的调试上下文打包与脱敏…（D05-new-096）

页面 D05-new-096 面向需要交付结果的读者：核心是串口 AT 模组与 UART 日志排错的调试上下文打包与脱敏，参数按 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 核对，种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372）。（记录 S4384-2820/1） 风险前置检查：波特率不匹配或 TX/RX 未交叉/未共地；同时避免 AT 命令未以 CRLF 结尾或发送过快未等响应。两项都要写成失败注入或回归用例（补充：见「面向AT/UART的调试上下文打包与脱敏全流程」）。（记录 S4384-2820/2）

将典型故障现象：AT+CIPSEND 后无 SEND OK 列为 D05-new-096 的必填证据（编号 S4384-2820）。对 D05-new-096 而言，日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK，这是后续判定与回归的依据（S4384-2820）。现场记录要点：波特率不匹配或 TX/RX 未交叉/未共地；填写时附上 D05-new-096 与编号 S4384-2820。

把上述事实落到串口 AT 模组与 UART 日志排错场景：AT 命令未以 CRLF 结尾或发送过快未等响应，最终以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 输出复核（D05-new-096 / S4384-2820）。另一条可核验信息：把含密钥的完整日志/固件直接贴给云端模型；上下文过长淹没关键错误；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D05-new-096 / S4384-2820）。本页 S4384-2820 复算样例：0xF720（CRC16）、72 B 载荷、-79 dBm、16 s、504/184 token、USD 0.000372，记录于 D05-new-096。

如果 ESP-AT 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「面向AT/UART的调试上下文打包与脱敏全流程」）。（记录 S4384-2820/3） 完成后把本页 D05-new-096 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4384-2820/4）

具体到 D05-new-096：脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。执行调试上下文打包与脱敏时注意：归档原始证据与脱敏上下文包的映射关系（哈希）；最终由 D05-new-096 的清单核验（S4384-2820）。现场记录要点：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-096）；填写时附上 D05-new-096 与编号 S4384-2820。记录 D05-new-096/S4384-2820 的示例参数：72 B 帧、0xF720 校验、-79 dBm、16 s 退避、504/184 token（USD 0.000372）。

D05-new-096 记录的对象为串口 AT 模组与 UART 日志排错，主验证命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`；本文用调试上下文打包与脱敏组织事实、操作与反例，种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372）。（记录 S4384-2820/5） 示例值核对行（D05-new-096 / S4384-2820）：72 B、CRC16=0xF720、-79 dBm、退避 16 s、token 504/184、费用 USD 0.000372。本页算例/预算口径：种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4384-2820/6）

对 D05-new-096 的验收而言，TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-096）；核对通过后登记 S4384-2820。从风险控制角度，上下文包包含：问题描述、复现命令、版本/commit、配置、最小日志、抓包摘要、硬件接线图与期望结果（补充：见「面向AT/UART的调试上下文打包与脱敏全流程」）。（D05-new-096）；在 D05-new-096 中把它写成失败注入或回归用例（S4384-2820）。记录 D05-new-096 的关键前提：提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-new-096）；对应 S4384-2820 的证据文件。

## 实践要点速览（8 条）（D05-new-096）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-096：对象串口 AT 模组与 UART 日志排错，方法调试上下文打包与脱敏，验收命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 context-pack-at-uart，来源锚点 ESP-AT 文档，算例/预算种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372） 仅用于说明计算口径。核验口径 D05-new-096：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-096：先执行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-096）：按模板整理问题、证据、版本与约束四块内容。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：波特率不匹配或 TX/RX 未交叉/未共地；次级风险：AT 命令未以 CRLF 结尾或发送过快未等响应。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-096）：波特率不匹配或 TX/RX 未交叉/未共地；次级风险 AT 命令未以 CRLF 结尾或发送过快未等响应。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-096）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-096）：下次重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-new-096）

以下命令按串口 AT 模组与 UART 日志排错与调试上下文打包与脱敏的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-096）（补充：见「面向AT/UART的调试上下文打包与脱敏全流程」）。

```bash
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
AT+CWMODE=1
AT+CWJAP="lab-ap","pass1234"
# 调试上下文打包与脱敏 记录：按模板整理问题、证据、版本与约束四块内容。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372）
sha256sum evidence_D05-new-096.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-096）

```text
# 观测点：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量
# 假设 1：波特率不匹配或 TX/RX 未交叉/未共地
# 假设 2：AT 命令未以 CRLF 结尾或发送过快未等响应
# 预期日志样例：AT+CWMODE=1 OK
# 注入/回退：把波特率改为 9600 观察乱码 → 采集证据 → 恢复环境
# 判定：上电 2 s 内 AT 返回 OK
# 方法要点：按模板整理问题、证据、版本与约束四块内容。；脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。
```

## 风险与证据矩阵（D05-new-096）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向AT/UART的调试上下文打包与脱敏全流程」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「面向AT/UART的调试上下文打包与脱敏全流程」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「面向AT/UART的调试上下文打包与脱敏全流程」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「面向AT/UART的调试上下文打包与脱敏全流程」核对：按模板整理问题、证据、版本与约束四块内容。| 是否满足「按模板整理问题、证据、版本与约束四块内容。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-096） |
| 检查维度 5 | 「面向AT/UART的调试上下文打包与脱敏全流程」核对：脱敏脚本扫描 token/password/private key… | 是否满足「脱敏脚本扫描 token/password/private key/MAC/IP…」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-096） |

## 预算与权限边界表（D05-new-096）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 504 token / 输出约 184 token | 按示例单价折算 USD 0.000372；种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -79 dBm，帧长 72 B，CRC16=0xF720 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-096 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-new-096）

- **误区 1：** 把「波特率不匹配或 TX/RX 未交叉/未共地」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-096）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-096）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D05-new-096）。纠正：SSID/密码中的引号、逗号、反斜杠未转义（记录 D05-new-096）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 命令未以 CRLF 结尾或发送过快未等响应，必须保留失败输出与 diff（D05-new-096）。纠正：把含密钥的完整日志/固件直接贴给云端模型；上下文过长淹没关键错误（记录 D05-new-096）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4384 示例：帧长 72 B、CRC16=0xF720、RSSI -79 dBm、退避 16 s、输入约 504 token/输出约 184 token（示例单价折算 USD 0.000372） 仅作口径说明，上板需仪器与环境记录（D05-new-096）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D05-new-096）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-096）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-096）。

## 验收核对表（D05-new-096）

- [ ] 按模板整理问题、证据、版本与约束四块内容。（D05-new-096）
- [ ] 脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。（D05-new-096）
- [ ] 裁剪日志到故障前后 10 s 窗口并按模块分组。（D05-new-096）
- [ ] 归档原始证据与脱敏上下文包的映射关系（哈希）。（D05-new-096）
- [ ] 上电 2 s 内 AT 返回 OK（D05-new-096）
- [ ] AT+GMR 返回版本信息（D05-new-096）
- [ ] 已保存 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-096）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D05-new-096）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-096）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-096）

## 关联阅读（D05-new-096）

- 配套深化页：[r05-deepen-096-context-pack-at-uart-capture-perm.md](r05-deepen-096-context-pack-at-uart-capture-perm.md)
- 同模块关联：[r05-030-fix-regression-mqtt-tls.md](r05-030-fix-regression-mqtt-tls.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-096）

以下来源用于「面向AT/UART的调试上下文打包与脱敏全流程」 口径核对（记录 D05-new-096），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-096）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-096）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-096）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-096）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-096）

---

**上一篇**：[串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归](./r05-095-hypothesis-loop-at-uart.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[串口 AT 模组与 UART 日志排错的抓包与仪器协作取证：AI 辅助调试实战](./r05-097-instrument-capture-at-uart.md)
