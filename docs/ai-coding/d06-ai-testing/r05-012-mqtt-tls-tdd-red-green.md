---
title: "TDD 红绿重构循环模板：MQTT/TLS验证矩阵"
description: "MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT）的TDD 红绿重构循环…（核验日期 2026-12-16）。"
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

# TDD 红绿重构循环模板：MQTT/TLS验证矩阵

「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-012）。本页按 TDD 红绿重构循环组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）（补充：见「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」）。」，核验日期 2026-12-16；算例口径种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327）。

## 工程锚点表：TDD 红绿重构循环模板：MQTT…（D06-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D06-new-012 |
| 主题焦点 | MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +… · 记录 D06-new-012 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D06-new-012 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D06-new-012 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D06-new-012 |
| 验收指标 | TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。· 记录 D06-new-012 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D06-new-012 |

## 现场速查卡：TDD 红绿重构循环模板：MQTT…（D06-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D06-new-012） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-012 的版本、链接与复查周期 |

## 数据与来源事实（D06-new-012）

- **事实 1：** TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-new-012）
- **事实 2：** 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-new-012）
- **事实 3：** 每次只让一个测试从红变绿，提交粒度小，便于 git bisect 与回滚。（D06-new-012）
- **事实 4：** 测试断言具体错误类型/错误码，而非仅断言抛异常，防止错误路径被吞。（D06-new-012）
- **事实 5：** 重构阶段保持测试不变且全绿；需要改测试说明行为变化需显式评审。（D06-new-012）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D06-new-012）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D06-new-012）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D06-new-012）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D06-new-012）
- **事实 10：** 种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327）（D06-new-012）

## 场景说明与限制条件：TDD 红绿重构循环模板：MQTT…（D06-new-012）

D06-new-012 把「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」当作可验证工程：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 TDD 红绿重构循环，预算口径种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327）。（记录 S7218-6484/1） 操作时先读 OASIS MQTT 3.1.1 规范的版本与章节，再对照本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出；若结果不符，回到固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 检查配置差异。（记录 S7218-6484/2）

围绕 D06-new-012，日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00；该条对应记录编号 S7218-6484。将先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿列为 D06-new-012 的必填证据（编号 S7218-6484）。复核清单第 D06-new-012 项：CA 证书未烧录或用错 SNI/域名（编号 S7218-6484）。

另一条可核验信息：keepalive 过短且 PINGREQ 被阻塞；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D06-new-012 / S7218-6484）。从风险控制角度，网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成；在 D06-new-012 中把它写成失败注入或回归用例（S7218-6484）。编号 S7218-6484（D06-new-012）的算例条件：CRC16=0x2092，帧长 26 B，信号 -53 dBm，重试退避 8 s，预算 538+138 token（USD 0.000327）。

事实依据来自 OASIS MQTT 3.1.1 规范与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…（补充：见「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」）。（记录 S7218-6484/3） 记录 D06-new-012 的下一步：按 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并保存输出；若仍失败，把先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿写成最小反例。（记录 S7218-6484/4）

工作底稿里应保留这一条：断网恢复后 30 s 内自动重连并收到离线消息（D06-new-012 / S7218-6484）。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，跑全量回归后重构代码保持全绿；在 D06-new-012 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S7218-6484。现场核对项（D06-new-012）：网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-new-012），同时保留 S7218-6484 的原始输出。对 D06-new-012 的预算口径（S7218-6484）：输入 538 token、输出 138 token、折算 USD 0.000327；伴随 0x2092/26 B/-53 dBm/8 s 的复算参数。

本页 D06-new-012 处理「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」，对象锁定为 MQTT 3.1.1/5 over TLS 联网与重连，方法以 TDD 红绿重构循环为主线，先固定种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327）。（记录 S7218-6484/5） 本页 D06-new-012 的种子算例（S7218-6484）：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（USD 0.000327）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」）。（记录 S7218-6484/6）

对 D06-new-012 的验收而言，测试断言具体错误类型/错误码，而非仅断言抛异常，防止错误路径被吞。（D06-new-012）；核对通过后登记 S7218-6484。另一条可核验信息：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D06-new-012）；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D06-new-012 / S7218-6484）（补充：见「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」）。具体到 D06-new-012：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D06-new-012）。

## 操作要点（8 条）（D06-new-012）

1. **范围与完成定义。** 处理「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」时先固定完成定义：以 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。」，改动范围限定在 MQTT 3.1.1/5 over TLS 联网与重连，不顺手修改无关模块。记录 D06-new-012：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 TDD 红绿重构循环，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 mqtt-tls-tdd-red-green，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327） 仅用于说明计算口径。核验口径 D06-new-012：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D06-new-012：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-new-012）：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-new-012）：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿；次级风险未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327） 记录。边界记录（D06-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D06-new-012）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D06-new-012）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与 TDD 红绿重构循环的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-012）（补充：见「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327）
sha256sum evidence_D06-new-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-012）

```python
# 测试方法：TDD 红绿重构循环；对象：MQTT 3.1.1/5 over TLS 联网与重连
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

## 记录与判定表（D06-new-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」核对：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→… | 是否满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构…」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-new-012） |
| 检查维度 5 | 「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」核对：网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测… | 是否满足「网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成… | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D06-new-012） |

## 资源与成本口径（D06-new-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 538 token / 输出约 138 token | 按示例单价折算 USD 0.000327；种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 26 B，CRC16=0x2092 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D06-new-012）

- **误区 1：** 把「先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-012）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D06-new-012）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D06-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D06-new-012）。纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D06-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7218 示例：帧长 26 B、CRC16=0x2092、RSSI -53 dBm、退避 8 s、输入约 538 token/输出约 138 token（示例单价折算 USD 0.000327） 仅作口径说明，上板需仪器与环境记录（D06-new-012）。纠正：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿（记录 D06-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-012）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D06-new-012）。

## 放行检查（D06-new-012）

- [ ] TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-new-012）
- [ ] 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-new-012）
- [ ] 连续在线 24 h 无异常重连（D06-new-012）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D06-new-012）
- [ ] QoS1 重传下业务只处理一次（D06-new-012）
- [ ] 证书过期注入后明确报错不静默降级（D06-new-012）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D06-new-012）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D06-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-012）

## 相关条目（D06-new-012）

- 配套深化页：[r05-deepen-012-mqtt-tls-tdd-red-green-routing-context.md](r05-deepen-012-mqtt-tls-tdd-red-green-routing-context.md)
- 同模块关联：[r05-008-ble-gatt-property-mutation.md](r05-008-ble-gatt-property-mutation.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与访问日期（D06-new-012）

以下来源用于「TDD 红绿重构循环模板：MQTT/TLS验证矩阵」 口径核对（记录 D06-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-012）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-012）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-012）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-012）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-012）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-012）

---

**上一篇**：[MQTT 3.1.1/5 over TLS 联网与重连边界值与等价类测试：测试设计](./r05-011-mqtt-tls-boundary-equivalence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 3.1.1/5 over TLS 联网与重连的属性测试与变异测试实战](./r05-013-mqtt-tls-property-mutation.md)
