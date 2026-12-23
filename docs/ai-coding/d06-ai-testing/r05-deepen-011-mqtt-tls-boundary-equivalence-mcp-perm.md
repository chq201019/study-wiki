---
title: "深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-011-mqtt-tls-boundary-equivalence.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计——MCP 工具权限与数据外发

「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-011）。本页按边界值与等价类测试组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计——MCP 工具权限与数据外发」）。」，核验日期 2026-12-16；算例口径种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777）。

## 场景事实卡：深化：MQTT 3.1.1/5 over…（D06-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D06-deepen-011 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-011 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D06-deepen-011 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D06-deepen-011 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D06-deepen-011 |
| 验收指标 | 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。· 记录 D06-deepen-011 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D06-deepen-011 |

## 故障现象与参数对照：深化：MQTT 3.1.1/5 over…（D06-deepen-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D06-deepen-011） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-011 的版本、链接与复查周期 |

## 数据与来源事实（D06-deepen-011）

- **事实 1：** 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-deepen-011）
- **事实 2：** 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-deepen-011）
- **事实 3：** 数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-deepen-011）
- **事实 4：** 每个边界用例写明输入、期望输出/错误码与来源（规范条款或手册章节）。（D06-deepen-011）
- **事实 5：** 用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-deepen-011）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D06-deepen-011）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D06-deepen-011）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D06-deepen-011）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D06-deepen-011）
- **事实 10：** 种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777）（D06-deepen-011）

## 场景说明与限制条件：深化：MQTT 3.1.1/5 over…（D06-deepen-011）

把「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：…」当作一次可复跑的小工程（D06-deepen-011）：对象 MQTT 3.1.1/5 over TLS 联网与重连，关键约束明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，并用边界值与等价类测试固定变量。（记录 S7134-0052/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 OASIS MQTT 3.1.1 规范的版本与访问日期。（记录 S7134-0052/2）

工作底稿里应保留这一条：用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-deepen-011）（D06-deepen-011 / S7134-0052）。现场核对项（D06-deepen-011）：Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计——MCP 工具权限与数据外发」）。（D06-deepen-011），同时保留 S7134-0052 的原始输出。工作底稿里应保留这一条：MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D06-deepen-011）（D06-deepen-011 / S7134-0052）。

从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777）（D06-deepen-011）；D06-deepen-011 的复跑结果记入 S7134-0052。结合边界值与等价类测试，固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16；若与预期不符，按 S7134-0052 回到原始证据定位（D06-deepen-011）。对 D06-deepen-011 的预算口径（S7134-0052）：输入 454 token、输出 534 token、折算 USD 0.000777；伴随 0x327E/62 B/-79 dBm/16 s 的复算参数。

如果 OASIS MQTT 3.1.1 规范的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计——MCP 工具权限与数据外发」）。（记录 S7134-0052/3） 本页算例/预算口径：种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7134-0052/4）

现场记录要点：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志；填写时附上 D06-deepen-011 与编号 S7134-0052。从风险控制角度，典型故障现象：TLS 握手失败 -0x7280/cert verify failed；在 D06-deepen-011 中把它写成失败注入或回归用例（S7134-0052）。将日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280 列为 D06-deepen-011 的必填证据（编号 S7134-0052）。本页 D06-deepen-011 的种子算例（S7134-0052）：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（USD 0.000777）。

阅读「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：…」（D06-deepen-011）前先确认明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按边界值与等价类测试收集证据并运行 `openssl s_client -connect broker.example:8883 -servername brok…`。（记录 S7134-0052/5） 记录 D06-deepen-011/S7134-0052 的示例参数：62 B 帧、0x327E 校验、-79 dBm、16 s 退避、454/534 token（USD 0.000777）。记录 D06-deepen-011 的下一步：按 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并保存输出；若仍失败，把只测正常值不测最大/超长/非法；期望值照抄实现而非规范写成最小反例。（记录 S7134-0052/6）

现场记录要点：日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0；填写时附上 D06-deepen-011 与编号 S7134-0052。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，未做 SNTP 时间同步导致证书有效期检查失败，随后用 D06-deepen-011/S7134-0052 的记录对照预期。围绕 D06-deepen-011，keepalive 过短且 PINGREQ 被阻塞；该条对应记录编号 S7134-0052。

## 关键要点（8 条）（D06-deepen-011）

1. **范围与完成定义。** 「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：…」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法边界值与等价类测试，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-deepen-011：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法边界值与等价类测试，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 mqtt-tls-boundary-equivalence-mcp-perm，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777）。
3. **事实参数与口径。** 参数与寄存器以固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。核验口径 D06-deepen-011：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D06-deepen-011：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-deepen-011）：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-deepen-011）：只测正常值不测最大/超长/非法；期望值照抄实现而非规范；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777） 记录。边界记录（D06-deepen-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D06-deepen-011）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D06-deepen-011）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与边界值与等价类测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-011）（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计——MCP 工具权限与数据外发」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777）
sha256sum evidence_D06-deepen-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-011）

```python
# 测试方法：边界值与等价类测试；对象：MQTT 3.1.1/5 over TLS 联网与重连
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

## 核对、判定与证据矩阵（D06-deepen-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：MQTT 3.1.1/5 over TLS…」核对：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节… | 是否满足「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值… | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-deepen-011） |
| 检查维度 5 | 「深化：MQTT 3.1.1/5 over TLS…」核对：协议边界示例：MQTT Remaining Length 127… | 是否满足「协议边界示例：MQTT Remaining Length 127/128/16383…」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-deepen-011） |

## 成本与时间口径（D06-deepen-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 454 token / 输出约 534 token | 按示例单价折算 USD 0.000777；种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -79 dBm，帧长 62 B，CRC16=0x327E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-deepen-011）

- **误区 1：** 把「只测正常值不测最大/超长/非法；期望值照抄实现而非规范」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-011）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-deepen-011）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D06-deepen-011）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D06-deepen-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D06-deepen-011）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D06-deepen-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7134 示例：帧长 62 B、CRC16=0x327E、RSSI -79 dBm、退避 16 s、输入约 454 token/输出约 534 token（示例单价折算 USD 0.000777） 仅作口径说明，上板需仪器与环境记录（D06-deepen-011）。纠正：只测正常值不测最大/超长/非法；期望值照抄实现而非规范（记录 D06-deepen-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-011）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-deepen-011）。

## 核对清单（D06-deepen-011）

- [ ] 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-deepen-011）
- [ ] 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-deepen-011）
- [ ] 连续在线 24 h 无异常重连（D06-deepen-011）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D06-deepen-011）
- [ ] QoS1 重传下业务只处理一次（D06-deepen-011）
- [ ] 证书过期注入后明确报错不静默降级（D06-deepen-011）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D06-deepen-011）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D06-deepen-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-011）

## 参考与互链（D06-deepen-011）

- 基础页：[r05-011-mqtt-tls-boundary-equivalence.md](r05-011-mqtt-tls-boundary-equivalence.md)
- 同模块关联：[r05-deepen-010-ble-gatt-weaknet-flaky-capture-perm.md](r05-deepen-010-ble-gatt-weaknet-flaky-capture-perm.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-deepen-011）

以下来源用于「深化：MQTT 3.1.1/5 over TLS 联网与重连…」 口径核对（记录 D06-deepen-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计——MCP 工具权限与数据外发」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-011）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-011）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-011）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-011）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-011）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-011）

---

**上一篇**：[BLE GATT项目弱网与 Flaky 治理清单——抓包/串口命令审批与沙箱](./r05-deepen-010-ble-gatt-weaknet-flaky-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构循环模板：MQTT/TLS验证矩阵——模型路由、上下文窗口与长日志](./r05-deepen-012-mqtt-tls-tdd-red-green-routing-context.md)
