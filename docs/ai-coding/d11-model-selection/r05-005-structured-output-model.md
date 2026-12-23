---
title: "GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南"
description: "比较模型按 JSON Schema/固定模板输出并保证可解析的能力；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "gnss-nfc", "topic/gnss", "topic/nfc"]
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

# GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南

「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-new-005）。本页按结构化输出稳定性选型组织：验收命令为 `python3 tools/json_bench.py --model modelA --schema schemas/wi…`，通过标准为「3 轮解析通过率 ≥99%」，核验日期 2026-12-16；算例口径种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509）。

## 场景事实卡：GNSS/NFC/ESP-NOW项目结构…（D11-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D11-new-005 |
| 主题焦点 | 比较模型按 JSON Schema/固定模板输出并保证可解析的能力；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI… · 记录 D11-new-005 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D11-new-005 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D11-new-005 |
| 主验证命令 | `python3 tools/json_bench.py --model modelA --schema schemas/wi…` · 记录 D11-new-005 |
| 验收指标 | 3 轮解析通过率 ≥99% · 记录 D11-new-005 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D11-new-005 |

## 协议参数与错误码速查：GNSS/NFC/ESP-NOW项目结构化输…（D11-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D11-new-005） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-new-005 的版本、链接与复查周期 |

## 具体事实（10 项）（D11-new-005）

- **事实 1：** 测试指标：json.loads 通过率、字段完整率、枚举合法率、数值单位/范围正确率。（D11-new-005）
- **事实 2：** 结构化输出可用服务端 JSON mode/schema 约束或提示+校验重试；记录重试次数。（D11-new-005）
- **事实 3：** 复杂嵌套 schema 容易字段缺失，优先扁平、字段少、语义明确的 schema。（D11-new-005）
- **事实 4：** 用同一批 30 条任务连续运行 3 次测稳定性而非单次成功。（D11-new-005）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D11-new-005）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D11-new-005）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D11-new-005）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D11-new-005）
- **事实 9：** 比较模型按 JSON Schema/固定模板输出并保证可解析的能力：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D11-new-005）
- **事实 10：** 种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509）（D11-new-005）

## 问题背景与适用边界：GNSS/NFC/ESP-NOW项目结构…（D11-new-005）

页面 D11-new-005 以 GNSS/NFC/ESP-NOW 外设联调为中心，不做范围外改动；主线结构化输出稳定性选型，种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509）。（记录 S1611-5137/1） 把正常与异常现象都转为可判定条目，并保存到 GNSS/NFC/ESP-NOW 外设联调的证据目录；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…。（记录 S1611-5137/2）

在 D11-new-005 的核查（编号 S1611-5137）中，用同一批 30 条任务连续运行 3 次测稳定性而非单次成功。（D11-new-005）。把以下内容写入 D11-new-005 的复现记录：NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D11-new-005）（S1611-5137）。现场核对项（D11-new-005）：NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D11-new-005），同时保留 S1611-5137 的原始输出。

面向 GNSS/NFC/ESP-NOW 外设联调，比较模型按 JSON Schema/固定模板输出并保证可解析的能力：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D11-new-005）；若偏差超阈值，按 D11-new-005 的步骤回退（S1611-5137）。把上述事实落到 GNSS/NFC/ESP-NOW 外设联调场景：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道，最终以 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 输出复核（D11-new-005 / S1611-5137）。示例值核对行（D11-new-005 / S1611-5137）：59 B、CRC16=0xCCDB、-56 dBm、退避 2 s、token 531/291、费用 USD 0.000509（补充：见「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」）。（记录 S1611-5137/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D11-new-005 记录不得只留结论。（记录 S1611-5137/4）

对 D11-new-005 而言，GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现，这是后续判定与回归的依据（S1611-5137）。面向 GNSS/NFC/ESP-NOW 外设联调的交叉验证：典型故障现象：GNSS 无定位/坐标跳变，与 S1611-5137 对应的日志/抓包时间窗一并归档（D11-new-005）。复核 D11-new-005 时逐字确认：典型故障现象：NFC 手机读不到标签（S1611-5137）。示例值核对行（D11-new-005 / S1611-5137）：59 B、CRC16=0xCCDB、-56 dBm、退避 2 s、token 531/291、费用 USD 0.000509（补充：见「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」）。

「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」是 D11-new-005 的核心记录：对象 GNSS/NFC/ESP-NOW 外设联调，方法结构化输出稳定性选型，所有数值均标注来源/测试条件，种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509）。（记录 S1611-5137/5） 示例值核对行（D11-new-005 / S1611-5137）：59 B、CRC16=0xCCDB、-56 dBm、退避 2 s、token 531/291、费用 USD 0.000509。遗留项须写清影响范围、临时绕过方式与到期复查日；D11-new-005 记录不得只留结论。（记录 S1611-5137/6）

围绕 D11-new-005，日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A；该条对应记录编号 S1611-5137。从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，3 轮解析通过率 ≥99%；D11-new-005 的复跑结果记入 S1611-5137。把以下内容写入 D11-new-005 的复现记录：对候选模型跑 3 轮统计解析/字段正确率（S1611-5137）。

## 核心操作要点（8 条）（D11-new-005）

1. **范围与完成定义。** 处理「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」时先固定完成定义：以 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 复跑并满足「3 轮解析通过率 ≥99%」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D11-new-005：对象 GNSS/NFC/ESP-NOW 外设联调，方法结构化输出稳定性选型，验收命令 `python3 tools/json_bench.py --model modelA --schema schemas/wi…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 NMEA 0183 标准说明，噪声日志先裁剪并保留行号。本页输入标识 structured-output-model，来源锚点 NMEA 0183 标准说明，算例/预算种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509）。
3. **事实参数与口径。** 引用官方来源 NMEA 0183 标准说明时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D11-new-005：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D11-new-005：先执行 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 3 轮解析通过率 ≥99% 与异常路径；保留 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D11-new-005）：3 轮解析通过率 ≥99%；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D11-new-005）：只跑一次偶发成功当稳定；次级风险 schema 过于复杂。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509） 记录。边界记录（D11-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D11-new-005）：下次重跑 `python3 tools/json_bench.py --model modelA --schema schemas/wi…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D11-new-005）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与结构化输出稳定性选型的路径改写后执行，输出与版本需保存到证据目录（记录 D11-new-005）。

```bash
python3 tools/json_bench.py --model modelA --schema schemas/wifi_report.json --runs 3
python3 -m jsonschema -i out.json schema.json
pytest tests/test_schema_validation.py -q
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509）
sha256sum evidence_D11-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-new-005）

```json
{
  "topic": "structured-output-model",
  "domain": "gnss-nfc",
  "steps": [
    "定义 schema 与校验器。",
    "对候选模型跑 3 轮统计解析/字段正确率。"
  ],
  "checks": [
    "3 轮解析通过率 ≥99%",
    "字段正确率达标",
    "失败原因有分类"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D11-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「GNSS/NFC/ESP-NOW项目结构化输出稳定性…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「GNSS/NFC/ESP-NOW项目结构化输出稳定性…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「GNSS/NFC/ESP-NOW项目结构化输出稳定性…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「GNSS/NFC/ESP-NOW项目结构化输出稳定性…」核对：3 轮解析通过率 ≥99% | 是否满足「3 轮解析通过率 ≥99%」 | 命令 `python3 tools/json_bench.py --model modelA… | 通过 / 需复核（D11-new-005） |
| 检查维度 5 | 「GNSS/NFC/ESP-NOW项目结构化输出稳定性…」核对：字段正确率达标 | 是否满足「字段正确率达标」 | 命令 `python3 tools/json_bench.py --model modelA… | 通过 / 需复核（D11-new-005） |

## 时间窗口与预算（D11-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 531 token / 输出约 291 token | 按示例单价折算 USD 0.000509；种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -56 dBm，帧长 59 B，CRC16=0xCCDB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D11-new-005）

- **误区 1：** 把「只跑一次偶发成功当稳定」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-new-005）。纠正：schema 过于复杂（记录 D11-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D11-new-005）。纠正：未处理截断/尾随逗号（记录 D11-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 schema 过于复杂，必须保留失败输出与 diff（D11-new-005）。纠正：数值单位未校验（记录 D11-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1611 示例：帧长 59 B、CRC16=0xCCDB、RSSI -56 dBm、退避 2 s、输入约 531 token/输出约 291 token（示例单价折算 USD 0.000509） 仅作口径说明，上板需仪器与环境记录（D11-new-005）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D11-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-new-005）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D11-new-005）。

## 放行检查（D11-new-005）

- [ ] 3 轮解析通过率 ≥99%（D11-new-005）
- [ ] 字段正确率达标（D11-new-005）
- [ ] 失败原因有分类（D11-new-005）
- [ ] 有重试上限（D11-new-005）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D11-new-005）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D11-new-005）
- [ ] 已保存 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 的原始输出、退出码与版本/日期（2026-12-16…（D11-new-005）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D11-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-new-005）

## 关联阅读（D11-new-005）

- 配套深化页：[r05-deepen-005-structured-output-model-routing-context.md](r05-deepen-005-structured-output-model-routing-context.md)
- 同模块关联：[r05-002-long-context-pcap.md](r05-002-long-context-pcap.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 来源与核验日期（D11-new-005）

以下来源用于「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」 口径核对（记录 D11-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-005）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-005）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-005）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-005）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-005）

---

**上一篇**：[专题：工具调用能力选型（OTA 升级）](./r05-004-tool-calling-model.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中文术语一致性选型：MQTT/TLS 实战](./r05-006-chinese-terminology-model.md)
