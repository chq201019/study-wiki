---
title: "弱网/断网测试清单：AT/UART 实战"
description: "弱网注入与断网恢复的测试矩阵与验收标准；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "at-uart", "topic/uart"]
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

# 弱网/断网测试清单：AT/UART 实战

「弱网/断网测试清单：AT/UART 实战」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-new-006）。本页按弱网/断网测试清单组织：验收命令为 `tc qdisc add dev eth0 root netem delay 200ms loss 5%`，通过标准为「矩阵覆盖延迟/丢包/乱序/断网」，核验日期 2026-12-16；算例口径种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508）。

## 场景锚点与输入事实：弱网/断网测试清单：AT/UART…（D18-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D18-new-006 |
| 主题焦点 | 弱网注入与断网恢复的测试矩阵与验收标准；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART /… · 记录 D18-new-006 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D18-new-006 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D18-new-006 |
| 主验证命令 | `tc qdisc add dev eth0 root netem delay 200ms loss 5%` · 记录 D18-new-006 |
| 验收指标 | 矩阵覆盖延迟/丢包/乱序/断网 · 记录 D18-new-006 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D18-new-006 |

## 故障现象与参数对照：弱网/断网测试清单：AT/UART …（D18-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D18-new-006） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-new-006 的版本、链接与复查周期 |

## 数据与来源事实（D18-new-006）

- **事实 1：** 注入参数：延迟 200 ms/500 ms、抖动、丢包 1/5/10%、乱序 10%、重复 1%、带宽限制。（D18-new-006）
- **事实 2：** 场景：连接中断网、传输中断网、握手超时、DNS 超时、broker 重启。（D18-new-006）
- **事实 3：** 验收阈值：重连成功时间、数据不重复/不丢失（按 QoS）、无崩溃、日志明确。（D18-new-006）
- **事实 4：** 恢复后清理 qdisc 并确认基线指标。（D18-new-006）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D18-new-006）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D18-new-006）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D18-new-006）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D18-new-006）
- **事实 9：** 弱网注入与断网恢复的测试矩阵与验收标准：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D18-new-006）
- **事实 10：** 种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508）（D18-new-006）

## 工程场景与边界条件：弱网/断网测试清单：AT/UART…（D18-new-006）

页面 D18-new-006 以串口 AT 模组与 UART 日志排错为中心，不做范围外改动；主线弱网/断网测试清单，种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508）。（记录 S8771-8678/1） 关键参数包括 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，寄存器/协议字段涉及 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S8771-8678/2）

记录 D18-new-006 的关键前提：种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508）（D18-new-006）；对应 S8771-8678 的证据文件。记录 D18-new-006 的关键前提：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE；对应 S8771-8678 的证据文件。复核 D18-new-006 时逐字确认：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量（S8771-8678）。

结合串口 AT 模组与 UART 日志排错的现场条件，典型故障现象：AT 无响应/乱码；在 D18-new-006 中以 `tc qdisc add dev eth0 root netem delay 200ms loss 5%` 复验并登记 S8771-8678。从串口 AT 模组与 UART 日志排错的观测点出发，典型故障现象：AT+CIPSEND 后无 SEND OK；D18-new-006 的复跑结果记入 S8771-8678。示例值核对行（D18-new-006 / S8771-8678）：19 B、CRC16=0x5B53、-66 dBm、退避 2 s、token 691/251、费用 USD 0.000508。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「弱网/断网测试清单：AT/UART 实战」）。（记录 S8771-8678/3） 完成后把本页 D18-new-006 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S8771-8678/4）

在 D18-new-006 的证据表中补一行：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK（编号 S8771-8678）。面向串口 AT 模组与 UART 日志排错的交叉验证：注入后未清理污染后续测试，与 S8771-8678 对应的日志/抓包时间窗一并归档（D18-new-006）。在 D18-new-006 的证据表中补一行：矩阵覆盖延迟/丢包/乱序/断网（编号 S8771-8678）。记录 D18-new-006/S8771-8678 的示例参数：19 B 帧、0x5B53 校验、-66 dBm、2 s 退避、691/251 token（USD 0.000508）。

把「弱网/断网测试清单：AT/UART 实战」当作一次可复跑的小工程（D18-new-006）：对象串口 AT 模组与 UART 日志排错，关键约束 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，并用弱网/断网测试清单固定变量。（记录 S8771-8678/5） 编号 S8771-8678（D18-new-006）的算例条件：CRC16=0x5B53，帧长 19 B，信号 -66 dBm，重试退避 2 s，预算 691+251 token（USD 0.000508）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「弱网/断网测试清单：AT/UART 实战」）。（记录 S8771-8678/6）

在 D18-new-006 的核查（编号 S8771-8678）中，按矩阵执行并记录日志/抓包。在执行记录中补充：注入参数：延迟 200 ms/500 ms、抖动、丢包 1/5/10%、乱序 10%、重复 1%、带宽限制。（D18-new-006），并由 D18-new-006 的验收清单核对（S8771-8678）。复核清单第 D18-new-006 项：验收阈值：重连成功时间、数据不重复/不丢失（按 QoS）、无崩溃、日志明确。（D18-new-006）（编号 S8771-8678）。

## 方法要点（8 条）（D18-new-006）

1. **范围与完成定义。** 处理「弱网/断网测试清单：AT/UART 实战」时先固定完成定义：以 `tc qdisc add dev eth0 root netem delay 200ms loss 5%` 复跑并满足「矩阵覆盖延迟/丢包/乱序/断网」，改动范围限定在串口 AT 模组与 UART 日志排错，不顺手修改无关模块。记录 D18-new-006：对象串口 AT 模组与 UART 日志排错，方法弱网/断网测试清单，验收命令 `tc qdisc add dev eth0 root netem delay 200ms loss 5%`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-AT 文档，噪声日志先裁剪并保留行号。本页输入标识 checklist-weaknet-test，来源锚点 ESP-AT 文档，算例/预算种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。核验口径 D18-new-006：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D18-new-006：先执行 `tc qdisc add dev eth0 root netem delay 200ms loss 5%` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D18-new-006）：矩阵覆盖延迟/丢包/乱序/断网；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D18-new-006）：注入后未清理污染后续测试；次级风险只测单次断网不测持续丢包。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508） 记录。边界记录（D18-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D18-new-006）：下次重跑 `tc qdisc add dev eth0 root netem delay 200ms loss 5%`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D18-new-006）

以下命令按串口 AT 模组与 UART 日志排错与弱网/断网测试清单的路径改写后执行，输出与版本需保存到证据目录（记录 D18-new-006）。

```bash
tc qdisc add dev eth0 root netem delay 200ms loss 5%
tc qdisc del dev eth0 root
pytest tests/weaknet -q
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508）
sha256sum evidence_D18-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-new-006）

```json
{
  "topic": "checklist-weaknet-test",
  "domain": "at-uart",
  "steps": [
    "准备 tc netem 脚本与恢复脚本。",
    "按矩阵执行并记录日志/抓包。"
  ],
  "checks": [
    "矩阵覆盖延迟/丢包/乱序/断网",
    "阈值明确可判定",
    "恢复清理确认"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D18-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「弱网/断网测试清单：AT/UART 实战」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「弱网/断网测试清单：AT/UART 实战」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「弱网/断网测试清单：AT/UART 实战」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「弱网/断网测试清单：AT/UART 实战」核对：矩阵覆盖延迟/丢包/乱序/断网 | 是否满足「矩阵覆盖延迟/丢包/乱序/断网」 | 命令 `tc qdisc add dev eth0 root netem delay 200ms… | 通过 / 需复核（D18-new-006） |
| 检查维度 5 | 「弱网/断网测试清单：AT/UART 实战」核对：阈值明确可判定 | 是否满足「阈值明确可判定」 | 命令 `tc qdisc add dev eth0 root netem delay 200ms… | 通过 / 需复核（D18-new-006） |

## 时间窗口与预算（D18-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 691 token / 输出约 251 token | 按示例单价折算 USD 0.000508；种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 19 B，CRC16=0x5B53 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D18-new-006）

- **误区 1：** 把「注入后未清理污染后续测试」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-new-006）。纠正：只测单次断网不测持续丢包（记录 D18-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D18-new-006）。纠正：无量化阈值（记录 D18-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖只测单次断网不测持续丢包，必须保留失败输出与 diff（D18-new-006）。纠正：恢复后未确认接口状态（记录 D18-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8771 示例：帧长 19 B、CRC16=0x5B53、RSSI -66 dBm、退避 2 s、输入约 691 token/输出约 251 token（示例单价折算 USD 0.000508） 仅作口径说明，上板需仪器与环境记录（D18-new-006）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D18-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-new-006）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D18-new-006）。

## 验收检查清单（D18-new-006）

- [ ] 矩阵覆盖延迟/丢包/乱序/断网（D18-new-006）
- [ ] 阈值明确可判定（D18-new-006）
- [ ] 恢复清理确认（D18-new-006）
- [ ] 报告含原始日志（D18-new-006）
- [ ] 上电 2 s 内 AT 返回 OK（D18-new-006）
- [ ] AT+GMR 返回版本信息（D18-new-006）
- [ ] 已保存 `tc qdisc add dev eth0 root netem delay 200ms loss 5%` 的原始输出、退出码与版本/日期（2026-12-16）（D18-new-006）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D18-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-new-006）

## 关联页面（D18-new-006）

- 配套深化页：[r05-deepen-006-checklist-weaknet-test-handoff.md](r05-deepen-006-checklist-weaknet-test-handoff.md)
- 同模块关联：[r05-003-checklist-mqtt-tls.md](r05-003-checklist-mqtt-tls.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 引用来源与核验（D18-new-006）

以下来源用于「弱网/断网测试清单：AT/UART 实战」 口径核对（记录 D18-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）

---

**上一篇**：[抓包分析项目OTA 发布验收清单指南](./r05-005-checklist-ota-release.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单](./r05-007-checklist-eth-link.md)
