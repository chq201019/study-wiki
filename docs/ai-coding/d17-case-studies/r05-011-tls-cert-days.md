---
title: "TLS 证书剩余有效期天数计算主机模型"
description: "主机模型实测案例 tls-cert-days：网络安全 / TLS 证书；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r05", "实测案例库", "新写", "实测案例", "host-model", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "tls-cert-days · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "tls-cert-days"
sources:
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 5280 X.509 证书 · https://www.rfc-editor.org/rfc/rfc5280.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# TLS 证书剩余有效期天数计算主机模型

「TLS 证书剩余有效期天数计算主机模型」不假设读者已记住手册细节，因此把对象「tls-cert-days 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-011）。 本页按 网络调试证据链 组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径 种子 8247 示例：帧长 95 B、CRC16=0x4507、RSSI -92 dBm、退避 4 s、输入约 1567 token/输出约 207 token（示例单价折算 USD 0.000718）。

## 场景锚点与输入事实：TLS 证书剩余有效期天数计算主机模型（D17-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | tls-cert-days 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连） · 记录 D17-new-011 |
| 主题焦点 | 主机模型实测案例 tls-cert-days：网络安全 / TLS 证书；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-011 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D17-new-011 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D17-new-011 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-011 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-011 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D17-new-011 |

## 现场速查卡：TLS 证书剩余有效期天数计算主机模型（D17-new-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D17-new-011） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8247 示例：帧长 95 B、CRC16=0x4507、RSSI -92 dBm、退避 4 s、输入约 1567 token/输出约 207 token（示例单价折算 USD 0.000718） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-011 的版本、链接与复查周期 |

## 本页事实清单（D17-new-011）

- **事实 1：** 实测对象：tls-cert-days「TLS 证书剩余有效期天数计算主机模型」，领域 网络安全 / TLS 证书，记录 D17-new-011
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `tls-cert-days` 目录运行
- **事实 4：** diff 事实：+13/-4 行（hunks=2），涉及源码/测试共 36 行
- **事实 5：** 测试事实：修复前 2/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6
- **事实 6：** 耗时事实：修复前 40.19 ms，修复后 42.93 ms，合计 83.12 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 56 token、输出估算 98 token，折算 USD 0.000134（示例单价口径）
- **事实 8：** 缺陷与修复：首版只取日期部分相减，忽略具体时刻和时区，证书在当天稍晚过期会返回 0 天仍被判有效，且未检查过期异常。 修复：用 UTC 完整时间解析（YYYY-MM-DDTHH:MM:SSZ），now ≥ not_after 时抛 ValueError("expired")，否则返回 floor(剩余秒/86400)。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-011）
- **事实 10：** 来源与复现：RFC 8446 TLS 1.3 等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/tls-cert-days`，核验日期 2026-12-16（记录 D17-new-011）

## 适用场景与风险边界：TLS 证书剩余有效期天数计算主机模型（D17-new-011）

把「TLS 证书剩余有效期天数计算主机模型」当作一次可复跑的小工程（D17-new-011）：对象 tls-cert-days 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连），关键约束 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，并用 网络调试证据链 固定变量。（记录 S8247-9557/1） 团队复用时把本页的检查清单和模板放入 MQTT 3.1.1/5 over TLS 联网与重连 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S8247-9557/2）

现场核对项（D17-new-011）：环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017，同时保留 S8247-9557 的原始输出。 现场核对项（D17-new-011）：diff 事实：+13/-4 行（hunks=2），涉及源码/测试共 36 行，同时保留 S8247-9557 的原始输出。 对 D17-new-011 而言，耗时事实：修复前 40.19 ms，修复后 42.93 ms，合计 83.12 ms（本机墙钟），这是后续判定与回归的依据（S8247-9557）。

面向 MQTT 3.1.1/5 over TLS 联网与重连，费用口径：输入估算 56 token、输出估算 98 token，折算 USD 0.000134（示例单价口径）；若偏差超阈值，按 D17-new-011 的步骤回退（S8247-9557）。 从 MQTT 3.1.1/5 over TLS 联网与重连 的观测点出发，验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-011）；D17-new-011 的复跑结果记入 S8247-9557。 对 D17-new-011 的预算口径（S8247-9557）：输入 1567 token、输出 207 token、折算 USD 0.000718；伴随 0x4507/95 B/-92 dBm/4 s 的复算参数。

执行顺序采用单变量：先记录基线 `python3 test_impl.py`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「TLS 证书剩余有效期天数计算主机模型」）。（记录 S8247-9557/3） 最终交付包含：证据包、命令记录、种子 8247 示例：帧长 95 B、CRC16=0x4507、RSSI -92 dBm、退避 4 s、输入约 1567 token/输出约 207 token（示例单价折算 USD 0.000718） 的预算说明、风险清单与验收签字。（记录 S8247-9557/4）

复核 D17-new-011 时逐字确认：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填（S8247-9557）。 另一条可核验信息：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1；它决定 MQTT 3.1.1/5 over TLS 联网与重连 的排错顺序与回退点（D17-new-011 / S8247-9557）（补充：见「TLS 证书剩余有效期天数计算主机模型」）。 本页证据要求写明：典型故障现象：CONNACK 0x05 not authorized，并据此记录 S8247-9557。 示例值核对行（D17-new-011 / S8247-9557）：95 B、CRC16=0x4507、-92 dBm、退避 4 s、token 1567/207、费用 USD 0.000718。

围绕「TLS 证书剩余有效期天数计算主机模型」（记录 D17-new-011），工程对象是 tls-cert-days 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连），本轮用 网络调试证据链 把现象、证据与验收拆成可复跑步骤，种子 8247 示例：帧长 95 B、CRC16=0x4507、RSSI -92 dBm、退避 4 s、输入约 1567 token/输出约 207 token（示例单价折算 USD 0.000718）。（记录 S8247-9557/5） 示例值核对行（D17-new-011 / S8247-9557）：95 B、CRC16=0x4507、-92 dBm、退避 4 s、token 1567/207、费用 USD 0.000718。 本页算例/预算口径：种子 8247 示例：帧长 95 B、CRC16=0x4507、RSSI -92 dBm、退避 4 s、输入约 1567 token/输出约 207 token（示例单价折算 USD 0.000718）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S8247-9557/6）

记录 D17-new-011 的关键前提：典型故障现象：每 90 s 断线重连；对应 S8247-9557 的证据文件。 结合 MQTT 3.1.1/5 over TLS 联网与重连 的现场条件，日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00；在 D17-new-011 中以 `python3 test_impl.py` 复验并登记 S8247-9557。 现场记录要点：首版只取日期部分相减，忽略具体时刻和时区，证书在当天稍晚过期会返回 0 天仍被判有效，且未检查过期异常；填写时附上 D17-new-011 与编号 S8247-9557。

## 关键要点（8 条）（D17-new-011）

1. **范围与完成定义。** 「TLS 证书剩余有效期天数计算主机模型」的第一约束是边界：对象 tls-cert-days 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连），方法 网络调试证据链，禁止把示例值当实测，任何范围外优化另立任务。 记录 D17-new-011：对象 tls-cert-days 主机模型实验（MQTT 3.1.1/5 over TLS 联网与重连），方法 网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 RFC 8446 TLS 1.3 的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 tls-cert-days，来源锚点 RFC 8446 TLS 1.3，算例/预算 种子 8247 示例：帧长 95 B、CRC16=0x4507、RSSI -92 dBm、退避 4 s、输入约 1567 token/输出约 207 token（示例单价折算 USD 0.000718）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 8247 示例：帧长 95 B、CRC16=0x4507、RSSI -92 dBm、退避 4 s、输入约 1567 token/输出约 207 token（示例单价折算 USD 0.000718） 仅用于说明计算口径。 核验口径 D17-new-011：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 test_impl.py` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D17-new-011：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D17-new-011）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D17-new-011）：首版只取日期部分相减，忽略具体时刻和时区，证书在当天稍晚过期会返回 0 天仍被判有效，且未检查过期异常。；次级风险 把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D17-new-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D17-new-011）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-011）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | TLS 证书剩余有效期天数计算主机模型；领域 网络安全 / TLS 证书；记录 D17-new-011 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 13 行、删除 4 行（hunks=2）；涉及源码/测试合计 36 行 |
| 测试结果 | 修复前 2/6 通过（rc=1）；修复后 6/6 通过（rc=0）；尾行 `PASS 6/6` |
| 耗时（墙钟） | 修复前 40.19 ms；修复后 42.93 ms；合计 83.12 ms（本机实测） |
| Token/费用口径 | 输入估算 56 token、输出估算 98 token，按示例单价折算 USD 0.000134；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。 |
| 失败与修复过程 | 失败：首版只取日期部分相减，忽略具体时刻和时区，证书在当天稍晚过期会返回 0 天仍被判有效，且未检查过期异常。 修复：用 UTC 完整时间解析（YYYY-MM-DDTHH:MM:SSZ），now ≥ not_after 时抛 ValueError("expired")，否则返回 floor(剩余秒/86400)。 |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-011） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/tls-cert-days`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-011）

```text
PASS 2/6
```

### 修复后输出尾行（D17-new-011）

```text
PASS 6/6
```

### 关键代码与 diff 摘要（D17-new-011）

```diff
--- before

+++ after

@@ -1,6 +1,15 @@

-from datetime import date
+from datetime import datetime, timezone
+
+def _p(s):
+    try:
+        dt = datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
+    except Exception:
+        raise ValueError("time format")
+    return dt.replace(tzinfo=timezone.utc)
 
 def run(not_after, now):
-    d1 = date.fromisoformat(not_after[:10])
-    d0 = date.fromisoformat(now[:10])
```

## 常见误区（D17-new-011）

- **误区 1：** 把「首版只取日期部分相减，忽略具体时刻和时区，证书在当天稍晚过期会返回 0 天仍被判有效，且未检查过期异常。」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-011）。 纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-011）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 8446 TLS 1.3 的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连 匹配（D17-new-011）。 纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-011）。 纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8247 示例：帧长 95 B、CRC16=0x4507、RSSI -92 dBm、退避 4 s、输入约 1567 token/输出约 207 token（示例单价折算 USD 0.000718） 仅作口径说明，上板需仪器与环境记录（D17-new-011）。 纠正：首版只取日期部分相减，忽略具体时刻和时区，证书在当天稍晚过期会返回 0 天仍被判有效，且未检查过期异常。（记录 D17-new-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-011）。 纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-011）。

## 签字前检查（D17-new-011）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-011）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-011）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-011）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-011）
- [ ] 明确标注 host-model 非开发板实测（D17-new-011）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-011）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-011）
- [ ] 已核对 RFC 8446 TLS 1.3 的适用版本/章节并标注来源（D17-new-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-011）

## 相关条目（D17-new-011）

- R05 原位补强原页：[r01-003-rp2040-pio-sdk.md](r01-003-rp2040-pio-sdk.md)
- 同模块关联：[r05-005-ipv4-checksum.md](r05-005-ipv4-checksum.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与口径核对（D17-new-011）

以下来源用于「TLS 证书剩余有效期天数计算主机模型」R05 口径核对（记录 D17-new-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）
- RFC 5280 X.509 证书：[https://www.rfc-editor.org/rfc/rfc5280.html](https://www.rfc-editor.org/rfc/rfc5280.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）
- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）
