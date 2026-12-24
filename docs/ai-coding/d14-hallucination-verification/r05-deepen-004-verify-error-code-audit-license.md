---
title: "深化：专题：错误码核验（GNSS/NFC/ESP-NOW）——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「 专题：错误码核验（GNSS/NFC/ESP-NOW）」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d14-hallucination-verification/r05-004-verify-error-code.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：错误码核验（GNSS/NFC/ESP-NOW）——审计证据、合规与许可

「深化：专题：错误码核验（GNSS/NFC/ESP-NOW）——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-deepen-004）。本页按审计证据、合规与许可组织：验收命令为 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…`，通过标准为「码值带栈/版本/符号」，核验日期 2026-12-16；算例口径种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627）。

## 本页信息卡：深化：专题：错误码核验（GNSS…（D14-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D14-deepen-004 |
| 主题焦点 | 审计证据、合规与许可：围绕「 专题：错误码核验（GNSS/NFC/ESP-NOW）」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-004 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D14-deepen-004 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D14-deepen-004 |
| 主验证命令 | `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` · 记录 D14-deepen-004 |
| 验收指标 | 码值带栈/版本/符号 · 记录 D14-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D14-deepen-004 |

## 关键字段与命令速查表：深化：专题：错误码核验（GNSS…（D14-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D14-deepen-004） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-deepen-004 的版本、链接与复查周期 |

## 可核验事实清单（D14-deepen-004）

- **事实 1：** Wi-Fi reason、ATT error、MQTT CONNACK/Reason Code、CoAP code、LwIP errno、TLS alert 各不相同。（D14-deepen-004）
- **事实 2：** 核验数值进制与符号（负数 errno、十六进制 reason），并注明归属栈与版本。（D14-deepen-004）
- **事实 3：** 符号名以头文件/规范为准，不凭记忆写含义。（D14-deepen-004）
- **事实 4：** 同一含义不同栈码值不同，回答必须带上下文。（D14-deepen-004）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D14-deepen-004）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D14-deepen-004）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D14-deepen-004）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D14-deepen-004）
- **事实 9：** 核验错误码来源、符号名、数值与含义，避免跨栈混淆：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D14-deepen-004）
- **事实 10：** 种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627）（D14-deepen-004）

## 场景拆解与适用边界：深化：专题：错误码核验（GNSS…（D14-deepen-004）

面向 GNSS/NFC/ESP-NOW 外设联调的「深化：专题：错误码核验（GNSS/NFC/ESP-NOW）——审计证据、合规与许可」（D14-deepen-004）：先列审计证据、合规与许可的输入/输出与判定阈值，再运行 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 对照结果。（记录 S4554-5110/1） 每条结论都对应 NMEA 0183 标准说明的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D14-deepen-004）。（记录 S4554-5110/2）

记录 D14-deepen-004 的关键前提：Wi-Fi reason、ATT error、MQTT CONNACK/Reason Code、CoAP code、LwIP errno、TLS alert 各不相同。（D14-deepen-004）；对应 S4554-5110 的证据文件。对 D14-deepen-004 的验收而言，符号名以头文件/规范为准，不凭记忆写含义。（D14-deepen-004）；核对通过后登记 S4554-5110。对 D14-deepen-004 而言，NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D14-deepen-004），这是后续判定与回归的依据（S4554-5110）。

在 GNSS/NFC/ESP-NOW 外设联调任务里，NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D14-deepen-004），随后用 D14-deepen-004/S4554-5110 的记录对照预期。结合审计证据、合规与许可，NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D14-deepen-004）；若与预期不符，按 S4554-5110 回到原始证据定位（D14-deepen-004）。本页 S4554-5110 复算样例：0xC6AA（CRC16）、122 B 载荷、-84 dBm、16 s、674/354 token、USD 0.000627，记录于 D14-deepen-004。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 NMEA 0183 标准说明的版本与访问日期。（记录 S4554-5110/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S4554-5110/4）

本页证据要求写明：种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627）（D14-deepen-004），并据此记录 S4554-5110。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t；在 D14-deepen-004 中以 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 复验并登记 S4554-5110。在 D14-deepen-004 的证据表中补一行：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端（编号 S4554-5110）。编号 S4554-5110（D14-deepen-004）的算例条件：CRC16=0xC6AA，帧长 122 B，信号 -84 dBm，重试退避 16 s，预算 674+354 token（USD 0.000627）。

本页 D14-deepen-004 的讨论边界限定在 GNSS/NFC/ESP-NOW 外设联调：不做无关 refactor，只围绕审计证据、合规与许可收集可验证证据，种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627）。（记录 S4554-5110/5） 本页 D14-deepen-004 的种子算例（S4554-5110）：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（USD 0.000627）。本页算例/预算口径：种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4554-5110/6）

对 D14-deepen-004 而言，典型故障现象：NMEA 校验和错误被丢弃，这是后续判定与回归的依据（S4554-5110）。执行审计证据、合规与许可时注意：日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47；最终由 D14-deepen-004 的清单核验（S4554-5110）。工作底稿里应保留这一条：日志样例：E (900) nmea: checksum mismatch got=0x2A expected=0x47（D14-deepen-004 / S4554-5110）（补充：见「深化：专题：错误码核验（GNSS/NFC/ESP-NOW）——审计证据、合规与许可」）。

## 方法要点（8 条）（D14-deepen-004）

1. **范围与完成定义。** 处理「深化：专题：错误码核验（GNSS/NFC/ESP-NOW）——审计证据、合规与许可」时先固定完成定义：以 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 复跑并满足「码值带栈/版本/符号」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D14-deepen-004：对象 GNSS/NFC/ESP-NOW 外设联调，方法审计证据、合规与许可，验收命令 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 NMEA 0183 标准说明，噪声日志先裁剪并保留行号。本页输入标识 verify-error-code-audit-license，来源锚点 NMEA 0183 标准说明，算例/预算种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627） 仅用于说明计算口径。核验口径 D14-deepen-004：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D14-deepen-004：先执行 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖码值带栈/版本/符号与异常路径；保留 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D14-deepen-004）：码值带栈/版本/符号；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D14-deepen-004）：把 HTTP 404 与 CoAP 4.04 混同；次级风险十进制/十六进制混淆。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D14-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D14-deepen-004）：下次重跑 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D14-deepen-004）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与审计证据、合规与许可的路径改写后执行，输出与版本需保存到证据目录（记录 D14-deepen-004）。

```bash
grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi/include/
grep -rn 'ERR_TIMEOUT' lwip/src/include/lwip/err.h
tshark -r cap.pcap -Y 'mqtt.msgtype == 2' -V | grep -i 'connect return'
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627）
sha256sum evidence_D14-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-deepen-004）

```json
{
  "topic": "verify-error-code",
  "domain": "gnss-nfc",
  "steps": [
    "确认错误码所属栈/芯片/版本。",
    "查头文件/规范原文。"
  ],
  "checks": [
    "码值带栈/版本/符号",
    "头文件/规范核对",
    "日志/抓包复现"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D14-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：错误码核验（GNSS/NFC…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：专题：错误码核验（GNSS/NFC…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：专题：错误码核验（GNSS/NFC…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：专题：错误码核验（GNSS/NFC…」核对：码值带栈/版本/符号 | 是否满足「码值带栈/版本/符号」 | 命令 `grep -rn 'WIFI_REASON_AUTH_FAIL' \$IDF_PATH… | 通过 / 需复核（D14-deepen-004） |
| 检查维度 5 | 「深化：专题：错误码核验（GNSS/NFC…」核对：头文件/规范核对 | 是否满足「头文件/规范核对」 | 命令 `grep -rn 'WIFI_REASON_AUTH_FAIL' \$IDF_PATH… | 通过 / 需复核（D14-deepen-004） |

## token/重试预算表（D14-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 674 token / 输出约 354 token | 按示例单价折算 USD 0.000627；种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -84 dBm，帧长 122 B，CRC16=0xC6AA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D14-deepen-004）

- **误区 1：** 把「把 HTTP 404 与 CoAP 4.04 混同」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-deepen-004）。纠正：十进制/十六进制混淆（记录 D14-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D14-deepen-004）。纠正：版本不同码值变化（记录 D14-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖十进制/十六进制混淆，必须保留失败输出与 diff（D14-deepen-004）。纠正：把 0 当错误（记录 D14-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4554 示例：帧长 122 B、CRC16=0xC6AA、RSSI -84 dBm、退避 16 s、输入约 674 token/输出约 354 token（示例单价折算 USD 0.000627） 仅作口径说明，上板需仪器与环境记录（D14-deepen-004）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D14-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-deepen-004）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D14-deepen-004）。

## 验收核对表（D14-deepen-004）

- [ ] 码值带栈/版本/符号（D14-deepen-004）
- [ ] 头文件/规范核对（D14-deepen-004）
- [ ] 日志/抓包复现（D14-deepen-004）
- [ ] 知识库更新（D14-deepen-004）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D14-deepen-004）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D14-deepen-004）
- [ ] 已保存 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 的原始输出、退出码与版本/日期（2026-12-16…（D14-deepen-004）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D14-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-deepen-004）

## 关联页面（D14-deepen-004）

- 基础页：[r05-004-verify-error-code.md](r05-004-verify-error-code.md)
- 同模块关联：[r05-deepen-006-verify-datasheet-citation-cross-tool.md](r05-deepen-006-verify-datasheet-citation-cross-tool.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 引用来源与核验（D14-deepen-004）

以下来源用于「深化：专题：错误码核验（GNSS/NFC/ESP-NOW…」 口径核对（记录 D14-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）

---

**上一篇**：[AT 指令核验——面向OTA 升级的操作与验收——团队席位、成本与退出迁移](./r05-deepen-003-verify-at-command-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT/TLS项目价格/版本/许可核验指南——版本升级回归](./r05-deepen-005-verify-price-version-upgrade-regression.md)
