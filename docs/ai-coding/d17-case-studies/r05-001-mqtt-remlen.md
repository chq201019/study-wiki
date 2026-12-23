---
title: "MQTT Remaining Length 变长编码主机模型"
description: "主机模型实测案例 mqtt-remlen：无线/网络协议 / MQTT 编解码；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "mqtt-remlen · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "mqtt-remlen"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT Remaining Length 变长编码主机模型

「MQTT Remaining Length 变长编码主机模型」不假设读者已记住手册细节，因此把对象「mqtt-remlen 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-001）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7277 示例：帧长 85 B、CRC16=0x2C5D、RSSI -57 dBm、退避 4 s、输入约 597 token/输出约 197 token（示例单价折算 USD 0.000415）。

## 对象、参数与验收锚点：MQTT Remaining…（D17-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | mqtt-remlen 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连） · 记录 D17-new-001 |
| 主题焦点 | 主机模型实测案例 mqtt-remlen：无线/网络协议 / MQTT 编解码；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-001 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D17-new-001 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D17-new-001 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-001 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-001 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D17-new-001 |

## 协议参数与错误码速查：MQTT Remaining Length…（D17-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D17-new-001） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7277 示例：帧长 85 B、CRC16=0x2C5D、RSSI -57 dBm、退避 4 s、输入约 597 token/输出约 197 token（示例单价折算 USD 0.000415） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-001 的版本、链接与复查周期 |

## 事实与参数记录（D17-new-001）

- **事实 1：** 实测对象：mqtt-remlen「MQTT Remaining Length 变长编码主机模型」，领域无线/网络协议 / MQTT 编解码，记录 D17-new-001
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `mqtt-remlen` 目录运行
- **事实 4：** diff 事实：+12/-1 行（hunks=1），涉及源码/测试共 34 行
- **事实 5：** 测试事实：修复前 2/8（rc=1），修复后 8/8（rc=0），尾行 PASS 8/8
- **事实 6：** 耗时事实：修复前 35.78 ms，修复后 42.12 ms，合计 77.9 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 27 token、输出估算 78 token，折算 USD 0.000102（示例单价口径）
- **事实 8：** 缺陷与修复：首版把 Remaining Length 按单字节 n%256 输出，未做 7-bit 变长编码，≥128 的报文长度全部编码错误，且不校验上限。修复：按 MQTT 3.1.1 变长整数编码：每次取低 7 位，若仍有剩余则置 bit7 继续；范围 0–268435455，越界抛 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-001）
- **事实 10：** 来源与复现：OASIS MQTT 3.1.1 规范等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/mqtt-remlen`，核验日期 2026-12-16（记录 D17-new-001）

## 对象拆解与边界：MQTT Remaining…（D17-new-001）

「MQTT Remaining Length 变长编码主机模型」是 D17-new-001 的核心记录：对象 mqtt-remlen 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连），方法网络调试证据链，所有数值均标注来源/测试条件，种子 7277 示例：帧长 85 B、CRC16=0x2C5D、RSSI -57 dBm、退避 4 s、输入约 597 token/输出约 197 token（示例单价折算 USD 0.000415）。（记录 S7277-1983/1） 关键参数包括明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，寄存器/协议字段涉及固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S7277-1983/2）

现场记录要点：示例值/测试计数与服务端记录不一致；填写时附上 D17-new-001 与编号 S7277-1983。复核 D17-new-001 时逐字确认：修复后目标测试全部通过且输出尾行为 PASS n/n（S7277-1983）。复核清单第 D17-new-001 项：耗时/token 估算口径与页内字段一致（编号 S7277-1983）。

在 MQTT 3.1.1/5 over TLS 联网与重连任务里，保存修复前失败输出与基线耗时，随后用 D17-new-001/S7277-1983 的记录对照预期。另一条可核验信息：运行测试脚本确认由失败转全部通过；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D17-new-001 / S7277-1983）。对 D17-new-001 的预算口径（S7277-1983）：输入 597 token、输出 197 token、折算 USD 0.000415；伴随 0x2C5D/85 B/-57 dBm/4 s 的复算参数。

操作时先读 OASIS MQTT 3.1.1 规范的版本与章节，再对照本地 `python3 test_impl.py` 输出；若结果不符，回到固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 检查配置差异（补充：见「MQTT Remaining Length 变长编码主机模型」）。（记录 S7277-1983/3） 最终交付包含：证据包、命令记录、种子 7277 示例：帧长 85 B、CRC16=0x2C5D、RSSI -57 dBm、退避 4 s、输入约 597 token/输出约 197 token（示例单价折算 USD 0.000415） 的预算说明、风险清单与验收签字。（记录 S7277-1983/4）

复核清单第 D17-new-001 项：环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（编号 S7277-1983）。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，diff 事实：+12/-1 行（hunks=1），涉及源码/测试共 34 行；在 D17-new-001 中以 `python3 test_impl.py` 复验并登记 S7277-1983。现场核对项（D17-new-001）：耗时事实：修复前 35.78 ms，修复后 42.12 ms，合计 77.9 ms（本机墙钟），同时保留 S7277-1983 的原始输出。编号 S7277-1983（D17-new-001）的算例条件：CRC16=0x2C5D，帧长 85 B，信号 -57 dBm，重试退避 4 s，预算 597+197 token（USD 0.000415）。

围绕「MQTT Remaining Length 变长编码主机模型」（记录 D17-new-001），工程对象是 mqtt-remlen 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连），本轮用网络调试证据链把现象、证据与验收拆成可复跑步骤，种子 7277 示例：帧长 85 B、CRC16=0x2C5D、RSSI -57 dBm、退避 4 s、输入约 597 token/输出约 197 token（示例单价折算 USD 0.000415）。（记录 S7277-1983/5） 记录 D17-new-001/S7277-1983 的示例参数：85 B 帧、0x2C5D 校验、-57 dBm、4 s 退避、597/197 token（USD 0.000415）。遗留项须写清影响范围、临时绕过方式与到期复查日；D17-new-001 记录不得只留结论。（记录 S7277-1983/6）

在 D17-new-001 的证据表中补一行：缺陷与修复：首版把 Remaining Length 按单字节 n%256 输出，未做 7-bit 变长编码，≥128 的报文长度全部编码错误，且不校验上限。修复：按 MQTT 3.1.1 变长整数编码：每次取低 7 位，若仍有剩余则置 bit7 继续；范围 0–268435455，越界抛 ValueError（编号 S7277-1983）。在执行记录中补充：来源与复现：OASIS MQTT 3.1.1 规范等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/mqtt-remlen`，核验日期 2026-12-16（记录 D17-new-001），并由 D17-new-001 的验收清单核对（S7277-1983）。复核 D17-new-001 时逐字确认：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16（S7277-1983）。

## 方法要点（8 条）（D17-new-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 test_impl.py` 的退出码/摘要，再决定是否修改配置或代码。记录 D17-new-001：对象 mqtt-remlen 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 mqtt-remlen，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 7277 示例：帧长 85 B、CRC16=0x2C5D、RSSI -57 dBm、退避 4 s、输入约 597 token/输出约 197 token（示例单价折算 USD 0.000415）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7277 示例：帧长 85 B、CRC16=0x2C5D、RSSI -57 dBm、退避 4 s、输入约 597 token/输出约 197 token（示例单价折算 USD 0.000415） 仅用于说明计算口径。核验口径 D17-new-001：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D17-new-001：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖修复前测试确实失败（rc≠0）且原因与缺陷描述一致与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D17-new-001）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：首版把 Remaining Length 按单字节 n%256 输出，未做 7-bit 变长编码，≥128…；次级风险：把主机模型实测结果冒充开发板上板实测。两者都应写成反例/失败注入并加入回归集。反例记录（D17-new-001）：首版把 Remaining Length 按单字节 n%256 输出，未做 7-bit 变长编码，≥128…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D17-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 test_impl.py` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D17-new-001）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-001）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | MQTT Remaining Length 变长编码主机模型；领域无线/网络协议 / MQTT 编解码；记录 D17-new-001 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 12 行、删除 1 行（hunks=1）；涉及源码/测试合计 34 行 |
| 测试结果 | 修复前 2/8 通过（rc=1）；修复后 8/8 通过（rc=0）；尾行 `PASS 8/8` |
| 耗时（墙钟） | 修复前 35.78 ms；修复后 42.12 ms；合计 77.9 ms（本机实测） |
| Token/费用口径 | 输入估算 27 token、输出估算 78 token，按示例单价折算 USD 0.000102；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版把 Remaining Length 按单字节 n%256 输出，未做 7-bit 变长编码，≥128 的报文长度全部编码错误，且不校验上限。修复：按 MQTT 3.1.1 变长整数编码：每次取低 7 位，若仍有剩余则置 bit7 继续；范围 0–268435455，越界抛 ValueError。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-001） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/mqtt-remlen`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-001）

```text
PASS 2/8
```

### 修复后输出尾行（D17-new-001）

```text
PASS 8/8
```

### 关键代码与 diff 摘要（D17-new-001）

```diff
--- before

+++ after

@@ -1,2 +1,13 @@

 def run(n):
-    return [n % 256]
+    if not isinstance(n, int) or n < 0 or n > 268435455:
+        raise ValueError("remaining length out of range")
+    out = []
+    while True:
+        b = n % 128
+        n //= 128
+        if n:
+            out.append(b | 0x80)
+        else:
+            out.append(b)
+            break
```

## 误区与纠正（D17-new-001）

- **误区 1：** 把「首版把 Remaining Length 按单字节 n%256 输出，未做 7-bit 变长编码…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-001）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D17-new-001）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-001）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7277 示例：帧长 85 B、CRC16=0x2C5D、RSSI -57 dBm、退避 4 s、输入约 597 token/输出约 197 token（示例单价折算 USD 0.000415） 仅作口径说明，上板需仪器与环境记录（D17-new-001）。纠正：首版把 Remaining Length 按单字节 n%256 输出，未做 7-bit 变长编码，≥128…（记录 D17-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-001）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-001）。

## 核对清单（D17-new-001）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-001）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-001）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-001）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-001）
- [ ] 明确标注 host-model 非开发板实测（D17-new-001）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-001）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-001）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D17-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-001）

## 关联阅读（D17-new-001）

- 配套深化页：[r05-deepen-001-mqtt-topic-match.md](r05-deepen-001-mqtt-topic-match.md)
- 同模块关联：[r05-012-at-response.md](r05-012-at-response.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与口径核对（D17-new-001）

以下来源用于「MQTT Remaining Length 变长编码主机模型」 口径核对（记录 D17-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）

---

**上一篇**：[r04-deepen-011-encoder-quadrature-deepen](./r04-deepen-011-encoder-quadrature-deepen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CoAP 选项 delta/length 扩展编码主机模型](./r05-002-coap-option.md)
