---
title: "深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「从用例到证据：MQTT/TLS 集成测试与抓包回放」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-014-mqtt-tls-integration-replay.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可

「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-014）。本页按集成测试与抓包回放组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚（补充：见「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」）。」，核验日期 2026-12-16；算例口径种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637）。

## 本页信息卡：深化：从用例到证据：MQTT/TLS…（D06-deepen-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D06-deepen-014 |
| 主题焦点 | 审计证据、合规与许可：围绕「从用例到证据：MQTT/TLS 集成测试与抓包回放」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-014 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D06-deepen-014 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D06-deepen-014 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D06-deepen-014 |
| 验收指标 | 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。· 记录 D06-deepen-014 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D06-deepen-014 |

## 现场速查卡：深化：从用例到证据：MQTT/TLS…（D06-deepen-014）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D06-deepen-014） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-014 的版本、链接与复查周期 |

## 具体事实（10 项）（D06-deepen-014）

- **事实 1：** 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-deepen-014）
- **事实 2：** 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-deepen-014）
- **事实 3：** 集成环境用容器跑 Mosquitto/CoAP 服务器与 tc netem 弱网，减少对真实 AP/broker 的依赖。（D06-deepen-014）
- **事实 4：** 断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-deepen-014）
- **事实 5：** 每个集成用例记录环境版本（broker/openssl/SDK）与随机种子，保证可重复。（D06-deepen-014）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D06-deepen-014）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D06-deepen-014）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D06-deepen-014）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D06-deepen-014）
- **事实 10：** 种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637）（D06-deepen-014）

## 问题背景与适用边界：深化：从用例到证据：MQTT/TLS…（D06-deepen-014）

页面 D06-deepen-014 以 MQTT 3.1.1/5 over TLS 联网与重连为中心，不做范围外改动；主线集成测试与抓包回放，种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637）。（记录 S7425-9490/1） 把正常与异常现象都转为可判定条目，并保存到 MQTT 3.1.1/5 over TLS 联网与重连的证据目录；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…。（记录 S7425-9490/2）

在 D06-deepen-014 的证据表中补一行：典型故障现象：每 90 s 断线重连（编号 S7425-9490）。检查 D06-deepen-014 时不要漏掉：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00；把它对应到编号 S7425-9490 的命令输出。复核清单第 D06-deepen-014 项：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互（编号 S7425-9490）。

另一条可核验信息：未做 SNTP 时间同步导致证书有效期检查失败；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D06-deepen-014 / S7425-9490）。在执行记录中补充：keepalive 过短且 PINGREQ 被阻塞，并由 D06-deepen-014 的验收清单核对（S7425-9490）。本页 S7425-9490 复算样例：0x86B1（CRC16）、113 B 载荷、-40 dBm、1 s、745/345 token、USD 0.000637，记录于 D06-deepen-014（补充：见「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」）。

操作时先读 OASIS MQTT 3.1.1 规范的版本与章节，再对照本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出；若结果不符，回到固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 检查配置差异（补充：见「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」）。（记录 S7425-9490/3） 验收以「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」）。（记录 S7425-9490/4）

复核清单第 D06-deepen-014 项：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出（编号 S7425-9490）。执行集成测试与抓包回放时注意：断网恢复后 30 s 内自动重连并收到离线消息；最终由 D06-deepen-014 的清单核验（S7425-9490）。本页证据要求写明：录制正常与异常抓包为夹具，并据此记录 S7425-9490。本页 S7425-9490 复算样例：0x86B1（CRC16）、113 B 载荷、-40 dBm、1 s、745/345 token、USD 0.000637，记录于 D06-deepen-014（补充：见「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」）。

D06-deepen-014 记录的对象为 MQTT 3.1.1/5 over TLS 联网与重连，主验证命令 `openssl s_client -connect broker.example:8883 -servername brok…`；本文用集成测试与抓包回放组织事实、操作与反例，种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637）。（记录 S7425-9490/5） 对 D06-deepen-014 的预算口径（S7425-9490）：输入 745 token、输出 345 token、折算 USD 0.000637；伴随 0x86B1/113 B/-40 dBm/1 s 的复算参数。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 MQTT 3.1.1/5 over TLS 联网与重连故障先读本页清单避免重复踩坑（补充：见「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」）。（记录 S7425-9490/6）

在 D06-deepen-014 的证据表中补一行：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-deepen-014）（编号 S7425-9490）。从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，集成环境用容器跑 Mosquitto/CoAP 服务器与 tc netem 弱网，减少对真实 AP/broker 的依赖。（D06-deepen-014）；D06-deepen-014 的复跑结果记入 S7425-9490。复核 D06-deepen-014 时逐字确认：每个集成用例记录环境版本（broker/openssl/SDK）与随机种子，保证可重复。（D06-deepen-014）（S7425-9490）。

## 关键要点（8 条）（D06-deepen-014）

1. **范围与完成定义。** 处理「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」时先固定完成定义：以 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。」，改动范围限定在 MQTT 3.1.1/5 over TLS 联网与重连，不顺手修改无关模块。记录 D06-deepen-014：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法集成测试与抓包回放，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 mqtt-tls-integration-replay-audit-license，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637）。
3. **事实参数与口径。** 参数与寄存器以固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。核验口径 D06-deepen-014：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D06-deepen-014：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D06-deepen-014）：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-deepen-014）：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D06-deepen-014）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `openssl s_client -connect broker.example:8883 -servername brok…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-deepen-014）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D06-deepen-014）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与集成测试与抓包回放的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-014）（补充：见「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637）
sha256sum evidence_D06-deepen-014.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-014）

```python
# 测试方法：集成测试与抓包回放；对象：MQTT 3.1.1/5 over TLS 联网与重连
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

## 风险与证据矩阵（D06-deepen-014）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：从用例到证据：MQTT/TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：从用例到证据：MQTT/TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：从用例到证据：MQTT/TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：从用例到证据：MQTT/TLS…」核对：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS… | 是否满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA…」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-deepen-014） |
| 检查维度 5 | 「深化：从用例到证据：MQTT/TLS…」核对：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序… | 是否满足「抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-deepen-014） |

## 预算与权限边界表（D06-deepen-014）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 745 token / 输出约 345 token | 按示例单价折算 USD 0.000637；种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 113 B，CRC16=0x86B1 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-014 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-deepen-014）

- **误区 1：** 把「集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-014）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-deepen-014）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D06-deepen-014）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D06-deepen-014）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D06-deepen-014）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D06-deepen-014）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7425 示例：帧长 113 B、CRC16=0x86B1、RSSI -40 dBm、退避 1 s、输入约 745 token/输出约 345 token（示例单价折算 USD 0.000637） 仅作口径说明，上板需仪器与环境记录（D06-deepen-014）。纠正：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互（记录 D06-deepen-014）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-014）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-deepen-014）。

## 签字前检查（D06-deepen-014）

- [ ] 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-deepen-014）
- [ ] 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-deepen-014）
- [ ] 连续在线 24 h 无异常重连（D06-deepen-014）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D06-deepen-014）
- [ ] QoS1 重传下业务只处理一次（D06-deepen-014）
- [ ] 证书过期注入后明确报错不静默降级（D06-deepen-014）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D06-deepen-014）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D06-deepen-014）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-014）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-014）

## 参考与互链（D06-deepen-014）

- 基础页：[r05-014-mqtt-tls-integration-replay.md](r05-014-mqtt-tls-integration-replay.md)
- 同模块关联：[r05-deepen-020-lwip-tcp-weaknet-flaky-handoff.md](r05-deepen-020-lwip-tcp-weaknet-flaky-handoff.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-deepen-014）

以下来源用于「深化：从用例到证据：MQTT/TLS 集成测试与抓包回放——审计…」 口径核对（记录 D06-deepen-014），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-014）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-014）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-014）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-014）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-014）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-014）

---

**上一篇**：[MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位](./r05-deepen-013-mqtt-tls-property-mutation-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT/TLS项目弱网与 Flaky 治理清单——版本升级回归](./r05-deepen-015-mqtt-tls-weaknet-flaky-upgrade-regression.md)
