---
title: "MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册"
description: "MQTT 3.1.1/5 over TLS 联网与重连场景下的调试上下文打包与脱敏：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "mqtt-tls", "topic/mqtt", "topic/tls"]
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

# MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册

「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-026）。本页按调试上下文打包与脱敏组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「按模板整理问题、证据、版本与约束四块内容（补充：见「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」）。」，核验日期 2026-12-16；算例口径种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085）。

## 场景事实卡：MQTT 3.1.1/5 over…（D05-new-026）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D05-new-026 |
| 主题焦点 | MQTT 3.1.1/5 over TLS 联网与重连场景下的调试上下文打包与脱敏：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-026 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D05-new-026 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D05-new-026 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D05-new-026 |
| 验收指标 | 按模板整理问题、证据、版本与约束四块内容。· 记录 D05-new-026 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D05-new-026 |

## 寄存器与命令速查：MQTT 3.1.1/5 over TLS…（D05-new-026）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D05-new-026） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-026 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-new-026）

- **事实 1：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D05-new-026）
- **事实 2：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D05-new-026）
- **事实 3：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D05-new-026）
- **事实 4：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D05-new-026）
- **事实 5：** Keep Alive 非零时，客户端必须在 1.5×Keep Alive 内发送控制报文，否则 broker 可断开并发布遗嘱消息。（D05-new-026）
- **事实 6：** 上下文包包含：问题描述、复现命令、版本/commit、配置、最小日志、抓包摘要、硬件接线图与期望结果。（D05-new-026）
- **事实 7：** 日志先按时间窗与关键字裁剪，单次提交给模型的证据建议 ≤4–8 k token 并标注文件名/行号。（D05-new-026）
- **事实 8：** 提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-new-026）
- **事实 9：** 抓包只提供关键帧摘要（握手、断连、重传、错误码），完整 pcap 仅本地留存。（D05-new-026）
- **事实 10：** 种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085）（D05-new-026）

## 适用场景与风险边界：MQTT 3.1.1/5 over…（D05-new-026）

「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」是 D05-new-026 的核心记录：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法调试上下文打包与脱敏，所有数值均标注来源/测试条件，种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」）。（记录 S7567-2779/1） 若日志或抓包与预期不符，先复核固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 与版本信息，再调整假设（D05-new-026）。（记录 S7567-2779/2）

围绕 D05-new-026，提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-new-026）；该条对应记录编号 S7567-2779。在 D05-new-026 的核查（编号 S7567-2779）中，种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085）（D05-new-026）。现场核对项（D05-new-026）：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16，同时保留 S7567-2779 的原始输出。

在 MQTT 3.1.1/5 over TLS 联网与重连任务里，keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1，随后用 D05-new-026/S7567-2779 的记录对照预期。从风险控制角度，典型故障现象：CONNACK 0x05 not authorized；在 D05-new-026 中把它写成失败注入或回归用例（S7567-2779）。示例值核对行（D05-new-026 / S7567-2779）：15 B、CRC16=0x06DF、-72 dBm、退避 4 s、token 887/487、费用 USD 0.00085。

风险前置检查：未做 SNTP 时间同步导致证书有效期检查失败；同时避免 CA 证书未烧录或用错 SNI/域名（补充：见「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」）。两项都要写成失败注入或回归用例（补充：见「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」）。（记录 S7567-2779/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 MQTT 3.1.1/5 over TLS 联网与重连故障先读本页清单避免重复踩坑。（记录 S7567-2779/4）

具体到 D05-new-026：典型故障现象：每 90 s 断线重连。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00，与 S7567-2779 对应的日志/抓包时间窗一并归档（D05-new-026）。复核清单第 D05-new-026 项：未做 SNTP 时间同步导致证书有效期检查失败（编号 S7567-2779）。本页 S7567-2779 复算样例：0x06DF（CRC16）、15 B 载荷、-72 dBm、4 s、887/487 token、USD 0.00085，记录于 D05-new-026。

「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」是 D05-new-026 的核心记录：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法调试上下文打包与脱敏，所有数值均标注来源/测试条件，种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」）。（记录 S7567-2779/5） 对 D05-new-026 的预算口径（S7567-2779）：输入 887 token、输出 487 token、折算 USD 0.00085；伴随 0x06DF/15 B/-72 dBm/4 s 的复算参数。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」）。（记录 S7567-2779/6）

在 D05-new-026 的证据表中补一行：keepalive 过短且 PINGREQ 被阻塞（编号 S7567-2779）。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，按模板整理问题、证据、版本与约束四块内容；在 D05-new-026 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S7567-2779。检查 D05-new-026 时不要漏掉：裁剪日志到故障前后 10 s 窗口并按模块分组；把它对应到编号 S7567-2779 的命令输出。

## 关键结论与口径（8 条）（D05-new-026）

1. **范围与完成定义。** 「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法调试上下文打包与脱敏，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-026：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法调试上下文打包与脱敏，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 context-pack-mqtt-tls，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-026：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-026：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖按模板整理问题、证据、版本与约束四块内容。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-026）：按模板整理问题、证据、版本与约束四块内容。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-026）：未做 SNTP 时间同步导致证书有效期检查失败；次级风险 CA 证书未烧录或用错 SNI/域名。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-026）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-026）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-026）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与调试上下文打包与脱敏的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-026）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.topic -e mqtt.msg
# 调试上下文打包与脱敏 记录：按模板整理问题、证据、版本与约束四块内容。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085）
sha256sum evidence_D05-new-026.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-026）

```text
# 观测点：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志
# 假设 1：未做 SNTP 时间同步导致证书有效期检查失败
# 假设 2：CA 证书未烧录或用错 SNI/域名
# 预期日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280
# 注入/回退：修改 broker 时钟 → 采集证据 → 恢复环境
# 判定：连续在线 24 h 无异常重连
# 方法要点：按模板整理问题、证据、版本与约束四块内容。；脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。
```

## 核对、判定与证据矩阵（D05-new-026）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「MQTT 3.1.1/5 over TLS…」核对：按模板整理问题、证据、版本与约束四块内容。| 是否满足「按模板整理问题、证据、版本与约束四块内容。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D05-new-026） |
| 检查维度 5 | 「MQTT 3.1.1/5 over TLS…」核对：脱敏脚本扫描 token/password/private key… | 是否满足「脱敏脚本扫描 token/password/private key/MAC/IP…」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D05-new-026） |

## 成本与时间口径（D05-new-026）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 887 token / 输出约 487 token | 按示例单价折算 USD 0.00085；种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -72 dBm，帧长 15 B，CRC16=0x06DF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-026 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-new-026）

- **误区 1：** 把「未做 SNTP 时间同步导致证书有效期检查失败」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-026）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D05-new-026）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D05-new-026）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D05-new-026）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CA 证书未烧录或用错 SNI/域名，必须保留失败输出与 diff（D05-new-026）。纠正：把含密钥的完整日志/固件直接贴给云端模型；上下文过长淹没关键错误（记录 D05-new-026）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7567 示例：帧长 15 B、CRC16=0x06DF、RSSI -72 dBm、退避 4 s、输入约 887 token/输出约 487 token（示例单价折算 USD 0.00085） 仅作口径说明，上板需仪器与环境记录（D05-new-026）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D05-new-026）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-026）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D05-new-026）。

## 交付前自查（D05-new-026）

- [ ] 按模板整理问题、证据、版本与约束四块内容。（D05-new-026）
- [ ] 脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。（D05-new-026）
- [ ] 裁剪日志到故障前后 10 s 窗口并按模块分组。（D05-new-026）
- [ ] 归档原始证据与脱敏上下文包的映射关系（哈希）。（D05-new-026）
- [ ] 连续在线 24 h 无异常重连（D05-new-026）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D05-new-026）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-026）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D05-new-026）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-026）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-026）

## 延伸阅读（D05-new-026）

- 配套深化页：[r05-deepen-026-context-pack-mqtt-tls-routing-context.md](r05-deepen-026-context-pack-mqtt-tls-routing-context.md)
- 同模块关联：[r05-039-register-diff-coap-thread.md](r05-039-register-diff-coap-thread.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-026）

以下来源用于「MQTT 3.1.1/5 over TLS 联网与重连…」 口径核对（记录 D05-new-026），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「MQTT 3.1.1/5 over TLS 联网与重连：调试上下文打包与脱敏排错手册」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-026）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-026）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-026）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-026）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-026）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-026）

---

**上一篇**：[MQTT 3.1.1/5 over TLS 联网与重连的假设清单与单变量实验：AI 辅助调试实战](./r05-025-hypothesis-loop-mqtt-tls.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[抓包与仪器协作取证：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收](./r05-027-instrument-capture-mqtt-tls.md)
