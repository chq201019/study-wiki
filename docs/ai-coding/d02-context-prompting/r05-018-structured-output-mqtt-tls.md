---
title: "MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表"
description: "结构化输出 Schema在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT…（核验日期 2026-12-16）。"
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

# MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表

「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-018）。本页按结构化输出 Schema 组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「定义最少字段的 schema 与枚举（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」）。」，核验日期 2026-12-16；算例口径种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014）。

## 工程锚点表：MQTT 3.1.1/5 over…（D02-new-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D02-new-018 |
| 主题焦点 | 结构化输出 Schema在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto /… · 记录 D02-new-018 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D02-new-018 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D02-new-018 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D02-new-018 |
| 验收指标 | 定义最少字段的 schema 与枚举。· 记录 D02-new-018 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D02-new-018 |

## 寄存器与命令速查：MQTT 3.1.1/5 over TLS…（D02-new-018）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D02-new-018） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-018 的版本、链接与复查周期 |

## 可核验事实（10 条）（D02-new-018）

- **事实 1：** 优先用 JSON Schema（type/properties/required/additionalProperties:false）或严格表格模板约束输出。（D02-new-018）
- **事实 2：** JSON 必须可被 json.loads 解析（RFC 8259），不要输出注释、尾随逗号或 Markdown 代码围栏夹带解释。（D02-new-018）
- **事实 3：** 枚举值用固定集合（如 PASS/FAIL/NEED_INFO），数字字段声明单位与范围（如 rssi_dbm: -127..0）。（D02-new-018）
- **事实 4：** 要求模型在字段中给出证据引用（文件:行号、命令输出、手册章节），无证据时填 NEED_INFO 而非猜测。（D02-new-018）
- **事实 5：** 解析失败时把校验错误信息回传模型修复，最多重试 2 次，仍失败则人工介入。（D02-new-018）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-new-018）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-new-018）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-new-018）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-new-018）
- **事实 10：** 种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014）（D02-new-018）

## 场景拆解与适用边界：MQTT 3.1.1/5 over…（D02-new-018）

面向 MQTT 3.1.1/5 over TLS 联网与重连的「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」（D02-new-018）：先列结构化输出 Schema 的输入/输出与判定阈值，再运行 `openssl s_client -connect broker.example:8883 -servername brok…` 对照结果。（记录 S3764-9302/1） 如果 OASIS MQTT 3.1.1 规范的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S3764-9302/2）

围绕 D02-new-018，keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1；该条对应记录编号 S3764-9302。把以下内容写入 D02-new-018 的复现记录：典型故障现象：CONNACK 0x05 not authorized（S3764-9302）。工作底稿里应保留这一条：典型故障现象：每 90 s 断线重连（D02-new-018 / S3764-9302）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」）。

在 MQTT 3.1.1/5 over TLS 联网与重连任务里，日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280，随后用 D02-new-018/S3764-9302 的记录对照预期。从风险控制角度，日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0；在 D02-new-018 中把它写成失败注入或回归用例（S3764-9302）。本页 D02-new-018 的种子算例（S3764-9302）：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（USD 0.001014）。

团队复用时把本页的检查清单和模板放入 MQTT 3.1.1/5 over TLS 联网与重连的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」）。（记录 S3764-9302/3） 本页 D02-new-018 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3764-9302/4）

现场记录要点：未做 SNTP 时间同步导致证书有效期检查失败；填写时附上 D02-new-018 与编号 S3764-9302。在执行记录中补充：keepalive 过短且 PINGREQ 被阻塞，并由 D02-new-018 的验收清单核对（S3764-9302）。在 D02-new-018 的证据表中补一行：给 1 个通过示例和 1 个校验失败示例（编号 S3764-9302）。示例值核对行（D02-new-018 / S3764-9302）：52 B、CRC16=0x3E74、-64 dBm、退避 16 s、token 1284/524、费用 USD 0.001014。

对「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」而言（D02-new-018），最省时间的顺序是先核对明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按结构化输出 Schema 执行并保留 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出。（记录 S3764-9302/5） 本页 D02-new-018 的种子算例（S3764-9302）：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（USD 0.001014）。记录 D02-new-018 的下一步：按 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并保存输出；若仍失败，把 schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置写成最小反例。（记录 S3764-9302/6）

具体到 D02-new-018：记录解析失败率并按错误类型迭代 schema。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，JSON 必须可被 json.loads 解析（RFC 8259），不要输出注释、尾随逗号或 Markdown 代码围栏夹带解释。（D02-new-018）；在 D02-new-018 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S3764-9302。复核清单第 D02-new-018 项：要求模型在字段中给出证据引用（文件:行号、命令输出、手册章节），无证据时填 NEED_INFO 而非猜测。（D02-new-018）（编号 S3764-9302）。

## 交付要点（8 条）（D02-new-018）

1. **范围与完成定义。** 「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法结构化输出 Schema，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-new-018：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法结构化输出 Schema，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 structured-output-mqtt-tls，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014） 仅用于说明计算口径。核验口径 D02-new-018：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `openssl s_client -connect broker.example:8883 -servername brok…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D02-new-018：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖定义最少字段的 schema 与枚举。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D02-new-018）：定义最少字段的 schema 与枚举。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-new-018）：schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014） 记录。边界记录（D02-new-018）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-new-018）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D02-new-018）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与结构化输出 Schema 的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-018）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014）
sha256sum evidence_D02-new-018.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-018）

```yaml
task_id: D02-new-018
objective: "MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表"
domain: "mqtt-tls"
method: "结构化输出 Schema"
params: "明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连续在线 24 h 无异常重连"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 判定矩阵与证据（D02-new-018）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「MQTT 3.1.1/5 over TLS…」核对：定义最少字段的 schema 与枚举。| 是否满足「定义最少字段的 schema 与枚举。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-new-018） |
| 检查维度 5 | 「MQTT 3.1.1/5 over TLS…」核对：给 1 个通过示例和 1 个校验失败示例。| 是否满足「给 1 个通过示例和 1 个校验失败示例。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-new-018） |

## 预算、重试与时间口径（D02-new-018）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1284 token / 输出约 524 token | 按示例单价折算 USD 0.001014；种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -64 dBm，帧长 52 B，CRC16=0x3E74 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-018 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D02-new-018）

- **误区 1：** 把「schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-018）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-new-018）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D02-new-018）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D02-new-018）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D02-new-018）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D02-new-018）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3764 示例：帧长 52 B、CRC16=0x3E74、RSSI -64 dBm、退避 16 s、输入约 1284 token/输出约 524 token（示例单价折算 USD 0.001014） 仅作口径说明，上板需仪器与环境记录（D02-new-018）。纠正：schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置（记录 D02-new-018）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-018）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-new-018）。

## 验收核对表（D02-new-018）

- [ ] 定义最少字段的 schema 与枚举。（D02-new-018）
- [ ] 给 1 个通过示例和 1 个校验失败示例。（D02-new-018）
- [ ] 用 json.loads/ajv 校验输出并检查必填与范围。（D02-new-018）
- [ ] 记录解析失败率并按错误类型迭代 schema。（D02-new-018）
- [ ] 任务书含验收命令与禁止项（D02-new-018）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-018）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-new-018）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D02-new-018）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-018）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-018）

## 参考与互链（D02-new-018）

- 配套深化页：[r05-deepen-018-structured-output-mqtt-tls-automation.md](r05-deepen-018-structured-output-mqtt-tls-automation.md)
- 同模块关联：[r05-019-structured-output-lwip-tcp.md](r05-019-structured-output-lwip-tcp.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-new-018）

以下来源用于「MQTT 3.1.1/5 over TLS…」 口径核对（记录 D02-new-018），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景的结构化输出 Schema核对表」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-018）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-018）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-018）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-018）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-018）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-018）

---

**上一篇**：[结构化输出 Schema——面向BLE GATT的上下文与提示设计](./r05-017-structured-output-ble-gatt.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[结构化输出 Schema：LwIP/TCP 协议栈与 Socket 排错场景的可验收写法](./r05-019-structured-output-lwip-tcp.md)
