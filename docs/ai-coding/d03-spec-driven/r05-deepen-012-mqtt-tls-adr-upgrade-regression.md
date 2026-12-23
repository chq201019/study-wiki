---
title: "深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归"
description: "版本升级回归：围绕「架构决策记录 ADR模板：MQTT/TLS协议栈规格包」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-012-mqtt-tls-adr.md"
manual_ref: "固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归

「深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-012）。本页按架构决策记录 ADR 组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因（补充：见「深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归」）。」，核验日期 2026-12-16；算例口径种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678）。

## 本页信息卡：深化：架构决策记录 ADR模板：MQTT…（D03-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D03-deepen-012 |
| 主题焦点 | 版本升级回归：围绕「架构决策记录 ADR模板：MQTT/TLS协议栈规格包」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-012 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D03-deepen-012 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D03-deepen-012 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D03-deepen-012 |
| 验收指标 | ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。· 记录 D03-deepen-012 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D03-deepen-012 |

## 协议参数与错误码速查：深化：架构决策记录 ADR模板：MQTT…（D03-deepen-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D03-deepen-012） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-012 的版本、链接与复查周期 |

## 可核验事实清单（D03-deepen-012）

- **事实 1：** ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-deepen-012）
- **事实 2：** 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-012）
- **事实 3：** ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-deepen-012）
- **事实 4：** ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-012）
- **事实 5：** 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-012）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D03-deepen-012）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D03-deepen-012）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D03-deepen-012）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D03-deepen-012）
- **事实 10：** 种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678）（D03-deepen-012）

## 工程边界与上下文：深化：架构决策记录 ADR模板：MQTT…（D03-deepen-012）

面向 MQTT 3.1.1/5 over TLS 联网与重连的「深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归」（D03-deepen-012）：先列架构决策记录 ADR 的输入/输出与判定阈值，再运行 `openssl s_client -connect broker.example:8883 -servername brok…` 对照结果。（记录 S4204-3536/1） 关键参数包括明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，寄存器/协议字段涉及固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S4204-3536/2）

复核清单第 D03-deepen-012 项：日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0（编号 S4204-3536）。现场记录要点：规格与测试/接口契约不一致；填写时附上 D03-deepen-012 与编号 S4204-3536。对 D03-deepen-012 的验收而言，CA 证书未烧录或用错 SNI/域名；核对通过后登记 S4204-3536。

结合架构决策记录 ADR，ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因；若与预期不符，按 S4204-3536 回到原始证据定位（D03-deepen-012）。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接；在 D03-deepen-012 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S4204-3536。对 D03-deepen-012 的预算口径（S4204-3536）：输入 324 token、输出 484 token、折算 USD 0.000678；伴随 0x66AC/12 B/-64 dBm/16 s 的复算参数。

团队复用时把本页的检查清单和模板放入 MQTT 3.1.1/5 over TLS 联网与重连的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归」）。（记录 S4204-3536/3） 最终交付包含：证据包、命令记录、种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678） 的预算说明、风险清单与验收签字。（记录 S4204-3536/4）

对 D03-deepen-012 而言，收集官方手册章节与现有实现，这是后续判定与回归的依据（S4204-3536）。面向 MQTT 3.1.1/5 over TLS 联网与重连，评审并映射测试/验收证据；若偏差超阈值，按 D03-deepen-012 的步骤回退（S4204-3536）。本页证据要求写明：嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-012），并据此记录 S4204-3536。编号 S4204-3536（D03-deepen-012）的算例条件：CRC16=0x66AC，帧长 12 B，信号 -64 dBm，重试退避 16 s，预算 324+484 token（USD 0.000678）。

本页 D03-deepen-012 处理「深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归」，对象锁定为 MQTT 3.1.1/5 over TLS 联网与重连，方法以架构决策记录 ADR 为主线，先固定种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678）。（记录 S4204-3536/5） 本页 D03-deepen-012 的种子算例（S4204-3536）：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（USD 0.000678）。本页算例/预算口径：种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4204-3536/6）

对 D03-deepen-012 而言，ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-012），这是后续判定与回归的依据（S4204-3536）。从风险控制角度，MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0（补充：见「深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归」）。（D03-deepen-012）；在 D03-deepen-012 中把它写成失败注入或回归用例（S4204-3536）。把以下内容写入 D03-deepen-012 的复现记录：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D03-deepen-012）（S4204-3536）。

## 操作要点（8 条）（D03-deepen-012）

1. **范围与完成定义。** 「深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法架构决策记录 ADR，禁止把示例值当实测，任何范围外优化另立任务。记录 D03-deepen-012：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法架构决策记录 ADR，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 mqtt-tls-adr-upgrade-regression，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678） 仅用于说明计算口径。核验口径 D03-deepen-012：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D03-deepen-012：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-deepen-012）：ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：ADR 缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-deepen-012）：ADR 缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D03-deepen-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D03-deepen-012）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D03-deepen-012）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与架构决策记录 ADR 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-012）（补充：见「深化：架构决策记录 ADR模板：MQTT/TLS协议栈规格包——版本升级回归」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678）
sha256sum evidence_D03-deepen-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 架构决策记录 ADR 字段模板（D03-deepen-012）

```yaml
- field: "标题与状态（Proposed/Accepted/Superseded）"
- field: "背景与约束"
- field: "候选方案（≥2）"
- field: "决策与理由"
- field: "后果与风险"
- field: "复查日期与关联 ADR"
  source: "固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)…"
  acceptance: "连续在线 24 h 无异常重连"
  status: draft
```

## 风险与证据矩阵（D03-deepen-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：架构决策记录 ADR模板：MQTT…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：架构决策记录 ADR模板：MQTT…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：架构决策记录 ADR模板：MQTT…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：架构决策记录 ADR模板：MQTT…」核对：ADR 记录为什么选 A 不选 B，必须列出至少 2… | 是否满足「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D03-deepen-012） |
| 检查维度 5 | 「深化：架构决策记录 ADR模板：MQTT…」核对：嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如… | 是否满足「嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部…」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D03-deepen-012） |

## 成本与时间口径（D03-deepen-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 324 token / 输出约 484 token | 按示例单价折算 USD 0.000678；种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -64 dBm，帧长 12 B，CRC16=0x66AC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D03-deepen-012）

- **误区 1：** 把「ADR 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-012）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-012）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D03-deepen-012）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D03-deepen-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-012）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D03-deepen-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4204 示例：帧长 12 B、CRC16=0x66AC、RSSI -64 dBm、退避 16 s、输入约 324 token/输出约 484 token（示例单价折算 USD 0.000678） 仅作口径说明，上板需仪器与环境记录（D03-deepen-012）。纠正：ADR 缺少可测字段或版本引用（记录 D03-deepen-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-012）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-012）。

## 验收检查清单（D03-deepen-012）

- [ ] ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-deepen-012）
- [ ] 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-012）
- [ ] ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-deepen-012）
- [ ] ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-012）
- [ ] 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-012）
- [ ] 字段带型号/版本/来源章节（D03-deepen-012）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D03-deepen-012）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D03-deepen-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-012）

## 延伸阅读（D03-deepen-012）

- 基础页：[r05-012-mqtt-tls-adr.md](r05-012-mqtt-tls-adr.md)
- 同模块关联：[r05-deepen-005-wifi-provision-testplan-handoff.md](r05-deepen-005-wifi-provision-testplan-handoff.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-deepen-012）

以下来源用于「深化：架构决策记录 ADR模板：MQTT…」 口径核对（记录 D03-deepen-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-012）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-012）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-012）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-012）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-012）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-012）

---

**上一篇**：[r05-deepen-011-mqtt-tls-prd-audit-license](./r05-deepen-011-mqtt-tls-prd-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-013-mqtt-tls-contract-cross-tool](./r05-deepen-013-mqtt-tls-contract-cross-tool.md)
