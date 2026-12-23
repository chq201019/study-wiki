---
title: "深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-013-mqtt-tls-property-mutation.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位、成本与退出迁移

「深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-013）。本页按属性测试与变异测试组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位、成本与退出迁移」）。」，核验日期 2026-12-16；算例口径种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492）。

## 对象、参数与验收锚点：深化：MQTT 3.1.1/5 over…（D06-deepen-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D06-deepen-013 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-013 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D06-deepen-013 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D06-deepen-013 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D06-deepen-013 |
| 验收指标 | 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。· 记录 D06-deepen-013 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D06-deepen-013 |

## 协议字段与现象速查：深化：MQTT 3.1.1/5 over…（D06-deepen-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D06-deepen-013） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-013 的版本、链接与复查周期 |

## 数据与来源事实（D06-deepen-013）

- **事实 1：** 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-deepen-013）
- **事实 2：** 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-deepen-013）
- **事实 3：** 随机种子固定并记录，失败时输出最小反例（shrinking）便于复现。（D06-deepen-013）
- **事实 4：** 属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑。（D06-deepen-013）
- **事实 5：** 变异存活说明断言不足或缺少边界用例，应补测试而非忽略。（D06-deepen-013）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D06-deepen-013）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D06-deepen-013）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D06-deepen-013）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D06-deepen-013）
- **事实 10：** 种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492）（D06-deepen-013）

## 适用场景与风险边界：深化：MQTT 3.1.1/5 over…（D06-deepen-013）

页面 D06-deepen-013 面向需要交付结果的读者：核心是 MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试，参数按明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 核对，种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492）。（记录 S7328-9318/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 OASIS MQTT 3.1.1 规范的版本与访问日期。（记录 S7328-9318/2）

对 D06-deepen-013 而言，keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1，这是后续判定与回归的依据（S7328-9318）。检查 D06-deepen-013 时不要漏掉：典型故障现象：CONNACK 0x05 not authorized；把它对应到编号 S7328-9318 的命令输出。把以下内容写入 D06-deepen-013 的复现记录：典型故障现象：每 90 s 断线重连（S7328-9318）。

把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280，最终以 `openssl s_client -connect broker.example:8883 -servername brok…` 输出复核（D06-deepen-013 / S7328-9318）（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位、成本与退出迁移」）。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0，随后用 D06-deepen-013/S7328-9318 的记录对照预期。对 D06-deepen-013 的预算口径（S7328-9318）：输入 648 token、输出 248 token、折算 USD 0.000492；伴随 0x6AA0/16 B/-53 dBm/8 s 的复算参数。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 OASIS MQTT 3.1.1 规范的版本与访问日期（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位、成本与退出迁移」）。（记录 S7328-9318/3） 最终交付包含：证据包、命令记录、种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492） 的预算说明、风险清单与验收签字。（记录 S7328-9318/4）

记录 D06-deepen-013 的关键前提：未做 SNTP 时间同步导致证书有效期检查失败；对应 S7328-9318 的证据文件。结合属性测试与变异测试，keepalive 过短且 PINGREQ 被阻塞；若与预期不符，按 S7328-9318 回到原始证据定位（D06-deepen-013）。复核 D06-deepen-013 时逐字确认：变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%（S7328-9318）。示例值核对行（D06-deepen-013 / S7328-9318）：16 B、CRC16=0x6AA0、-53 dBm、退避 8 s、token 648/248、费用 USD 0.000492。

面向 MQTT 3.1.1/5 over TLS 联网与重连的「深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位…」（D06-deepen-013）：先列属性测试与变异测试的输入/输出与判定阈值，再运行 `openssl s_client -connect broker.example:8883 -servername brok…` 对照结果。（记录 S7328-9318/5） 对 D06-deepen-013 的预算口径（S7328-9318）：输入 648 token、输出 248 token、折算 USD 0.000492；伴随 0x6AA0/16 B/-53 dBm/8 s 的复算参数。完成后把本页 D06-deepen-013 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7328-9318/6）

在 D06-deepen-013 的核查（编号 S7328-9318）中，断网恢复后 30 s 内自动重连并收到离线消息。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，写属性测试并固定种子运行 1000 次；在 D06-deepen-013 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S7328-9318。记录 D06-deepen-013 的关键前提：属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-deepen-013）；对应 S7328-9318 的证据文件。

## 关键结论与口径（8 条）（D06-deepen-013）

1. **范围与完成定义。** 处理「深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位…」时先固定完成定义：以 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。」，改动范围限定在 MQTT 3.1.1/5 over TLS 联网与重连，不顺手修改无关模块。记录 D06-deepen-013：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法属性测试与变异测试，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 mqtt-tls-property-mutation-team-seat，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D06-deepen-013：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D06-deepen-013：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-deepen-013）：属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险：未做 SNTP 时间同步导致证书有效期检查失败。两者都应写成反例/失败注入并加入回归集。反例记录（D06-deepen-013）：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492） 记录。边界记录（D06-deepen-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D06-deepen-013）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D06-deepen-013）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与属性测试与变异测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-013）（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位、成本与退出迁移」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492）
sha256sum evidence_D06-deepen-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-013）

```python
# 测试方法：属性测试与变异测试；对象：MQTT 3.1.1/5 over TLS 联网与重连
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

## 记录与判定表（D06-deepen-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：MQTT 3.1.1/5 over TLS…」核对：属性测试用随机输入验证不变量：如 decode(encode(x)… | 是否满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x… | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-deepen-013） |
| 检查维度 5 | 「深化：MQTT 3.1.1/5 over TLS…」核对：变异测试通过故意改错代码（运算符/边界/常量… | 是否满足「变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率…」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-deepen-013） |

## token/重试预算表（D06-deepen-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 648 token / 输出约 248 token | 按示例单价折算 USD 0.000492；种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 16 B，CRC16=0x6AA0 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D06-deepen-013）

- **误区 1：** 把「随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-013）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-deepen-013）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D06-deepen-013）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D06-deepen-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D06-deepen-013）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D06-deepen-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7328 示例：帧长 16 B、CRC16=0x6AA0、RSSI -53 dBm、退避 8 s、输入约 648 token/输出约 248 token（示例单价折算 USD 0.000492） 仅作口径说明，上板需仪器与环境记录（D06-deepen-013）。纠正：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率（记录 D06-deepen-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-013）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-deepen-013）。

## 签字前检查（D06-deepen-013）

- [ ] 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-deepen-013）
- [ ] 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-deepen-013）
- [ ] 连续在线 24 h 无异常重连（D06-deepen-013）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D06-deepen-013）
- [ ] QoS1 重传下业务只处理一次（D06-deepen-013）
- [ ] 证书过期注入后明确报错不静默降级（D06-deepen-013）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D06-deepen-013）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D06-deepen-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-013）

## 关联页面（D06-deepen-013）

- 基础页：[r05-013-mqtt-tls-property-mutation.md](r05-013-mqtt-tls-property-mutation.md)
- 同模块关联：[r05-deepen-017-lwip-tcp-tdd-red-green-failure-postmortem.md](r05-deepen-017-lwip-tcp-tdd-red-green-failure-postmortem.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与访问日期（D06-deepen-013）

以下来源用于「深化：MQTT 3.1.1/5 over TLS…」 口径核对（记录 D06-deepen-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战——团队席位、成本与退出迁移」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-013）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-013）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-013）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-013）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-013）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-013）

---

**上一篇**：[TDD 红绿重构循环模板：MQTT/TLS验证矩阵——模型路由、上下文窗口与长日志](./r05-deepen-012-mqtt-tls-tdd-red-green-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从用例到证据：MQTT/TLS 集成测试与抓包回放——审计证据、合规与许可](./r05-deepen-014-mqtt-tls-integration-replay-audit-license.md)
