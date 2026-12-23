---
title: "深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收」补充 MQTT 3.1.1/5 over TLS 联网与重连的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-021-min-repro-mqtt-tls.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理

「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-021）。本页按最小可复现构建组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理」）。」，核验日期 2026-12-16；算例口径种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718）。

## 本页信息卡：深化：最小可复现构建：MQTT…（D05-deepen-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D05-deepen-021 |
| 主题焦点 | 自动化脚本与批处理：围绕「最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收」补充 MQTT 3.1.1/5 over TLS 联网与重连的失败假设复盘、跨工具对照、弱网… · 记录 D05-deepen-021 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D05-deepen-021 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D05-deepen-021 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D05-deepen-021 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。· 记录 D05-deepen-021 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D05-deepen-021 |

## 现场速查卡：深化：最小可复现构建：MQTT 3.1.1…（D05-deepen-021）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D05-deepen-021） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-021 的版本、链接与复查周期 |

## 核验事实列表（D05-deepen-021）

- **事实 1：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D05-deepen-021）
- **事实 2：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D05-deepen-021）
- **事实 3：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D05-deepen-021）
- **事实 4：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D05-deepen-021）
- **事实 5：** Keep Alive 非零时，客户端必须在 1.5×Keep Alive 内发送控制报文，否则 broker 可断开并发布遗嘱消息。（D05-deepen-021）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-deepen-021）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-deepen-021）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-021）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-deepen-021）
- **事实 10：** 种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718）（D05-deepen-021）

## 场景说明与限制条件：深化：最小可复现构建：MQTT…（D05-deepen-021）

D05-deepen-021 把「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚…」当作可验证工程：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法最小可复现构建，预算口径种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718）。（记录 S7095-5532/1） 团队复用时把本页的检查清单和模板放入 MQTT 3.1.1/5 over TLS 联网与重连的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S7095-5532/2）

工作底稿里应保留这一条：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16（D05-deepen-021 / S7095-5532）。记录 D05-deepen-021 的关键前提：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志；对应 S7095-5532 的证据文件。检查 D05-deepen-021 时不要漏掉：典型故障现象：TLS 握手失败 -0x7280/cert verify failed；把它对应到编号 S7095-5532 的命令输出。

另一条可核验信息：典型故障现象：每 90 s 断线重连；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D05-deepen-021 / S7095-5532）（补充：见「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理」）。面向 MQTT 3.1.1/5 over TLS 联网与重连，日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00；若偏差超阈值，按 D05-deepen-021 的步骤回退（S7095-5532）。本页 D05-deepen-021 的种子算例（S7095-5532）：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（USD 0.000718）（补充：见「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理」）。

事实依据来自 OASIS MQTT 3.1.1 规范与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…（补充：见「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理」）。（记录 S7095-5532/3） 本页算例/预算口径：种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7095-5532/4）

现场核对项（D05-deepen-021）：未做 SNTP 时间同步导致证书有效期检查失败，同时保留 S7095-5532 的原始输出。面向 MQTT 3.1.1/5 over TLS 联网与重连，keepalive 过短且 PINGREQ 被阻塞；若偏差超阈值，按 D05-deepen-021 的步骤回退（S7095-5532）。在 D05-deepen-021 的核查（编号 S7095-5532）中，列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。本页 D05-deepen-021 的种子算例（S7095-5532）：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（USD 0.000718）（补充：见「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理」）。

把「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚…」当作一次可复跑的小工程（D05-deepen-021）：对象 MQTT 3.1.1/5 over TLS 联网与重连，关键约束明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，并用最小可复现构建固定变量。（记录 S7095-5532/5） 对 D05-deepen-021 的预算口径（S7095-5532）：输入 415 token、输出 495 token、折算 USD 0.000718；伴随 0xA887/23 B/-40 dBm/1 s 的复算参数。本页算例/预算口径：种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7095-5532/6）

复核 D05-deepen-021 时逐字确认：连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量（S7095-5532）。在执行记录中补充：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0（补充：见「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理」）。（D05-deepen-021），并由 D05-deepen-021 的验收清单核对（S7095-5532）。复核清单第 D05-deepen-021 项：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D05-deepen-021）（编号 S7095-5532）。

## 方法要点（8 条）（D05-deepen-021）

1. **范围与完成定义。** 「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚…」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法最小可复现构建，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-021：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法最小可复现构建，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 min-repro-mqtt-tls-automation，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-021：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-021：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-021）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-021）：未做 SNTP 时间同步导致证书有效期检查失败；次级风险 CA 证书未烧录或用错 SNI/域名。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-021）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-021）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D05-deepen-021）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与最小可复现构建的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-021）（补充：见「深化：最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收——自动化脚本与批处理」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.topic -e mqtt.msg
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718）
sha256sum evidence_D05-deepen-021.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-021）

```text
# 观测点：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志
# 假设 1：未做 SNTP 时间同步导致证书有效期检查失败
# 假设 2：CA 证书未烧录或用错 SNI/域名
# 预期日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280
# 注入/回退：修改 broker 时钟 → 采集证据 → 恢复环境
# 判定：连续在线 24 h 无异常重连
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 风险与证据矩阵（D05-deepen-021）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：最小可复现构建：MQTT 3.1.1/5…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：最小可复现构建：MQTT 3.1.1/5…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：最小可复现构建：MQTT 3.1.1/5…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：最小可复现构建：MQTT 3.1.1/5…」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。| 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D05-deepen-021） |
| 检查维度 5 | 「深化：最小可复现构建：MQTT 3.1.1/5…」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D05-deepen-021） |

## 预算、重试与时间口径（D05-deepen-021）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 415 token / 输出约 495 token | 按示例单价折算 USD 0.000718；种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 23 B，CRC16=0xA887 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-021 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-deepen-021）

- **误区 1：** 把「未做 SNTP 时间同步导致证书有效期检查失败」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-021）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D05-deepen-021）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D05-deepen-021）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D05-deepen-021）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CA 证书未烧录或用错 SNI/域名，必须保留失败输出与 diff（D05-deepen-021）。纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-deepen-021）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7095 示例：帧长 23 B、CRC16=0xA887、RSSI -40 dBm、退避 1 s、输入约 415 token/输出约 495 token（示例单价折算 USD 0.000718） 仅作口径说明，上板需仪器与环境记录（D05-deepen-021）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D05-deepen-021）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-021）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D05-deepen-021）。

## 签字前检查（D05-deepen-021）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-deepen-021）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-deepen-021）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-deepen-021）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-deepen-021）
- [ ] 连续在线 24 h 无异常重连（D05-deepen-021）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D05-deepen-021）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-deepen-021）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D05-deepen-021）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-021）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-021）

## 关联页面（D05-deepen-021）

- 基础页：[r05-021-min-repro-mqtt-tls.md](r05-021-min-repro-mqtt-tls.md)
- 同模块关联：[r05-deepen-017-instrument-capture-ble-gatt-upgrade-regression.md](r05-deepen-017-instrument-capture-ble-gatt-upgrade-regression.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-deepen-021）

以下来源用于「深化：最小可复现构建：MQTT 3.1.1/5 over TLS…」 口径核对（记录 D05-deepen-021），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-021）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-021）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-021）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-021）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-021）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-021）

---

**上一篇**：[BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测](./r05-deepen-020-fix-regression-ble-gatt-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——MQTT 3.1.1/5 over TLS 联网与重连×日志分级与断点调](./r05-deepen-022-logs-breakpoints-mqtt-tls-handoff.md)
