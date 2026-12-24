---
title: "深化：API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测"
description: "弱网与并发压测：围绕「API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d14-hallucination-verification/r05-008-verify-api-signature.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测

「深化：API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-deepen-008）。本页按弱网与并发压测组织：验收命令为 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…`，通过标准为「签名与头文件一致」，核验日期 2026-12-16；算例口径种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633）。

## 事实速查与参数表：深化：API/函数签名核验——面向GNS…（D14-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D14-deepen-008 |
| 主题焦点 | 弱网与并发压测：围绕「API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-008 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D14-deepen-008 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D14-deepen-008 |
| 主验证命令 | `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…` · 记录 D14-deepen-008 |
| 验收指标 | 签名与头文件一致 · 记录 D14-deepen-008 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D14-deepen-008 |

## 寄存器与命令速查：深化：API/函数签名核验——面向GNSS…（D14-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D14-deepen-008） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-deepen-008 的版本、链接与复查周期 |

## 本页事实清单（D14-deepen-008）

- **事实 1：** 核对 API 所属组件/头文件与 SDK 版本（如 ESP-IDF v5.x `esp_wifi_set_config`）。（D14-deepen-008）
- **事实 2：** 参数结构体字段与枚举值需对照头文件，不能凭旧版本记忆。（D14-deepen-008）
- **事实 3：** 返回值语义（ESP_OK=0、负错误码）与所有权/内存释放责任要写清。（D14-deepen-008）
- **事实 4：** 有疑问时写最小编译样例验证，而不是口头推断。（D14-deepen-008）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D14-deepen-008）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D14-deepen-008）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D14-deepen-008）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D14-deepen-008）
- **事实 9：** 核验 SDK API 名称、参数类型、返回值与头文件版本：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D14-deepen-008）
- **事实 10：** 种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633）（D14-deepen-008）

## 工程场景与边界条件：深化：API/函数签名核验——面向GNS…（D14-deepen-008）

D14-deepen-008 记录的对象为 GNSS/NFC/ESP-NOW 外设联调，主验证命令 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…`；本文用弱网与并发压测组织事实、操作与反例，种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633）。（记录 S4942-1214/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 NMEA 0183 标准说明的版本与访问日期。（记录 S4942-1214/2）

记录 D14-deepen-008 的关键前提：典型故障现象：GNSS 无定位/坐标跳变；对应 S4942-1214 的证据文件。对 D14-deepen-008 而言，典型故障现象：NFC 手机读不到标签，这是后续判定与回归的依据（S4942-1214）。工作底稿里应保留这一条：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A（D14-deepen-008 / S4942-1214）。

从风险控制角度，日志样例：E (900) nmea: checksum mismatch got=0x2A expected=0x47；在 D14-deepen-008 中把它写成失败注入或回归用例（S4942-1214）。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，对照头文件/官方文档核对签名与返回值；在 D14-deepen-008 中以 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…` 复验并登记 S4942-1214。对 D14-deepen-008 的预算口径（S4942-1214）：输入 1062 token、输出 262 token、折算 USD 0.000633；伴随 0x36EE/30 B/-87 dBm/4 s 的复算参数。

把正常与异常现象都转为可判定条目，并保存到 GNSS/NFC/ESP-NOW 外设联调的证据目录；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…（补充：见「深化：API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测」）。（记录 S4942-1214/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S4942-1214/4）

记录 D14-deepen-008 的关键前提：参数结构体字段与枚举值需对照头文件，不能凭旧版本记忆。（D14-deepen-008）；对应 S4942-1214 的证据文件。在 GNSS/NFC/ESP-NOW 外设联调任务里，有疑问时写最小编译样例验证，而不是口头推断。（D14-deepen-008），随后用 D14-deepen-008/S4942-1214 的记录对照预期。对 D14-deepen-008 的验收而言，NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D14-deepen-008）；核对通过后登记 S4942-1214。示例值核对行（D14-deepen-008 / S4942-1214）：30 B、CRC16=0x36EE、-87 dBm、退避 4 s、token 1062/262、费用 USD 0.000633。

本页 D14-deepen-008 处理「深化：API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测」，对象锁定为 GNSS/NFC/ESP-NOW 外设联调，方法以弱网与并发压测为主线，先固定种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633）。（记录 S4942-1214/5） 记录 D14-deepen-008/S4942-1214 的示例参数：30 B 帧、0x36EE 校验、-87 dBm、4 s 退避、1062/262 token（USD 0.000633）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测」）。（记录 S4942-1214/6）

围绕 D14-deepen-008，NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D14-deepen-008）；该条对应记录编号 S4942-1214。另一条可核验信息：种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633）（D14-deepen-008）；它决定 GNSS/NFC/ESP-NOW 外设联调的排错顺序与回退点（D14-deepen-008 / S4942-1214）。将 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t 列为 D14-deepen-008 的必填证据（编号 S4942-1214）。

## 落地步骤要点（8 条）（D14-deepen-008）

1. **范围与完成定义。** 处理「深化：API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测」时先固定完成定义：以 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…` 复跑并满足「签名与头文件一致」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D14-deepen-008：对象 GNSS/NFC/ESP-NOW 外设联调，方法弱网与并发压测，验收命令 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 verify-api-signature-weaknet-stress，来源锚点 NMEA 0183 标准说明，算例/预算种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633）。
3. **事实参数与口径。** 参数与寄存器以 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 为准，写清单位、位宽与条件（如 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…）；涉及写 1 清除/只读位需回读确认。核验口径 D14-deepen-008：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D14-deepen-008：先执行 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖签名与头文件一致与异常路径；保留 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D14-deepen-008）：签名与头文件一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D14-deepen-008）：API 已改名/弃用；次级风险参数结构体字段变化。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633） 记录。边界记录（D14-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D14-deepen-008）：下次重跑 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D14-deepen-008）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与弱网与并发压测的路径改写后执行，输出与版本需保存到证据目录（记录 D14-deepen-008）（补充：见「深化：API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测」）。

```bash
grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/include/ | head
grep -rn 'ESP_OK' $IDF_PATH/components/esp_common/include/esp_err.h | head
idf.py build
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633）
sha256sum evidence_D14-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-deepen-008）

```json
{
  "topic": "verify-api-signature",
  "domain": "gnss-nfc",
  "steps": [
    "给出 API 版本与头文件路径。",
    "对照头文件/官方文档核对签名与返回值。"
  ],
  "checks": [
    "签名与头文件一致",
    "最小样例可编译",
    "版本标注明确"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D14-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：API/函数签名核验——面向GNSS/NFC…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：API/函数签名核验——面向GNSS/NFC…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：API/函数签名核验——面向GNSS/NFC…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：API/函数签名核验——面向GNSS/NFC…」核对：签名与头文件一致 | 是否满足「签名与头文件一致」 | 命令 `grep -rn 'esp_wifi_set_config' \$IDF_PATH… | 通过 / 需复核（D14-deepen-008） |
| 检查维度 5 | 「深化：API/函数签名核验——面向GNSS/NFC…」核对：最小样例可编译 | 是否满足「最小样例可编译」 | 命令 `grep -rn 'esp_wifi_set_config' \$IDF_PATH… | 通过 / 需复核（D14-deepen-008） |

## 预算、重试与时间口径（D14-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1062 token / 输出约 262 token | 按示例单价折算 USD 0.000633；种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -87 dBm，帧长 30 B，CRC16=0x36EE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D14-deepen-008）

- **误区 1：** 把「API 已改名/弃用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-deepen-008）。纠正：参数结构体字段变化（记录 D14-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D14-deepen-008）。纠正：忽略返回值错误码（记录 D14-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖参数结构体字段变化，必须保留失败输出与 diff（D14-deepen-008）。纠正：示例缺少初始化前置步骤（记录 D14-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4942 示例：帧长 30 B、CRC16=0x36EE、RSSI -87 dBm、退避 4 s、输入约 1062 token/输出约 262 token（示例单价折算 USD 0.000633） 仅作口径说明，上板需仪器与环境记录（D14-deepen-008）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D14-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-deepen-008）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D14-deepen-008）。

## 放行检查（D14-deepen-008）

- [ ] 签名与头文件一致（D14-deepen-008）
- [ ] 最小样例可编译（D14-deepen-008）
- [ ] 版本标注明确（D14-deepen-008）
- [ ] 返回值和内存责任写清（D14-deepen-008）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D14-deepen-008）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D14-deepen-008）
- [ ] 已保存 `grep -rn 'esp_wifi_set_config' $IDF_PATH/components/esp_wifi/i…` 的原始输出、退出码与版本/日期（2026-12-16…（D14-deepen-008）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D14-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-deepen-008）

## 参考与互链（D14-deepen-008）

- 基础页：[r05-008-verify-api-signature.md](r05-008-verify-api-signature.md)
- 同模块关联：[r05-deepen-007-verify-pcap-decode-failure-postmortem.md](r05-deepen-007-verify-pcap-decode-failure-postmortem.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与口径核对（D14-deepen-008）

以下来源用于「深化：API/函数签名核验——面向GNSS/NFC…」 口径核对（记录 D14-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-008）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-008）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-008）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-008）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-008）

---

**上一篇**：[无线 OTA 升级、签名与回滚场景下的抓包解码核验——失败案例复盘](./r05-deepen-007-verify-pcap-decode-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：公式/单位与算例核验（MQTT/TLS）——自动化脚本与批处理](./r05-deepen-009-verify-formula-unit-automation.md)
