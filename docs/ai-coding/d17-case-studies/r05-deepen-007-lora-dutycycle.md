---
title: "LoRaWAN 占空比最小发送间隔主机模型"
description: "主机模型深化实测 lora-dutycycle：无线/网络 / LoRaWAN 占空比；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r05-007-lora-airtime.md"
case_env: "lora-dutycycle · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "lora-dutycycle"
sources:
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LoRaWAN 占空比最小发送间隔主机模型

「LoRaWAN 占空比最小发送间隔主机模型」不假设读者已记住手册细节，因此把对象「lora-dutycycle 主机模型实验（LoRa/LoRaWAN 入网与距离排错）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-deepen-007）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7872 示例：帧长 80 B、CRC16=0x02C0、RSSI -47 dBm、退避 4 s、输入约 1192 token/输出约 312 token（示例单价折算 USD 0.000732）。

## 输入与约束锚点：LoRaWAN 占空比最小发送间隔主机模…（D17-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | lora-dutycycle 主机模型实验（LoRa/LoRaWAN 入网与距离排错） · 记录 D17-deepen-007 |
| 主题焦点 | 主机模型深化实测 lora-dutycycle：无线/网络 / LoRaWAN 占空比；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测） · 记录 D17-deepen-007 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D17-deepen-007 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D17-deepen-007 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-007 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-deepen-007 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D17-deepen-007 |

## 寄存器与命令速查：LoRaWAN 占空比最小发送间隔主机模型（D17-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D17-deepen-007） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7872 示例：帧长 80 B、CRC16=0x02C0、RSSI -47 dBm、退避 4 s、输入约 1192 token/输出约 312 token（示例单价折算 USD 0.000732） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-deepen-007 的版本、链接与复查周期 |

## 事实与参数记录（D17-deepen-007）

- **事实 1：** 实测对象：lora-dutycycle「LoRaWAN 占空比最小发送间隔主机模型」，领域无线/网络 / LoRaWAN 占空比，记录 D17-deepen-007
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `lora-dutycycle` 目录运行
- **事实 4：** diff 事实：+7/-1 行（hunks=2），涉及源码/测试共 29 行
- **事实 5：** 测试事实：修复前 0/7（rc=1），修复后 7/7（rc=0），尾行 PASS 7/7
- **事实 6：** 耗时事实：修复前 36.54 ms，修复后 43.21 ms，合计 79.75 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 36 token、输出估算 61 token，折算 USD 8.4e-05（示例单价口径）
- **事实 8：** 缺陷与修复：首版把百分比直接除以 100 当前算术错误（airtime/duty_pct），少乘 100，且向下取整导致间隔不足违反占空比。修复：最小间隔秒 = ceil(airtime_s * 100 / duty_pct)，airtime_ms>0、0<duty_pct<=100。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-deepen-007）
- **事实 10：** 来源与复现：LoRaWAN 规范 1.0.3 等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/lora-dutycycle`，核验日期 2026-12-16（记录 D17-deepen-007）

## 适用场景与风险边界：LoRaWAN 占空比最小发送间隔主机模…（D17-deepen-007）

面向 LoRa/LoRaWAN 入网与距离排错的「LoRaWAN 占空比最小发送间隔主机模型」（D17-deepen-007）：先列网络调试证据链的输入/输出与判定阈值，再运行 `python3 test_impl.py` 对照结果。（记录 S7872-8467/1） 如果 LoRaWAN 规范 1.0.3 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S7872-8467/2）

具体到 D17-deepen-007：在最小实现上应用修复并复查 diff。复核 D17-deepen-007 时逐字确认：实测对象：lora-dutycycle「LoRaWAN 占空比最小发送间隔主机模型」，领域无线/网络 / LoRaWAN 占空比，记录 D17-deepen-007（S7872-8467）。对 D17-deepen-007 的验收而言，命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `lora-dutycycle` 目录运行；核对通过后登记 S7872-8467。

在执行记录中补充：diff 事实：+7/-1 行（hunks=2），涉及源码/测试共 29 行，并由 D17-deepen-007 的验收清单核对（S7872-8467）。另一条可核验信息：耗时事实：修复前 36.54 ms，修复后 43.21 ms，合计 79.75 ms（本机墙钟）；它决定 LoRa/LoRaWAN 入网与距离排错的排错顺序与回退点（D17-deepen-007 / S7872-8467）。编号 S7872-8467（D17-deepen-007）的算例条件：CRC16=0x02C0，帧长 80 B，信号 -47 dBm，重试退避 4 s，预算 1192+312 token（USD 0.000732）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「LoRaWAN 占空比最小发送间隔主机模型」）。（记录 S7872-8467/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S7872-8467/4）

复核清单第 D17-deepen-007 项：缺陷与修复：首版把百分比直接除以 100 当前算术错误（airtime/duty_pct），少乘 100，且向下取整导致间隔不足违反占空比。修复：最小间隔秒 = ceil(airtime_s * 100 / duty_pct)，airtime_ms>0、0<duty_pct<=100（编号 S7872-8467）。结合网络调试证据链，来源与复现：LoRaWAN 规范 1.0.3 等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/lora-dutycycle`，核验日期 2026-12-16（记录 D17-deepen-007）；若与预期不符，按 S7872-8467 回到原始证据定位（D17-deepen-007）。记录 D17-deepen-007 的关键前提：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；对应 S7872-8467 的证据文件。本页 D17-deepen-007 的种子算例（S7872-8467）：帧长 80 B、CRC16=0x02C0、RSSI -47 dBm、退避 4 s、输入约 1192 token/输出约 312 token（USD 0.000732）。

「LoRaWAN 占空比最小发送间隔主机模型」（D17-deepen-007）不假设读者记住手册细节，先把 lora-dutycycle 主机模型实验（LoRa/LoRaWAN 入网与距离排错） 的寄存器/协议字段与网络调试证据链的观测点放到同一证据目录。（记录 S7872-8467/5） 示例值核对行（D17-deepen-007 / S7872-8467）：80 B、CRC16=0x02C0、-47 dBm、退避 4 s、token 1192/312、费用 USD 0.000732。验收以「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「LoRaWAN 占空比最小发送间隔主机模型」）。（记录 S7872-8467/6）

在 D17-deepen-007 的核查（编号 S7872-8467）中，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack。把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：典型故障现象：上报距离只有 200 m，最终以 `python3 test_impl.py` 输出复核（D17-deepen-007 / S7872-8467）（补充：见「LoRaWAN 占空比最小发送间隔主机模型」）。本页证据要求写明：日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B，并据此记录 S7872-8467。

## 实践要点速览（8 条）（D17-deepen-007）

1. **范围与完成定义。** 处理「LoRaWAN 占空比最小发送间隔主机模型」时先固定完成定义：以 `python3 test_impl.py` 复跑并满足「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，改动范围限定在 lora-dutycycle 主机模型实验（LoRa/LoRaWAN 入网与距离排错），不顺手修改无关模块。记录 D17-deepen-007：对象 lora-dutycycle 主机模型实验（LoRa/LoRaWAN 入网与距离排错），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 LoRaWAN 规范 1.0.3 的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 lora-dutycycle，来源锚点 LoRaWAN 规范 1.0.3，算例/预算种子 7872 示例：帧长 80 B、CRC16=0x02C0、RSSI -47 dBm、退避 4 s、输入约 1192 token/输出约 312 token（示例单价折算 USD 0.000732）。
3. **事实参数与口径。** 引用官方来源 LoRaWAN 规范 1.0.3 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D17-deepen-007：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 test_impl.py` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D17-deepen-007：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖修复前测试确实失败（rc≠0）且原因与缺陷描述一致与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D17-deepen-007）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D17-deepen-007）：首版把百分比直接除以 100 当前算术错误（airtime/duty_pct），少乘 100…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7872 示例：帧长 80 B、CRC16=0x02C0、RSSI -47 dBm、退避 4 s、输入约 1192 token/输出约 312 token（示例单价折算 USD 0.000732） 记录。边界记录（D17-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D17-deepen-007）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-deepen-007）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | LoRaWAN 占空比最小发送间隔主机模型；领域无线/网络 / LoRaWAN 占空比；记录 D17-deepen-007 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 7 行、删除 1 行（hunks=2）；涉及源码/测试合计 29 行 |
| 测试结果 | 修复前 0/7 通过（rc=1）；修复后 7/7 通过（rc=0）；尾行 `PASS 7/7` |
| 耗时（墙钟） | 修复前 36.54 ms；修复后 43.21 ms；合计 79.75 ms（本机实测） |
| Token/费用口径 | 输入估算 36 token、输出估算 61 token，按示例单价折算 USD 8.4e-05；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版把百分比直接除以 100 当前算术错误（airtime/duty_pct），少乘 100，且向下取整导致间隔不足违反占空比。修复：最小间隔秒 = ceil(airtime_s * 100 / duty_pct)，airtime_ms>0、0<duty_pct<=100。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-deepen-007） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/lora-dutycycle`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-deepen-007）

```text
PASS 0/7
```

### 修复后输出尾行（D17-deepen-007）

```text
PASS 7/7
```

### 关键代码与 diff 摘要（D17-deepen-007）

```diff
--- before

+++ after

@@ -1,2 +1,8 @@

+import math
+
 def run(airtime_ms, duty_pct):
-    return int((airtime_ms / 1000.0) / duty_pct)
+    if airtime_ms <= 0:
+        raise ValueError("airtime")
+    if duty_pct <= 0 or duty_pct > 100:
+        raise ValueError("duty")
+    return int(math.ceil((airtime_ms / 1000.0) * 100.0 / duty_pct))
```

## 反例与修正（D17-deepen-007）

- **误区 1：** 把「首版把百分比直接除以 100 当前算术错误（airtime/duty_pct），少乘 100…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-deepen-007）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：LoRaWAN 规范 1.0.3 的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D17-deepen-007）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-deepen-007）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7872 示例：帧长 80 B、CRC16=0x02C0、RSSI -47 dBm、退避 4 s、输入约 1192 token/输出约 312 token（示例单价折算 USD 0.000732） 仅作口径说明，上板需仪器与环境记录（D17-deepen-007）。纠正：首版把百分比直接除以 100 当前算术错误（airtime/duty_pct），少乘 100，且向下取整导致间隔不足违反占空比。（记录 D17-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-deepen-007）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-007）。

## 签字前检查（D17-deepen-007）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-deepen-007）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-deepen-007）
- [ ] diff 仅包含必要改动且可逐行解释（D17-deepen-007）
- [ ] 耗时/token 估算口径与页内字段一致（D17-deepen-007）
- [ ] 明确标注 host-model 非开发板实测（D17-deepen-007）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-deepen-007）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-deepen-007）
- [ ] 已核对 LoRaWAN 规范 1.0.3 的适用版本/章节并标注来源（D17-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-deepen-007）

## 关联阅读（D17-deepen-007）

- 基础页：[r05-007-lora-airtime.md](r05-007-lora-airtime.md)
- 同模块关联：[r05-deepen-005-udp-checksum.md](r05-deepen-005-udp-checksum.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与访问日期（D17-deepen-007）

以下来源用于「LoRaWAN 占空比最小发送间隔主机模型」 口径核对（记录 D17-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-007）
- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-007）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-007）

---

**上一篇**：[2.4GHz Wi-Fi 信道重叠评分主机模型](./r05-deepen-006-wifi-channel-plan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NMEA ddmm.mmmm 坐标转十进制度主机模型](./r05-deepen-008-nmea-coord.md)
