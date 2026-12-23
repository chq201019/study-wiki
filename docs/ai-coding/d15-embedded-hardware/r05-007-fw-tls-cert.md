---
title: "串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS 证书与时间同步"
description: "为固件配置 CA 证书/SNI/时间同步，处理证书过期与内存占用；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux…（核验日期 2026-12-16）。"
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

# 串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS 证书与时间同步

「串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS 证书与时间同步」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-007）。本页按嵌入式 TLS 证书与时间同步组织：验收命令为 `openssl x509 -in ca.pem -noout -dates -subject -ext subjectAlt…`，通过标准为「生产校验证书与主机名」，核验日期 2026-12-16；算例口径种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041）。

## 事实速查与参数表：串口 AT 模组与 UART…（D15-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D15-new-007 |
| 主题焦点 | 为固件配置 CA 证书/SNI/时间同步，处理证书过期与内存占用；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 +… · 记录 D15-new-007 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D15-new-007 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D15-new-007 |
| 主验证命令 | `openssl x509 -in ca.pem -noout -dates -subject -ext subjectAlt…` · 记录 D15-new-007 |
| 验收指标 | 生产校验证书与主机名 · 记录 D15-new-007 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D15-new-007 |

## 现场速查卡：串口 AT 模组与 UART…（D15-new-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D15-new-007） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-007 的版本、链接与复查周期 |

## 本页事实清单（D15-new-007）

- **事实 1：** 确定验证模式（服务器证书校验必需）、CA 来源（cert bundle/内嵌 PEM）与 SNI。（D15-new-007）
- **事实 2：** 首次联网需 SNTP 同步时间，或用证书 pinning；记录同步状态与时间戳。（D15-new-007）
- **事实 3：** 核对 mbedTLS 配置（MBEDTLS_SSL_IN_CONTENT_LEN 等）对内部 RAM 的占用。（D15-new-007）
- **事实 4：** 注入过期证书、错误主机名、无时间同步，确认失败路径明确。（D15-new-007）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D15-new-007）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D15-new-007）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D15-new-007）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D15-new-007）
- **事实 9：** 为固件配置 CA 证书/SNI/时间同步，处理证书过期与内存占用：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D15-new-007）
- **事实 10：** 种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041）（D15-new-007）

## 问题背景与适用边界：串口 AT 模组与 UART…（D15-new-007）

对「串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS 证书与时间同步」而言（D15-new-007），最省时间的顺序是先核对 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按嵌入式 TLS 证书与时间同步执行并保留 `openssl x509 -in ca.pem -noout -dates -subject -ext subjectAlt…` 的原始输出。（记录 S5841-0272/1） 团队复用时把本页的检查清单和模板放入串口 AT 模组与 UART 日志排错的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S5841-0272/2）

复核 D15-new-007 时逐字确认：种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041）（D15-new-007）（S5841-0272）。具体到 D15-new-007：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE。复核 D15-new-007 时逐字确认：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量（S5841-0272）。

结合嵌入式 TLS 证书与时间同步，典型故障现象：AT 无响应/乱码；若与预期不符，按 S5841-0272 回到原始证据定位（D15-new-007）。针对嵌入式 TLS 证书与时间同步的落地：典型故障现象：AT+CIPSEND 后无 SEND OK；把 D15-new-007 的判定结果写入 S5841-0272。记录 D15-new-007/S5841-0272 的示例参数：89 B 帧、0x8F81 校验、-51 dBm、2 s 退避、561/201 token（USD 0.00041）。

团队复用时把本页的检查清单和模板放入串口 AT 模组与 UART 日志排错的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS 证书与时间同步」）。（记录 S5841-0272/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S5841-0272/4）

检查 D15-new-007 时不要漏掉：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK；把它对应到编号 S5841-0272 的命令输出。另一条可核验信息：设备时间 1970 导致 NotBefore 失败；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D15-new-007 / S5841-0272）。对 D15-new-007 的验收而言，SNTP 成功后再 HTTPS；核对通过后登记 S5841-0272。本页 S5841-0272 复算样例：0x8F81（CRC16）、89 B 载荷、-51 dBm、2 s、561/201 token、USD 0.00041，记录于 D15-new-007。

「串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS 证书与时间同步」是 D15-new-007 的核心记录：对象串口 AT 模组与 UART 日志排错，方法嵌入式 TLS 证书与时间同步，所有数值均标注来源/测试条件，种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041）。（记录 S5841-0272/5） 本页 D15-new-007 的种子算例（S5841-0272）：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（USD 0.00041）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS 证书与时间同步」）。（记录 S5841-0272/6）

复核 D15-new-007 时逐字确认：读取证书有效期与 SAN，烧录 CA（S5841-0272）。结合嵌入式 TLS 证书与时间同步，TLS 握手测试并记录内存水位；若与预期不符，按 S5841-0272 回到原始证据定位（D15-new-007）。对 D15-new-007 的验收而言，首次联网需 SNTP 同步时间，或用证书 pinning；记录同步状态与时间戳。（D15-new-007）；核对通过后登记 S5841-0272。

## 方法要点（8 条）（D15-new-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `openssl x509 -in ca.pem -noout -dates -subject -ext subjectAlt…` 的退出码/摘要，再决定是否修改配置或代码。记录 D15-new-007：对象串口 AT 模组与 UART 日志排错，方法嵌入式 TLS 证书与时间同步，验收命令 `openssl x509 -in ca.pem -noout -dates -subject -ext subjectAlt…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fw-tls-cert，来源锚点 ESP-AT 文档，算例/预算种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041）。
3. **事实参数与口径。** 参数与寄存器以 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len… 为准，写清单位、位宽与条件（如 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…）；涉及写 1 清除/只读位需回读确认。核验口径 D15-new-007：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D15-new-007：先执行 `openssl x509 -in ca.pem -noout -dates -subject -ext subjectAlt…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D15-new-007）：生产校验证书与主机名；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：关闭校验绕过证书错误；次级风险：设备时间 1970 导致 NotBefore 失败。两者都应写成反例/失败注入并加入回归集。反例记录（D15-new-007）：关闭校验绕过证书错误；次级风险设备时间 1970 导致 NotBefore 失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D15-new-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D15-new-007）：下次重跑 `openssl x509 -in ca.pem -noout -dates -subject -ext subjectAlt…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D15-new-007）

以下命令按串口 AT 模组与 UART 日志排错与嵌入式 TLS 证书与时间同步的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-007）。

```bash
openssl x509 -in ca.pem -noout -dates -subject -ext subjectAltName
openssl s_client -connect broker:8883 -servername broker -showcerts
idf.py monitor  # 查看 mbedtls 错误码
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041）
sha256sum evidence_D15-new-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-007）

```json
{
  "topic": "fw-tls-cert",
  "domain": "at-uart",
  "steps": [
    "读取证书有效期与 SAN，烧录 CA。",
    "实现 SNTP 同步与失败重试。"
  ],
  "checks": [
    "生产校验证书与主机名",
    "SNTP 成功后再 HTTPS",
    "内存水位可接受"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D15-new-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「串口 AT 模组与 UART 日志排错场景下的嵌入式…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「串口 AT 模组与 UART 日志排错场景下的嵌入式…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「串口 AT 模组与 UART 日志排错场景下的嵌入式…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「串口 AT 模组与 UART 日志排错场景下的嵌入式…」核对：生产校验证书与主机名 | 是否满足「生产校验证书与主机名」 | 命令 `openssl x509 -in ca.pem -noout -dates… | 通过 / 需复核（D15-new-007） |
| 检查维度 5 | 「串口 AT 模组与 UART 日志排错场景下的嵌入式…」核对：SNTP 成功后再 HTTPS | 是否满足「SNTP 成功后再 HTTPS」 | 命令 `openssl x509 -in ca.pem -noout -dates… | 通过 / 需复核（D15-new-007） |

## 预算与权限边界表（D15-new-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 561 token / 输出约 201 token | 按示例单价折算 USD 0.00041；种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -51 dBm，帧长 89 B，CRC16=0x8F81 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D15-new-007）

- **误区 1：** 把「关闭校验绕过证书错误」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-007）。纠正：设备时间 1970 导致 NotBefore 失败（记录 D15-new-007）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D15-new-007）。纠正：证书过大挤爆 flash/RAM（记录 D15-new-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖设备时间 1970 导致 NotBefore 失败，必须保留失败输出与 diff（D15-new-007）。纠正：把私钥烧录到设备明文区（记录 D15-new-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5841 示例：帧长 89 B、CRC16=0x8F81、RSSI -51 dBm、退避 2 s、输入约 561 token/输出约 201 token（示例单价折算 USD 0.00041） 仅作口径说明，上板需仪器与环境记录（D15-new-007）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D15-new-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-007）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D15-new-007）。

## 核对清单（D15-new-007）

- [ ] 生产校验证书与主机名（D15-new-007）
- [ ] SNTP 成功后再 HTTPS（D15-new-007）
- [ ] 内存水位可接受（D15-new-007）
- [ ] 错误路径明确且不静默降级（D15-new-007）
- [ ] 上电 2 s 内 AT 返回 OK（D15-new-007）
- [ ] AT+GMR 返回版本信息（D15-new-007）
- [ ] 已保存 `openssl x509 -in ca.pem -noout -dates -subject -ext subjectAlt…` 的原始输出、退出码与版本/日期（2026-12-16…（D15-new-007）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D15-new-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-007）

## 相关条目（D15-new-007）

- 配套深化页：[r05-deepen-007-fw-tls-cert-weaknet-stress.md](r05-deepen-007-fw-tls-cert-weaknet-stress.md)
- 同模块关联：[r05-005-fw-http-client.md](r05-005-fw-http-client.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 来源与口径核对（D15-new-007）

以下来源用于「串口 AT 模组与 UART 日志排错场景下的嵌入式 TLS…」 口径核对（记录 D15-new-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）

---

**上一篇**：[固件 OTA 升级实现：抓包分析实战](./r05-006-fw-ota-update.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式以太网 PHY 驱动与链路——面向Wi-Fi 配网的操作与验收](./r05-008-fw-eth-link.md)
