---
title: "NFC NDEF TLV 长短长度解析主机模型"
description: "主机模型深化实测 ndef-tlv：近场通信 / NDEF TLV；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r05-009-ndef-uri.md"
case_env: "ndef-tlv · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "ndef-tlv"
sources:
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档（NTAG 参考） · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# NFC NDEF TLV 长短长度解析主机模型

「NFC NDEF TLV 长短长度解析主机模型」不假设读者已记住手册细节，因此把对象「ndef-tlv 主机模型实验（GNSS/NFC/ESP-NOW 外设联调）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-deepen-009）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 8066 示例：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（示例单价折算 USD 0.001023）。

## 场景锚点与输入事实：NFC NDEF TLV 长短长度解析主…（D17-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ndef-tlv 主机模型实验（GNSS/NFC/ESP-NOW 外设联调） · 记录 D17-deepen-009 |
| 主题焦点 | 主机模型深化实测 ndef-tlv：近场通信 / NDEF TLV；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测） · 记录 D17-deepen-009 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D17-deepen-009 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D17-deepen-009 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-009 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-deepen-009 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D17-deepen-009 |

## 协议参数与错误码速查：NFC NDEF TLV 长短长度解析主机模…（D17-deepen-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D17-deepen-009） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8066 示例：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（示例单价折算 USD 0.001023） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-deepen-009 的版本、链接与复查周期 |

## 核验事实列表（D17-deepen-009）

- **事实 1：** 实测对象：ndef-tlv「NFC NDEF TLV 长短长度解析主机模型」，领域近场通信 / NDEF TLV，记录 D17-deepen-009
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `ndef-tlv` 目录运行
- **事实 4：** diff 事实：+17/-3 行（hunks=3），涉及源码/测试共 46 行
- **事实 5：** 测试事实：修复前 2/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6
- **事实 6：** 耗时事实：修复前 44.42 ms，修复后 37.64 ms，合计 82.06 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 82 token、输出估算 167 token，折算 USD 0.000225（示例单价口径）
- **事实 8：** 缺陷与修复：首版只按单字节长度解析，遇到 0xFF 长长度（两字节）会把 0xFF 当长度并整体错位，空 TLV 0x00 也当作未知标签处理。修复：循环解析 TLV：0x00 跳过，0xFE 结束；短长度 1 字节，0xFF 时后跟 2 字节大端长度；越界抛 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-deepen-009）
- **事实 10：** 来源与复现：Android NFC NDEF 开发文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/ndef-tlv`，核验日期 2026-12-16（记录 D17-deepen-009）

## 对象拆解与边界：NFC NDEF TLV 长短长度解析主…（D17-deepen-009）

「NFC NDEF TLV 长短长度解析主机模型」是 D17-deepen-009 的核心记录：对象 ndef-tlv 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），方法网络调试证据链，所有数值均标注来源/测试条件，种子 8066 示例：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（示例单价折算 USD 0.001023）。（记录 S8066-0276/1） 风险前置检查：首版只按单字节长度解析，遇到 0xFF 长长度（两字节）会把 0xFF 当长度并整体错位，空 TLV 0x00…；同时避免把主机模型实测结果冒充开发板上板实测。两项都要写成失败注入或回归用例（补充：见「NFC NDEF TLV 长短长度解析主机模型」）。（记录 S8066-0276/2）

把以下内容写入 D17-deepen-009 的复现记录：费用口径：输入估算 82 token、输出估算 167 token，折算 USD 0.000225（示例单价口径）（S8066-0276）。记录 D17-deepen-009 的关键前提：验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-deepen-009）；对应 S8066-0276 的证据文件。在 D17-deepen-009 的核查（编号 S8066-0276）中，GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道。

面向 GNSS/NFC/ESP-NOW 外设联调的交叉验证：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t，与 S8066-0276 对应的日志/抓包时间窗一并归档（D17-deepen-009）。结合网络调试证据链，GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端；若与预期不符，按 S8066-0276 回到原始证据定位（D17-deepen-009）。本页 D17-deepen-009 的种子算例（S8066-0276）：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（USD 0.001023）。

把正常与异常现象都转为可判定条目，并保存到 GNSS/NFC/ESP-NOW 外设联调的证据目录；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…（补充：见「NFC NDEF TLV 长短长度解析主机模型」）。（记录 S8066-0276/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D17-deepen-009 记录不得只留结论。（记录 S8066-0276/4）

围绕 D17-deepen-009，典型故障现象：NMEA 校验和错误被丢弃；该条对应记录编号 S8066-0276。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47；在 D17-deepen-009 中以 `python3 test_impl.py` 复验并登记 S8066-0276。工作底稿里应保留这一条：日志样例：E (900) nmea: checksum mismatch got=0x2A expected=0x47（D17-deepen-009 / S8066-0276）（补充：见「NFC NDEF TLV 长短长度解析主机模型」）。对 D17-deepen-009 的预算口径（S8066-0276）：输入 1386 token、输出 506 token、折算 USD 0.001023；伴随 0x3AE2/34 B/-76 dBm/2 s 的复算参数。

阅读「NFC NDEF TLV 长短长度解析主机模型」（D17-deepen-009）前先确认 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，再按网络调试证据链收集证据并运行 `python3 test_impl.py`。（记录 S8066-0276/5） 本页 D17-deepen-009 的种子算例（S8066-0276）：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（USD 0.001023）。最终交付包含：证据包、命令记录、种子 8066 示例：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（示例单价折算 USD 0.001023） 的预算说明、风险清单与验收签字。（记录 S8066-0276/6）

将把主机模型实测结果冒充开发板上板实测列为 D17-deepen-009 的必填证据（编号 S8066-0276）。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，示例值/测试计数与服务端记录不一致；在 D17-deepen-009 中以 `python3 test_impl.py` 复验并登记 S8066-0276。现场记录要点：修复后目标测试全部通过且输出尾行为 PASS n/n；填写时附上 D17-deepen-009 与编号 S8066-0276。

## 关键结论与口径（8 条）（D17-deepen-009）

1. **范围与完成定义。** 「NFC NDEF TLV 长短长度解析主机模型」的第一约束是边界：对象 ndef-tlv 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），方法网络调试证据链，禁止把示例值当实测，任何范围外优化另立任务。记录 D17-deepen-009：对象 ndef-tlv 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 Android NFC NDEF 开发文档的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 ndef-tlv，来源锚点 Android NFC NDEF 开发文档，算例/预算种子 8066 示例：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（示例单价折算 USD 0.001023）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8066 示例：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（示例单价折算 USD 0.001023） 仅用于说明计算口径。核验口径 D17-deepen-009：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D17-deepen-009：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D17-deepen-009）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D17-deepen-009）：首版只按单字节长度解析，遇到 0xFF 长长度（两字节）会把 0xFF 当长度并整体错位，空 TLV 0x00…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D17-deepen-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 test_impl.py` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D17-deepen-009）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-deepen-009）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | NFC NDEF TLV 长短长度解析主机模型；领域近场通信 / NDEF TLV；记录 D17-deepen-009 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 17 行、删除 3 行（hunks=3）；涉及源码/测试合计 46 行 |
| 测试结果 | 修复前 2/6 通过（rc=1）；修复后 6/6 通过（rc=0）；尾行 `PASS 6/6` |
| 耗时（墙钟） | 修复前 44.42 ms；修复后 37.64 ms；合计 82.06 ms（本机实测） |
| Token/费用口径 | 输入估算 82 token、输出估算 167 token，按示例单价折算 USD 0.000225；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版只按单字节长度解析，遇到 0xFF 长长度（两字节）会把 0xFF 当长度并整体错位，空 TLV 0x00 也当作未知标签处理。修复：循环解析 TLV：0x00 跳过，0xFE 结束；短长度 1 字节，0xFF 时后跟 2 字节大端长度；越界抛 ValueError。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-deepen-009） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/ndef-tlv`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-deepen-009）

```text
PASS 2/6
```

### 修复后输出尾行（D17-deepen-009）

```text
PASS 6/6
```

### 关键代码与 diff 摘要（D17-deepen-009）

```diff
--- before

+++ after

@@ -5,7 +5,21 @@

         tag = raw[i]
-        if tag == 0xFE or i + 1 >= len(raw):
+        if tag == 0x00:
+            i += 1
+            continue
+        if tag == 0xFE:
             break
+        if i + 1 >= len(raw):
+            raise ValueError("truncated")
         ln = raw[i + 1]
-        out.append((tag, bytes(raw[i + 2:i + 2 + ln])))
-        i += 2 + ln
+        if ln == 0xFF:
```

## 失败样例与纠正（D17-deepen-009）

- **误区 1：** 把「首版只按单字节长度解析，遇到 0xFF 长长度（两字节）会把 0xFF 当长度并整体错位，空 TLV…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-deepen-009）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-009）。
- **误区 2：** 未核对版本与来源就引用参数：Android NFC NDEF 开发文档的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D17-deepen-009）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-deepen-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-deepen-009）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-deepen-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8066 示例：帧长 34 B、CRC16=0x3AE2、RSSI -76 dBm、退避 2 s、输入约 1386 token/输出约 506 token（示例单价折算 USD 0.001023） 仅作口径说明，上板需仪器与环境记录（D17-deepen-009）。纠正：首版只按单字节长度解析，遇到 0xFF 长长度（两字节）会把 0xFF 当长度并整体错位，空 TLV 0x00…（记录 D17-deepen-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-deepen-009）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-009）。

## 验收检查清单（D17-deepen-009）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-deepen-009）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-deepen-009）
- [ ] diff 仅包含必要改动且可逐行解释（D17-deepen-009）
- [ ] 耗时/token 估算口径与页内字段一致（D17-deepen-009）
- [ ] 明确标注 host-model 非开发板实测（D17-deepen-009）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-deepen-009）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-deepen-009）
- [ ] 已核对 Android NFC NDEF 开发文档的适用版本/章节并标注来源（D17-deepen-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-deepen-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-deepen-009）

## 关联阅读（D17-deepen-009）

- 基础页：[r05-009-ndef-uri.md](r05-009-ndef-uri.md)
- 同模块关联：[r05-deepen-002-coap-message-parse.md](r05-deepen-002-coap-message-parse.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与口径核对（D17-deepen-009）

以下来源用于「NFC NDEF TLV 长短长度解析主机模型」 口径核对（记录 D17-deepen-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-009）
- Android NFC NDEF 开发文档（NTAG 参考）：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-009）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-009）

---

**上一篇**：[NMEA ddmm.mmmm 坐标转十进制度主机模型](./r05-deepen-008-nmea-coord.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[IPv4 CIDR 子网/广播/可用主机计算主机模型](./r05-deepen-010-ipv4-cidr.md)
