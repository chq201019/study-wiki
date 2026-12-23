---
title: "深化：过期价格/许可清理：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「过期价格/许可清理：GNSS/NFC/ESP-NOW 实战」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d20", "维护与误区", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d20-maintenance-antipatterns/r05-006-stale-price-license.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 过期价格/许可清理：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱

「深化：过期价格/许可清理：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-deepen-006）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20`，通过标准为「价格含来源/日期」，核验日期 2026-12-16；算例口径种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908）。

## 场景事实卡：深化：过期价格/许可清理：GNSS…（D20-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D20-deepen-006 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「过期价格/许可清理：GNSS/NFC/ESP-NOW 实战」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-006 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D20-deepen-006 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D20-deepen-006 |
| 主验证命令 | `grep -rnE 'MIT 许可\|75\+\|旧套餐名' docs/ai-coding/ \| head -20` · 记录 D20-deepen-006 |
| 验收指标 | 价格含来源/日期 · 记录 D20-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D20-deepen-006 |

## 故障现象与参数对照：深化：过期价格/许可清理：GNSS/NFC…（D20-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D20-deepen-006） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-deepen-006 的版本、链接与复查周期 |

## 可核验事实清单（D20-deepen-006）

- **事实 1：** 按工具/模型整理官方当前价格/许可/套餐，标注访问日期。（D20-deepen-006）
- **事实 2：** 旧价格不直接删除结论，而是更正并留修订说明。（D20-deepen-006）
- **事实 3：** 区分客户端开源许可与模型/服务商业条款（如 opencode 以官方仓库 LICENSE 为准）。（D20-deepen-006）
- **事实 4：** 抽查全库遗留旧数字/旧许可关键词并清零。（D20-deepen-006）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D20-deepen-006）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D20-deepen-006）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D20-deepen-006）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D20-deepen-006）
- **事实 9：** 清理文档中过期的价格档位、许可描述与套餐名称：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D20-deepen-006）
- **事实 10：** 种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908）（D20-deepen-006）

## 工程边界与上下文：深化：过期价格/许可清理：GNSS…（D20-deepen-006）

「深化：过期价格/许可清理：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱」是 D20-deepen-006 的核心记录：对象 GNSS/NFC/ESP-NOW 外设联调，方法抓包/串口命令审批与沙箱，所有数值均标注来源/测试条件，种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908）。（记录 S0829-8282/1） 如果 NMEA 0183 标准说明的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S0829-8282/2）

记录 D20-deepen-006 的关键前提：典型故障现象：NMEA 校验和错误被丢弃；对应 S0829-8282 的证据文件。记录 D20-deepen-006 的关键前提：日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47；对应 S0829-8282 的证据文件。把以下内容写入 D20-deepen-006 的复现记录：日志样例：E (900) nmea: checksum mismatch got=0x2A expected=0x47（S0829-8282）。

执行抓包/串口命令审批与沙箱时注意：生成价格/许可关键词命中清单；最终由 D20-deepen-006 的清单核验（S0829-8282）。面向 GNSS/NFC/ESP-NOW 外设联调，按工具/模型整理官方当前价格/许可/套餐，标注访问日期。（D20-deepen-006）；若偏差超阈值，按 D20-deepen-006 的步骤回退（S0829-8282）。编号 S0829-8282（D20-deepen-006）的算例条件：CRC16=0x122D，帧长 117 B，信号 -44 dBm，重试退避 16 s，预算 1149+469 token（USD 0.000908）。

团队复用时把本页的检查清单和模板放入 GNSS/NFC/ESP-NOW 外设联调的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：过期价格/许可清理：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱」）。（记录 S0829-8282/3） 本页算例/预算口径：种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S0829-8282/4）

在 D20-deepen-006 的核查（编号 S0829-8282）中，区分客户端开源许可与模型/服务商业条款（如 opencode 以官方仓库 LICENSE 为准）。（D20-deepen-006）。在 GNSS/NFC/ESP-NOW 外设联调任务里，NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D20-deepen-006），随后用 D20-deepen-006/S0829-8282 的记录对照预期。具体到 D20-deepen-006：NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D20-deepen-006）。记录 D20-deepen-006/S0829-8282 的示例参数：117 B 帧、0x122D 校验、-44 dBm、16 s 退避、1149/469 token（USD 0.000908）。

页面 D20-deepen-006 以 GNSS/NFC/ESP-NOW 外设联调为中心，不做范围外改动；主线抓包/串口命令审批与沙箱，种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908）。（记录 S0829-8282/5） 本页 D20-deepen-006 的种子算例（S0829-8282）：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（USD 0.000908）。遗留项须写清影响范围、临时绕过方式与到期复查日；D20-deepen-006 记录不得只留结论。（记录 S0829-8282/6）

复核 D20-deepen-006 时逐字确认：清理文档中过期的价格档位、许可描述与套餐名称：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D20-deepen-006）（S0829-8282）。针对抓包/串口命令审批与沙箱的落地：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道；把 D20-deepen-006 的判定结果写入 S0829-8282。具体到 D20-deepen-006：GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现。

## 实践要点速览（8 条）（D20-deepen-006）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20` 的退出码/摘要，再决定是否修改配置或代码。记录 D20-deepen-006：对象 GNSS/NFC/ESP-NOW 外设联调，方法抓包/串口命令审批与沙箱，验收命令 `grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 NMEA 0183 标准说明，噪声日志先裁剪并保留行号。本页输入标识 stale-price-license-capture-perm，来源锚点 NMEA 0183 标准说明，算例/预算种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908）。
3. **事实参数与口径。** 参数与寄存器以 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 为准，写清单位、位宽与条件（如 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…）；涉及写 1 清除/只读位需回读确认。核验口径 D20-deepen-006：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D20-deepen-006：先执行 `grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D20-deepen-006）：价格含来源/日期；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D20-deepen-006）：复制旧文章价格；次级风险开源许可与服务条款混淆。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D20-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D20-deepen-006）：下次重跑 `grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D20-deepen-006）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D20-deepen-006）（补充：见「深化：过期价格/许可清理：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱」）。

```bash
grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20
curl -sL https://aider.chat/docs/ | head -10
python3 tools/volatile_review.py --keywords price,license
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908）
sha256sum evidence_D20-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-deepen-006）

```json
{
  "topic": "stale-price-license",
  "domain": "gnss-nfc",
  "steps": [
    "生成价格/许可关键词命中清单。",
    "对照官方页面更新。"
  ],
  "checks": [
    "价格含来源/日期",
    "条款区分清楚",
    "旧表述复扫 0"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D20-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：过期价格/许可清理：GNSS/NFC…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：过期价格/许可清理：GNSS/NFC…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：过期价格/许可清理：GNSS/NFC…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：过期价格/许可清理：GNSS/NFC…」核对：价格含来源/日期 | 是否满足「价格含来源/日期」 | 命令 `grep -rnE 'MIT 许可\|75\+\|旧套餐名' docs/ai-coding/… | 通过 / 需复核（D20-deepen-006） |
| 检查维度 5 | 「深化：过期价格/许可清理：GNSS/NFC…」核对：条款区分清楚 | 是否满足「条款区分清楚」 | 命令 `grep -rnE 'MIT 许可\|75\+\|旧套餐名' docs/ai-coding/… | 通过 / 需复核（D20-deepen-006） |

## 预算、重试与时间口径（D20-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1149 token / 输出约 469 token | 按示例单价折算 USD 0.000908；种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -44 dBm，帧长 117 B，CRC16=0x122D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D20-deepen-006）

- **误区 1：** 把「复制旧文章价格」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-deepen-006）。纠正：开源许可与服务条款混淆（记录 D20-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D20-deepen-006）。纠正：只改新页不修旧页（记录 D20-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖开源许可与服务条款混淆，必须保留失败输出与 diff（D20-deepen-006）。纠正：修订无日期/来源（记录 D20-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 829 示例：帧长 117 B、CRC16=0x122D、RSSI -44 dBm、退避 16 s、输入约 1149 token/输出约 469 token（示例单价折算 USD 0.000908） 仅作口径说明，上板需仪器与环境记录（D20-deepen-006）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D20-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-deepen-006）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D20-deepen-006）。

## 放行检查（D20-deepen-006）

- [ ] 价格含来源/日期（D20-deepen-006）
- [ ] 条款区分清楚（D20-deepen-006）
- [ ] 旧表述复扫 0（D20-deepen-006）
- [ ] 修订记录留痕（D20-deepen-006）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D20-deepen-006）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D20-deepen-006）
- [ ] 已保存 `grep -rnE 'MIT 许可|75\+|旧套餐名' docs/ai-coding/ | head -20` 的原始输出、退出码与版本/日期（2026-12-16）（D20-deepen-006）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D20-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-deepen-006）

## 延伸阅读（D20-deepen-006）

- 基础页：[r05-006-stale-price-license.md](r05-006-stale-price-license.md)
- 同模块关联：[r05-deepen-008-sdk-version-watch-routing-context.md](r05-deepen-008-sdk-version-watch-routing-context.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 引用来源与核验（D20-deepen-006）

以下来源用于「深化：过期价格/许可清理：GNSS/NFC/ESP-NOW…」 口径核对（记录 D20-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-006）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-006）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-006）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-006）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-006）

---

**上一篇**：[OTA 升级项目文档死链与来源审计指南——网络出口、代理与离线回退](./r05-deepen-005-dead-link-audit-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP](./r05-deepen-007-capture-tool-upgrade-mcp-perm.md)
