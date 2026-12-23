---
title: "围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南"
description: "上下文分层与预算在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南

「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-008）。本页按上下文分层与预算组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「列出常驻规则并压缩成要点清单（补充：见「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」）。」，核验日期 2026-12-16；算例口径种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131）。

## 输入与约束锚点：围绕MQTT 3.1.1/5 over…（D02-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D02-new-008 |
| 主题焦点 | 上下文分层与预算在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto /… · 记录 D02-new-008 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D02-new-008 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D02-new-008 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D02-new-008 |
| 验收指标 | 列出常驻规则并压缩成要点清单。· 记录 D02-new-008 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D02-new-008 |

## 硬件/网络参数速查：围绕MQTT 3.1.1/5 over…（D02-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D02-new-008） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-008 的版本、链接与复查周期 |

## 具体事实（10 项）（D02-new-008）

- **事实 1：** 上下文分三层：常驻规则（项目约定/编码规范）、任务输入（需求/日志/抓包摘要）、按需证据（手册章节/源码片段）。（D02-new-008）
- **事实 2：** 给路径与行号区间优于粘贴整文件；单次任务建议把 60% 预算留给源码与日志证据，20% 给规则，20% 留输出。（D02-new-008）
- **事实 3：** 长日志先按时间窗与关键字过滤，重复行聚合计数，保留首尾各 20 行与错误上下文。（D02-new-008）
- **事实 4：** 上下文接近上限时先做摘要/检查点文件，再开新会话，避免模型遗忘早期约束。（D02-new-008）
- **事实 5：** 抓包证据给字段摘要（tshark -T fields）而不是整段 hex dump，除非需要逐字节核对。（D02-new-008）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-new-008）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-new-008）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-new-008）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-new-008）
- **事实 10：** 种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131）（D02-new-008）

## 问题背景与适用边界：围绕MQTT 3.1.1/5 over…（D02-new-008）

本页 D02-new-008 的讨论边界限定在 MQTT 3.1.1/5 over TLS 联网与重连：不做无关 refactor，只围绕上下文分层与预算收集可验证证据，种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131）。（记录 S2794-5099/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S2794-5099/2）

现场记录要点：CA 证书未烧录或用错 SNI/域名；填写时附上 D02-new-008 与编号 S2794-5099。复核 D02-new-008 时逐字确认：列出常驻规则并压缩成要点清单（S2794-5099）。工作底稿里应保留这一条：估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量（D02-new-008 / S2794-5099）（补充：见「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」）。

另一条可核验信息：长任务写检查点文件：已完成/待办/关键事实/下一步命令；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D02-new-008 / S2794-5099）。从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，给路径与行号区间优于粘贴整文件；单次任务建议把 60% 预算留给源码与日志证据，20% 给规则，20% 留输出。（D02-new-008）；D02-new-008 的复跑结果记入 S2794-5099。记录 D02-new-008/S2794-5099 的示例参数：42 B 帧、0x25CA 校验、-84 dBm、16 s 退避、1714/514 token（USD 0.001131）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」）。（记录 S2794-5099/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S2794-5099/4）

工作底稿里应保留这一条：上下文接近上限时先做摘要/检查点文件，再开新会话，避免模型遗忘早期约束。（D02-new-008）（D02-new-008 / S2794-5099）。针对上下文分层与预算的落地：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-new-008）；把 D02-new-008 的判定结果写入 S2794-5099。现场记录要点：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权（补充：见「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」）。（D02-new-008）；填写时附上 D02-new-008 与编号 S2794-5099。编号 S2794-5099（D02-new-008）的算例条件：CRC16=0x25CA，帧长 42 B，信号 -84 dBm，重试退避 16 s，预算 1714+514 token（USD 0.001131）。

面向 MQTT 3.1.1/5 over TLS 联网与重连的「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」（D02-new-008）：先列上下文分层与预算的输入/输出与判定阈值，再运行 `openssl s_client -connect broker.example:8883 -servername brok…` 对照结果。（记录 S2794-5099/5） 记录 D02-new-008/S2794-5099 的示例参数：42 B 帧、0x25CA 校验、-84 dBm、16 s 退避、1714/514 token（USD 0.001131）。本页 D02-new-008 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S2794-5099/6）

将种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131）（D02-new-008） 列为 D02-new-008 的必填证据（编号 S2794-5099）。执行上下文分层与预算时注意：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16；最终由 D02-new-008 的清单核验（S2794-5099）。对 D02-new-008 而言，Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志，这是后续判定与回归的依据（S2794-5099）。

## 方法要点（8 条）（D02-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `openssl s_client -connect broker.example:8883 -servername brok…` 的退出码/摘要，再决定是否修改配置或代码。记录 D02-new-008：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法上下文分层与预算，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 context-budget-mqtt-tls，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131）。
3. **事实参数与口径。** 参数与寄存器以固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。核验口径 D02-new-008：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `openssl s_client -connect broker.example:8883 -servername brok…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D02-new-008：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-new-008）：列出常驻规则并压缩成要点清单。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险：未做 SNTP 时间同步导致证书有效期检查失败。两者都应写成反例/失败注入并加入回归集。反例记录（D02-new-008）：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-new-008）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D02-new-008）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与上下文分层与预算的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-008）（补充：见「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131）
sha256sum evidence_D02-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-008）

```yaml
task_id: D02-new-008
objective: "围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南"
domain: "mqtt-tls"
method: "上下文分层与预算"
params: "明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连续在线 24 h 无异常重连"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 记录与判定表（D02-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「围绕MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「围绕MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「围绕MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「围绕MQTT 3.1.1/5 over TLS…」核对：列出常驻规则并压缩成要点清单。| 是否满足「列出常驻规则并压缩成要点清单。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-new-008） |
| 检查维度 5 | 「围绕MQTT 3.1.1/5 over TLS…」核对：按时间窗裁剪日志/抓包并标注来源文件与行号。| 是否满足「按时间窗裁剪日志/抓包并标注来源文件与行号。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-new-008） |

## 预算、重试与时间口径（D02-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1714 token / 输出约 514 token | 按示例单价折算 USD 0.001131；种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -84 dBm，帧长 42 B，CRC16=0x25CA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D02-new-008）

- **误区 1：** 把「把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-008）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D02-new-008）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D02-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D02-new-008）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D02-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2794 示例：帧长 42 B、CRC16=0x25CA、RSSI -84 dBm、退避 16 s、输入约 1714 token/输出约 514 token（示例单价折算 USD 0.001131） 仅作口径说明，上板需仪器与环境记录（D02-new-008）。纠正：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳（记录 D02-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-008）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-new-008）。

## 核对清单（D02-new-008）

- [ ] 列出常驻规则并压缩成要点清单。（D02-new-008）
- [ ] 按时间窗裁剪日志/抓包并标注来源文件与行号。（D02-new-008）
- [ ] 估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量。（D02-new-008）
- [ ] 长任务写检查点文件：已完成/待办/关键事实/下一步命令。（D02-new-008）
- [ ] 任务书含验收命令与禁止项（D02-new-008）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-008）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-new-008）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D02-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-008）

## 参考与互链（D02-new-008）

- 配套深化页：[r05-deepen-008-context-budget-mqtt-tls-egress-offline.md](r05-deepen-008-context-budget-mqtt-tls-egress-offline.md)
- 同模块关联：[r05-018-structured-output-mqtt-tls.md](r05-018-structured-output-mqtt-tls.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-new-008）

以下来源用于「围绕MQTT 3.1.1/5 over TLS…」 口径核对（记录 D02-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-008）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-008）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-008）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-008）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-008）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-008）

---

**上一篇**：[上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法](./r05-007-context-budget-ble-gatt.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单](./r05-009-context-budget-lwip-tcp.md)
