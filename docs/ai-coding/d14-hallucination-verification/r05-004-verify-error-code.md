---
title: " 专题：错误码核验（GNSS/NFC/ESP-NOW）"
description: "核验错误码来源、符号名、数值与含义，避免跨栈混淆；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…（核验日期 2026-12-16）。"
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

# 专题：错误码核验（GNSS/NFC/ESP-NOW）

「 专题：错误码核验（GNSS/NFC/ESP-NOW）」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-004）。本页按错误码核验组织：验收命令为 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…`，通过标准为「码值带栈/版本/符号」，核验日期 2026-12-16；算例口径种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607）。

## 场景事实卡：专题：错误码核验（GNSS…（D14-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D14-new-004 |
| 主题焦点 | 核验错误码来源、符号名、数值与含义，避免跨栈混淆；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+… · 记录 D14-new-004 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D14-new-004 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D14-new-004 |
| 主验证命令 | `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` · 记录 D14-new-004 |
| 验收指标 | 码值带栈/版本/符号 · 记录 D14-new-004 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D14-new-004 |

## 协议字段与现象速查：专题：错误码核验（GNSS/NFC…（D14-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D14-new-004） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-004 的版本、链接与复查周期 |

## 事实与参数记录（D14-new-004）

- **事实 1：** Wi-Fi reason、ATT error、MQTT CONNACK/Reason Code、CoAP code、LwIP errno、TLS alert 各不相同。（D14-new-004）
- **事实 2：** 核验数值进制与符号（负数 errno、十六进制 reason），并注明归属栈与版本。（D14-new-004）
- **事实 3：** 符号名以头文件/规范为准，不凭记忆写含义。（D14-new-004）
- **事实 4：** 同一含义不同栈码值不同，回答必须带上下文。（D14-new-004）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D14-new-004）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D14-new-004）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D14-new-004）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D14-new-004）
- **事实 9：** 核验错误码来源、符号名、数值与含义，避免跨栈混淆：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D14-new-004）
- **事实 10：** 种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607）（D14-new-004）

## 工程场景与边界条件：专题：错误码核验（GNSS…（D14-new-004）

本页 D14-new-004 处理「 专题：错误码核验（GNSS/NFC/ESP-NOW）」，对象锁定为 GNSS/NFC/ESP-NOW 外设联调，方法以错误码核验为主线，先固定种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607）。（记录 S4541-4835/1） 把正常与异常现象都转为可判定条目，并保存到 GNSS/NFC/ESP-NOW 外设联调的证据目录；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…。（记录 S4541-4835/2）

在 D14-new-004 的核查（编号 S4541-4835）中，种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607）（D14-new-004）。复核 D14-new-004 时逐字确认：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t（S4541-4835）。现场记录要点：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端；填写时附上 D14-new-004 与编号 S4541-4835。

执行错误码核验时注意：典型故障现象：GNSS 无定位/坐标跳变；最终由 D14-new-004 的清单核验（S4541-4835）。执行错误码核验时注意：典型故障现象：NFC 手机读不到标签；最终由 D14-new-004 的清单核验（S4541-4835）。记录 D14-new-004/S4541-4835 的示例参数：109 B 帧、0x98AD 校验、-71 dBm、2 s 退避、661/341 token（USD 0.000607）（补充：见「 专题：错误码核验（GNSS/NFC/ESP-NOW）」）。

团队复用时把本页的检查清单和模板放入 GNSS/NFC/ESP-NOW 外设联调的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「 专题：错误码核验（GNSS/NFC/ESP-NOW）」）。（记录 S4541-4835/3） 完成后把本页 D14-new-004 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4541-4835/4）

本页证据要求写明：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A，并据此记录 S4541-4835。面向 GNSS/NFC/ESP-NOW 外设联调，把 HTTP 404 与 CoAP 4.04 混同；若偏差超阈值，按 D14-new-004 的步骤回退（S4541-4835）。现场核对项（D14-new-004）：Wi-Fi reason、ATT error、MQTT CONNACK/Reason Code、CoAP code、LwIP errno、TLS alert 各不相同。（D14-new-004），同时保留 S4541-4835 的原始输出。记录 D14-new-004/S4541-4835 的示例参数：109 B 帧、0x98AD 校验、-71 dBm、2 s 退避、661/341 token（USD 0.000607）（补充：见「 专题：错误码核验（GNSS/NFC/ESP-NOW）」）。

D14-new-004 记录的对象为 GNSS/NFC/ESP-NOW 外设联调，主验证命令 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…`；本文用错误码核验组织事实、操作与反例，种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607）。（记录 S4541-4835/5） 编号 S4541-4835（D14-new-004）的算例条件：CRC16=0x98AD，帧长 109 B，信号 -71 dBm，重试退避 2 s，预算 661+341 token（USD 0.000607）。记录 D14-new-004 的下一步：按 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 复跑并保存输出；若仍失败，把把 HTTP 404 与 CoAP 4.04 混同写成最小反例。（记录 S4541-4835/6）

围绕 D14-new-004，符号名以头文件/规范为准，不凭记忆写含义。（D14-new-004）；该条对应记录编号 S4541-4835。面向 GNSS/NFC/ESP-NOW 外设联调，NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D14-new-004）；若偏差超阈值，按 D14-new-004 的步骤回退（S4541-4835）。工作底稿里应保留这一条：NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D14-new-004）（D14-new-004 / S4541-4835）。

## 方法要点（8 条）（D14-new-004）

1. **范围与完成定义。** 「 专题：错误码核验（GNSS/NFC/ESP-NOW）」的第一约束是边界：对象 GNSS/NFC/ESP-NOW 外设联调，方法错误码核验，禁止把示例值当实测，任何范围外优化另立任务。记录 D14-new-004：对象 GNSS/NFC/ESP-NOW 外设联调，方法错误码核验，验收命令 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 verify-error-code，来源锚点 NMEA 0183 标准说明，算例/预算种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607）。
3. **事实参数与口径。** 引用官方来源 NMEA 0183 标准说明时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D14-new-004：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D14-new-004：先执行 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D14-new-004）：码值带栈/版本/符号；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D14-new-004）：把 HTTP 404 与 CoAP 4.04 混同；次级风险十进制/十六进制混淆。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D14-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D14-new-004）：下次重跑 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D14-new-004）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与错误码核验的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-004）。

```bash
grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi/include/
grep -rn 'ERR_TIMEOUT' lwip/src/include/lwip/err.h
tshark -r cap.pcap -Y 'mqtt.msgtype == 2' -V | grep -i 'connect return'
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607）
sha256sum evidence_D14-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-004）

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

## 记录与判定表（D14-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：错误码核验（GNSS/NFC…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「 专题：错误码核验（GNSS/NFC…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「 专题：错误码核验（GNSS/NFC…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「 专题：错误码核验（GNSS/NFC…」核对：码值带栈/版本/符号 | 是否满足「码值带栈/版本/符号」 | 命令 `grep -rn 'WIFI_REASON_AUTH_FAIL' \$IDF_PATH… | 通过 / 需复核（D14-new-004） |
| 检查维度 5 | 「 专题：错误码核验（GNSS/NFC…」核对：头文件/规范核对 | 是否满足「头文件/规范核对」 | 命令 `grep -rn 'WIFI_REASON_AUTH_FAIL' \$IDF_PATH… | 通过 / 需复核（D14-new-004） |

## 成本与时间口径（D14-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 661 token / 输出约 341 token | 按示例单价折算 USD 0.000607；种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -71 dBm，帧长 109 B，CRC16=0x98AD | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D14-new-004）

- **误区 1：** 把「把 HTTP 404 与 CoAP 4.04 混同」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-004）。纠正：十进制/十六进制混淆（记录 D14-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D14-new-004）。纠正：版本不同码值变化（记录 D14-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖十进制/十六进制混淆，必须保留失败输出与 diff（D14-new-004）。纠正：把 0 当错误（记录 D14-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4541 示例：帧长 109 B、CRC16=0x98AD、RSSI -71 dBm、退避 2 s、输入约 661 token/输出约 341 token（示例单价折算 USD 0.000607） 仅作口径说明，上板需仪器与环境记录（D14-new-004）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D14-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-004）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D14-new-004）。

## 放行检查（D14-new-004）

- [ ] 码值带栈/版本/符号（D14-new-004）
- [ ] 头文件/规范核对（D14-new-004）
- [ ] 日志/抓包复现（D14-new-004）
- [ ] 知识库更新（D14-new-004）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D14-new-004）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D14-new-004）
- [ ] 已保存 `grep -rn 'WIFI_REASON_AUTH_FAIL' $IDF_PATH/components/esp_wifi…` 的原始输出、退出码与版本/日期（2026-12-16…（D14-new-004）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D14-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-004）

## 相关条目（D14-new-004）

- 配套深化页：[r05-deepen-004-verify-error-code-audit-license.md](r05-deepen-004-verify-error-code-audit-license.md)
- 同模块关联：[r05-012-fact-check-workflow.md](r05-012-fact-check-workflow.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与访问日期（D14-new-004）

以下来源用于「 专题：错误码核验（GNSS/NFC/ESP-NOW）」 口径核对（记录 D14-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-004）

---

**上一篇**：[AT 指令核验——面向OTA 升级的操作与验收](./r05-003-verify-at-command.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT/TLS项目价格/版本/许可核验指南](./r05-005-verify-price-version.md)
