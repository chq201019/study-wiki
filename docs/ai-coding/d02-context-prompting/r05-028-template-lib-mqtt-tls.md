---
title: "MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理"
description: "模板库与版本管理在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT…（核验日期 2026-12-16）。"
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

# MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理

「MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-028）。本页按模板库与版本管理组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「把验证有效的提示词/检查表沉淀为模板并编号（补充：见「MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理」）。」，核验日期 2026-12-16；算例口径种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897）。

## 输入与约束锚点：MQTT 3.1.1/5 over…（D02-new-028）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D02-new-028 |
| 主题焦点 | 模板库与版本管理在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto /… · 记录 D02-new-028 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D02-new-028 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D02-new-028 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D02-new-028 |
| 验收指标 | 把验证有效的提示词/检查表沉淀为模板并编号。· 记录 D02-new-028 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D02-new-028 |

## 参数、时序与日志速查：MQTT 3.1.1/5 over TLS…（D02-new-028）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D02-new-028） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-028 的版本、链接与复查周期 |

## 核验事实列表（D02-new-028）

- **事实 1：** 模板库按任务类型（配网/抓包/OTA/代码审查）组织，每个模板带版本号、适用 SDK/模型版本与更新日期。（D02-new-028）
- **事实 2：** 模板包含变量替换标记（如 {{log_window}}、{{firmware_sha}}），禁止硬编码个人密钥或临时路径。（D02-new-028）
- **事实 3：** 模板变更与回归样例一起提交审查，旧版本保留可回滚。（D02-new-028）
- **事实 4：** 每季度按易变信息复查（工具版本/价格/API）更新模板，并记录修订原因。（D02-new-028）
- **事实 5：** 模板使用率与失败率纳入评估，低效模板定期淘汰。（D02-new-028）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-new-028）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-new-028）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-new-028）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-new-028）
- **事实 10：** 种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897）（D02-new-028）

## 场景拆解与适用边界：MQTT 3.1.1/5 over…（D02-new-028）

本页 D02-new-028 的讨论边界限定在 MQTT 3.1.1/5 over TLS 联网与重连：不做无关 refactor，只围绕模板库与版本管理收集可验证证据，种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897）。（记录 S4734-1972/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S4734-1972/2）

复核 D02-new-028 时逐字确认：模板变更与回归样例一起提交审查，旧版本保留可回滚。（D02-new-028）（S4734-1972）。检查 D02-new-028 时不要漏掉：模板使用率与失败率纳入评估，低效模板定期淘汰。（D02-new-028）；把它对应到编号 S4734-1972 的命令输出。在 D02-new-028 的证据表中补一行：Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-new-028）（编号 S4734-1972）。

针对模板库与版本管理的落地：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-new-028）；把 D02-new-028 的判定结果写入 S4734-1972。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897）（D02-new-028），最终以 `openssl s_client -connect broker.example:8883 -servername brok…` 输出复核（D02-new-028 / S4734-1972）。本页 S4734-1972 复算样例：0x571E（CRC16）、62 B 载荷、-44 dBm、16 s、854/534 token、USD 0.000897，记录于 D02-new-028。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 OASIS MQTT 3.1.1 规范的版本与访问日期（补充：见「MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理」）。（记录 S4734-1972/3） 记录 D02-new-028 的下一步：按 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并保存输出；若仍失败，把模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token 写成最小反例。（记录 S4734-1972/4）

对 D02-new-028 的验收而言，固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16；核对通过后登记 S4734-1972。从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志；D02-new-028 的复跑结果记入 S4734-1972。现场核对项（D02-new-028）：典型故障现象：TLS 握手失败 -0x7280/cert verify failed，同时保留 S4734-1972 的原始输出。记录 D02-new-028/S4734-1972 的示例参数：62 B 帧、0x571E 校验、-44 dBm、16 s 退避、854/534 token（USD 0.000897）。

对「MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理」而言（D02-new-028），最省时间的顺序是先核对明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按模板库与版本管理执行并保留 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出。（记录 S4734-1972/5） 记录 D02-new-028/S4734-1972 的示例参数：62 B 帧、0x571E 校验、-44 dBm、16 s 退避、854/534 token（USD 0.000897）。完成后把本页 D02-new-028 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4734-1972/6）

具体到 D02-new-028：日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0，随后用 D02-new-028/S4734-1972 的记录对照预期。记录 D02-new-028 的关键前提：未做 SNTP 时间同步导致证书有效期检查失败；对应 S4734-1972 的证据文件。

## 实践要点速览（8 条）（D02-new-028）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `openssl s_client -connect broker.example:8883 -servername brok…` 的退出码/摘要，再决定是否修改配置或代码。记录 D02-new-028：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法模板库与版本管理，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 template-lib-mqtt-tls，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-new-028：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D02-new-028：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖把验证有效的提示词/检查表沉淀为模板并编号。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-new-028）：把验证有效的提示词/检查表沉淀为模板并编号。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-new-028）：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-new-028）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-new-028）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D02-new-028）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与模板库与版本管理的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-028）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897）
sha256sum evidence_D02-new-028.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-028）

```yaml
task_id: D02-new-028
objective: "MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理"
domain: "mqtt-tls"
method: "模板库与版本管理"
params: "明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连续在线 24 h 无异常重连"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 证据与判定表（D02-new-028）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「MQTT 3.1.1/5 over TLS…」核对：把验证有效的提示词/检查表沉淀为模板并编号。| 是否满足「把验证有效的提示词/检查表沉淀为模板并编号。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-new-028） |
| 检查维度 5 | 「MQTT 3.1.1/5 over TLS…」核对：抽取变量替换标记并写清必填项。| 是否满足「抽取变量替换标记并写清必填项。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-new-028） |

## 资源与成本口径（D02-new-028）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 854 token / 输出约 534 token | 按示例单价折算 USD 0.000897；种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -44 dBm，帧长 62 B，CRC16=0x571E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-028 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D02-new-028）

- **误区 1：** 把「模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-028）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-new-028）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D02-new-028）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D02-new-028）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D02-new-028）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D02-new-028）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4734 示例：帧长 62 B、CRC16=0x571E、RSSI -44 dBm、退避 16 s、输入约 854 token/输出约 534 token（示例单价折算 USD 0.000897） 仅作口径说明，上板需仪器与环境记录（D02-new-028）。纠正：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token（记录 D02-new-028）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-028）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-new-028）。

## 交付前自查（D02-new-028）

- [ ] 把验证有效的提示词/检查表沉淀为模板并编号。（D02-new-028）
- [ ] 抽取变量替换标记并写清必填项。（D02-new-028）
- [ ] 配 2 个正例与 1 个反例作为模板测试。（D02-new-028）
- [ ] 登记版本、适用范围与复查日期，纳入评审。（D02-new-028）
- [ ] 任务书含验收命令与禁止项（D02-new-028）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-028）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-new-028）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D02-new-028）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-028）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-028）

## 相关页面（D02-new-028）

- 同模块关联：[r05-019-structured-output-lwip-tcp.md](r05-019-structured-output-lwip-tcp.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-new-028）

以下来源用于「MQTT 3.1.1/5 over TLS…」 口径核对（记录 D02-new-028），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「MQTT 3.1.1/5 over TLS 联网与重连项目如何做模板库与版本管理」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-028）

---

**上一篇**：[模板库与版本管理模板：BLE GATT/GAP 连接与通知调试任务单](./r05-027-template-lib-ble-gatt.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模板库与版本管理——面向LwIP/TCP的上下文与提示设计](./r05-029-template-lib-lwip-tcp.md)
