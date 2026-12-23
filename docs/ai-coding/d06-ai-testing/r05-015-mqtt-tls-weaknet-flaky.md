---
title: "MQTT/TLS项目弱网与 Flaky 治理清单"
description: "MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT）的弱网与 Flaky 治理…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "mqtt-tls", "topic/mqtt", "topic/tls"]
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

# MQTT/TLS项目弱网与 Flaky 治理清单

「MQTT/TLS项目弱网与 Flaky 治理清单」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-015）。本页按弱网与 Flaky 治理组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%（补充：见「MQTT/TLS项目弱网与 Flaky 治理清单」）。」，核验日期 2026-12-16；算例口径种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764）。

## 事实速查与参数表：MQTT/TLS项目弱网与 Flaky…（D06-new-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D06-new-015 |
| 主题焦点 | MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +… · 记录 D06-new-015 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D06-new-015 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D06-new-015 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D06-new-015 |
| 验收指标 | 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。· 记录 D06-new-015 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D06-new-015 |

## 硬件/网络参数速查：MQTT/TLS项目弱网与 Flaky…（D06-new-015）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D06-new-015） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-015 的版本、链接与复查周期 |

## 本页事实清单（D06-new-015）

- **事实 1：** 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-new-015）
- **事实 2：** Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包。（D06-new-015）
- **事实 3：** 治理顺序：去除时间/网络/顺序依赖 → 加显式等待条件（轮询事件而非 sleep）→ 固定随机种子/时钟。（D06-new-015）
- **事实 4：** 对确实无法稳定的硬件在环用例标记隔离并每日跑，不计入阻断门禁但单独跟踪。（D06-new-015）
- **事实 5：** 修复后连续 50 次运行 0 失败才移出隔离名单。（D06-new-015）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D06-new-015）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D06-new-015）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D06-new-015）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D06-new-015）
- **事实 10：** 种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764）（D06-new-015）

## 场景拆解与适用边界：MQTT/TLS项目弱网与 Flaky…（D06-new-015）

阅读「MQTT/TLS项目弱网与 Flaky 治理清单」（D06-new-015）前先确认明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按弱网与 Flaky 治理收集证据并运行 `openssl s_client -connect broker.example:8883 -servername brok…`。（记录 S7509-2631/1） 关键参数包括明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，寄存器/协议字段涉及固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S7509-2631/2）

在 D06-new-015 的核查（编号 S7509-2631）中，MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D06-new-015）。复核 D06-new-015 时逐字确认：种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764）（D06-new-015）（S7509-2631）。在 D06-new-015 的证据表中补一行：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16（编号 S7509-2631）。

执行弱网与 Flaky 治理时注意：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1；最终由 D06-new-015 的清单核验（S7509-2631）。结合弱网与 Flaky 治理，典型故障现象：CONNACK 0x05 not authorized；若与预期不符，按 S7509-2631 回到原始证据定位（D06-new-015）。记录 D06-new-015/S7509-2631 的示例参数：77 B 帧、0x74C5 校验、-69 dBm、16 s 退避、829/429 token（USD 0.000764）（补充：见「MQTT/TLS项目弱网与 Flaky 治理清单」）。

每条结论都对应 OASIS MQTT 3.1.1 规范的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D06-new-015）（补充：见「MQTT/TLS项目弱网与 Flaky 治理清单」）。（记录 S7509-2631/3） 记录 D06-new-015 的下一步：按 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并保存输出；若仍失败，把用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI 写成最小反例。（记录 S7509-2631/4）

在 D06-new-015 的核查（编号 S7509-2631）中，典型故障现象：每 90 s 断线重连。面向 MQTT 3.1.1/5 over TLS 联网与重连，日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00；若偏差超阈值，按 D06-new-015 的步骤回退（S7509-2631）。将用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI 列为 D06-new-015 的必填证据（编号 S7509-2631）。记录 D06-new-015/S7509-2631 的示例参数：77 B 帧、0x74C5 校验、-69 dBm、16 s 退避、829/429 token（USD 0.000764）（补充：见「MQTT/TLS项目弱网与 Flaky 治理清单」）。

本页 D06-new-015 的讨论边界限定在 MQTT 3.1.1/5 over TLS 联网与重连：不做无关 refactor，只围绕弱网与 Flaky 治理收集可验证证据，种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764）。（记录 S7509-2631/5） 本页 S7509-2631 复算样例：0x74C5（CRC16）、77 B 载荷、-69 dBm、16 s、829/429 token、USD 0.000764，记录于 D06-new-015。记录 D06-new-015 的下一步：按 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并保存输出；若仍失败，把用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI 写成最小反例。（记录 S7509-2631/6）

对 D06-new-015 而言，CA 证书未烧录或用错 SNI/域名，这是后续判定与回归的依据（S7509-2631）。另一条可核验信息：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D06-new-015 / S7509-2631）。复核清单第 D06-new-015 项：连续在线 24 h 无异常重连（编号 S7509-2631）。

## 操作要点（8 条）（D06-new-015）

1. **范围与完成定义。** 「MQTT/TLS项目弱网与 Flaky 治理清单」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法弱网与 Flaky 治理，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-new-015：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法弱网与 Flaky 治理，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 mqtt-tls-weaknet-flaky，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764） 仅用于说明计算口径。核验口径 D06-new-015：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D06-new-015：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D06-new-015）：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D06-new-015）：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D06-new-015）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D06-new-015）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D06-new-015）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与弱网与 Flaky 治理的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-015）（补充：见「MQTT/TLS项目弱网与 Flaky 治理清单」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764）
sha256sum evidence_D06-new-015.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-015）

```python
# 测试方法：弱网与 Flaky 治理；对象：MQTT 3.1.1/5 over TLS 联网与重连
CASES = [
    ("happy_path", "连续在线 24 h 无异常重连", True),
    ("boundary_max", "断网恢复后 30 s 内自动重连并收到离线消息", True),
    ("bad_input", "QoS1 重传下业务只处理一次", False),
    ("weak_net", "修改 broker 时钟 → 可恢复", True),
]
for name, expected, ok in CASES:
    assert run_case(name) == ok, f"{name}: expected {expected}"
print(f"PASS {len(CASES)}/{len(CASES)}")
```

## 证据与判定表（D06-new-015）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT/TLS项目弱网与 Flaky 治理清单」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「MQTT/TLS项目弱网与 Flaky 治理清单」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「MQTT/TLS项目弱网与 Flaky 治理清单」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「MQTT/TLS项目弱网与 Flaky 治理清单」核对：弱网场景用 tc netem 明确参数：延迟 200 ms、抖动… | 是否满足「弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包… | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-new-015） |
| 检查维度 5 | 「MQTT/TLS项目弱网与 Flaky 治理清单」核对：Flaky 测试首先隔离：同一提交重复运行 20 次… | 是否满足「Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包… | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-new-015） |

## 资源与成本口径（D06-new-015）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 829 token / 输出约 429 token | 按示例单价折算 USD 0.000764；种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 77 B，CRC16=0x74C5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-015 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D06-new-015）

- **误区 1：** 把「用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-015）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-new-015）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D06-new-015）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D06-new-015）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D06-new-015）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D06-new-015）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7509 示例：帧长 77 B、CRC16=0x74C5、RSSI -69 dBm、退避 16 s、输入约 829 token/输出约 429 token（示例单价折算 USD 0.000764） 仅作口径说明，上板需仪器与环境记录（D06-new-015）。纠正：用 retry 掩盖真实缺陷；sleep 时间不足或过长拖慢 CI（记录 D06-new-015）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-015）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-new-015）。

## 验收核对表（D06-new-015）

- [ ] 弱网场景用 tc netem 明确参数：延迟 200 ms、抖动 50 ms、丢包 5%、乱序 10%、重复 1%。（D06-new-015）
- [ ] Flaky 测试首先隔离：同一提交重复运行 20 次，统计失败率并保存失败日志/截图/抓包。（D06-new-015）
- [ ] 连续在线 24 h 无异常重连（D06-new-015）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D06-new-015）
- [ ] QoS1 重传下业务只处理一次（D06-new-015）
- [ ] 证书过期注入后明确报错不静默降级（D06-new-015）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D06-new-015）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D06-new-015）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-015）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-015）

## 参考与互链（D06-new-015）

- 配套深化页：[r05-deepen-015-mqtt-tls-weaknet-flaky-upgrade-regression.md](r05-deepen-015-mqtt-tls-weaknet-flaky-upgrade-regression.md)
- 同模块关联：[r05-018-lwip-tcp-property-mutation.md](r05-018-lwip-tcp-property-mutation.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-new-015）

以下来源用于「MQTT/TLS项目弱网与 Flaky 治理清单」 口径核对（记录 D06-new-015），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-015）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-015）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-015）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-015）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-015）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-015）

---

**上一篇**：[从用例到证据：MQTT/TLS 集成测试与抓包回放](./r05-014-mqtt-tls-integration-replay.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP 协议栈与 Socket 排错边界值与等价类测试：测试设计](./r05-016-lwip-tcp-boundary-equivalence.md)
