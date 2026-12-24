---
title: "NMEA 0183 校验和核对主机模型"
description: "主机模型实测案例 nmea-checksum：定位/GNSS / NMEA 协议；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "nmea-checksum · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "nmea-checksum"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-AT 文档 · https://docs.espressif.com/projects/esp-at/en/latest/esp32/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# NMEA 0183 校验和核对主机模型

「NMEA 0183 校验和核对主机模型」不假设读者已记住手册细节，因此把对象「nmea-checksum 主机模型实验（GNSS/NFC/ESP-NOW 外设联调）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-008）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7956 示例：帧长 44 B、CRC16=0xF0D4、RSSI -76 dBm、退避 2 s、输入约 1276 token/输出约 396 token（示例单价折算 USD 0.000858）。

## 对象、参数与验收锚点：NMEA 0183 校验和核对主机模型（D17-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nmea-checksum 主机模型实验（GNSS/NFC/ESP-NOW 外设联调） · 记录 D17-new-008 |
| 主题焦点 | 主机模型实测案例 nmea-checksum：定位/GNSS / NMEA 协议；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-008 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D17-new-008 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D17-new-008 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-008 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-008 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D17-new-008 |

## 现场速查卡：NMEA 0183 校验和核对主机模型（D17-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D17-new-008） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7956 示例：帧长 44 B、CRC16=0xF0D4、RSSI -76 dBm、退避 2 s、输入约 1276 token/输出约 396 token（示例单价折算 USD 0.000858） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-008 的版本、链接与复查周期 |

## 可核验事实清单（D17-new-008）

- **事实 1：** 实测对象：nmea-checksum「NMEA 0183 校验和核对主机模型」，领域定位/GNSS / NMEA 协议，记录 D17-new-008
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `nmea-checksum` 目录运行
- **事实 4：** diff 事实：+11/-2 行（hunks=3），涉及源码/测试共 35 行
- **事实 5：** 测试事实：修复前 0/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6
- **事实 6：** 耗时事实：修复前 37.69 ms，修复后 37.36 ms，合计 75.05 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 41 token、输出估算 98 token，折算 USD 0.00013（示例单价口径）
- **事实 8：** 缺陷与修复：首版对整句（含 \$ 和 *）做异或后返回十六进制字符串，未排除定界符也未与句内校验字段比较，任何句子都被判为有效。修复：取 \$ 与 * 之间的字符逐字节 XOR，与 * 后两位十六进制（大小写不敏感）比较；缺少 \$/* 或长度非 2 抛 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-008）
- **事实 10：** 来源与复现：NMEA 0183 标准说明等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/nmea-checksum`，核验日期 2026-12-16（记录 D17-new-008）

## 适用场景与风险边界：NMEA 0183 校验和核对主机模型（D17-new-008）

D17-new-008 把「NMEA 0183 校验和核对主机模型」当作可验证工程：对象 nmea-checksum 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），方法网络调试证据链，预算口径种子 7956 示例：帧长 44 B、CRC16=0xF0D4、RSSI -76 dBm、退避 2 s、输入约 1276 token/输出约 396 token（示例单价折算 USD 0.000858）。（记录 S7956-5165/1） 风险前置检查：首版对整句（含 \$ 和 *）做异或后返回十六进制字符串，未排除定界符也未与句内校验字段比较，任何句子都被判为有效。；同时避免把主机模型实测结果冒充开发板上板实测。两项都要写成失败注入或回归用例（补充：见「NMEA 0183 校验和核对主机模型」）。（记录 S7956-5165/2）

对 D17-new-008 而言，首版对整句（含 \$ 和 *）做异或后返回十六进制字符串，未排除定界符也未与句内校验字段比较，任何句子都被判为有效，这是后续判定与回归的依据（S7956-5165）。在 D17-new-008 的核查（编号 S7956-5165）中，只保留成功日志而丢失失败与修复证据。具体到 D17-new-008：修复前测试确实失败（rc≠0）且原因与缺陷描述一致。

结合网络调试证据链，修复后目标测试全部通过且输出尾行为 PASS n/n；若与预期不符，按 S7956-5165 回到原始证据定位（D17-new-008）。另一条可核验信息：耗时/token 估算口径与页内字段一致；它决定 GNSS/NFC/ESP-NOW 外设联调的排错顺序与回退点（D17-new-008 / S7956-5165）。示例值核对行（D17-new-008 / S7956-5165）：44 B、CRC16=0xF0D4、-76 dBm、退避 2 s、token 1276/396、费用 USD 0.000858（补充：见「NMEA 0183 校验和核对主机模型」）。

每条结论都对应 NMEA 0183 标准说明的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D17-new-008）（补充：见「NMEA 0183 校验和核对主机模型」）。（记录 S7956-5165/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D17-new-008 记录不得只留结论。（记录 S7956-5165/4）

复核清单第 D17-new-008 项：在最小实现上应用修复并复查 diff（编号 S7956-5165）。在 GNSS/NFC/ESP-NOW 外设联调任务里，实测对象：nmea-checksum「NMEA 0183 校验和核对主机模型」，领域定位/GNSS / NMEA 协议，记录 D17-new-008，随后用 D17-new-008/S7956-5165 的记录对照预期。复核清单第 D17-new-008 项：命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `nmea-checksum` 目录运行（编号 S7956-5165）。示例值核对行（D17-new-008 / S7956-5165）：44 B、CRC16=0xF0D4、-76 dBm、退避 2 s、token 1276/396、费用 USD 0.000858（补充：见「NMEA 0183 校验和核对主机模型」）。

本页 D17-new-008 的讨论边界限定在 nmea-checksum 主机模型实验（GNSS/NFC/ESP-NOW 外设联调）：不做无关 refactor，只围绕网络调试证据链收集可验证证据，种子 7956 示例：帧长 44 B、CRC16=0xF0D4、RSSI -76 dBm、退避 2 s、输入约 1276 token/输出约 396 token（示例单价折算 USD 0.000858）。（记录 S7956-5165/5） 本页 S7956-5165 复算样例：0xF0D4（CRC16）、44 B 载荷、-76 dBm、2 s、1276/396 token、USD 0.000858，记录于 D17-new-008。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「NMEA 0183 校验和核对主机模型」）。（记录 S7956-5165/6）

围绕 D17-new-008，测试事实：修复前 0/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6；该条对应记录编号 S7956-5165。在执行记录中补充：费用口径：输入估算 41 token、输出估算 98 token，折算 USD 0.00013（示例单价口径），并由 D17-new-008 的验收清单核对（S7956-5165）。复核 D17-new-008 时逐字确认：验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-008）（S7956-5165）。

## 落地步骤要点（8 条）（D17-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 test_impl.py` 的退出码/摘要，再决定是否修改配置或代码。记录 D17-new-008：对象 nmea-checksum 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 NMEA 0183 标准说明的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 nmea-checksum，来源锚点 NMEA 0183 标准说明，算例/预算种子 7956 示例：帧长 44 B、CRC16=0xF0D4、RSSI -76 dBm、退避 2 s、输入约 1276 token/输出约 396 token（示例单价折算 USD 0.000858）。
3. **事实参数与口径。** 参数与寄存器以 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 为准，写清单位、位宽与条件（如 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…）；涉及写 1 清除/只读位需回读确认。核验口径 D17-new-008：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 test_impl.py` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D17-new-008：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D17-new-008）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D17-new-008）：首版对整句（含 \$ 和 *）做异或后返回十六进制字符串，未排除定界符也未与句内校验字段比较，任何句子都被判为有效。；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7956 示例：帧长 44 B、CRC16=0xF0D4、RSSI -76 dBm、退避 2 s、输入约 1276 token/输出约 396 token（示例单价折算 USD 0.000858） 记录。边界记录（D17-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D17-new-008）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-008）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | NMEA 0183 校验和核对主机模型；领域定位/GNSS / NMEA 协议；记录 D17-new-008 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 11 行、删除 2 行（hunks=3）；涉及源码/测试合计 35 行 |
| 测试结果 | 修复前 0/6 通过（rc=1）；修复后 6/6 通过（rc=0）；尾行 `PASS 6/6` |
| 耗时（墙钟） | 修复前 37.69 ms；修复后 37.36 ms；合计 75.05 ms（本机实测） |
| Token/费用口径 | 输入估算 41 token、输出估算 98 token，按示例单价折算 USD 0.00013；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版对整句（含 \$ 和 *）做异或后返回十六进制字符串，未排除定界符也未与句内校验字段比较，任何句子都被判为有效。修复：取 \$ 与 * 之间的字符逐字节 XOR，与 * 后两位十六进制（大小写不敏感）比较；缺少 \$/* 或长度非 2 抛 ValueError。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-008） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/nmea-checksum`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-008）

```text
PASS 0/6
```

### 修复后输出尾行（D17-new-008）

```text
PASS 6/6
```

### 关键代码与 diff 摘要（D17-new-008）

```diff
--- before

+++ after

@@ -1,5 +1,14 @@

 def run(sentence):
+    if not sentence.startswith("$") or "*" not in sentence:
+        raise ValueError("malformed")
+    body, _, tail = sentence[1:].partition("*")
+    if len(tail) < 2:
+        raise ValueError("malformed")
     x = 0
-    for c in sentence:
+    for c in body:
         x ^= ord(c)
-    return format(x, "02X")
+    try:
+        got = int(tail[:2], 16)
```

## 反例与修正（D17-new-008）

- **误区 1：** 把「首版对整句（含 \$ 和 *）做异或后返回十六进制字符串，未排除定界符也未与句内校验字段比较…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-008）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D17-new-008）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-008）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7956 示例：帧长 44 B、CRC16=0xF0D4、RSSI -76 dBm、退避 2 s、输入约 1276 token/输出约 396 token（示例单价折算 USD 0.000858） 仅作口径说明，上板需仪器与环境记录（D17-new-008）。纠正：首版对整句（含 \$ 和 *）做异或后返回十六进制字符串，未排除定界符也未与句内校验字段比较，任何句子都被判为有效。（记录 D17-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-008）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-008）。

## 放行检查（D17-new-008）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-008）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-008）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-008）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-008）
- [ ] 明确标注 host-model 非开发板实测（D17-new-008）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-008）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-008）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D17-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-008）

## 关联页面（D17-new-008）

- 配套深化页：[r05-deepen-008-nmea-coord.md](r05-deepen-008-nmea-coord.md)
- 同模块关联：[r05-009-ndef-uri.md](r05-009-ndef-uri.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与核验日期（D17-new-008）

以下来源用于「NMEA 0183 校验和核对主机模型」 口径核对（记录 D17-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-008）
- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-008）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-008）

---

**上一篇**：[LoRa 空中时间（Time on Air）计算主机模型](./r05-007-lora-airtime.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NFC NDEF URI 前缀压缩编码主机模型](./r05-009-ndef-uri.md)
