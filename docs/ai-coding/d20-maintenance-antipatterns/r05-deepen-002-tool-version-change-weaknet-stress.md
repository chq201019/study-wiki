---
title: "深化：GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测"
description: "弱网与并发压测：围绕「GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d20", "维护与误区", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d20-maintenance-antipatterns/r05-002-tool-version-change.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测

「深化：GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-deepen-002）。本页按弱网与并发压测组织：验收命令为 `claude --version || codex --version`，通过标准为「版本/变更点记录」，核验日期 2026-12-16；算例口径种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901）。

## 事实速查与参数表：深化：GNSS/NFC/ESP-NOW…（D20-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D20-deepen-002 |
| 主题焦点 | 弱网与并发压测：围绕「GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-002 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D20-deepen-002 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D20-deepen-002 |
| 主验证命令 | `claude --version \|\| codex --version` · 记录 D20-deepen-002 |
| 验收指标 | 版本/变更点记录 · 记录 D20-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D20-deepen-002 |

## 现场速查卡：深化：GNSS/NFC/ESP-NOW…（D20-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D20-deepen-002） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-deepen-002 的版本、链接与复查周期 |

## 具体事实（10 项）（D20-deepen-002）

- **事实 1：** 记录工具版本与变更点（flags、配置字段、权限默认值、模型列表）。（D20-deepen-002）
- **事实 2：** 更新后跑关键任务回归（规则文件/权限/hooks/非交互/成本）。（D20-deepen-002）
- **事实 3：** 文档与模板中旧参数/截图/命令同步更新。（D20-deepen-002）
- **事实 4：** 发现破坏性变更保留旧版本安装/回滚路径。（D20-deepen-002）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D20-deepen-002）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D20-deepen-002）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D20-deepen-002）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D20-deepen-002）
- **事实 9：** AI 编程工具/CLI 更新后验证配置、权限、行为与文档：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D20-deepen-002）
- **事实 10：** 种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901）（D20-deepen-002）

## 适用场景与风险边界：深化：GNSS/NFC/ESP-NOW…（D20-deepen-002）

「深化：GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测」是 D20-deepen-002 的核心记录：对象 GNSS/NFC/ESP-NOW 外设联调，方法弱网与并发压测，所有数值均标注来源/测试条件，种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901）。（记录 S0441-6890/1） 关键参数包括 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，寄存器/协议字段涉及 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S0441-6890/2）

现场核对项（D20-deepen-002）：种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901）（D20-deepen-002），同时保留 S0441-6890 的原始输出。现场记录要点：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t；填写时附上 D20-deepen-002 与编号 S0441-6890。复核 D20-deepen-002 时逐字确认：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端（S0441-6890）。

执行弱网与并发压测时注意：典型故障现象：GNSS 无定位/坐标跳变；最终由 D20-deepen-002 的清单核验（S0441-6890）。针对弱网与并发压测的落地：典型故障现象：NFC 手机读不到标签；把 D20-deepen-002 的判定结果写入 S0441-6890。本页 D20-deepen-002 的种子算例（S0441-6890）：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（USD 0.000901）。

把正常与异常现象都转为可判定条目，并保存到 GNSS/NFC/ESP-NOW 外设联调的证据目录；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…（补充：见「深化：GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测」）。（记录 S0441-6890/3） 记录 D20-deepen-002 的下一步：按 `claude --version || codex --version` 复跑并保存输出；若仍失败，把自动更新导致行为变化未验证写成最小反例。（记录 S0441-6890/4）

记录 D20-deepen-002 的关键前提：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A；对应 S0441-6890 的证据文件。把上述事实落到 GNSS/NFC/ESP-NOW 外设联调场景：自动更新导致行为变化未验证，最终以 `claude --version || codex --version` 输出复核（D20-deepen-002 / S0441-6890）。工作底稿里应保留这一条：在隔离环境安装新版本跑回归（D20-deepen-002 / S0441-6890）。记录 D20-deepen-002/S0441-6890 的示例参数：89 B 帧、0xA1E9 校验、-41 dBm、2 s 退避、761/561 token（USD 0.000901）。

把「深化：GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测」当作一次可复跑的小工程（D20-deepen-002）：对象 GNSS/NFC/ESP-NOW 外设联调，关键约束 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，并用弱网与并发压测固定变量。（记录 S0441-6890/5） 记录 D20-deepen-002/S0441-6890 的示例参数：89 B 帧、0xA1E9 校验、-41 dBm、2 s 退避、761/561 token（USD 0.000901）。记录 D20-deepen-002 的下一步：按 `claude --version || codex --version` 复跑并保存输出；若仍失败，把自动更新导致行为变化未验证写成最小反例。（记录 S0441-6890/6）

围绕 D20-deepen-002，记录工具版本与变更点（flags、配置字段、权限默认值、模型列表）。（D20-deepen-002）；该条对应记录编号 S0441-6890。结合弱网与并发压测，文档与模板中旧参数/截图/命令同步更新。（D20-deepen-002）；若与预期不符，按 S0441-6890 回到原始证据定位（D20-deepen-002）。对 D20-deepen-002 而言，NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D20-deepen-002），这是后续判定与回归的依据（S0441-6890）。

## 交付要点（8 条）（D20-deepen-002）

1. **范围与完成定义。** 处理「深化：GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测」时先固定完成定义：以 `claude --version || codex --version` 复跑并满足「版本/变更点记录」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D20-deepen-002：对象 GNSS/NFC/ESP-NOW 外设联调，方法弱网与并发压测，验收命令 `claude --version || codex --version`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 NMEA 0183 标准说明，噪声日志先裁剪并保留行号。本页输入标识 tool-version-change-weaknet-stress，来源锚点 NMEA 0183 标准说明，算例/预算种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901）。
3. **事实参数与口径。** 引用官方来源 NMEA 0183 标准说明时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D20-deepen-002：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D20-deepen-002：先执行 `claude --version || codex --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D20-deepen-002）：版本/变更点记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D20-deepen-002）：自动更新导致行为变化未验证；次级风险旧配置字段被弃用。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D20-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D20-deepen-002）：下次重跑 `claude --version || codex --version`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D20-deepen-002）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与弱网与并发压测的路径改写后执行，输出与版本需保存到证据目录（记录 D20-deepen-002）（补充：见「深化：GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测」）。

```bash
claude --version || codex --version
python3 tools/cli_regression.py --tool opencode
grep -rn 'old_flag' docs/ai-coding/ | head
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901）
sha256sum evidence_D20-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-deepen-002）

```json
{
  "topic": "tool-version-change",
  "domain": "gnss-nfc",
  "steps": [
    "读取 release notes 并列出影响面。",
    "在隔离环境安装新版本跑回归。"
  ],
  "checks": [
    "版本/变更点记录",
    "回归任务通过",
    "文档同步"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D20-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：GNSS/NFC/ESP-NOW…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：GNSS/NFC/ESP-NOW…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：GNSS/NFC/ESP-NOW…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：GNSS/NFC/ESP-NOW…」核对：版本/变更点记录 | 是否满足「版本/变更点记录」 | 命令 `claude --version \|\| codex --version` 输出/日志 | 通过 / 需复核（D20-deepen-002） |
| 检查维度 5 | 「深化：GNSS/NFC/ESP-NOW…」核对：回归任务通过 | 是否满足「回归任务通过」 | 命令 `claude --version \|\| codex --version` 输出/日志 | 通过 / 需复核（D20-deepen-002） |

## 预算与权限边界表（D20-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 761 token / 输出约 561 token | 按示例单价折算 USD 0.000901；种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 89 B，CRC16=0xA1E9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D20-deepen-002）

- **误区 1：** 把「自动更新导致行为变化未验证」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-deepen-002）。纠正：旧配置字段被弃用（记录 D20-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D20-deepen-002）。纠正：文档示例失效（记录 D20-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖旧配置字段被弃用，必须保留失败输出与 diff（D20-deepen-002）。纠正：无法回滚（记录 D20-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 441 示例：帧长 89 B、CRC16=0xA1E9、RSSI -41 dBm、退避 2 s、输入约 761 token/输出约 561 token（示例单价折算 USD 0.000901） 仅作口径说明，上板需仪器与环境记录（D20-deepen-002）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D20-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-deepen-002）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D20-deepen-002）。

## 放行检查（D20-deepen-002）

- [ ] 版本/变更点记录（D20-deepen-002）
- [ ] 回归任务通过（D20-deepen-002）
- [ ] 文档同步（D20-deepen-002）
- [ ] 回滚路径可用（D20-deepen-002）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D20-deepen-002）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D20-deepen-002）
- [ ] 已保存 `claude --version || codex --version` 的原始输出、退出码与版本/日期（2026-12-16）（D20-deepen-002）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D20-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-deepen-002）

## 延伸阅读（D20-deepen-002）

- 基础页：[r05-002-tool-version-change.md](r05-002-tool-version-change.md)
- 同模块关联：[r05-deepen-004-api-deprecation-handoff.md](r05-deepen-004-api-deprecation-handoff.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 来源与访问日期（D20-deepen-002）

以下来源用于「深化：GNSS/NFC/ESP-NOW 外设联调场景下的工具版本…」 口径核对（记录 D20-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-002）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-002）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-002）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-002）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-002）

---

**上一篇**：[易变信息巡查：OTA 升级实战——失败案例复盘](./r05-deepen-001-volatile-info-patrol-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理](./r05-deepen-003-model-deprecation-automation.md)
