---
title: "深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」补充 MQTT 3.1.1/5 over TLS 联网与重连的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-013-few-shot-mqtt-tls.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法——审计证据、合规与许可

「深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-013）。本页按 Few-shot 与反例组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「挑 2–3 个覆盖主要分支的真实（脱敏）样例（补充：见「深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法——审计证据、合规与许可」）。」，核验日期 2026-12-16；算例口径种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882）。

## 事实与参数锚点：深化：Few-shot 与反例：MQTT…（D02-deepen-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D02-deepen-013 |
| 主题焦点 | 审计证据、合规与许可：围绕「Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法」补充 MQTT 3.1.1/5 over TLS 联网与重连的失败样例、裁剪前后… · 记录 D02-deepen-013 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D02-deepen-013 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D02-deepen-013 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D02-deepen-013 |
| 验收指标 | 挑 2–3 个覆盖主要分支的真实（脱敏）样例。· 记录 D02-deepen-013 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D02-deepen-013 |

## 协议参数与错误码速查：深化：Few-shot 与反例：MQTT…（D02-deepen-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D02-deepen-013） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-013 的版本、链接与复查周期 |

## 数据与来源事实（D02-deepen-013）

- **事实 1：** Few-shot 示例选 2–4 个高信息量样例即可，超过 5 个边际收益低且占用大量上下文。（D02-deepen-013）
- **事实 2：** 每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-deepen-013）
- **事实 3：** 反例（错误输出/日志）比正例更能约束模型避开常见错误，至少配 1 个反例。（D02-deepen-013）
- **事实 4：** 示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-deepen-013）
- **事实 5：** 示例顺序把最接近当前任务的放最后，并明确「按示例格式输出，不解释过程」。（D02-deepen-013）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-deepen-013）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-deepen-013）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-deepen-013）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-deepen-013）
- **事实 10：** 种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882）（D02-deepen-013）

## 场景拆解与适用边界：深化：Few-shot 与反例：MQTT…（D02-deepen-013）

本页 D02-deepen-013 的讨论边界限定在 MQTT 3.1.1/5 over TLS 联网与重连：不做无关 refactor，只围绕 Few-shot 与反例收集可验证证据，种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882）。（记录 S3292-0156/1） 团队复用时把本页的检查清单和模板放入 MQTT 3.1.1/5 over TLS 联网与重连的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S3292-0156/2）

本页证据要求写明：典型故障现象：每 90 s 断线重连，并据此记录 S3292-0156。对 D02-deepen-013 而言，日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00，这是后续判定与回归的依据（S3292-0156）。具体到 D02-deepen-013：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算。

面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：未做 SNTP 时间同步导致证书有效期检查失败，与 S3292-0156 对应的日志/抓包时间窗一并归档（D02-deepen-013）。针对 Few-shot 与反例的落地：keepalive 过短且 PINGREQ 被阻塞；把 D02-deepen-013 的判定结果写入 S3292-0156。对 D02-deepen-013 的预算口径（S3292-0156）：输入 812 token、输出 532 token、折算 USD 0.000882；伴随 0xE01C/60 B/-87 dBm/4 s 的复算参数。

每条结论都对应 OASIS MQTT 3.1.1 规范的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D02-deepen-013）（补充：见「深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法——审计证据、合规与许可」）。（记录 S3292-0156/3） 本页算例/预算口径：种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3292-0156/4）

将构造 1 个典型错误输出反例并标注错因列为 D02-deepen-013 的必填证据（编号 S3292-0156）。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，在验收样例上测试格式遵循率与内容正确率，随后用 D02-deepen-013/S3292-0156 的记录对照预期。在 D02-deepen-013 的核查（编号 S3292-0156）中，每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-deepen-013）。记录 D02-deepen-013/S3292-0156 的示例参数：60 B 帧、0xE01C 校验、-87 dBm、4 s 退避、812/532 token（USD 0.000882）。

本页 D02-deepen-013 处理「深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS…」，对象锁定为 MQTT 3.1.1/5 over TLS 联网与重连，方法以 Few-shot 与反例为主线，先固定种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882）。（记录 S3292-0156/5） 对 D02-deepen-013 的预算口径（S3292-0156）：输入 812 token、输出 532 token、折算 USD 0.000882；伴随 0xE01C/60 B/-87 dBm/4 s 的复算参数。本页 D02-deepen-013 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3292-0156/6）

在 D02-deepen-013 的证据表中补一行：示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-deepen-013）（编号 S3292-0156）。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-deepen-013），与 S3292-0156 对应的日志/抓包时间窗一并归档（D02-deepen-013）。本页证据要求写明：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权（补充：见「深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法——审计证据、合规与许可」）。（D02-deepen-013），并据此记录 S3292-0156。

## 核心操作要点（8 条）（D02-deepen-013）

1. **范围与完成定义。** 处理「深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS…」时先固定完成定义：以 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」，改动范围限定在 MQTT 3.1.1/5 over TLS 联网与重连，不顺手修改无关模块。记录 D02-deepen-013：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 Few-shot 与反例，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 few-shot-mqtt-tls-audit-license，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-deepen-013：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-deepen-013：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-deepen-013）：挑 2–3 个覆盖主要分支的真实（脱敏）样例。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-deepen-013）：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882） 记录。边界记录（D02-deepen-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-deepen-013）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D02-deepen-013）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与 Few-shot 与反例的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-013）（补充：见「深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法——审计证据、合规与许可」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882）
sha256sum evidence_D02-deepen-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-013）

```yaml
task_id: D02-deepen-013
objective: "深化：Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验收写法——审计证据…"
domain: "mqtt-tls"
method: "Few-shot 与反例"
params: "明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连续在线 24 h 无异常重连"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 风险与证据矩阵（D02-deepen-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Few-shot 与反例：MQTT 3.1.1…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：Few-shot 与反例：MQTT 3.1.1…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：Few-shot 与反例：MQTT 3.1.1…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：Few-shot 与反例：MQTT 3.1.1…」核对：挑 2–3 个覆盖主要分支的真实（脱敏）样例。| 是否满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-deepen-013） |
| 检查维度 5 | 「深化：Few-shot 与反例：MQTT 3.1.1…」核对：构造 1 个典型错误输出反例并标注错因。| 是否满足「构造 1 个典型错误输出反例并标注错因。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-deepen-013） |

## 预算与权限边界表（D02-deepen-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 812 token / 输出约 532 token | 按示例单价折算 USD 0.000882；种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -87 dBm，帧长 60 B，CRC16=0xE01C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D02-deepen-013）

- **误区 1：** 把「示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-013）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-deepen-013）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D02-deepen-013）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D02-deepen-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D02-deepen-013）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D02-deepen-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3292 示例：帧长 60 B、CRC16=0xE01C、RSSI -87 dBm、退避 4 s、输入约 812 token/输出约 532 token（示例单价折算 USD 0.000882） 仅作口径说明，上板需仪器与环境记录（D02-deepen-013）。纠正：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算（记录 D02-deepen-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-013）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-deepen-013）。

## 签字前检查（D02-deepen-013）

- [ ] 挑 2–3 个覆盖主要分支的真实（脱敏）样例。（D02-deepen-013）
- [ ] 构造 1 个典型错误输出反例并标注错因。（D02-deepen-013）
- [ ] 统一输入输出格式与字段名。（D02-deepen-013）
- [ ] 在验收样例上测试格式遵循率与内容正确率。（D02-deepen-013）
- [ ] 任务书含验收命令与禁止项（D02-deepen-013）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-013）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-deepen-013）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D02-deepen-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-013）

## 参考与互链（D02-deepen-013）

- 基础页：[r05-013-few-shot-mqtt-tls.md](r05-013-few-shot-mqtt-tls.md)
- 同模块关联：[r05-deepen-022-injection-isolation-ble-gatt-mcp-perm.md](r05-deepen-022-injection-isolation-ble-gatt-mcp-perm.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-deepen-013）

以下来源用于「深化：Few-shot 与反例：MQTT 3.1.1/5…」 口径核对（记录 D02-deepen-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-013）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-013）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-013）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-013）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-013）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-013）

---

**上一篇**：[BLE GATT/GAP 连接与通知场景的Few-shot 与反例核对表——团队席位、成本](./r05-deepen-012-few-shot-ble-gatt-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升](./r05-deepen-014-few-shot-lwip-tcp-upgrade-regression.md)
