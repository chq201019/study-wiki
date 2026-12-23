---
title: "MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归"
description: "MQTT 3.1.1/5 over TLS 联网与重连场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归

「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-023）。本页按 Core Dump 与回溯分析组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」）。」，核验日期 2026-12-16；算例口径种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414）。

## 场景事实卡：MQTT 3.1.1/5 over…（D05-new-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D05-new-023 |
| 主题焦点 | MQTT 3.1.1/5 over TLS 联网与重连场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-023 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D05-new-023 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D05-new-023 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D05-new-023 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-new-023 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D05-new-023 |

## 寄存器与命令速查：MQTT 3.1.1/5 over TLS…（D05-new-023）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D05-new-023） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-023 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-new-023）

- **事实 1：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D05-new-023）
- **事实 2：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D05-new-023）
- **事实 3：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D05-new-023）
- **事实 4：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D05-new-023）
- **事实 5：** Keep Alive 非零时，客户端必须在 1.5×Keep Alive 内发送控制报文，否则 broker 可断开并发布遗嘱消息。（D05-new-023）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-new-023）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-new-023）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-new-023）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-new-023）
- **事实 10：** 种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414）（D05-new-023）

## 工程边界与上下文：MQTT 3.1.1/5 over…（D05-new-023）

对「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」而言（D05-new-023），最省时间的顺序是先核对明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按 Core Dump 与回溯分析执行并保留 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出。（记录 S7276-5899/1） 如果 OASIS MQTT 3.1.1 规范的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S7276-5899/2）

工作底稿里应保留这一条：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（D05-new-023 / S7276-5899）。工作底稿里应保留这一条：检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问（D05-new-023 / S7276-5899）。本页证据要求写明：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0（补充：见「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」）。（D05-new-023），并据此记录 S7276-5899。

结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01（补充：见「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」）。（D05-new-023）；在 D05-new-023 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S7276-5899。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D05-new-023），随后用 D05-new-023/S7276-5899 的记录对照预期。对 D05-new-023 的预算口径（S7276-5899）：输入 596 token、输出 196 token、折算 USD 0.000414；伴随 0xB2AC/84 B/-56 dBm/2 s 的复算参数。

每条结论都对应 OASIS MQTT 3.1.1 规范的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-new-023）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」）。（记录 S7276-5899/3） 验收以「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」）。（记录 S7276-5899/4）

将 ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-new-023） 列为 D05-new-023 的必填证据（编号 S7276-5899）。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-new-023），最终以 `openssl s_client -connect broker.example:8883 -servername brok…` 输出复核（D05-new-023 / S7276-5899）。复核 D05-new-023 时逐字确认：种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414）（D05-new-023）（S7276-5899）。示例值核对行（D05-new-023 / S7276-5899）：84 B、CRC16=0xB2AC、-56 dBm、退避 2 s、token 596/196、费用 USD 0.000414。

页面 D05-new-023 以 MQTT 3.1.1/5 over TLS 联网与重连为中心，不做范围外改动；主线 Core Dump 与回溯分析，种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414）。（记录 S7276-5899/5） 示例值核对行（D05-new-023 / S7276-5899）：84 B、CRC16=0xB2AC、-56 dBm、退避 2 s、token 596/196、费用 USD 0.000414。本页 D05-new-023 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S7276-5899/6）

对 D05-new-023 的验收而言，固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16；核对通过后登记 S7276-5899。针对 Core Dump 与回溯分析的落地：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志；把 D05-new-023 的判定结果写入 S7276-5899。在 D05-new-023 的核查（编号 S7276-5899）中，典型故障现象：TLS 握手失败 -0x7280/cert verify failed。

## 方法要点（8 条）（D05-new-023）

1. **范围与完成定义。** 「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 Core Dump 与回溯分析，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-023：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 Core Dump 与回溯分析，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 core-dump-mqtt-tls，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-023：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-023：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-023）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-023）：未做 SNTP 时间同步导致证书有效期检查失败；次级风险 CA 证书未烧录或用错 SNI/域名。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-023）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `openssl s_client -connect broker.example:8883 -servername brok…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-023）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-new-023）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-023）（补充：见「MQTT 3.1.1/5 over TLS 联网与重连 Core Dump 与回溯分析：证据、命令与回归」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.topic -e mqtt.msg
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414）
sha256sum evidence_D05-new-023.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-023）

```text
# 观测点：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志
# 假设 1：未做 SNTP 时间同步导致证书有效期检查失败
# 假设 2：CA 证书未烧录或用错 SNI/域名
# 预期日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280
# 注入/回退：修改 broker 时钟 → 采集证据 → 恢复环境
# 判定：连续在线 24 h 无异常重连
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 检查维度对照（D05-new-023）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「MQTT 3.1.1/5 over TLS…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D05-new-023） |
| 检查维度 5 | 「MQTT 3.1.1/5 over TLS…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D05-new-023） |

## 预算、重试与时间口径（D05-new-023）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 596 token / 输出约 196 token | 按示例单价折算 USD 0.000414；种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -56 dBm，帧长 84 B，CRC16=0xB2AC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-023 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-new-023）

- **误区 1：** 把「未做 SNTP 时间同步导致证书有效期检查失败」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-023）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D05-new-023）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D05-new-023）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D05-new-023）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CA 证书未烧录或用错 SNI/域名，必须保留失败输出与 diff（D05-new-023）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-new-023）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7276 示例：帧长 84 B、CRC16=0xB2AC、RSSI -56 dBm、退避 2 s、输入约 596 token/输出约 196 token（示例单价折算 USD 0.000414） 仅作口径说明，上板需仪器与环境记录（D05-new-023）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D05-new-023）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-023）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D05-new-023）。

## 放行检查（D05-new-023）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-new-023）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-new-023）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-new-023）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-new-023）
- [ ] 连续在线 24 h 无异常重连（D05-new-023）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D05-new-023）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-023）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D05-new-023）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-023）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-023）

## 相关条目（D05-new-023）

- 配套深化页：[r05-deepen-023-core-dump-mqtt-tls-egress-offline.md](r05-deepen-023-core-dump-mqtt-tls-egress-offline.md)
- 同模块关联：[r05-030-fix-regression-mqtt-tls.md](r05-030-fix-regression-mqtt-tls.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-023）

以下来源用于「MQTT 3.1.1/5 over TLS 联网与重连 Core…」 口径核对（记录 D05-new-023），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-023）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-023）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-023）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-023）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-023）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-023）

---

**上一篇**：[AI 辅助调试——MQTT 3.1.1/5 over TLS 联网与重连×日志分级与断点调试](./r05-022-logs-breakpoints-mqtt-tls.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向MQTT/TLS的Git Bisect 二分定位全流程](./r05-024-git-bisect-mqtt-tls.md)
