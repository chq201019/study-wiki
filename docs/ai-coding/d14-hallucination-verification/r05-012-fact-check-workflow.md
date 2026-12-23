---
title: "GNSS/NFC/ESP-NOW 外设联调场景下的事实核验工作流"
description: "把 AI 生成内容的核验拆成抽取事实→分级→查证→修订→留痕五步；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "gnss-nfc", "topic/gnss", "topic/nfc"]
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

# GNSS/NFC/ESP-NOW 外设联调场景下的事实核验工作流

「GNSS/NFC/ESP-NOW 外设联调场景下的事实核验工作流」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-012）。本页按事实核验工作流组织：验收命令为 `python3 tools/fact_extract.py page.md --out facts.json`，通过标准为「核验项/证据/结论可追溯」，核验日期 2026-12-16；算例口径种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619）。

## 输入与约束锚点：GNSS/NFC/ESP-NOW…（D14-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D14-new-012 |
| 主题焦点 | 把 AI 生成内容的核验拆成抽取事实→分级→查证→修订→留痕五步；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI… · 记录 D14-new-012 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D14-new-012 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D14-new-012 |
| 主验证命令 | `python3 tools/fact_extract.py page.md --out facts.json` · 记录 D14-new-012 |
| 验收指标 | 核验项/证据/结论可追溯 · 记录 D14-new-012 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D14-new-012 |

## 协议参数与错误码速查：GNSS/NFC/ESP-NOW…（D14-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D14-new-012） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-012 的版本、链接与复查周期 |

## 本页事实清单（D14-new-012）

- **事实 1：** 步骤：抽取可核验事实（型号/地址/参数/命令/价格）→ 标来源 → 分级查证 → 修订差异 → 记录复查日期。（D14-new-012）
- **事实 2：** 对易变事实（价格/版本/许可/链接）单独列表并按周期复查。（D14-new-012）
- **事实 3：** 核验不通过的结论立即更正并在页面追加修订说明，保留旧结论与日期。（D14-new-012）
- **事实 4：** 把常见幻觉（寄存器地址、错误码、API 签名、价格）加入自动检查/抽查集。（D14-new-012）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D14-new-012）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D14-new-012）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D14-new-012）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D14-new-012）
- **事实 9：** 把 AI 生成内容的核验拆成抽取事实→分级→查证→修订→留痕五步：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D14-new-012）
- **事实 10：** 种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619）（D14-new-012）

## 适用场景与风险边界：GNSS/NFC/ESP-NOW…（D14-new-012）

「GNSS/NFC/ESP-NOW 外设联调场景下的事实核验工作流」是 D14-new-012 的核心记录：对象 GNSS/NFC/ESP-NOW 外设联调，方法事实核验工作流，所有数值均标注来源/测试条件，种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619）。（记录 S5317-8498/1） 把正常与异常现象都转为可判定条目，并保存到 GNSS/NFC/ESP-NOW 外设联调的证据目录；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…。（记录 S5317-8498/2）

现场记录要点：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端；填写时附上 D14-new-012 与编号 S5317-8498。把以下内容写入 D14-new-012 的复现记录：典型故障现象：NMEA 校验和错误被丢弃（S5317-8498）。在 D14-new-012 的核查（编号 S5317-8498）中，日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47。

从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A；D14-new-012 的复跑结果记入 S5317-8498。执行事实核验工作流时注意：易变信息与稳定事实混在一起；最终由 D14-new-012 的清单核验（S5317-8498）。编号 S5317-8498（D14-new-012）的算例条件：CRC16=0x7935，帧长 45 B，信号 -77 dBm，重试退避 4 s，预算 1437+157 token（USD 0.000619）。

执行顺序采用单变量：先记录基线 `python3 tools/fact_extract.py page.md --out facts.json`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「GNSS/NFC/ESP-NOW 外设联调场景下的事实核验工作流」）。（记录 S5317-8498/3） 完成后把本页 D14-new-012 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S5317-8498/4）

将运行事实抽取脚本列出待核验项列为 D14-new-012 的必填证据（编号 S5317-8498）。针对事实核验工作流的落地：步骤：抽取可核验事实（型号/地址/参数/命令/价格）→ 标来源 → 分级查证 → 修订差异 → 记录复查日期。（D14-new-012）；把 D14-new-012 的判定结果写入 S5317-8498。对 D14-new-012 而言，核验不通过的结论立即更正并在页面追加修订说明，保留旧结论与日期。（D14-new-012），这是后续判定与回归的依据（S5317-8498）。对 D14-new-012 的预算口径（S5317-8498）：输入 1437 token、输出 157 token、折算 USD 0.000619；伴随 0x7935/45 B/-77 dBm/4 s 的复算参数。

页面 D14-new-012 面向需要交付结果的读者：核心是 GNSS/NFC/ESP-NOW 外设联调的事实核验工作流，参数按 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 核对，种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619）。（记录 S5317-8498/5） 示例值核对行（D14-new-012 / S5317-8498）：45 B、CRC16=0x7935、-77 dBm、退避 4 s、token 1437/157、费用 USD 0.000619。记录 D14-new-012 的下一步：按 `python3 tools/fact_extract.py page.md --out facts.json` 复跑并保存输出；若仍失败，把核验只打勾不给证据写成最小反例。（记录 S5317-8498/6）

本页证据要求写明：NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D14-new-012），并据此记录 S5317-8498。结合事实核验工作流，NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D14-new-012）；若与预期不符，按 S5317-8498 回到原始证据定位（D14-new-012）。在 D14-new-012 的核查（编号 S5317-8498）中，把 AI 生成内容的核验拆成抽取事实→分级→查证→修订→留痕五步：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D14-new-012）。

## 方法要点（8 条）（D14-new-012）

1. **范围与完成定义。** 处理「GNSS/NFC/ESP-NOW 外设联调场景下的事实核验工作流」时先固定完成定义：以 `python3 tools/fact_extract.py page.md --out facts.json` 复跑并满足「核验项/证据/结论可追溯」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D14-new-012：对象 GNSS/NFC/ESP-NOW 外设联调，方法事实核验工作流，验收命令 `python3 tools/fact_extract.py page.md --out facts.json`。
2. **输入证据与上下文。** 把 NMEA 0183 标准说明的适用版本、章节与本地 `python3 tools/fact_extract.py page.md --out facts.json` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fact-check-workflow，来源锚点 NMEA 0183 标准说明，算例/预算种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619）。
3. **事实参数与口径。** 引用官方来源 NMEA 0183 标准说明时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D14-new-012：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/fact_extract.py page.md --out facts.json` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D14-new-012：先执行 `python3 tools/fact_extract.py page.md --out facts.json` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验项/证据/结论可追溯与异常路径；保留 `python3 tools/fact_extract.py page.md --out facts.json` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D14-new-012）：核验项/证据/结论可追溯；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：核验只打勾不给证据；次级风险：易变信息与稳定事实混在一起。两者都应写成反例/失败注入并加入回归集。反例记录（D14-new-012）：核验只打勾不给证据；次级风险易变信息与稳定事实混在一起。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D14-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D14-new-012）：下次重跑 `python3 tools/fact_extract.py page.md --out facts.json`，更新来源日期与遗留项清单。

## 可执行示例与模板（D14-new-012）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与事实核验工作流的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-012）。

```bash
python3 tools/fact_extract.py page.md --out facts.json
python3 tools/fact_check.py facts.json --sources evidence.json
python3 tools/volatile_review.py --since 2026-09-01
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619）
sha256sum evidence_D14-new-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-012）

```json
{
  "topic": "fact-check-workflow",
  "domain": "gnss-nfc",
  "steps": [
    "运行事实抽取脚本列出待核验项。",
    "按来源分级逐项查证并记录证据。"
  ],
  "checks": [
    "核验项/证据/结论可追溯",
    "易变信息单独跟踪",
    "修订留痕"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D14-new-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「GNSS/NFC/ESP-NOW 外设联调场景下的事…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「GNSS/NFC/ESP-NOW 外设联调场景下的事…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「GNSS/NFC/ESP-NOW 外设联调场景下的事…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「GNSS/NFC/ESP-NOW 外设联调场景下的事…」核对：核验项/证据/结论可追溯 | 是否满足「核验项/证据/结论可追溯」 | 命令 `python3 tools/fact_extract.py page.md --out… | 通过 / 需复核（D14-new-012） |
| 检查维度 5 | 「GNSS/NFC/ESP-NOW 外设联调场景下的事…」核对：易变信息单独跟踪 | 是否满足「易变信息单独跟踪」 | 命令 `python3 tools/fact_extract.py page.md --out… | 通过 / 需复核（D14-new-012） |

## 预算与权限边界表（D14-new-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1437 token / 输出约 157 token | 按示例单价折算 USD 0.000619；种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -77 dBm，帧长 45 B，CRC16=0x7935 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D14-new-012）

- **误区 1：** 把「核验只打勾不给证据」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-012）。纠正：易变信息与稳定事实混在一起（记录 D14-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D14-new-012）。纠正：修订不留痕（记录 D14-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖易变信息与稳定事实混在一起，必须保留失败输出与 diff（D14-new-012）。纠正：只抽一次样本不复查（记录 D14-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5317 示例：帧长 45 B、CRC16=0x7935、RSSI -77 dBm、退避 4 s、输入约 1437 token/输出约 157 token（示例单价折算 USD 0.000619） 仅作口径说明，上板需仪器与环境记录（D14-new-012）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D14-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-012）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D14-new-012）。

## 交付前自查（D14-new-012）

- [ ] 核验项/证据/结论可追溯（D14-new-012）
- [ ] 易变信息单独跟踪（D14-new-012）
- [ ] 修订留痕（D14-new-012）
- [ ] 通过率与抽样记录（D14-new-012）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D14-new-012）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D14-new-012）
- [ ] 已保存 `python3 tools/fact_extract.py page.md --out facts.json` 的原始输出、退出码与版本/日期（2026-12-16）（D14-new-012）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D14-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-012）

## 参考与互链（D14-new-012）

- 同模块关联：[r05-002-verify-protocol-field.md](r05-002-verify-protocol-field.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与核验日期（D14-new-012）

以下来源用于「GNSS/NFC/ESP-NOW 外设联调场景下的事实核验工作流」 口径核对（记录 D14-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-012）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-012）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-012）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-012）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-012）

---

**上一篇**：[来源可信度分级：OTA 升级实战](./r05-011-source-grading.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发](./r05-deepen-001-verify-register-address-mcp-perm.md)
