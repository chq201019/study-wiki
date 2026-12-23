---
title: "GNSS/NFC/ESP-NOW项目修订日志与追溯指南"
description: "维护文档修订日志：改了什么、为什么、来源与影响页面；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d20", "维护与误区", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GNSS/NFC/ESP-NOW项目修订日志与追溯指南

「GNSS/NFC/ESP-NOW项目修订日志与追溯指南」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-new-010）。本页按修订日志与追溯组织：验收命令为 `python3 tools/revision_log_check.py docs/revision-log-r05.md`，通过标准为「修订字段完整」，核验日期 2026-12-16；算例口径种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894）。

## 输入与约束锚点：GNSS/NFC/ESP-NOW项目修订…（D20-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D20-new-010 |
| 主题焦点 | 维护文档修订日志：改了什么、为什么、来源与影响页面；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+… · 记录 D20-new-010 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D20-new-010 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D20-new-010 |
| 主验证命令 | `python3 tools/revision_log_check.py docs/revision-log-r05.md` · 记录 D20-new-010 |
| 验收指标 | 修订字段完整 · 记录 D20-new-010 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D20-new-010 |

## 寄存器与命令速查：GNSS/NFC/ESP-NOW项目修订日志…（D20-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D20-new-010） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-new-010 的版本、链接与复查周期 |

## 可核验事实（10 条）（D20-new-010）

- **事实 1：** 修订记录字段：日期、页面、变更摘要、原因（来源更新/纠错/新增）、核验人、关联链接。（D20-new-010）
- **事实 2：** 涉及过时结论的修订保留旧结论摘要并说明变更依据。（D20-new-010）
- **事实 3：** 批量修订生成汇总并抽样复核。（D20-new-010）
- **事实 4：** 修订日志与页面 frontmatter 的 updated/verified_at 一致。（D20-new-010）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D20-new-010）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D20-new-010）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D20-new-010）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D20-new-010）
- **事实 9：** 维护文档修订日志：改了什么、为什么、来源与影响页面：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D20-new-010）
- **事实 10：** 种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894）（D20-new-010）

## 对象拆解与边界：GNSS/NFC/ESP-NOW项目修订…（D20-new-010）

D20-new-010 把「GNSS/NFC/ESP-NOW项目修订日志与追溯指南」当作可验证工程：对象 GNSS/NFC/ESP-NOW 外设联调，方法修订日志与追溯，预算口径种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894）（补充：见「GNSS/NFC/ESP-NOW项目修订日志与追溯指南」）。（记录 S1204-8661/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S1204-8661/2）

记录 D20-new-010 的关键前提：NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D20-new-010）；对应 S1204-8661 的证据文件。对 D20-new-010 而言，NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D20-new-010），这是后续判定与回归的依据（S1204-8661）。复核清单第 D20-new-010 项：维护文档修订日志：改了什么、为什么、来源与影响页面：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D20-new-010）（编号 S1204-8661）。

面向 GNSS/NFC/ESP-NOW 外设联调的交叉验证：种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894）（D20-new-010），与 S1204-8661 对应的日志/抓包时间窗一并归档（D20-new-010）。在 GNSS/NFC/ESP-NOW 外设联调任务里，NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t，随后用 D20-new-010/S1204-8661 的记录对照预期。本页 D20-new-010 的种子算例（S1204-8661）：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（USD 0.000894）。

事实依据来自 NMEA 0183 标准说明与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…。（记录 S1204-8661/3） 完成后把本页 D20-new-010 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1204-8661/4）

围绕 D20-new-010，GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端；该条对应记录编号 S1204-8661。另一条可核验信息：典型故障现象：NMEA 校验和错误被丢弃；它决定 GNSS/NFC/ESP-NOW 外设联调的排错顺序与回退点（D20-new-010 / S1204-8661）。对 D20-new-010 而言，日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47，这是后续判定与回归的依据（S1204-8661）。本页 S1204-8661 复算样例：0x5474（CRC16）、12 B 载荷、-89 dBm、16 s、1524/364 token、USD 0.000894，记录于 D20-new-010。

D20-new-010 把「GNSS/NFC/ESP-NOW项目修订日志与追溯指南」当作可验证工程：对象 GNSS/NFC/ESP-NOW 外设联调，方法修订日志与追溯，预算口径种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894）（补充：见「GNSS/NFC/ESP-NOW项目修订日志与追溯指南」）。（记录 S1204-8661/5） 对 D20-new-010 的预算口径（S1204-8661）：输入 1524 token、输出 364 token、折算 USD 0.000894；伴随 0x5474/12 B/-89 dBm/16 s 的复算参数。遗留项须写清影响范围、临时绕过方式与到期复查日；D20-new-010 记录不得只留结论。（记录 S1204-8661/6）

本页证据要求写明：日志样例：E (900) nmea: checksum mismatch got=0x2A expected=0x47，并据此记录 S1204-8661。从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，涉及过时结论的修订保留旧结论摘要并说明变更依据。（D20-new-010）；D20-new-010 的复跑结果记入 S1204-8661。把以下内容写入 D20-new-010 的复现记录：修订日志与页面 frontmatter 的 updated/verified_at 一致。（D20-new-010）（S1204-8661）。

## 核心操作要点（8 条）（D20-new-010）

1. **范围与完成定义。** 处理「GNSS/NFC/ESP-NOW项目修订日志与追溯指南」时先固定完成定义：以 `python3 tools/revision_log_check.py docs/revision-log-r05.md` 复跑并满足「修订字段完整」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D20-new-010：对象 GNSS/NFC/ESP-NOW 外设联调，方法修订日志与追溯，验收命令 `python3 tools/revision_log_check.py docs/revision-log-r05.md`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 revision-log，来源锚点 NMEA 0183 标准说明，算例/预算种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894）。
3. **事实参数与口径。** 参数与寄存器以 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 为准，写清单位、位宽与条件（如 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…）；涉及写 1 清除/只读位需回读确认。核验口径 D20-new-010：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D20-new-010：先执行 `python3 tools/revision_log_check.py docs/revision-log-r05.md` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D20-new-010）：修订字段完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：改完不记录原因；次级风险：日志与页面日期不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D20-new-010）：改完不记录原因；次级风险日志与页面日期不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D20-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D20-new-010）：下次重跑 `python3 tools/revision_log_check.py docs/revision-log-r05.md`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D20-new-010）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与修订日志与追溯的路径改写后执行，输出与版本需保存到证据目录（记录 D20-new-010）。

```bash
python3 tools/revision_log_check.py docs/revision-log-r05.md
grep -n '2026-12-16' docs/revision-log-r05.md | wc -l
git log --stat -1
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894）
sha256sum evidence_D20-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-new-010）

```json
{
  "topic": "revision-log",
  "domain": "gnss-nfc",
  "steps": [
    "每次修改追加修订条目。",
    "批量修订生成清单。"
  ],
  "checks": [
    "修订字段完整",
    "页面/日志日期一致",
    "批量抽样核对"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D20-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「GNSS/NFC/ESP-NOW项目修订日志与追溯指…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「GNSS/NFC/ESP-NOW项目修订日志与追溯指…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「GNSS/NFC/ESP-NOW项目修订日志与追溯指…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「GNSS/NFC/ESP-NOW项目修订日志与追溯指…」核对：修订字段完整 | 是否满足「修订字段完整」 | 命令 `python3 tools/revision_log_check.py docs… | 通过 / 需复核（D20-new-010） |
| 检查维度 5 | 「GNSS/NFC/ESP-NOW项目修订日志与追溯指…」核对：页面/日志日期一致 | 是否满足「页面/日志日期一致」 | 命令 `python3 tools/revision_log_check.py docs… | 通过 / 需复核（D20-new-010） |

## 时间窗口与预算（D20-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1524 token / 输出约 364 token | 按示例单价折算 USD 0.000894；种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -89 dBm，帧长 12 B，CRC16=0x5474 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D20-new-010）

- **误区 1：** 把「改完不记录原因」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-new-010）。纠正：日志与页面日期不一致（记录 D20-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D20-new-010）。纠正：批量修改无汇总（记录 D20-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖日志与页面日期不一致，必须保留失败输出与 diff（D20-new-010）。纠正：删除旧结论无追溯（记录 D20-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1204 示例：帧长 12 B、CRC16=0x5474、RSSI -89 dBm、退避 16 s、输入约 1524 token/输出约 364 token（示例单价折算 USD 0.000894） 仅作口径说明，上板需仪器与环境记录（D20-new-010）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D20-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-new-010）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D20-new-010）。

## 验收核对表（D20-new-010）

- [ ] 修订字段完整（D20-new-010）
- [ ] 页面/日志日期一致（D20-new-010）
- [ ] 批量抽样核对（D20-new-010）
- [ ] 月度统计归档（D20-new-010）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D20-new-010）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D20-new-010）
- [ ] 已保存 `python3 tools/revision_log_check.py docs/revision-log-r05.md` 的原始输出、退出码与版本/日期（2026-12-16）（D20-new-010）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D20-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-new-010）

## 延伸阅读（D20-new-010）

- 同模块关联：[r05-008-sdk-version-watch.md](r05-008-sdk-version-watch.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 来源与访问日期（D20-new-010）

以下来源用于「GNSS/NFC/ESP-NOW项目修订日志与追溯指南」 口径核对（记录 D20-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-010）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-010）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-010）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-010）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-010）

---

**上一篇**：[专题：文档复查节奏与责任人（OTA 升级）](./r05-009-doc-revision-cadence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[易变信息巡查：OTA 升级实战——失败案例复盘](./r05-deepen-001-volatile-info-patrol-failure-postmortem.md)
