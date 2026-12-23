---
title: "深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」补充 MQTT 3.1.1/5 over TLS 联网与重连的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-008-context-budget-mqtt-tls.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退

「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-008）。本页按上下文分层与预算组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「列出常驻规则并压缩成要点清单（补充：见「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」）。」，核验日期 2026-12-16；算例口径种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073）。

## 本页信息卡：深化：围绕MQTT 3.1.1/5…（D02-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D02-deepen-008 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南」补充 MQTT 3.1.1/5 over TLS 联网与重连的失败样例、裁剪前后 token 对比… · 记录 D02-deepen-008 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D02-deepen-008 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D02-deepen-008 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D02-deepen-008 |
| 验收指标 | 列出常驻规则并压缩成要点清单。· 记录 D02-deepen-008 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D02-deepen-008 |

## 关键字段与命令速查表：深化：围绕MQTT 3.1.1/5 over…（D02-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D02-deepen-008） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-008 的版本、链接与复查周期 |

## 核验事实列表（D02-deepen-008）

- **事实 1：** 上下文分三层：常驻规则（项目约定/编码规范）、任务输入（需求/日志/抓包摘要）、按需证据（手册章节/源码片段）。（D02-deepen-008）
- **事实 2：** 给路径与行号区间优于粘贴整文件；单次任务建议把 60% 预算留给源码与日志证据，20% 给规则，20% 留输出。（D02-deepen-008）
- **事实 3：** 长日志先按时间窗与关键字过滤，重复行聚合计数，保留首尾各 20 行与错误上下文。（D02-deepen-008）
- **事实 4：** 上下文接近上限时先做摘要/检查点文件，再开新会话，避免模型遗忘早期约束。（D02-deepen-008）
- **事实 5：** 抓包证据给字段摘要（tshark -T fields）而不是整段 hex dump，除非需要逐字节核对。（D02-deepen-008）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-deepen-008）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-deepen-008）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-deepen-008）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-deepen-008）
- **事实 10：** 种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073）（D02-deepen-008）

## 对象拆解与边界：深化：围绕MQTT 3.1.1/5…（D02-deepen-008）

阅读「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口…」（D02-deepen-008）前先确认明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按上下文分层与预算收集证据并运行 `openssl s_client -connect broker.example:8883 -servername brok…`。（记录 S2807-5078/1） 如果 OASIS MQTT 3.1.1 规范的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S2807-5078/2）

本页证据要求写明：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权（补充：见「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」）。（D02-deepen-008），并据此记录 S2807-5078。本页证据要求写明：种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073）（D02-deepen-008），并据此记录 S2807-5078。现场核对项（D02-deepen-008）：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16，同时保留 S2807-5078 的原始输出。

把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1，最终以 `openssl s_client -connect broker.example:8883 -servername brok…` 输出复核（D02-deepen-008 / S2807-5078）（补充：见「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」）。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，典型故障现象：CONNACK 0x05 not authorized，随后用 D02-deepen-008/S2807-5078 的记录对照预期。示例值核对行（D02-deepen-008 / S2807-5078）：55 B、CRC16=0x53C7、-42 dBm、退避 4 s、token 327/527、费用 USD 0.00073。

风险前置检查：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；同时避免未做 SNTP 时间同步导致证书有效期检查失败。两项都要写成失败注入或回归用例（补充：见「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」）。（记录 S2807-5078/3） 最终交付包含：证据包、命令记录、种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073） 的预算说明、风险清单与验收签字。（记录 S2807-5078/4）

工作底稿里应保留这一条：典型故障现象：每 90 s 断线重连（D02-deepen-008 / S2807-5078）（补充：见「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」）。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00，最终以 `openssl s_client -connect broker.example:8883 -servername brok…` 输出复核（D02-deepen-008 / S2807-5078）（补充：见「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」）。记录 D02-deepen-008 的关键前提：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；对应 S2807-5078 的证据文件。对 D02-deepen-008 的预算口径（S2807-5078）：输入 327 token、输出 527 token、折算 USD 0.00073；伴随 0x53C7/55 B/-42 dBm/4 s 的复算参数。

页面 D02-deepen-008 面向需要交付结果的读者：核心是 MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算，参数按明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 核对，种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073）。（记录 S2807-5078/5） 编号 S2807-5078（D02-deepen-008）的算例条件：CRC16=0x53C7，帧长 55 B，信号 -42 dBm，重试退避 4 s，预算 327+527 token（USD 0.00073）。验收以「列出常驻规则并压缩成要点清单。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」）。（记录 S2807-5078/6）

现场记录要点：CA 证书未烧录或用错 SNI/域名；填写时附上 D02-deepen-008 与编号 S2807-5078。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，列出常驻规则并压缩成要点清单；在 D02-deepen-008 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S2807-5078。围绕 D02-deepen-008，估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量；该条对应记录编号 S2807-5078。

## 落地步骤要点（8 条）（D02-deepen-008）

1. **范围与完成定义。** 处理「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口…」时先固定完成定义：以 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并满足「列出常驻规则并压缩成要点清单。」，改动范围限定在 MQTT 3.1.1/5 over TLS 联网与重连，不顺手修改无关模块。记录 D02-deepen-008：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法上下文分层与预算，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 context-budget-mqtt-tls-egress-offline，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-deepen-008：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `openssl s_client -connect broker.example:8883 -servername brok…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D02-deepen-008：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖列出常驻规则并压缩成要点清单。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-deepen-008）：列出常驻规则并压缩成要点清单。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险：未做 SNTP 时间同步导致证书有效期检查失败。两者都应写成反例/失败注入并加入回归集。反例记录（D02-deepen-008）：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `openssl s_client -connect broker.example:8883 -servername brok…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D02-deepen-008）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D02-deepen-008）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与上下文分层与预算的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-008）（补充：见「深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073）
sha256sum evidence_D02-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-008）

```yaml
task_id: D02-deepen-008
objective: "深化：围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出口、代理与离线回退"
domain: "mqtt-tls"
method: "上下文分层与预算"
params: "明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连续在线 24 h 无异常重连"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 检查维度对照（D02-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：围绕MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：围绕MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：围绕MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：围绕MQTT 3.1.1/5 over TLS…」核对：列出常驻规则并压缩成要点清单。| 是否满足「列出常驻规则并压缩成要点清单。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-deepen-008） |
| 检查维度 5 | 「深化：围绕MQTT 3.1.1/5 over TLS…」核对：按时间窗裁剪日志/抓包并标注来源文件与行号。| 是否满足「按时间窗裁剪日志/抓包并标注来源文件与行号。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-deepen-008） |

## 预算、重试与时间口径（D02-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 327 token / 输出约 527 token | 按示例单价折算 USD 0.00073；种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -42 dBm，帧长 55 B，CRC16=0x53C7 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D02-deepen-008）

- **误区 1：** 把「把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-008）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D02-deepen-008）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D02-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D02-deepen-008）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D02-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2807 示例：帧长 55 B、CRC16=0x53C7、RSSI -42 dBm、退避 4 s、输入约 327 token/输出约 527 token（示例单价折算 USD 0.00073） 仅作口径说明，上板需仪器与环境记录（D02-deepen-008）。纠正：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳（记录 D02-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-008）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-deepen-008）。

## 验收检查清单（D02-deepen-008）

- [ ] 列出常驻规则并压缩成要点清单。（D02-deepen-008）
- [ ] 按时间窗裁剪日志/抓包并标注来源文件与行号。（D02-deepen-008）
- [ ] 估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量。（D02-deepen-008）
- [ ] 长任务写检查点文件：已完成/待办/关键事实/下一步命令。（D02-deepen-008）
- [ ] 任务书含验收命令与禁止项（D02-deepen-008）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-008）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-deepen-008）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D02-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-008）

## 参考与互链（D02-deepen-008）

- 基础页：[r05-008-context-budget-mqtt-tls.md](r05-008-context-budget-mqtt-tls.md)
- 同模块关联：[r05-deepen-006-context-budget-wifi-provision-automation.md](r05-deepen-006-context-budget-wifi-provision-automation.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 引用来源与核验（D02-deepen-008）

以下来源用于「深化：围绕MQTT 3.1.1/5 over TLS…」 口径核对（记录 D02-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-008）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-008）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-008）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-008）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-008）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-008）

---

**上一篇**：[上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉](./r05-deepen-007-context-budget-ble-gatt-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单——抓包/串](./r05-deepen-009-context-budget-lwip-tcp-capture-perm.md)
