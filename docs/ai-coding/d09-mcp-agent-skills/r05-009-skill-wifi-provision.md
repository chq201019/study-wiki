---
title: " 专题：Skill：Wi-Fi 配网失败分诊（AT/UART）"
description: "固化 STA/SoftAP 配网失败流程：扫描、认证、DHCP、DNS、配网页；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "at-uart", "topic/uart"]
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

# 专题：Skill：Wi-Fi 配网失败分诊（AT/UART）

「 专题：Skill：Wi-Fi 配网失败分诊（AT/UART）」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-new-009）。本页按 Skill：Wi-Fi 配网失败分诊组织：验收命令为 `iw dev wlan0 link`，通过标准为「按 reason 分流」，核验日期 2026-12-16；算例口径种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711）。

## 事实与参数锚点：专题：Skill：Wi-Fi…（D09-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D09-new-009 |
| 主题焦点 | 固化 STA/SoftAP 配网失败流程：扫描、认证、DHCP、DNS、配网页；结合串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组… · 记录 D09-new-009 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D09-new-009 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D09-new-009 |
| 主验证命令 | `iw dev wlan0 link` · 记录 D09-new-009 |
| 验收指标 | 按 reason 分流 · 记录 D09-new-009 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D09-new-009 |

## 硬件/网络参数速查：专题：Skill：Wi-Fi…（D09-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D09-new-009） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-new-009 的版本、链接与复查周期 |

## 事实与参数记录（D09-new-009）

- **事实 1：** 输入芯片/信道/AP 信息、串口日志、配网方式（SoftAP/BLE/AP 热点）。（D09-new-009）
- **事实 2：** 按 reason 码（201/202/203/204/15）分流并给出验证命令与空口抓包检查点。（D09-new-009）
- **事实 3：** 覆盖 2.4 GHz 限制、隐藏 SSID、中文 SSID、WPA2/WPA3 兼容与 NVS 残留。（D09-new-009）
- **事实 4：** 验收要求 10 次重连成功 ≥9 次且日志无刷屏。（D09-new-009）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D09-new-009）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D09-new-009）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D09-new-009）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D09-new-009）
- **事实 9：** 固化 STA/SoftAP 配网失败流程：扫描、认证、DHCP、DNS、配网页：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D09-new-009）
- **事实 10：** 种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711）（D09-new-009）

## 适用场景与风险边界：专题：Skill：Wi-Fi…（D09-new-009）

对「 专题：Skill：Wi-Fi 配网失败分诊（AT/UART）」而言（D09-new-009），最省时间的顺序是先核对 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，再按 Skill：Wi-Fi 配网失败分诊执行并保留 `iw dev wlan0 link` 的原始输出。（记录 S9954-4836/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S9954-4836/2）

现场核对项（D09-new-009）：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK，同时保留 S9954-4836 的原始输出。对 D09-new-009 的验收而言，忽略 5 GHz-only AP；核对通过后登记 S9954-4836。在 D09-new-009 的证据表中补一行：DHCP/DNS/HTTP 分层验证（编号 S9954-4836）。

另一条可核验信息：10 次回归 ≥9 成功；它决定串口 AT 模组与 UART 日志排错的排错顺序与回退点（D09-new-009 / S9954-4836）。结合 Skill：Wi-Fi 配网失败分诊，核对 AP 2.4 GHz/信道/安全模式与密码；若与预期不符，按 S9954-4836 回到原始证据定位（D09-new-009）。记录 D09-new-009/S9954-4836 的示例参数：122 B 帧、0xB442 校验、-94 dBm、16 s 退避、474/474 token（USD 0.000711）。

关键参数包括 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…，寄存器/协议字段涉及 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S9954-4836/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S9954-4836/4）

在 D09-new-009 的证据表中补一行：输入芯片/信道/AP 信息、串口日志、配网方式（SoftAP/BLE/AP 热点）。（D09-new-009）（编号 S9954-4836）（补充：见「 专题：Skill：Wi-Fi 配网失败分诊（AT/UART）」）。面向串口 AT 模组与 UART 日志排错的交叉验证：覆盖 2.4 GHz 限制、隐藏 SSID、中文 SSID、WPA2/WPA3 兼容与 NVS 残留。（D09-new-009），与 S9954-4836 对应的日志/抓包时间窗一并归档（D09-new-009）。现场记录要点：ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR（补充：见「 专题：Skill：Wi-Fi 配网失败分诊（AT/UART）」）。（D09-new-009）；填写时附上 D09-new-009 与编号 S9954-4836。对 D09-new-009 的预算口径（S9954-4836）：输入 474 token、输出 474 token、折算 USD 0.000711；伴随 0xB442/122 B/-94 dBm/16 s 的复算参数。

D09-new-009 把「 专题：Skill：Wi-Fi 配网失败分诊（AT/UART）」当作可验证工程：对象串口 AT 模组与 UART 日志排错，方法 Skill：Wi-Fi 配网失败分诊，预算口径种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711）。（记录 S9954-4836/5） 记录 D09-new-009/S9954-4836 的示例参数：122 B 帧、0xB442 校验、-94 dBm、16 s 退避、474/474 token（USD 0.000711）。记录 D09-new-009 的下一步：按 `iw dev wlan0 link` 复跑并保存输出；若仍失败，把建议关闭密码校验写成最小反例。（记录 S9954-4836/6）

复核清单第 D09-new-009 项：AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D09-new-009）（编号 S9954-4836）（补充：见「 专题：Skill：Wi-Fi 配网失败分诊（AT/UART）」）。在串口 AT 模组与 UART 日志排错任务里，固化 STA/SoftAP 配网失败流程：扫描、认证、DHCP、DNS、配网页：本页采用串口 AT 模组与 UART 日志排错作为落地对象，示例值均标注条件（D09-new-009），随后用 D09-new-009/S9954-4836 的记录对照预期。复核 D09-new-009 时逐字确认：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节（S9954-4836）。

## 关键结论与口径（8 条）（D09-new-009）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `iw dev wlan0 link` 的退出码/摘要，再决定是否修改配置或代码。记录 D09-new-009：对象串口 AT 模组与 UART 日志排错，方法 Skill：Wi-Fi 配网失败分诊，验收命令 `iw dev wlan0 link`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 skill-wifi-provision，来源锚点 ESP-AT 文档，算例/预算种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711） 仅用于说明计算口径。核验口径 D09-new-009：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D09-new-009：先执行 `iw dev wlan0 link` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖按 reason 分流与异常路径；保留 `iw dev wlan0 link` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D09-new-009）：按 reason 分流；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D09-new-009）：建议关闭密码校验；次级风险忽略 5 GHz-only AP。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711） 记录。边界记录（D09-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D09-new-009）：下次重跑 `iw dev wlan0 link`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D09-new-009）

以下命令按串口 AT 模组与 UART 日志排错与 Skill：Wi-Fi 配网失败分诊的路径改写后执行，输出与版本需保存到证据目录（记录 D09-new-009）。

```bash
iw dev wlan0 link
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
tcpdump -i wlan0 -nn -s0 'port 67 or port 53 or port 80'
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711）
sha256sum evidence_D09-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-new-009）

```json
{
  "topic": "skill-wifi-provision",
  "domain": "at-uart",
  "steps": [
    "采集扫描结果与断开 reason。",
    "核对 AP 2.4 GHz/信道/安全模式与密码。"
  ],
  "checks": [
    "按 reason 分流",
    "DHCP/DNS/HTTP 分层验证",
    "10 次回归 ≥9 成功"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D09-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：Skill：Wi-Fi 配网失败分诊…」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「 专题：Skill：Wi-Fi 配网失败分诊…」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「 专题：Skill：Wi-Fi 配网失败分诊…」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「 专题：Skill：Wi-Fi 配网失败分诊…」核对：按 reason 分流 | 是否满足「按 reason 分流」 | 命令 `iw dev wlan0 link` 输出/日志 | 通过 / 需复核（D09-new-009） |
| 检查维度 5 | 「 专题：Skill：Wi-Fi 配网失败分诊…」核对：DHCP/DNS/HTTP 分层验证 | 是否满足「DHCP/DNS/HTTP 分层验证」 | 命令 `iw dev wlan0 link` 输出/日志 | 通过 / 需复核（D09-new-009） |

## 资源与成本口径（D09-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 474 token / 输出约 474 token | 按示例单价折算 USD 0.000711；种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -94 dBm，帧长 122 B，CRC16=0xB442 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D09-new-009）

- **误区 1：** 把「建议关闭密码校验」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-new-009）。纠正：忽略 5 GHz-only AP（记录 D09-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档的适用版本/章节需与串口 AT 模组与 UART 日志排错匹配（D09-new-009）。纠正：未检查 NVS 旧配置（记录 D09-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略 5 GHz-only AP，必须保留失败输出与 diff（D09-new-009）。纠正：把 DNS 失败当作未联网（记录 D09-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9954 示例：帧长 122 B、CRC16=0xB442、RSSI -94 dBm、退避 16 s、输入约 474 token/输出约 474 token（示例单价折算 USD 0.000711） 仅作口径说明，上板需仪器与环境记录（D09-new-009）。纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D09-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-new-009）。纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D09-new-009）。

## 放行检查（D09-new-009）

- [ ] 按 reason 分流（D09-new-009）
- [ ] DHCP/DNS/HTTP 分层验证（D09-new-009）
- [ ] 10 次回归 ≥9 成功（D09-new-009）
- [ ] 日志无连续重连刷屏（D09-new-009）
- [ ] 上电 2 s 内 AT 返回 OK（D09-new-009）
- [ ] AT+GMR 返回版本信息（D09-new-009）
- [ ] 已保存 `iw dev wlan0 link` 的原始输出、退出码与版本/日期（2026-12-16）（D09-new-009）
- [ ] 已核对 ESP-AT 文档的适用版本/章节并标注来源（D09-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-new-009）

## 关联阅读（D09-new-009）

- 配套深化页：[r05-deepen-009-skill-wifi-provision-audit-license.md](r05-deepen-009-skill-wifi-provision-audit-license.md)
- 同模块关联：[r05-005-mcp-ota-deploy.md](r05-005-mcp-ota-deploy.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 来源与口径核对（D09-new-009）

以下来源用于「 专题：Skill：Wi-Fi 配网失败分诊（AT…」 口径核对（记录 D09-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）

---

**上一篇**：[Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收](./r05-008-skill-mqtt-debug.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi 配网项目Skill：协议错误码查询与解释指南](./r05-010-skill-error-lookup.md)
