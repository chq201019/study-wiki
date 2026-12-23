---
title: "串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归"
description: "串口 AT 模组与 UART 日志排错场景下的假设清单与单变量实验：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归

「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-095）。本页按假设清单与单变量实验组织：验收命令为 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，通过标准为「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）（补充：见「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」）。」，核验日期 2026-12-16；算例口径种子 4287 示例：帧长 95 B、CRC16=0xDB0F、RSSI -92 dBm、退避 4 s、输入约 407 token/输出约 567 token（示例单价折算 USD 0.000802）。

## 场景锚点与输入事实：串口 AT 模组与 UART 日志排错…（D05-new-095）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D05-new-095 |
| 主题焦点 | 串口 AT 模组与 UART 日志排错场景下的假设清单与单变量实验：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-095 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D05-new-095 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D05-new-095 |
| 主验证命令 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` · 记录 D05-new-095 |
| 验收指标 | 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。· 记录 D05-new-095 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D05-new-095 |

## 关键字段与命令速查表：串口 AT 模组与 UART 日志排错…（D05-new-095）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D05-new-095） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4287 示例：帧长 95 B、CRC16=0xDB0F、RSSI -92 dBm、退避 4 s、输入约 407 token/输出约 567 token（示例单价折算 USD 0.000802） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-095 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-095）

- **事实 1：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D05-new-095）
- **事实 2：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D05-new-095）
- **事实 3：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D05-new-095）
- **事实 4：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-095）
- **事实 5：** +IPD,<len>:<data> 为接收数据前缀，必须按 <len> 读取后续字节，不能按行读取（payload 可能含 CR/LF）。（D05-new-095）
- **事实 6：** 每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-new-095）
- **事实 7：** 实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-new-095）
- **事实 8：** 优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-new-095）
- **事实 9：** 连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-new-095）
- **事实 10：** 种子 4287 示例：帧长 95 B、CRC16=0xDB0F、RSSI -92 dBm、退避 4 s、输入约 407 token/输出约 567 token（示例单价折算 USD 0.000802）（D05-new-095）

## 适用场景与风险边界：串口 AT 模组与 UART 日志排错…（D05-new-095）

阅读「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」（D05-new-095）前先确认 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按假设清单与单变量实验收集证据并运行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`（补充：见「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」）。（记录 S4287-2965/1） 每条结论都对应 ESP-AT 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-new-095）。（记录 S4287-2965/2）

检查 D05-new-095 时不要漏掉：TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D05-new-095）；把它对应到编号 S4287-2965 的命令输出。在 D05-new-095 的核查（编号 S4287-2965）中，每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-new-095）。本页证据要求写明：优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-new-095），并据此记录 S4287-2965。

从风险控制角度，连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-new-095）；在 D05-new-095 中把它写成失败注入或回归用例（S4287-2965）。把上述事实落到串口 AT 模组与 UART 日志排错场景：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节，最终以 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 输出复核（D05-new-095 / S4287-2965）（补充：见「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」）。对 D05-new-095 的预算口径（S4287-2965）：输入 407 token、输出 567 token、折算 USD 0.000802；伴随 0xDB0F/95 B/-92 dBm/4 s 的复算参数。

把正常与异常现象都转为可判定条目，并保存到串口 AT 模组与 UART 日志排错的证据目录；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…（补充：见「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」）。（记录 S4287-2965/3） 本页 D05-new-095 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S4287-2965/4）

现场核对项（D05-new-095）：UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入，同时保留 S4287-2965 的原始输出。面向串口 AT 模组与 UART 日志排错的交叉验证：典型故障现象：AT 无响应/乱码，与 S4287-2965 对应的日志/抓包时间窗一并归档（D05-new-095）。复核 D05-new-095 时逐字确认：典型故障现象：AT+CIPSEND 后无 SEND OK（S4287-2965）。示例值核对行（D05-new-095 / S4287-2965）：95 B、CRC16=0xDB0F、-92 dBm、退避 4 s、token 407/567、费用 USD 0.000802。

阅读「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」（D05-new-095）前先确认 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按假设清单与单变量实验收集证据并运行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`（补充：见「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」）。（记录 S4287-2965/5） 编号 S4287-2965（D05-new-095）的算例条件：CRC16=0xDB0F，帧长 95 B，信号 -92 dBm，重试退避 4 s，预算 407+567 token（USD 0.000802）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」）。（记录 S4287-2965/6）

复核 D05-new-095 时逐字确认：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK（S4287-2965）。在执行记录中补充：波特率不匹配或 TX/RX 未交叉/未共地，并由 D05-new-095 的验收清单核对（S4287-2965）。记录 D05-new-095 的关键前提：SSID/密码中的引号、逗号、反斜杠未转义；对应 S4287-2965 的证据文件。

## 核心操作要点（8 条）（D05-new-095）

1. **范围与完成定义。** 「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」的第一约束是边界：对象串口 AT 模组与 UART 日志排错，方法假设清单与单变量实验，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-095：对象串口 AT 模组与 UART 日志排错，方法假设清单与单变量实验，验收命令 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 hypothesis-loop-at-uart，来源锚点 ESP-AT 文档，算例/预算种子 4287 示例：帧长 95 B、CRC16=0xDB0F、RSSI -92 dBm、退避 4 s、输入约 407 token/输出约 567 token（示例单价折算 USD 0.000802）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-095：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-095：先执行 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-095）：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：波特率不匹配或 TX/RX 未交叉/未共地；次级风险：AT 命令未以 CRLF 结尾或发送过快未等响应。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-095）：波特率不匹配或 TX/RX 未交叉/未共地；次级风险 AT 命令未以 CRLF 结尾或发送过快未等响应。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-095）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-095）：下次重跑 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-095）

以下命令按串口 AT 模组与 UART 日志排错与假设清单与单变量实验的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-095）（补充：见「串口 AT 模组与 UART 日志排错假设清单与单变量实验：证据、命令与回归」）。

```bash
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
AT+GMR
AT+CWMODE=1
AT+CWJAP="lab-ap","pass1234"
# 假设清单与单变量实验 记录：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 4287 示例：帧长 95 B、CRC16=0xDB0F、RSSI -92 dBm、退避 4 s、输入约 407 token/输出约 567 token（示例单价折算 USD 0.000802）
sha256sum evidence_D05-new-095.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-095）

```text
# 观测点：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量
# 假设 1：波特率不匹配或 TX/RX 未交叉/未共地
# 假设 2：AT 命令未以 CRLF 结尾或发送过快未等响应
# 预期日志样例：AT+CWMODE=1 OK
# 注入/回退：把波特率改为 9600 观察乱码 → 采集证据 → 恢复环境
# 判定：上电 2 s 内 AT 返回 OK
# 方法要点：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；为每个假设设计单变量实验与观测指标（日志/抓包/电流）。
```

## 证据与判定表（D05-new-095）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「串口 AT 模组与 UART 日志排错…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「串口 AT 模组与 UART 日志排错…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「串口 AT 模组与 UART 日志排错…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「串口 AT 模组与 UART 日志排错…」核对：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。| 是否满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-095） |
| 检查维度 5 | 「串口 AT 模组与 UART 日志排错…」核对：为每个假设设计单变量实验与观测指标（日志/抓包/电流）。| 是否满足「为每个假设设计单变量实验与观测指标（日志/抓包/电流）。」 | 命令 `python3 -m serial.tools.miniterm /dev… | 通过 / 需复核（D05-new-095） |

## 预算、重试与时间口径（D05-new-095）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 407 token / 输出约 567 token | 按示例单价折算 USD 0.000802；种子 4287 示例：帧长 95 B、CRC16=0xDB0F、RSSI -92 dBm、退避 4 s、输入约 407 token/输出约 567 token（示例单价折算 USD 0.000802） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 95 B，CRC16=0xDB0F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-095 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-new-095）

- **误区 1：** 把「波特率不匹配或 TX/RX 未交叉/未共地」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-095）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-095）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D05-new-095）。纠正：SSID/密码中的引号、逗号、反斜杠未转义（记录 D05-new-095）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 命令未以 CRLF 结尾或发送过快未等响应，必须保留失败输出与 diff（D05-new-095）。纠正：同时改多个变量导致无法归因；凭直觉直接改代码不记录假设（记录 D05-new-095）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4287 示例：帧长 95 B、CRC16=0xDB0F、RSSI -92 dBm、退避 4 s、输入约 407 token/输出约 567 token（示例单价折算 USD 0.000802） 仅作口径说明，上板需仪器与环境记录（D05-new-095）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D05-new-095）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-095）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D05-new-095）。

## 核对清单（D05-new-095）

- [ ] 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。（D05-new-095）
- [ ] 为每个假设设计单变量实验与观测指标（日志/抓包/电流）。（D05-new-095）
- [ ] 执行实验并记录预测 vs 实际；淘汰被证伪假设。（D05-new-095）
- [ ] 收敛到根因后补回归用例，并更新排查手册。（D05-new-095）
- [ ] 上电 2 s 内 AT 返回 OK（D05-new-095）
- [ ] AT+GMR 返回版本信息（D05-new-095）
- [ ] 已保存 `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-095）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D05-new-095）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-095）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-095）

## 关联阅读（D05-new-095）

- 配套深化页：[r05-deepen-095-hypothesis-loop-at-uart-egress-offline.md](r05-deepen-095-hypothesis-loop-at-uart-egress-offline.md)
- 同模块关联：[r05-027-instrument-capture-mqtt-tls.md](r05-027-instrument-capture-mqtt-tls.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-new-095）

以下来源用于「串口 AT 模组与 UART 日志排错假设清单与单变量实验…」 口径核对（记录 D05-new-095），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-095）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-095）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-095）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-095）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-095）

---

**上一篇**：[AI 辅助调试——串口 AT 模组与 UART 日志排错×Git Bisect 二分定位](./r05-094-git-bisect-at-uart.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向AT/UART的调试上下文打包与脱敏全流程](./r05-096-context-pack-at-uart.md)
