---
title: "深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照"
description: "跨工具同任务对照：围绕「任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单」补充 MQTT 3.1.1/5 over TLS 联网与重连的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-003-task-brief-mqtt-tls.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照

「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-003）。本页按任务书五件套组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照」）。」，核验日期 2026-12-16；算例口径种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999）。

## 工程锚点表：深化：任务书五件套模板：MQTT…（D02-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D02-deepen-003 |
| 主题焦点 | 跨工具同任务对照：围绕「任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单」补充 MQTT 3.1.1/5 over TLS 联网与重连的失败样例、裁剪前后 token 对比… · 记录 D02-deepen-003 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D02-deepen-003 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D02-deepen-003 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D02-deepen-003 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。· 记录 D02-deepen-003 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D02-deepen-003 |

## 现场速查卡：深化：任务书五件套模板：MQTT 3.1.1…（D02-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D02-deepen-003） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-003 的版本、链接与复查周期 |

## 本页事实清单（D02-deepen-003）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-deepen-003）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-deepen-003）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-deepen-003）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-deepen-003）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-deepen-003）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-deepen-003）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-deepen-003）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-deepen-003）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-deepen-003）
- **事实 10：** 种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999）（D02-deepen-003）

## 对象拆解与边界：深化：任务书五件套模板：MQTT…（D02-deepen-003）

对「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS…」而言（D02-deepen-003），最省时间的顺序是先核对明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按任务书五件套执行并保留 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出。（记录 S2322-6916/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S2322-6916/2）

具体到 D02-deepen-003：任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-deepen-003）。记录 D02-deepen-003 的关键前提：输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-deepen-003）；对应 S2322-6916 的证据文件。在 D02-deepen-003 的核查（编号 S2322-6916）中，边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-deepen-003）。

在执行记录中补充：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0（补充：见「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照」）。（D02-deepen-003），并由 D02-deepen-003 的验收清单核对（S2322-6916）。针对任务书五件套的落地：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-deepen-003）；把 D02-deepen-003 的判定结果写入 S2322-6916。对 D02-deepen-003 的预算口径（S2322-6916）：输入 1242 token、输出 522 token、折算 USD 0.000999；伴随 0xC772/50 B/-52 dBm/4 s 的复算参数。

事实依据来自 OASIS MQTT 3.1.1 规范与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…（补充：见「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照」）。（记录 S2322-6916/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S2322-6916/4）

在 D02-deepen-003 的证据表中补一行：种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999）（D02-deepen-003）（编号 S2322-6916）。另一条可核验信息：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D02-deepen-003 / S2322-6916）。具体到 D02-deepen-003：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志。本页 D02-deepen-003 的种子算例（S2322-6916）：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（USD 0.000999）。

「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS…」（D02-deepen-003）不假设读者记住手册细节，先把 MQTT 3.1.1/5 over TLS 联网与重连的寄存器/协议字段与任务书五件套的观测点放到同一证据目录。（记录 S2322-6916/5） 编号 S2322-6916（D02-deepen-003）的算例条件：CRC16=0xC772，帧长 50 B，信号 -52 dBm，重试退避 4 s，预算 1242+522 token（USD 0.000999）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 MQTT 3.1.1/5 over TLS 联网与重连故障先读本页清单避免重复踩坑（补充：见「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照」）。（记录 S2322-6916/6）

记录 D02-deepen-003 的关键前提：典型故障现象：TLS 握手失败 -0x7280/cert verify failed；对应 S2322-6916 的证据文件。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280，最终以 `openssl s_client -connect broker.example:8883 -servername brok…` 输出复核（D02-deepen-003 / S2322-6916）（补充：见「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照」）。本页证据要求写明：日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0，并据此记录 S2322-6916。

## 核心操作要点（8 条）（D02-deepen-003）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `openssl s_client -connect broker.example:8883 -servername brok…` 的退出码/摘要，再决定是否修改配置或代码。记录 D02-deepen-003：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法任务书五件套，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 task-brief-mqtt-tls-cross-tool，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999）。
3. **事实参数与口径。** 参数与寄存器以固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。核验口径 D02-deepen-003：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `openssl s_client -connect broker.example:8883 -servername brok…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D02-deepen-003：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D02-deepen-003）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险：未做 SNTP 时间同步导致证书有效期检查失败。两者都应写成反例/失败注入并加入回归集。反例记录（D02-deepen-003）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `openssl s_client -connect broker.example:8883 -servername brok…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D02-deepen-003）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D02-deepen-003）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与任务书五件套的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-003）（补充：见「深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999）
sha256sum evidence_D02-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-003）

```yaml
task_id: D02-deepen-003
objective: "深化：任务书五件套模板：MQTT 3.1.1/5 over TLS 联网与重连调试任务单——跨工具同任务对照"
domain: "mqtt-tls"
method: "任务书五件套"
params: "明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连续在线 24 h 无异常重连"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 判定矩阵与证据（D02-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：任务书五件套模板：MQTT 3.1.1/5…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：任务书五件套模板：MQTT 3.1.1/5…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：任务书五件套模板：MQTT 3.1.1/5…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：任务书五件套模板：MQTT 3.1.1/5…」核对：写目标与完成定义（一条可执行验收命令）。| 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-deepen-003） |
| 检查维度 5 | 「深化：任务书五件套模板：MQTT 3.1.1/5…」核对：列出输入证据路径与版本。| 是否满足「列出输入证据路径与版本。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-deepen-003） |

## 资源与成本口径（D02-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1242 token / 输出约 522 token | 按示例单价折算 USD 0.000999；种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -52 dBm，帧长 50 B，CRC16=0xC772 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D02-deepen-003）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-003）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D02-deepen-003）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D02-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D02-deepen-003）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D02-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999） 仅作口径说明，上板需仪器与环境记录（D02-deepen-003）。纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-003）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-deepen-003）。

## 交付前自查（D02-deepen-003）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-deepen-003）
- [ ] 列出输入证据路径与版本。（D02-deepen-003）
- [ ] 固定事实参数与来源，标注未知项。（D02-deepen-003）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-deepen-003）
- [ ] 任务书含验收命令与禁止项（D02-deepen-003）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-003）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-deepen-003）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D02-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-003）

## 关联阅读（D02-deepen-003）

- 基础页：[r05-003-task-brief-mqtt-tls.md](r05-003-task-brief-mqtt-tls.md)
- 同模块关联：[r05-deepen-017-structured-output-ble-gatt-weaknet-stress.md](r05-deepen-017-structured-output-ble-gatt-weaknet-stress.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-deepen-003）

以下来源用于「深化：任务书五件套模板：MQTT 3.1.1/5 over…」 口径核对（记录 D02-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-003）

---

**上一篇**：[围绕BLE GATT/GAP 连接与通知的任务书五件套指南——版本升级回归](./r05-deepen-002-task-brief-ble-gatt-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘](./r05-deepen-004-task-brief-lwip-tcp-failure-postmortem.md)
