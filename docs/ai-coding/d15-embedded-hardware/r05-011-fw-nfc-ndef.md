---
title: "NFC NDEF 读写固件实现：AT/UART 实战"
description: "用 PN532/ST25R 实现 NDEF 读写、TLV 解析与手机兼容性验证；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "at-uart", "topic/uart"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP=\"ssid\",\"pwd\"；AT+CIFSR 查 IP；AT+CIPSTART=\"TCP\",\"host\",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,\"cid\",\"user\",\"pass\",0,0,\"\"；AT+MQTTCONN=0,\"broker\",1883,0；AT+MQTTPUB=0,\"topic\",\"data\",1,0；AT+GMR 版本；AT+RST/AT+RESTORE"
sources:
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# NFC NDEF 读写固件实现：AT/UART 实战

「NFC NDEF 读写固件实现：AT/UART 实战」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-011）。本页按 NFC NDEF 读写固件实现组织：验收命令为 `i2cdetect -y 1`，通过标准为「短/长 NDEF 解析正确」，核验日期 2026-12-16；算例口径种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991）。

## 事实与参数锚点：NFC NDEF 读写固件实现：AT…（D15-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D15-new-011 |
| 主题焦点 | 用 PN532/ST25R 实现 NDEF 读写、TLV 解析与手机兼容性验证；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组… · 记录 D15-new-011 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D15-new-011 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D15-new-011 |
| 主验证命令 | `i2cdetect -y 1` · 记录 D15-new-011 |
| 验收指标 | 短/长 NDEF 解析正确 · 记录 D15-new-011 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D15-new-011 |

## 协议字段与现象速查：NFC NDEF 读写固件实现：AT…（D15-new-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D15-new-011） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-011 的版本、链接与复查周期 |

## 可核验事实清单（D15-new-011）

- **事实 1：** 初始化 NFC 读卡器（I2C/SPI）并轮询 ISO 14443-A 标签，读取 UID 与容量。（D15-new-011）
- **事实 2：** 解析 TLV（0x03 NDEF、0xFE 终止），处理短长度与 0xFF 长长度；写前检查容量。（D15-new-011）
- **事实 3：** 构造 NDEF URI 记录：TNF=0x01、type='U'、前缀码 + UTF-8 URI。（D15-new-011）
- **事实 4：** 用手机/卡片互操作验证，注意天线匹配与读卡距离。（D15-new-011）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D15-new-011）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D15-new-011）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D15-new-011）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D15-new-011）
- **事实 9：** 用 PN532/ST25R 实现 NDEF 读写、TLV 解析与手机兼容性验证：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D15-new-011）
- **事实 10：** 种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991）（D15-new-011）

## 工程场景与边界条件：NFC NDEF 读写固件实现：AT…（D15-new-011）

对「NFC NDEF 读写固件实现：AT/UART 实战」而言（D15-new-011），最省时间的顺序是先核对 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按 NFC NDEF 读写固件实现执行并保留 `i2cdetect -y 1` 的原始输出。（记录 S6229-5133/1） 如果 ESP-AT 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S6229-5133/2）

围绕 D15-new-011，日志样例：AT+CIPSEND=5 OK > hello SEND OK；该条对应记录编号 S6229-5133。复核 D15-new-011 时逐字确认：URI 前缀码与文本不匹配（S6229-5133）。将手机 10 次读取 10 成功列为 D15-new-011 的必填证据（编号 S6229-5133）。

在执行记录中补充：初始化读卡器并读 UID，并由 D15-new-011 的验收清单核对（S6229-5133）。在串口 AT 模组与 UART 日志排错任务里，读写 NTAG213 与手机验证，随后用 D15-new-011/S6229-5133 的记录对照预期。编号 S6229-5133（D15-new-011）的算例条件：CRC16=0xFFC5，帧长 117 B，信号 -54 dBm，重试退避 16 s，预算 949+589 token（USD 0.000991）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-AT 文档的版本与访问日期（补充：见「NFC NDEF 读写固件实现：AT/UART 实战」）。（记录 S6229-5133/3） 验收以「短/长 NDEF 解析正确」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S6229-5133/4）

围绕 D15-new-011，解析 TLV（0x03 NDEF、0xFE 终止），处理短长度与 0xFF 长长度；写前检查容量。（D15-new-011）；该条对应记录编号 S6229-5133。另一条可核验信息：用手机/卡片互操作验证，注意天线匹配与读卡距离。（D15-new-011）；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D15-new-011 / S6229-5133）（补充：见「NFC NDEF 读写固件实现：AT/UART 实战」）。对 D15-new-011 而言，ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D15-new-011），这是后续判定与回归的依据（S6229-5133）。记录 D15-new-011/S6229-5133 的示例参数：117 B 帧、0xFFC5 校验、-54 dBm、16 s 退避、949/589 token（USD 0.000991）。

本页 D15-new-011 处理「NFC NDEF 读写固件实现：AT/UART 实战」，对象锁定为串口 AT 模组与 UART 日志排错，方法以 NFC NDEF 读写固件实现为主线，先固定种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991）。（记录 S6229-5133/5） 本页 D15-new-011 的种子算例（S6229-5133）：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（USD 0.000991）。记录 D15-new-011 的下一步：按 `i2cdetect -y 1` 复跑并保存输出；若仍失败，把长长度 0xFF 未处理写成最小反例。（记录 S6229-5133/6）

在 D15-new-011 的核查（编号 S6229-5133）中，TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D15-new-011）。面向串口 AT 模组与 UART 日志排错的交叉验证：种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991）（D15-new-011），与 S6229-5133 对应的日志/抓包时间窗一并归档（D15-new-011）。本页证据要求写明：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE，并据此记录 S6229-5133。

## 落地步骤要点（8 条）（D15-new-011）

1. **范围与完成定义。** 处理「NFC NDEF 读写固件实现：AT/UART 实战」时先固定完成定义：以 `i2cdetect -y 1` 复跑并满足「短/长 NDEF 解析正确」，改动范围限定在串口 AT 模组与 UART 日志排错，不顺手修改无关模块。记录 D15-new-011：对象串口 AT 模组与 UART 日志排错，方法 NFC NDEF 读写固件实现，验收命令 `i2cdetect -y 1`。
2. **输入证据与上下文。** 把 ESP-AT 文档的适用版本、章节与本地 `i2cdetect -y 1` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fw-nfc-ndef，来源锚点 ESP-AT 文档，算例/预算种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。核验口径 D15-new-011：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D15-new-011：先执行 `i2cdetect -y 1` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D15-new-011）：短/长 NDEF 解析正确；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D15-new-011）：长长度 0xFF 未处理；次级风险写入超容量未检查。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D15-new-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D15-new-011）：下次重跑 `i2cdetect -y 1`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D15-new-011）

以下命令按串口 AT 模组与 UART 日志排错与 NFC NDEF 读写固件实现的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-011）。

```bash
i2cdetect -y 1
nfc-list
idf.py -p /dev/ttyUSB0 monitor
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991）
sha256sum evidence_D15-new-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-011）

```json
{
  "topic": "fw-nfc-ndef",
  "domain": "at-uart",
  "steps": [
    "初始化读卡器并读 UID。",
    "实现 TLV 与 NDEF 解析/构造。"
  ],
  "checks": [
    "短/长 NDEF 解析正确",
    "超容量写入报错",
    "手机 10 次读取 10 成功"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D15-new-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「NFC NDEF 读写固件实现：AT/UART…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「NFC NDEF 读写固件实现：AT/UART…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「NFC NDEF 读写固件实现：AT/UART…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「NFC NDEF 读写固件实现：AT/UART…」核对：短/长 NDEF 解析正确 | 是否满足「短/长 NDEF 解析正确」 | 命令 `i2cdetect -y 1` 输出/日志 | 通过 / 需复核（D15-new-011） |
| 检查维度 5 | 「NFC NDEF 读写固件实现：AT/UART…」核对：超容量写入报错 | 是否满足「超容量写入报错」 | 命令 `i2cdetect -y 1` 输出/日志 | 通过 / 需复核（D15-new-011） |

## 资源与成本口径（D15-new-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 949 token / 输出约 589 token | 按示例单价折算 USD 0.000991；种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -54 dBm，帧长 117 B，CRC16=0xFFC5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D15-new-011）

- **误区 1：** 把「长长度 0xFF 未处理」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-011）。纠正：写入超容量未检查（记录 D15-new-011）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D15-new-011）。纠正：URI 前缀码与文本不匹配（记录 D15-new-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖写入超容量未检查，必须保留失败输出与 diff（D15-new-011）。纠正：I2C 上拉/地址错误（记录 D15-new-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6229 示例：帧长 117 B、CRC16=0xFFC5、RSSI -54 dBm、退避 16 s、输入约 949 token/输出约 589 token（示例单价折算 USD 0.000991） 仅作口径说明，上板需仪器与环境记录（D15-new-011）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D15-new-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-011）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D15-new-011）。

## 验收检查清单（D15-new-011）

- [ ] 短/长 NDEF 解析正确（D15-new-011）
- [ ] 超容量写入报错（D15-new-011）
- [ ] 手机 10 次读取 10 成功（D15-new-011）
- [ ] 读卡器初始化稳定（D15-new-011）
- [ ] 上电 2 s 内 AT 返回 OK（D15-new-011）
- [ ] AT+GMR 返回版本信息（D15-new-011）
- [ ] 已保存 `i2cdetect -y 1` 的原始输出、退出码与版本/日期（2026-12-16）（D15-new-011）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D15-new-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-011）

## 关联页面（D15-new-011）

- 同模块关联：[r05-005-fw-http-client.md](r05-005-fw-http-client.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 引用来源与核验（D15-new-011）

以下来源用于「NFC NDEF 读写固件实现：AT/UART 实战」 口径核对（记录 D15-new-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-011）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-011）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-011）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-011）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-011）

---

**上一篇**：[抓包分析项目GNSS NMEA 解析固件实现指南](./r05-010-fw-gnss-nmea.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现](./r05-012-fw-esp-now-mesh.md)
