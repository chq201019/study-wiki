---
title: "BLE 广播 AD Structure 长度边界解析主机模型"
description: "主机模型深化实测 ble-adv-parse：无线/网络 / BLE 广播解析；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r05-003-ble-crc24.md"
case_env: "ble-adv-parse · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "ble-adv-parse"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE 广播 AD Structure 长度边界解析主机模型

「BLE 广播 AD Structure 长度边界解析主机模型」不假设读者已记住手册细节，因此把对象「ble-adv-parse 主机模型实验（BLE GATT/GAP 连接与通知）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-deepen-003）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7484 示例：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（示例单价折算 USD 0.000726）。

## 事实速查与参数表：BLE 广播 AD Structure…（D17-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ble-adv-parse 主机模型实验（BLE GATT/GAP 连接与通知） · 记录 D17-deepen-003 |
| 主题焦点 | 主机模型深化实测 ble-adv-parse：无线/网络 / BLE 广播解析；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测） · 记录 D17-deepen-003 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D17-deepen-003 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D17-deepen-003 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-003 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-deepen-003 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D17-deepen-003 |

## 硬件/网络参数速查：BLE 广播 AD Structure…（D17-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D17-deepen-003） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7484 示例：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（示例单价折算 USD 0.000726） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-deepen-003 的版本、链接与复查周期 |

## 事实与参数记录（D17-deepen-003）

- **事实 1：** 实测对象：ble-adv-parse「BLE 广播 AD Structure 长度边界解析主机模型」，领域无线/网络 / BLE 广播解析，记录 D17-deepen-003
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `ble-adv-parse` 目录运行
- **事实 4：** diff 事实：+13/-3 行（hunks=1），涉及源码/测试共 35 行
- **事实 5：** 测试事实：修复前 2/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6
- **事实 6：** 耗时事实：修复前 46.68 ms，修复后 46.15 ms，合计 92.83 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 41 token、输出估算 85 token，折算 USD 0.000114（示例单价口径）
- **事实 8：** 缺陷与修复：首版把剩余所有字节都当成一个 AD 字段，不按 length 迭代，也不检查 length=0 或越界，遇到多段 AD 或截断广播就解析错。修复：按 length/type/data 循环解析：length=0 表示填充结束，length 超出剩余字节抛 ValueError；返回 (ad_type, data bytes) 列表。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-deepen-003）
- **事实 10：** 来源与复现：Bluetooth SIG 规范页等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/ble-adv-parse`，核验日期 2026-12-16（记录 D17-deepen-003）

## 问题背景与适用边界：BLE 广播 AD Structure…（D17-deepen-003）

「BLE 广播 AD Structure 长度边界解析主机模型」是 D17-deepen-003 的核心记录：对象 ble-adv-parse 主机模型实验（BLE GATT/GAP 连接与通知），方法网络调试证据链，所有数值均标注来源/测试条件，种子 7484 示例：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（示例单价折算 USD 0.000726）。（记录 S7484-7404/1） 每条结论都对应 Bluetooth SIG 规范页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D17-deepen-003）。（记录 S7484-7404/2）

复核 D17-deepen-003 时逐字确认：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流（S7484-7404）。围绕 D17-deepen-003，典型故障现象：写特征返回 ATT 0x0D；该条对应记录编号 S7484-7404。将日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms 列为 D17-deepen-003 的必填证据（编号 S7484-7404）。

结合 BLE GATT/GAP 连接与通知的现场条件，日志样例：W (15320) bt: supervision timeout, reason=0x08；在 D17-deepen-003 中以 `python3 test_impl.py` 复验并登记 S7484-7404。从 BLE GATT/GAP 连接与通知的观测点出发，首版把剩余所有字节都当成一个 AD 字段，不按 length 迭代，也不检查 length=0 或越界，遇到多段 AD 或截断广播就解析错；D17-deepen-003 的复跑结果记入 S7484-7404。本页 D17-deepen-003 的种子算例（S7484-7404）：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（USD 0.000726）（补充：见「BLE 广播 AD Structure 长度边界解析主机模型」）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「BLE 广播 AD Structure 长度边界解析主机模型」）。（记录 S7484-7404/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D17-deepen-003 记录不得只留结论。（记录 S7484-7404/4）

在 D17-deepen-003 的证据表中补一行：只保留成功日志而丢失失败与修复证据（编号 S7484-7404）。从 BLE GATT/GAP 连接与通知的观测点出发，修复前测试确实失败（rc≠0）且原因与缺陷描述一致；D17-deepen-003 的复跑结果记入 S7484-7404。对 D17-deepen-003 的验收而言，diff 仅包含必要改动且可逐行解释；核对通过后登记 S7484-7404。本页 D17-deepen-003 的种子算例（S7484-7404）：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（USD 0.000726）（补充：见「BLE 广播 AD Structure 长度边界解析主机模型」）。

「BLE 广播 AD Structure 长度边界解析主机模型」（D17-deepen-003）不假设读者记住手册细节，先把 ble-adv-parse 主机模型实验（BLE GATT/GAP 连接与通知） 的寄存器/协议字段与网络调试证据链的观测点放到同一证据目录。（记录 S7484-7404/5） 本页 D17-deepen-003 的种子算例（S7484-7404）：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（USD 0.000726）。最终交付包含：证据包、命令记录、种子 7484 示例：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（示例单价折算 USD 0.000726） 的预算说明、风险清单与验收签字。（记录 S7484-7404/6）

围绕 D17-deepen-003，保存修复前失败输出与基线耗时；该条对应记录编号 S7484-7404。另一条可核验信息：运行测试脚本确认由失败转全部通过；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D17-deepen-003 / S7484-7404）。检查 D17-deepen-003 时不要漏掉：环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017；把它对应到编号 S7484-7404 的命令输出。

## 落地步骤要点（8 条）（D17-deepen-003）

1. **范围与完成定义。** 「BLE 广播 AD Structure 长度边界解析主机模型」的第一约束是边界：对象 ble-adv-parse 主机模型实验（BLE GATT/GAP 连接与通知），方法网络调试证据链，禁止把示例值当实测，任何范围外优化另立任务。记录 D17-deepen-003：对象 ble-adv-parse 主机模型实验（BLE GATT/GAP 连接与通知），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 ble-adv-parse，来源锚点 Bluetooth SIG 规范页，算例/预算种子 7484 示例：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（示例单价折算 USD 0.000726）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。核验口径 D17-deepen-003：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D17-deepen-003：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D17-deepen-003）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D17-deepen-003）：首版把剩余所有字节都当成一个 AD 字段，不按 length 迭代，也不检查 length=0 或越界，遇到多段…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D17-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D17-deepen-003）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-deepen-003）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | BLE 广播 AD Structure 长度边界解析主机模型；领域无线/网络 / BLE 广播解析；记录 D17-deepen-003 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 13 行、删除 3 行（hunks=1）；涉及源码/测试合计 35 行 |
| 测试结果 | 修复前 2/6 通过（rc=1）；修复后 6/6 通过（rc=0）；尾行 `PASS 6/6` |
| 耗时（墙钟） | 修复前 46.68 ms；修复后 46.15 ms；合计 92.83 ms（本机实测） |
| Token/费用口径 | 输入估算 41 token、输出估算 85 token，按示例单价折算 USD 0.000114；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版把剩余所有字节都当成一个 AD 字段，不按 length 迭代，也不检查 length=0 或越界，遇到多段 AD 或截断广播就解析错。修复：按 length/type/data 循环解析：length=0 表示填充结束，length 超出剩余字节抛 ValueError；返回 (ad_type, data bytes) 列表。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-deepen-003） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/ble-adv-parse`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-deepen-003）

```text
PASS 2/6
```

### 修复后输出尾行（D17-deepen-003）

```text
PASS 6/6
```

### 关键代码与 diff 摘要（D17-deepen-003）

```diff
--- before

+++ after

@@ -1,4 +1,14 @@

 def run(raw):
-    if len(raw) < 2:
-        return []
-    return [(raw[1], bytes(raw[2:]))]
+    out = []
+    i = 0
+    while i < len(raw):
+        ln = raw[i]
+        if ln == 0:
+            break
+        if i + 1 + ln > len(raw):
+            raise ValueError("truncated ad")
+        ad_type = raw[i + 1]
```

## 常见误区（D17-deepen-003）

- **误区 1：** 把「首版把剩余所有字节都当成一个 AD 字段，不按 length 迭代，也不检查 length=0 或越界…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-deepen-003）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D17-deepen-003）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-deepen-003）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7484 示例：帧长 52 B、CRC16=0x927C、RSSI -44 dBm、退避 16 s、输入约 804 token/输出约 404 token（示例单价折算 USD 0.000726） 仅作口径说明，上板需仪器与环境记录（D17-deepen-003）。纠正：首版把剩余所有字节都当成一个 AD 字段，不按 length 迭代，也不检查 length=0 或越界，遇到多段 AD…（记录 D17-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-deepen-003）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-003）。

## 放行检查（D17-deepen-003）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-deepen-003）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-deepen-003）
- [ ] diff 仅包含必要改动且可逐行解释（D17-deepen-003）
- [ ] 耗时/token 估算口径与页内字段一致（D17-deepen-003）
- [ ] 明确标注 host-model 非开发板实测（D17-deepen-003）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-deepen-003）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-deepen-003）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D17-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-deepen-003）

## 延伸阅读（D17-deepen-003）

- 基础页：[r05-003-ble-crc24.md](r05-003-ble-crc24.md)
- 同模块关联：[r05-deepen-002-coap-message-parse.md](r05-deepen-002-coap-message-parse.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 引用来源与核验（D17-deepen-003）

以下来源用于「BLE 广播 AD Structure 长度边界解析主机模型」 口径核对（记录 D17-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-003）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-003）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-003）

---

**上一篇**：[CoAP 固定报头/Token/TKL 校验解析主机模型](./r05-deepen-002-coap-message-parse.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SLIP 帧转义/反转义边界主机模型](./r05-deepen-004-slip-frame-escape.md)
