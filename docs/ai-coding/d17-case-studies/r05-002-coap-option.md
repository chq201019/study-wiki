---
title: "CoAP 选项 delta/length 扩展编码主机模型"
description: "主机模型实测案例 coap-option：无线/网络协议 / CoAP 选项编码；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "coap-option · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "coap-option"
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CoAP 选项 delta/length 扩展编码主机模型

「CoAP 选项 delta/length 扩展编码主机模型」不假设读者已记住手册细节，因此把对象「coap-option 主机模型实验（CoAP 与 Thread/Matter 入网）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-002）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7374 示例：帧长 62 B、CRC16=0x486E、RSSI -44 dBm、退避 16 s、输入约 694 token/输出约 294 token（示例单价折算 USD 0.000561）。

## 事实与参数锚点：CoAP 选项 delta/length…（D17-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | coap-option 主机模型实验（CoAP 与 Thread/Matter 入网） · 记录 D17-new-002 |
| 主题焦点 | 主机模型实测案例 coap-option：无线/网络协议 / CoAP 选项编码；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-002 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D17-new-002 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D17-new-002 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-002 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-002 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D17-new-002 |

## 参数、时序与日志速查：CoAP 选项 delta/length…（D17-new-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D17-new-002） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7374 示例：帧长 62 B、CRC16=0x486E、RSSI -44 dBm、退避 16 s、输入约 694 token/输出约 294 token（示例单价折算 USD 0.000561） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-002 的版本、链接与复查周期 |

## 事实与参数记录（D17-new-002）

- **事实 1：** 实测对象：coap-option「CoAP 选项 delta/length 扩展编码主机模型」，领域无线/网络协议 / CoAP 选项编码，记录 D17-new-002
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `coap-option` 目录运行
- **事实 4：** diff 事实：+12/-5 行（hunks=2），涉及源码/测试共 34 行
- **事实 5：** 测试事实：修复前 4/8（rc=1），修复后 8/8（rc=0），尾行 PASS 8/8
- **事实 6：** 耗时事实：修复前 39.11 ms，修复后 44.61 ms，合计 83.72 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 68 token、输出估算 84 token，折算 USD 0.000121（示例单价口径）
- **事实 8：** 缺陷与修复：首版只支持 0–12 的直接 nibble 编码，delta 或 length >12 时直接抛错，无法编码 RFC 7252 的 13/14 扩展形式。修复：按 RFC 7252 选项编码：<13 直接；13–268 用 nibble 13 + 1 字节减 13；269–65804 用 nibble 14 + 2 字节减 269；超出抛 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-002）
- **事实 10：** 来源与复现：RFC 7252 CoAP 等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/coap-option`，核验日期 2026-12-16（记录 D17-new-002）

## 对象拆解与边界：CoAP 选项 delta/length…（D17-new-002）

D17-new-002 记录的对象为 coap-option 主机模型实验（CoAP 与 Thread/Matter 入网），主验证命令 `python3 test_impl.py`；本文用网络调试证据链组织事实、操作与反例，种子 7374 示例：帧长 62 B、CRC16=0x486E、RSSI -44 dBm、退避 16 s、输入约 694 token/输出约 294 token（示例单价折算 USD 0.000561）。（记录 S7374-6950/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 RFC 7252 CoAP 的版本与访问日期。（记录 S7374-6950/2）

对 D17-new-002 的验收而言，耗时/token 估算口径与页内字段一致；核对通过后登记 S7374-6950。现场核对项（D17-new-002）：在最小实现上应用修复并复查 diff，同时保留 S7374-6950 的原始输出。在 D17-new-002 的证据表中补一行：实测对象：coap-option「CoAP 选项 delta/length 扩展编码主机模型」，领域无线/网络协议 / CoAP 选项编码，记录 D17-new-002（编号 S7374-6950）。

从风险控制角度，环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017；在 D17-new-002 中把它写成失败注入或回归用例（S7374-6950）。面向 CoAP 与 Thread/Matter 入网，diff 事实：+12/-5 行（hunks=2），涉及源码/测试共 34 行；若偏差超阈值，按 D17-new-002 的步骤回退（S7374-6950）。本页 D17-new-002 的种子算例（S7374-6950）：帧长 62 B、CRC16=0x486E、RSSI -44 dBm、退避 16 s、输入约 694 token/输出约 294 token（USD 0.000561）。

把正常与异常现象都转为可判定条目，并保存到 CoAP 与 Thread/Matter 入网的证据目录；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…（补充：见「CoAP 选项 delta/length 扩展编码主机模型」）。（记录 S7374-6950/3） 完成后把本页 D17-new-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7374-6950/4）

现场记录要点：耗时事实：修复前 39.11 ms，修复后 44.61 ms，合计 83.72 ms（本机墙钟）；填写时附上 D17-new-002 与编号 S7374-6950。面向 CoAP 与 Thread/Matter 入网的交叉验证：缺陷与修复：首版只支持 0–12 的直接 nibble 编码，delta 或 length >12 时直接抛错，无法编码 RFC 7252 的 13/14 扩展形式。修复：按 RFC 7252 选项编码：<13 直接；13–268 用 nibble 13 + 1 字节减 13；269–65804 用 nibble 14 + 2 字节减 269；超出抛 ValueError，与 S7374-6950 对应的日志/抓包时间窗一并归档（D17-new-002）。复核清单第 D17-new-002 项：来源与复现：RFC 7252 CoAP 等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/coap-option`，核验日期 2026-12-16（记录 D17-new-002）（编号 S7374-6950）。示例值核对行（D17-new-002 / S7374-6950）：62 B、CRC16=0x486E、-44 dBm、退避 16 s、token 694/294、费用 USD 0.000561。

「CoAP 选项 delta/length 扩展编码主机模型」（D17-new-002）不假设读者记住手册细节，先把 coap-option 主机模型实验（CoAP 与 Thread/Matter 入网） 的寄存器/协议字段与网络调试证据链的观测点放到同一证据目录。（记录 S7374-6950/5） 编号 S7374-6950（D17-new-002）的算例条件：CRC16=0x486E，帧长 62 B，信号 -44 dBm，重试退避 16 s，预算 694+294 token（USD 0.000561）。完成后把本页 D17-new-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7374-6950/6）

把以下内容写入 D17-new-002 的复现记录：CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26（S7374-6950）。结合 CoAP 与 Thread/Matter 入网的现场条件，OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端；在 D17-new-002 中以 `python3 test_impl.py` 复验并登记 S7374-6950。复核清单第 D17-new-002 项：典型故障现象：CoAP 4.04 或超时无响应（编号 S7374-6950）。

## 关键结论与口径（8 条）（D17-new-002）

1. **范围与完成定义。** 「CoAP 选项 delta/length 扩展编码主机模型」的第一约束是边界：对象 coap-option 主机模型实验（CoAP 与 Thread/Matter 入网），方法网络调试证据链，禁止把示例值当实测，任何范围外优化另立任务。记录 D17-new-002：对象 coap-option 主机模型实验（CoAP 与 Thread/Matter 入网），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 RFC 7252 CoAP 的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 coap-option，来源锚点 RFC 7252 CoAP，算例/预算种子 7374 示例：帧长 62 B、CRC16=0x486E、RSSI -44 dBm、退避 16 s、输入约 694 token/输出约 294 token（示例单价折算 USD 0.000561）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D17-new-002：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D17-new-002：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖修复前测试确实失败（rc≠0）且原因与缺陷描述一致与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D17-new-002）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D17-new-002）：首版只支持 0–12 的直接 nibble 编码，delta 或 length >12 时直接抛错，无法编码 RFC…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7374 示例：帧长 62 B、CRC16=0x486E、RSSI -44 dBm、退避 16 s、输入约 694 token/输出约 294 token（示例单价折算 USD 0.000561） 记录。边界记录（D17-new-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 test_impl.py` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D17-new-002）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-002）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | CoAP 选项 delta/length 扩展编码主机模型；领域无线/网络协议 / CoAP 选项编码；记录 D17-new-002 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 12 行、删除 5 行（hunks=2）；涉及源码/测试合计 34 行 |
| 测试结果 | 修复前 4/8 通过（rc=1）；修复后 8/8 通过（rc=0）；尾行 `PASS 8/8` |
| 耗时（墙钟） | 修复前 39.11 ms；修复后 44.61 ms；合计 83.72 ms（本机实测） |
| Token/费用口径 | 输入估算 68 token、输出估算 84 token，按示例单价折算 USD 0.000121；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版只支持 0–12 的直接 nibble 编码，delta 或 length >12 时直接抛错，无法编码 RFC 7252 的 13/14 扩展形式。修复：按 RFC 7252 选项编码：<13 直接；13–268 用 nibble 13 + 1 字节减 13；269–65804 用 nibble 14 + 2 字节减 269；超出抛 ValueError。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-002） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/coap-option`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-002）

```text
PASS 4/8
```

### 修复后输出尾行（D17-new-002）

```text
PASS 8/8
```

### 关键代码与 diff 摘要（D17-new-002）

```diff
--- before

+++ after

@@ -1,6 +1,13 @@

+def _enc(v):
+    if v < 0 or v > 65804:
+        raise ValueError("option field out of range")
+    if v < 13:
+        return v, []
+    if v < 269:
+        return 13, [v - 13]
+    return 14, list((v - 269).to_bytes(2, "big"))
+
 def run(delta, length):
-    if delta > 12 or length > 12:
-        raise ValueError("too large")
-    if delta < 0 or length < 0:
```

## 反模式提醒（D17-new-002）

- **误区 1：** 把「首版只支持 0–12 的直接 nibble 编码，delta 或 length >12 时直接抛错…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-002）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-002）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D17-new-002）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-002）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7374 示例：帧长 62 B、CRC16=0x486E、RSSI -44 dBm、退避 16 s、输入约 694 token/输出约 294 token（示例单价折算 USD 0.000561） 仅作口径说明，上板需仪器与环境记录（D17-new-002）。纠正：首版只支持 0–12 的直接 nibble 编码，delta 或 length >12 时直接抛错，无法编码 RFC 7252…（记录 D17-new-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-002）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-002）。

## 签字前检查（D17-new-002）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-002）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-002）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-002）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-002）
- [ ] 明确标注 host-model 非开发板实测（D17-new-002）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-002）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-002）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D17-new-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-002）

## 关联页面（D17-new-002）

- 配套深化页：[r05-deepen-002-coap-message-parse.md](r05-deepen-002-coap-message-parse.md)
- 同模块关联：[r05-003-ble-crc24.md](r05-003-ble-crc24.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与核验日期（D17-new-002）

以下来源用于「CoAP 选项 delta/length 扩展编码主机模型」 口径核对（记录 D17-new-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-002）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-002）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-002）

---

**上一篇**：[MQTT Remaining Length 变长编码主机模型](./r05-001-mqtt-remlen.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE 链路层 CRC24 计算主机模型](./r05-003-ble-crc24.md)
