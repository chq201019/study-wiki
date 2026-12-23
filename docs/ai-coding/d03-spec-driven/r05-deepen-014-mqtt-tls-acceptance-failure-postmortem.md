---
title: "深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘"
description: "失败案例复盘：围绕「从需求到证据：MQTT/TLS 验收标准」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-014-mqtt-tls-acceptance.md"
manual_ref: "固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从需求到证据：MQTT/TLS 验收标准——失败案例复盘

「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-014）。本页按验收标准组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词（补充：见「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」）。」，核验日期 2026-12-16；算例口径种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393）。

## 工程锚点表：深化：从需求到证据：MQTT/TLS…（D03-deepen-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D03-deepen-014 |
| 主题焦点 | 失败案例复盘：围绕「从需求到证据：MQTT/TLS 验收标准」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-014 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D03-deepen-014 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D03-deepen-014 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D03-deepen-014 |
| 验收指标 | 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。· 记录 D03-deepen-014 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D03-deepen-014 |

## 故障现象与参数对照：深化：从需求到证据：MQTT/TLS…（D03-deepen-014）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D03-deepen-014） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-014 的版本、链接与复查周期 |

## 核验事实列表（D03-deepen-014）

- **事实 1：** 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-deepen-014）
- **事实 2：** 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-deepen-014）
- **事实 3：** 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-deepen-014）
- **事实 4：** 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-deepen-014）
- **事实 5：** 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-deepen-014）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D03-deepen-014）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D03-deepen-014）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D03-deepen-014）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D03-deepen-014）
- **事实 10：** 种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393）（D03-deepen-014）

## 场景拆解与工程边界：深化：从需求到证据：MQTT/TLS…（D03-deepen-014）

「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」（D03-deepen-014）不假设读者记住手册细节，先把 MQTT 3.1.1/5 over TLS 联网与重连的寄存器/协议字段与验收标准的观测点放到同一证据目录。（记录 S4398-9374/1） 风险前置检查：验收标准缺少可测字段或版本引用；同时避免规格与测试/接口契约不一致。两项都要写成失败注入或回归用例（补充：见「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」）。（记录 S4398-9374/2）

围绕 D03-deepen-014，量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s；该条对应记录编号 S4398-9374。围绕 D03-deepen-014，填写验收标准字段并标注来源；该条对应记录编号 S4398-9374。检查 D03-deepen-014 时不要漏掉：验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-deepen-014）；把它对应到编号 S4398-9374 的命令输出。

从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-deepen-014）；D03-deepen-014 的复跑结果记入 S4398-9374。另一条可核验信息：量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-deepen-014）；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D03-deepen-014 / S4398-9374）（补充：见「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」）。示例值核对行（D03-deepen-014 / S4398-9374）：86 B、CRC16=0x9ECE、-93 dBm、退避 8 s、token 518/198、费用 USD 0.000393。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」）。（记录 S4398-9374/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S4398-9374/4）

现场核对项（D03-deepen-014）：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0（补充：见「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」）。（D03-deepen-014），同时保留 S4398-9374 的原始输出。针对验收标准的落地：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D03-deepen-014）；把 D03-deepen-014 的判定结果写入 S4398-9374。现场核对项（D03-deepen-014）：种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393）（D03-deepen-014），同时保留 S4398-9374 的原始输出。对 D03-deepen-014 的预算口径（S4398-9374）：输入 518 token、输出 198 token、折算 USD 0.000393；伴随 0x9ECE/86 B/-93 dBm/8 s 的复算参数。

本页 D03-deepen-014 的讨论边界限定在 MQTT 3.1.1/5 over TLS 联网与重连：不做无关 refactor，只围绕验收标准收集可验证证据，种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393）。（记录 S4398-9374/5） 记录 D03-deepen-014/S4398-9374 的示例参数：86 B 帧、0x9ECE 校验、-93 dBm、8 s 退避、518/198 token（USD 0.000393）。完成后把本页 D03-deepen-014 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4398-9374/6）

检查 D03-deepen-014 时不要漏掉：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16；把它对应到编号 S4398-9374 的命令输出。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志，与 S4398-9374 对应的日志/抓包时间窗一并归档（D03-deepen-014）。复核清单第 D03-deepen-014 项：典型故障现象：TLS 握手失败 -0x7280/cert verify failed（编号 S4398-9374）。

## 操作要点（8 条）（D03-deepen-014）

1. **范围与完成定义。** 处理「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」时先固定完成定义：以 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并满足「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。」，改动范围限定在 MQTT 3.1.1/5 over TLS 联网与重连，不顺手修改无关模块。记录 D03-deepen-014：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法验收标准，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 mqtt-tls-acceptance-failure-postmortem，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-deepen-014：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D03-deepen-014：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-deepen-014）：验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D03-deepen-014）：验收标准缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D03-deepen-014）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D03-deepen-014）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D03-deepen-014）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与验收标准的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-014）（补充：见「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393）
sha256sum evidence_D03-deepen-014.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 验收标准字段模板（D03-deepen-014）

```yaml
- field: "验收项编号与关联需求"
- field: "前置条件与环境"
- field: "操作步骤/命令"
- field: "期望结果（可观测）"
- field: "判定方式（自动/人工）"
- field: "证据与签字"
  source: "固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)…"
  acceptance: "连续在线 24 h 无异常重连"
  status: draft
```

## 证据与判定表（D03-deepen-014）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：从需求到证据：MQTT/TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：从需求到证据：MQTT/TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：从需求到证据：MQTT/TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：从需求到证据：MQTT/TLS…」核对：验收标准使用 Given-When-Then… | 是否满足「验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式…」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D03-deepen-014） |
| 检查维度 5 | 「深化：从需求到证据：MQTT/TLS…」核对：每条验收项对应一条可执行命令：pytest 用例… | 是否满足「每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言…」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D03-deepen-014） |

## 成本与时间口径（D03-deepen-014）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 518 token / 输出约 198 token | 按示例单价折算 USD 0.000393；种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -93 dBm，帧长 86 B，CRC16=0x9ECE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-014 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D03-deepen-014）

- **误区 1：** 把「验收标准缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-014）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-014）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D03-deepen-014）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D03-deepen-014）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-014）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D03-deepen-014）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4398 示例：帧长 86 B、CRC16=0x9ECE、RSSI -93 dBm、退避 8 s、输入约 518 token/输出约 198 token（示例单价折算 USD 0.000393） 仅作口径说明，上板需仪器与环境记录（D03-deepen-014）。纠正：验收标准缺少可测字段或版本引用（记录 D03-deepen-014）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-014）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-014）。

## 核对清单（D03-deepen-014）

- [ ] 验收标准使用 Given-When-Then 或「操作→可观测结果→判定命令」格式，避免主观词。（D03-deepen-014）
- [ ] 每条验收项对应一条可执行命令：pytest 用例、mosquitto_sub 断言、tshark 字段检查或串口日志正则。（D03-deepen-014）
- [ ] 网络类验收必须包含负面测试：错误密码 CONNACK 0x05、证书过期、断网 30 s 重连。（D03-deepen-014）
- [ ] 量化阈值写明测量条件：ping 1000 包丢包率 0%（有线）、弱网 tc netem 5% 丢包下重连 <60 s。（D03-deepen-014）
- [ ] 验收证据保存命令、版本、原始输出与时间戳，失败项不勾选。（D03-deepen-014）
- [ ] 字段带型号/版本/来源章节（D03-deepen-014）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D03-deepen-014）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D03-deepen-014）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-014）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-014）

## 参考与互链（D03-deepen-014）

- 基础页：[r05-014-mqtt-tls-acceptance.md](r05-014-mqtt-tls-acceptance.md)
- 同模块关联：[r05-deepen-011-mqtt-tls-prd-audit-license.md](r05-deepen-011-mqtt-tls-prd-audit-license.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与口径核对（D03-deepen-014）

以下来源用于「深化：从需求到证据：MQTT/TLS 验收标准——失败案例复盘」 口径核对（记录 D03-deepen-014），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-014）

---

**上一篇**：[r05-deepen-013-mqtt-tls-contract-cross-tool](./r05-deepen-013-mqtt-tls-contract-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-015-mqtt-tls-testplan-weaknet-stress](./r05-deepen-015-mqtt-tls-testplan-weaknet-stress.md)
