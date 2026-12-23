---
title: "LoRa 空中时间（Time on Air）计算主机模型"
description: "主机模型实测案例 lora-airtime：无线/网络 / LoRa 物理层；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "lora-airtime · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "lora-airtime"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LoRa 空中时间（Time on Air）计算主机模型

「LoRa 空中时间（Time on Air）计算主机模型」不假设读者已记住手册细节，因此把对象「lora-airtime 主机模型实验（LoRa/LoRaWAN 入网与距离排错）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-007）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7859 示例：帧长 67 B、CRC16=0xD4C3、RSSI -89 dBm、退避 16 s、输入约 1179 token/输出约 299 token（示例单价折算 USD 0.000713）。

## 工程锚点表：LoRa 空中时间（Time on…（D17-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | lora-airtime 主机模型实验（LoRa/LoRaWAN 入网与距离排错） · 记录 D17-new-007 |
| 主题焦点 | 主机模型实测案例 lora-airtime：无线/网络 / LoRa 物理层；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-007 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D17-new-007 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D17-new-007 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-007 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-007 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D17-new-007 |

## 故障现象与参数对照：LoRa 空中时间（Time on Air…（D17-new-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D17-new-007） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7859 示例：帧长 67 B、CRC16=0xD4C3、RSSI -89 dBm、退避 16 s、输入约 1179 token/输出约 299 token（示例单价折算 USD 0.000713） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-007 的版本、链接与复查周期 |

## 本页事实清单（D17-new-007）

- **事实 1：** 实测对象：lora-airtime「LoRa 空中时间（Time on Air）计算主机模型」，领域无线/网络 / LoRa 物理层，记录 D17-new-007
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `lora-airtime` 目录运行
- **事实 4：** diff 事实：+17/-2 行（hunks=2），涉及源码/测试共 39 行
- **事实 5：** 测试事实：修复前 0/7（rc=1），修复后 7/7（rc=0），尾行 PASS 7/7
- **事实 6：** 耗时事实：修复前 34.59 ms，修复后 36.82 ms，合计 71.41 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 47 token、输出估算 164 token，折算 USD 0.000211（示例单价口径）
- **事实 8：** 缺陷与修复：首版只用 8 个前导符号乘符号时间估算，完全忽略载荷符号数、低数据速率优化 DE、显式首部与 CRC 开销，SF12 误差巨大。修复：按 Semtech 公式：Tsym=2^SF/BW；DE=Tsym>16ms；payloadSymbols=8+ceil((8PL-4SF+28+16CRC-20IH)/(4(SF-2DE)))*(CR+4)；总时间=(前导 8+4.25)+payloadSymbols 个符号。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-007）
- **事实 10：** 来源与复现：Semtech SX1276 产品页等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/lora-airtime`，核验日期 2026-12-16（记录 D17-new-007）

## 场景拆解与适用边界：LoRa 空中时间（Time on…（D17-new-007）

本页 D17-new-007 处理「LoRa 空中时间（Time on Air）计算主机模型」，对象锁定为 lora-airtime 主机模型实验（LoRa/LoRaWAN 入网与距离排错），方法以网络调试证据链为主线，先固定种子 7859 示例：帧长 67 B、CRC16=0xD4C3、RSSI -89 dBm、退避 16 s、输入约 1179 token/输出约 299 token（示例单价折算 USD 0.000713）。（记录 S7859-3219/1） 把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…。（记录 S7859-3219/2）

将典型故障现象：网关收不到 uplink 列为 D17-new-007 的必填证据（编号 S7859-3219）。对 D17-new-007 的验收而言，日志样例：W (6500) lorawan: JoinAccept not received, retry 1；核对通过后登记 S7859-3219。本页证据要求写明：首版只用 8 个前导符号乘符号时间估算，完全忽略载荷符号数、低数据速率优化 DE、显式首部与 CRC 开销，SF12 误差巨大，并据此记录 S7859-3219。

面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：把主机模型实测结果冒充开发板上板实测，与 S7859-3219 对应的日志/抓包时间窗一并归档（D17-new-007）。从风险控制角度，示例值/测试计数与服务端记录不一致；在 D17-new-007 中把它写成失败注入或回归用例（S7859-3219）。本页 S7859-3219 复算样例：0xD4C3（CRC16）、67 B 载荷、-89 dBm、16 s、1179/299 token、USD 0.000713，记录于 D17-new-007。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「LoRa 空中时间（Time on Air）计算主机模型」）。（记录 S7859-3219/3） 本页算例/预算口径：种子 7859 示例：帧长 67 B、CRC16=0xD4C3、RSSI -89 dBm、退避 16 s、输入约 1179 token/输出约 299 token（示例单价折算 USD 0.000713）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7859-3219/4）

复核清单第 D17-new-007 项：修复后目标测试全部通过且输出尾行为 PASS n/n（编号 S7859-3219）。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，耗时/token 估算口径与页内字段一致；在 D17-new-007 中以 `python3 test_impl.py` 复验并登记 S7859-3219。对 D17-new-007 的验收而言，在最小实现上应用修复并复查 diff；核对通过后登记 S7859-3219。编号 S7859-3219（D17-new-007）的算例条件：CRC16=0xD4C3，帧长 67 B，信号 -89 dBm，重试退避 16 s，预算 1179+299 token（USD 0.000713）。

页面 D17-new-007 面向需要交付结果的读者：核心是 lora-airtime 主机模型实验（LoRa/LoRaWAN 入网与距离排错） 的网络调试证据链，参数按 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 核对，种子 7859 示例：帧长 67 B、CRC16=0xD4C3、RSSI -89 dBm、退避 16 s、输入约 1179 token/输出约 299 token（示例单价折算 USD 0.000713）。（记录 S7859-3219/5） 本页 S7859-3219 复算样例：0xD4C3（CRC16）、67 B 载荷、-89 dBm、16 s、1179/299 token、USD 0.000713，记录于 D17-new-007。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「LoRa 空中时间（Time on Air）计算主机模型」）。（记录 S7859-3219/6）

本页证据要求写明：实测对象：lora-airtime「LoRa 空中时间（Time on Air）计算主机模型」，领域无线/网络 / LoRa 物理层，记录 D17-new-007，并据此记录 S7859-3219。执行网络调试证据链时注意：命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `lora-airtime` 目录运行；最终由 D17-new-007 的清单核验（S7859-3219）。复核 D17-new-007 时逐字确认：测试事实：修复前 0/7（rc=1），修复后 7/7（rc=0），尾行 PASS 7/7（S7859-3219）。

## 落地步骤要点（8 条）（D17-new-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 test_impl.py` 的退出码/摘要，再决定是否修改配置或代码。记录 D17-new-007：对象 lora-airtime 主机模型实验（LoRa/LoRaWAN 入网与距离排错），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 lora-airtime，来源锚点 Semtech SX1276 产品页，算例/预算种子 7859 示例：帧长 67 B、CRC16=0xD4C3、RSSI -89 dBm、退避 16 s、输入约 1179 token/输出约 299 token（示例单价折算 USD 0.000713）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7859 示例：帧长 67 B、CRC16=0xD4C3、RSSI -89 dBm、退避 16 s、输入约 1179 token/输出约 299 token（示例单价折算 USD 0.000713） 仅用于说明计算口径。核验口径 D17-new-007：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D17-new-007：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖修复前测试确实失败（rc≠0）且原因与缺陷描述一致与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D17-new-007）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D17-new-007）：首版只用 8 个前导符号乘符号时间估算，完全忽略载荷符号数、低数据速率优化 DE、显式首部与 CRC 开销，SF12…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D17-new-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D17-new-007）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-007）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | LoRa 空中时间（Time on Air）计算主机模型；领域无线/网络 / LoRa 物理层；记录 D17-new-007 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 17 行、删除 2 行（hunks=2）；涉及源码/测试合计 39 行 |
| 测试结果 | 修复前 0/7 通过（rc=1）；修复后 7/7 通过（rc=0）；尾行 `PASS 7/7` |
| 耗时（墙钟） | 修复前 34.59 ms；修复后 36.82 ms；合计 71.41 ms（本机实测） |
| Token/费用口径 | 输入估算 47 token、输出估算 164 token，按示例单价折算 USD 0.000211；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版只用 8 个前导符号乘符号时间估算，完全忽略载荷符号数、低数据速率优化 DE、显式首部与 CRC 开销，SF12 误差巨大。修复：按 Semtech 公式：Tsym=2^SF/BW；DE=Tsym>16ms；payloadSymbols=8+ceil((8PL-4SF+28+16CRC-20IH)/(4(SF-2DE)))*(CR+4)；总时间=(前导 8+4.25)+payloadSymbols 个符号。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-007） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/lora-airtime`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-007）

```text
PASS 0/7
```

### 修复后输出尾行（D17-new-007）

```text
PASS 7/7
```

### 关键代码与 diff 摘要（D17-new-007）

```diff
--- before

+++ after

@@ -1,3 +1,18 @@

-def run(sf, bw_khz, payload):
+import math
+
+def run(sf, bw_khz, payload, cr=1, preamble=8, crc=1, ih=0):
+    if sf < 7 or sf > 12:
+        raise ValueError("sf")
+    if bw_khz not in (125, 250, 500):
+        raise ValueError("bw")
+    if payload < 0 or payload > 255:
+        raise ValueError("payload")
+    if cr < 1 or cr > 4:
+        raise ValueError("cr")
     tsym_ms = (2 ** sf) / (bw_khz * 1000.0) * 1000.0
```

## 常见误区（D17-new-007）

- **误区 1：** 把「首版只用 8 个前导符号乘符号时间估算，完全忽略载荷符号数、低数据速率优化 DE、显式首部与 CRC…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-007）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-007）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D17-new-007）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-007）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7859 示例：帧长 67 B、CRC16=0xD4C3、RSSI -89 dBm、退避 16 s、输入约 1179 token/输出约 299 token（示例单价折算 USD 0.000713） 仅作口径说明，上板需仪器与环境记录（D17-new-007）。纠正：首版只用 8 个前导符号乘符号时间估算，完全忽略载荷符号数、低数据速率优化 DE、显式首部与 CRC 开销，SF12 误差巨大。（记录 D17-new-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-007）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-007）。

## 签字前检查（D17-new-007）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-007）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-007）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-007）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-007）
- [ ] 明确标注 host-model 非开发板实测（D17-new-007）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-007）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-007）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D17-new-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-007）

## 关联页面（D17-new-007）

- 配套深化页：[r05-deepen-007-lora-dutycycle.md](r05-deepen-007-lora-dutycycle.md)
- 同模块关联：[r05-005-ipv4-checksum.md](r05-005-ipv4-checksum.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与口径核对（D17-new-007）

以下来源用于「LoRa 空中时间（Time on Air）计算主机模型」 口径核对（记录 D17-new-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-007）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-007）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-007）

---

**上一篇**：[Wi-Fi 2.4G/5G 信道中心频率换算主机模型](./r05-006-wifi-channel.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NMEA 0183 校验和核对主机模型](./r05-008-nmea-checksum.md)
