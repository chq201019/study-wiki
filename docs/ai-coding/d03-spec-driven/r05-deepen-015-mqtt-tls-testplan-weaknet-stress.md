---
title: "深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测"
description: "弱网与并发压测：围绕「MQTT/TLS项目测试计划字段与判定表」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-015-mqtt-tls-testplan.md"
manual_ref: "固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT/TLS项目测试计划字段与判定表——弱网与并发压测

「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-015）。本页按测试计划组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」）。」，核验日期 2026-12-16；算例口径种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538）。

## 事实与参数锚点：深化：MQTT/TLS项目测试计划…（D03-deepen-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D03-deepen-015 |
| 主题焦点 | 弱网与并发压测：围绕「MQTT/TLS项目测试计划字段与判定表」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-015 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D03-deepen-015 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D03-deepen-015 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D03-deepen-015 |
| 验收指标 | 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。· 记录 D03-deepen-015 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D03-deepen-015 |

## 现场速查卡：深化：MQTT/TLS项目测试计划…（D03-deepen-015）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D03-deepen-015） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-015 的版本、链接与复查周期 |

## 事实与参数记录（D03-deepen-015）

- **事实 1：** 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-deepen-015）
- **事实 2：** 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-deepen-015）
- **事实 3：** 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-deepen-015）
- **事实 4：** 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-deepen-015）
- **事实 5：** 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-deepen-015）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D03-deepen-015）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D03-deepen-015）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D03-deepen-015）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D03-deepen-015）
- **事实 10：** 种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538）（D03-deepen-015）

## 适用场景与风险边界：深化：MQTT/TLS项目测试计划…（D03-deepen-015）

页面 D03-deepen-015 以 MQTT 3.1.1/5 over TLS 联网与重连为中心，不做范围外改动；主线测试计划，种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538）。（记录 S4495-5677/1） 每条结论都对应 OASIS MQTT 3.1.1 规范的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D03-deepen-015）。（记录 S4495-5677/2）

检查 D03-deepen-015 时不要漏掉：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-deepen-015）；把它对应到编号 S4495-5677 的命令输出。本页证据要求写明：网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-deepen-015），并据此记录 S4495-5677。在 D03-deepen-015 的核查（编号 S4495-5677）中，退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-deepen-015）。

针对测试计划的落地：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D03-deepen-015）；把 D03-deepen-015 的判定结果写入 S4495-5677。结合测试计划，MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D03-deepen-015）；若与预期不符，按 S4495-5677 回到原始证据定位（D03-deepen-015）。记录 D03-deepen-015/S4495-5677 的示例参数：63 B 帧、0xBADF 校验、-80 dBm、1 s 退避、615/295 token（USD 0.000538）（补充：见「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」）。

风险前置检查：测试计划缺少可测字段或版本引用；同时避免规格与测试/接口契约不一致。两项都要写成失败注入或回归用例（补充：见「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」）。（记录 S4495-5677/3） 本页 D03-deepen-015 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S4495-5677/4）

现场记录要点：种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538）（D03-deepen-015）；填写时附上 D03-deepen-015 与编号 S4495-5677。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16，随后用 D03-deepen-015/S4495-5677 的记录对照预期。复核清单第 D03-deepen-015 项：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志（编号 S4495-5677）。记录 D03-deepen-015/S4495-5677 的示例参数：63 B 帧、0xBADF 校验、-80 dBm、1 s 退避、615/295 token（USD 0.000538）（补充：见「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」）。

本页 D03-deepen-015 的讨论边界限定在 MQTT 3.1.1/5 over TLS 联网与重连：不做无关 refactor，只围绕测试计划收集可验证证据，种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538）。（记录 S4495-5677/5） 本页 D03-deepen-015 的种子算例（S4495-5677）：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（USD 0.000538）。验收以「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」）。（记录 S4495-5677/6）

现场核对项（D03-deepen-015）：典型故障现象：TLS 握手失败 -0x7280/cert verify failed，同时保留 S4495-5677 的原始输出。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280，随后用 D03-deepen-015/S4495-5677 的记录对照预期。对 D03-deepen-015 的验收而言，日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0；核对通过后登记 S4495-5677。

## 操作要点（8 条）（D03-deepen-015）

1. **范围与完成定义。** 「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法测试计划，禁止把示例值当实测，任何范围外优化另立任务。记录 D03-deepen-015：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法测试计划，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 mqtt-tls-testplan-weaknet-stress，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538） 仅用于说明计算口径。核验口径 D03-deepen-015：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D03-deepen-015：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D03-deepen-015）：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：测试计划缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-deepen-015）：测试计划缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D03-deepen-015）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D03-deepen-015）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D03-deepen-015）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与测试计划的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-015）（补充：见「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发压测」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538）
sha256sum evidence_D03-deepen-015.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 测试计划字段模板（D03-deepen-015）

```yaml
- field: "测试范围与不在范围"
- field: "测试环境/硬件/仪器/版本"
- field: "测试类型（单元/集成/弱网/压力/安全）"
- field: "用例矩阵与优先级"
- field: "通过/退出标准"
- field: "缺陷跟踪与回归策略"
  source: "固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)…"
  acceptance: "连续在线 24 h 无异常重连"
  status: draft
```

## 记录与判定表（D03-deepen-015）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：MQTT/TLS项目测试计划…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：MQTT/TLS项目测试计划…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：MQTT/TLS项目测试计划…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：MQTT/TLS项目测试计划…」核对：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈… | 是否满足「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D03-deepen-015） |
| 检查维度 5 | 「深化：MQTT/TLS项目测试计划…」核对：弱网测试用 tc netem 或衰减器设定明确参数：delay… | 是否满足「弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss… | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D03-deepen-015） |

## 资源与成本口径（D03-deepen-015）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 615 token / 输出约 295 token | 按示例单价折算 USD 0.000538；种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -80 dBm，帧长 63 B，CRC16=0xBADF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-015 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D03-deepen-015）

- **误区 1：** 把「测试计划缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-015）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-015）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D03-deepen-015）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D03-deepen-015）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-015）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D03-deepen-015）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4495 示例：帧长 63 B、CRC16=0xBADF、RSSI -80 dBm、退避 1 s、输入约 615 token/输出约 295 token（示例单价折算 USD 0.000538） 仅作口径说明，上板需仪器与环境记录（D03-deepen-015）。纠正：测试计划缺少可测字段或版本引用（记录 D03-deepen-015）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-015）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-015）。

## 放行检查（D03-deepen-015）

- [ ] 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-deepen-015）
- [ ] 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-deepen-015）
- [ ] 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-deepen-015）
- [ ] 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-deepen-015）
- [ ] 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-deepen-015）
- [ ] 字段带型号/版本/来源章节（D03-deepen-015）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D03-deepen-015）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D03-deepen-015）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-015）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-015）

## 参考与互链（D03-deepen-015）

- 基础页：[r05-015-mqtt-tls-testplan.md](r05-015-mqtt-tls-testplan.md)
- 同模块关联：[r05-deepen-014-mqtt-tls-acceptance-failure-postmortem.md](r05-deepen-014-mqtt-tls-acceptance-failure-postmortem.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 引用来源与核验（D03-deepen-015）

以下来源用于「深化：MQTT/TLS项目测试计划字段与判定表——弱网与并发…」 口径核对（记录 D03-deepen-015），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-015）

---

**上一篇**：[r05-deepen-014-mqtt-tls-acceptance-failure-postm](./r05-deepen-014-mqtt-tls-acceptance-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-016-coap-thread-prd-automation](./r05-deepen-016-coap-thread-prd-automation.md)
