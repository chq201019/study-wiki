---
title: "MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归"
description: "MQTT 3.1.1/5 over TLS 联网与重连场景下的寄存器/配置差异对比：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归

「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-029）。本页按寄存器/配置差异对比组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「保存正常与异常场景下的完整寄存器/配置 dump 及时间点（补充：见「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」）。」，核验日期 2026-12-16；算例口径种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711）。

## 事实与参数锚点：MQTT 3.1.1/5 over…（D05-new-029）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D05-new-029 |
| 主题焦点 | MQTT 3.1.1/5 over TLS 联网与重连场景下的寄存器/配置差异对比：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-029 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D05-new-029 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D05-new-029 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D05-new-029 |
| 验收指标 | 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。· 记录 D05-new-029 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D05-new-029 |

## 参数、时序与日志速查：MQTT 3.1.1/5 over TLS…（D05-new-029）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D05-new-029） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-029 的版本、链接与复查周期 |

## 10 条具体事实（D05-new-029）

- **事实 1：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D05-new-029）
- **事实 2：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D05-new-029）
- **事实 3：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D05-new-029）
- **事实 4：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D05-new-029）
- **事实 5：** Keep Alive 非零时，客户端必须在 1.5×Keep Alive 内发送控制报文，否则 broker 可断开并发布遗嘱消息。（D05-new-029）
- **事实 6：** 寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-new-029）
- **事实 7：** 只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-new-029）
- **事实 8：** 对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-new-029）
- **事实 9：** 读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-new-029）
- **事实 10：** 种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711）（D05-new-029）

## 工程场景与边界条件：MQTT 3.1.1/5 over…（D05-new-029）

本页 D05-new-029 的讨论边界限定在 MQTT 3.1.1/5 over TLS 联网与重连：不做无关 refactor，只围绕寄存器/配置差异对比收集可验证证据，种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711）。（记录 S7858-7784/1） 若日志或抓包与预期不符，先复核固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 与版本信息，再调整假设（D05-new-029）。（记录 S7858-7784/2）

工作底稿里应保留这一条：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00（D05-new-029 / S7858-7784）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」）。具体到 D05-new-029：未做 SNTP 时间同步导致证书有效期检查失败。现场核对项（D05-new-029）：keepalive 过短且 PINGREQ 被阻塞，同时保留 S7858-7784 的原始输出。

结合寄存器/配置差异对比，页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作；若与预期不符，按 S7858-7784 回到原始证据定位（D05-new-029）。从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，按模块分组 diff，标注地址、字段、期望值与实际值；D05-new-029 的复跑结果记入 S7858-7784。记录 D05-new-029/S7858-7784 的示例参数：66 B 帧、0x5B12 校验、-88 dBm、8 s 退避、1178/298 token（USD 0.000711）。

风险前置检查：未做 SNTP 时间同步导致证书有效期检查失败；同时避免 CA 证书未烧录或用错 SNI/域名（补充：见「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」）。两项都要写成失败注入或回归用例（补充：见「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」）。（记录 S7858-7784/3） 本页 D05-new-029 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S7858-7784/4）

复核 D05-new-029 时逐字确认：修改单个字段验证因果关系并回读确认（S7858-7784）。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01（补充：见「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」）。（D05-new-029）；在 D05-new-029 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S7858-7784。对 D05-new-029 而言，MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D05-new-029），这是后续判定与回归的依据（S7858-7784）。本页 S7858-7784 复算样例：0x5B12（CRC16）、66 B 载荷、-88 dBm、8 s、1178/298 token、USD 0.000711，记录于 D05-new-029。

把「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」当作一次可复跑的小工程（D05-new-029）：对象 MQTT 3.1.1/5 over TLS 联网与重连，关键约束明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，并用寄存器/配置差异对比固定变量。（记录 S7858-7784/5） 对 D05-new-029 的预算口径（S7858-7784）：输入 1178 token、输出 298 token、折算 USD 0.000711；伴随 0x5B12/66 B/-88 dBm/8 s 的复算参数。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」）。（记录 S7858-7784/6）

在 D05-new-029 的核查（编号 S7858-7784）中，寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-new-029）。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-new-029），与 S7858-7784 对应的日志/抓包时间窗一并归档（D05-new-029）。对 D05-new-029 而言，种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711）（D05-new-029），这是后续判定与回归的依据（S7858-7784）。

## 关键要点（8 条）（D05-new-029）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `openssl s_client -connect broker.example:8883 -servername brok…` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-029：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法寄存器/配置差异对比，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 register-diff-mqtt-tls，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-029：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-029：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-029）：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-029）：未做 SNTP 时间同步导致证书有效期检查失败；次级风险 CA 证书未烧录或用错 SNI/域名。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-029）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-new-029）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-new-029）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与寄存器/配置差异对比的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-029）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连寄存器/配置差异对比：证据、命令与回归」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.topic -e mqtt.msg
# 寄存器/配置差异对比 记录：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711）
sha256sum evidence_D05-new-029.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-029）

```text
# 观测点：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志
# 假设 1：未做 SNTP 时间同步导致证书有效期检查失败
# 假设 2：CA 证书未烧录或用错 SNI/域名
# 预期日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280
# 注入/回退：修改 broker 时钟 → 采集证据 → 恢复环境
# 判定：连续在线 24 h 无异常重连
# 方法要点：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；按模块分组 diff，标注地址、字段、期望值与实际值。
```

## 证据与判定表（D05-new-029）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「MQTT 3.1.1/5 over TLS…」核对：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。| 是否满足「保存正常与异常场景下的完整寄存器/配置 dump 及时间点。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D05-new-029） |
| 检查维度 5 | 「MQTT 3.1.1/5 over TLS…」核对：按模块分组 diff，标注地址、字段、期望值与实际值。| 是否满足「按模块分组 diff，标注地址、字段、期望值与实际值。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D05-new-029） |

## 成本与时间口径（D05-new-029）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1178 token / 输出约 298 token | 按示例单价折算 USD 0.000711；种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 66 B，CRC16=0x5B12 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-029 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-new-029）

- **误区 1：** 把「未做 SNTP 时间同步导致证书有效期检查失败」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-029）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D05-new-029）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D05-new-029）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D05-new-029）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CA 证书未烧录或用错 SNI/域名，必须保留失败输出与 diff（D05-new-029）。纠正：页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作（记录 D05-new-029）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7858 示例：帧长 66 B、CRC16=0x5B12、RSSI -88 dBm、退避 8 s、输入约 1178 token/输出约 298 token（示例单价折算 USD 0.000711） 仅作口径说明，上板需仪器与环境记录（D05-new-029）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D05-new-029）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-029）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D05-new-029）。

## 核对清单（D05-new-029）

- [ ] 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。（D05-new-029）
- [ ] 按模块分组 diff，标注地址、字段、期望值与实际值。（D05-new-029）
- [ ] 对照数据手册/参考手册确认复位值、位域与副作用。（D05-new-029）
- [ ] 修改单个字段验证因果关系并回读确认。（D05-new-029）
- [ ] 连续在线 24 h 无异常重连（D05-new-029）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D05-new-029）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-029）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D05-new-029）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-029）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-029）

## 关联阅读（D05-new-029）

- 配套深化页：[r05-deepen-029-register-diff-mqtt-tls-upgrade-regression.md](r05-deepen-029-register-diff-mqtt-tls-upgrade-regression.md)
- 同模块关联：[r05-048-fault-inject-lorawan.md](r05-048-fault-inject-lorawan.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-new-029）

以下来源用于「MQTT 3.1.1/5 over TLS 联网与重连寄存器…」 口径核对（记录 D05-new-029），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-029）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-029）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-029）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-029）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-029）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-029）

---

**上一篇**：[AI 辅助调试——MQTT 3.1.1/5 over TLS 联网与重连×故障注入与边界复现](./r05-028-fault-inject-mqtt-tls.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向MQTT/TLS的修复验证与回归防复发全流程](./r05-030-fix-regression-mqtt-tls.md)
