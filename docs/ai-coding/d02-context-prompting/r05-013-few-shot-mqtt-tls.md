---
title: "Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法"
description: "Few-shot 与反例在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT…（核验日期 2026-12-16）。"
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

# Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法

「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-013）。本页按 Few-shot 与反例组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「挑 2–3 个覆盖主要分支的真实（脱敏）样例（补充：见「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」）。」，核验日期 2026-12-16；算例口径种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863）。

## 场景锚点与输入事实：Few-shot 与反例：MQTT…（D02-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D02-new-013 |
| 主题焦点 | Few-shot 与反例在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto /… · 记录 D02-new-013 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D02-new-013 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D02-new-013 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D02-new-013 |
| 验收指标 | 挑 2–3 个覆盖主要分支的真实（脱敏）样例。· 记录 D02-new-013 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D02-new-013 |

## 现场速查卡：Few-shot 与反例：MQTT…（D02-new-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D02-new-013） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-013 的版本、链接与复查周期 |

## 本页事实清单（D02-new-013）

- **事实 1：** Few-shot 示例选 2–4 个高信息量样例即可，超过 5 个边际收益低且占用大量上下文。（D02-new-013）
- **事实 2：** 每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-new-013）
- **事实 3：** 反例（错误输出/日志）比正例更能约束模型避开常见错误，至少配 1 个反例。（D02-new-013）
- **事实 4：** 示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-new-013）
- **事实 5：** 示例顺序把最接近当前任务的放最后，并明确「按示例格式输出，不解释过程」。（D02-new-013）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-new-013）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-new-013）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-new-013）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-new-013）
- **事实 10：** 种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863）（D02-new-013）

## 对象拆解与边界：Few-shot 与反例：MQTT…（D02-new-013）

围绕「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」（记录 D02-new-013），工程对象是 MQTT 3.1.1/5 over TLS 联网与重连，本轮用 Few-shot 与反例把现象、证据与验收拆成可复跑步骤，种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863）。（记录 S3279-0742/1） 团队复用时把本页的检查清单和模板放入 MQTT 3.1.1/5 over TLS 联网与重连的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S3279-0742/2）

具体到 D02-new-013：示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-new-013）。现场核对项（D02-new-013）：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0（补充：见「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」）。（D02-new-013），同时保留 S3279-0742 的原始输出。对 D02-new-013 而言，MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-new-013），这是后续判定与回归的依据（S3279-0742）。

结合 Few-shot 与反例，MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-new-013）；若与预期不符，按 S3279-0742 回到原始证据定位（D02-new-013）。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填，最终以 `openssl s_client -connect broker.example:8883 -servername brok…` 输出复核（D02-new-013 / S3279-0742）（补充：见「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」）。本页 S3279-0742 复算样例：0xB21F（CRC16）、47 B 载荷、-74 dBm、16 s、799/519 token、USD 0.000863，记录于 D02-new-013。

操作时先读 OASIS MQTT 3.1.1 规范的版本与章节，再对照本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出；若结果不符，回到固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 检查配置差异（补充：见「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」）。（记录 S3279-0742/3） 完成后把本页 D02-new-013 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S3279-0742/4）

把以下内容写入 D02-new-013 的复现记录：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1（S3279-0742）。执行 Few-shot 与反例时注意：典型故障现象：CONNACK 0x05 not authorized；最终由 D02-new-013 的清单核验（S3279-0742）。在 D02-new-013 的核查（编号 S3279-0742）中，典型故障现象：每 90 s 断线重连。示例值核对行（D02-new-013 / S3279-0742）：47 B、CRC16=0xB21F、-74 dBm、退避 16 s、token 799/519、费用 USD 0.000863。

页面 D02-new-013 面向需要交付结果的读者：核心是 MQTT 3.1.1/5 over TLS 联网与重连的 Few-shot 与反例，参数按明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 核对，种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863）。（记录 S3279-0742/5） 本页 D02-new-013 的种子算例（S3279-0742）：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（USD 0.000863）。最终交付包含：证据包、命令记录、种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863） 的预算说明、风险清单与验收签字。（记录 S3279-0742/6）

现场核对项（D02-new-013）：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00，同时保留 S3279-0742 的原始输出。执行 Few-shot 与反例时注意：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；最终由 D02-new-013 的清单核验（S3279-0742）。把以下内容写入 D02-new-013 的复现记录：CA 证书未烧录或用错 SNI/域名（S3279-0742）。

## 落地步骤要点（8 条）（D02-new-013）

1. **范围与完成定义。** 「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 Few-shot 与反例，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-new-013：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 Few-shot 与反例，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 few-shot-mqtt-tls，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-new-013：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `openssl s_client -connect broker.example:8883 -servername brok…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D02-new-013：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖挑 2–3 个覆盖主要分支的真实（脱敏）样例。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-new-013）：挑 2–3 个覆盖主要分支的真实（脱敏）样例。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-new-013）：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-new-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-new-013）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D02-new-013）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与 Few-shot 与反例的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-013）（补充：见「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863）
sha256sum evidence_D02-new-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-013）

```yaml
task_id: D02-new-013
objective: "Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法"
domain: "mqtt-tls"
method: "Few-shot 与反例"
params: "明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连续在线 24 h 无异常重连"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 检查维度对照（D02-new-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Few-shot 与反例：MQTT 3.1.1/5…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「Few-shot 与反例：MQTT 3.1.1/5…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「Few-shot 与反例：MQTT 3.1.1/5…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「Few-shot 与反例：MQTT 3.1.1/5…」核对：挑 2–3 个覆盖主要分支的真实（脱敏）样例。| 是否满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-new-013） |
| 检查维度 5 | 「Few-shot 与反例：MQTT 3.1.1/5…」核对：构造 1 个典型错误输出反例并标注错因。| 是否满足「构造 1 个典型错误输出反例并标注错因。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-new-013） |

## 时间窗口与预算（D02-new-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 799 token / 输出约 519 token | 按示例单价折算 USD 0.000863；种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -74 dBm，帧长 47 B，CRC16=0xB21F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D02-new-013）

- **误区 1：** 把「示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-013）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-new-013）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D02-new-013）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D02-new-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D02-new-013）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D02-new-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3279 示例：帧长 47 B、CRC16=0xB21F、RSSI -74 dBm、退避 16 s、输入约 799 token/输出约 519 token（示例单价折算 USD 0.000863） 仅作口径说明，上板需仪器与环境记录（D02-new-013）。纠正：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算（记录 D02-new-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-013）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-new-013）。

## 签字前检查（D02-new-013）

- [ ] 挑 2–3 个覆盖主要分支的真实（脱敏）样例。（D02-new-013）
- [ ] 构造 1 个典型错误输出反例并标注错因。（D02-new-013）
- [ ] 统一输入输出格式与字段名。（D02-new-013）
- [ ] 在验收样例上测试格式遵循率与内容正确率。（D02-new-013）
- [ ] 任务书含验收命令与禁止项（D02-new-013）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-013）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-new-013）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D02-new-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-013）

## 关联阅读（D02-new-013）

- 配套深化页：[r05-deepen-013-few-shot-mqtt-tls-audit-license.md](r05-deepen-013-few-shot-mqtt-tls-audit-license.md)
- 同模块关联：[r05-003-task-brief-mqtt-tls.md](r05-003-task-brief-mqtt-tls.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-new-013）

以下来源用于「Few-shot 与反例：MQTT 3.1.1/5 over…」 口径核对（记录 D02-new-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-013）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-013）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-013）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-013）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-013）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-013）

---

**上一篇**：[BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表](./r05-012-few-shot-ble-gatt.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南](./r05-014-few-shot-lwip-tcp.md)
