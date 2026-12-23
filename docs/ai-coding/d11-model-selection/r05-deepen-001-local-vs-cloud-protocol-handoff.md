---
title: "深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d11-model-selection/r05-001-local-vs-cloud-protocol.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团队交接与知识沉淀

「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-deepen-001）。本页按团队交接与知识沉淀组织：验收命令为 `ollama list && ollama ps`，通过标准为「评估集盲评记录」，核验日期 2026-12-16；算例口径种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942）。

## 事实速查与参数表：深化：本地模型 vs 云端模型协议分析选…（D11-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D11-deepen-001 |
| 主题焦点 | 团队交接与知识沉淀：围绕「本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-001 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D11-deepen-001 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D11-deepen-001 |
| 主验证命令 | `ollama list && ollama ps` · 记录 D11-deepen-001 |
| 验收指标 | 评估集盲评记录 · 记录 D11-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D11-deepen-001 |

## 硬件/网络参数速查：深化：本地模型 vs 云端模型协议分析选型…（D11-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D11-deepen-001） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-deepen-001 的版本、链接与复查周期 |

## 数据与来源事实（D11-deepen-001）

- **事实 1：** 本地模型适合机密固件/日志、离线内网与稳定低边际成本场景，但需评估显存/内存与上下文窗口。（D11-deepen-001）
- **事实 2：** 云端模型适合复杂推理与长上下文，但需审查数据留存/训练条款与网络出口合规。（D11-deepen-001）
- **事实 3：** 用同一组 20–30 条真实调试任务做盲评，比较根因命中率、证据引用、token/费用与耗时。（D11-deepen-001）
- **事实 4：** 混合架构：敏感数据本地预处理脱敏，复杂推理走云端；保留模型路由与回退。（D11-deepen-001）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D11-deepen-001）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D11-deepen-001）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D11-deepen-001）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D11-deepen-001）
- **事实 9：** 比较本地模型与云端模型在抓包/日志分析、隐私、成本与延迟上的取舍：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D11-deepen-001）
- **事实 10：** 种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942）（D11-deepen-001）

## 问题背景与适用边界：深化：本地模型 vs 云端模型协议分析选…（D11-deepen-001）

页面 D11-deepen-001 面向需要交付结果的读者：核心是 GNSS/NFC/ESP-NOW 外设联调的团队交接与知识沉淀，参数按 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 核对，种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942）。（记录 S1236-5410/1） 关键参数包括 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，寄存器/协议字段涉及 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S1236-5410/2）

在 D11-deepen-001 的核查（编号 S1236-5410）中，日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47。将日志样例：E (900) nmea: checksum mismatch got=0x2A expected=0x47 列为 D11-deepen-001 的必填证据（编号 S1236-5410）。记录 D11-deepen-001 的关键前提：搭建本地/云端双通道并固定版本；对应 S1236-5410 的证据文件。

面向 GNSS/NFC/ESP-NOW 外设联调，跑同一评估集记录准确率/延迟/成本；若偏差超阈值，按 D11-deepen-001 的步骤回退（S1236-5410）。执行团队交接与知识沉淀时注意：云端模型适合复杂推理与长上下文，但需审查数据留存/训练条款与网络出口合规。（D11-deepen-001）；最终由 D11-deepen-001 的清单核验（S1236-5410）（补充：见「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团队交接与知识沉淀」）。本页 D11-deepen-001 的种子算例（S1236-5410）：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（USD 0.000942）。

操作时先读 NMEA 0183 标准说明的版本与章节，再对照本地 `ollama list && ollama ps` 输出；若结果不符，回到 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 检查配置差异（补充：见「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团队交接与知识沉淀」）。（记录 S1236-5410/3） 验收以「评估集盲评记录」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S1236-5410/4）

检查 D11-deepen-001 时不要漏掉：混合架构：敏感数据本地预处理脱敏，复杂推理走云端；保留模型路由与回退。（D11-deepen-001）；把它对应到编号 S1236-5410 的命令输出。执行团队交接与知识沉淀时注意：NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D11-deepen-001）；最终由 D11-deepen-001 的清单核验（S1236-5410）（补充：见「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团队交接与知识沉淀」）。围绕 D11-deepen-001，NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D11-deepen-001）；该条对应记录编号 S1236-5410。示例值核对行（D11-deepen-001 / S1236-5410）：44 B、CRC16=0x8A94、-66 dBm、退避 2 s、token 1556/396、费用 USD 0.000942。

「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW …」是 D11-deepen-001 的核心记录：对象 GNSS/NFC/ESP-NOW 外设联调，方法团队交接与知识沉淀，所有数值均标注来源/测试条件，种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942）。（记录 S1236-5410/5） 对 D11-deepen-001 的预算口径（S1236-5410）：输入 1556 token、输出 396 token、折算 USD 0.000942；伴随 0x8A94/44 B/-66 dBm/2 s 的复算参数。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团队交接与知识沉淀」）。（记录 S1236-5410/6）

对 D11-deepen-001 的验收而言，种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942）（D11-deepen-001）；核对通过后登记 S1236-5410。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t；在 D11-deepen-001 中以 `ollama list && ollama ps` 复验并登记 S1236-5410。工作底稿里应保留这一条：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端（D11-deepen-001 / S1236-5410）。

## 核心操作要点（8 条）（D11-deepen-001）

1. **范围与完成定义。** 处理「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW …」时先固定完成定义：以 `ollama list && ollama ps` 复跑并满足「评估集盲评记录」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D11-deepen-001：对象 GNSS/NFC/ESP-NOW 外设联调，方法团队交接与知识沉淀，验收命令 `ollama list && ollama ps`。
2. **输入证据与上下文。** 把 NMEA 0183 标准说明的适用版本、章节与本地 `ollama list && ollama ps` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 local-vs-cloud-protocol-handoff，来源锚点 NMEA 0183 标准说明，算例/预算种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942） 仅用于说明计算口径。核验口径 D11-deepen-001：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D11-deepen-001：先执行 `ollama list && ollama ps` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖评估集盲评记录与异常路径；保留 `ollama list && ollama ps` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D11-deepen-001）：评估集盲评记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D11-deepen-001）：只看跑分不看领域任务；次级风险忽略数据合规。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D11-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ollama list && ollama ps` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D11-deepen-001）：下次重跑 `ollama list && ollama ps`，更新来源日期与遗留项清单。

## 可执行示例与模板（D11-deepen-001）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与团队交接与知识沉淀的路径改写后执行，输出与版本需保存到证据目录（记录 D11-deepen-001）（补充：见「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团队交接与知识沉淀」）。

```bash
ollama list && ollama ps
python3 tools/bench_llm.py --model local-q4 --eval network_tasks.json
curl -s https://api.example.com/v1/models | head
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942）
sha256sum evidence_D11-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-deepen-001）

```json
{
  "topic": "local-vs-cloud-protocol",
  "domain": "gnss-nfc",
  "steps": [
    "列出数据密级与任务类型。",
    "搭建本地/云端双通道并固定版本。"
  ],
  "checks": [
    "评估集盲评记录",
    "数据分级与路由规则",
    "成本/延迟可接受"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D11-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：本地模型 vs 云端模型协议分析选型：GNSS…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：本地模型 vs 云端模型协议分析选型：GNSS…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：本地模型 vs 云端模型协议分析选型：GNSS…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：本地模型 vs 云端模型协议分析选型：GNSS…」核对：评估集盲评记录 | 是否满足「评估集盲评记录」 | 命令 `ollama list && ollama ps` 输出/日志 | 通过 / 需复核（D11-deepen-001） |
| 检查维度 5 | 「深化：本地模型 vs 云端模型协议分析选型：GNSS…」核对：数据分级与路由规则 | 是否满足「数据分级与路由规则」 | 命令 `ollama list && ollama ps` 输出/日志 | 通过 / 需复核（D11-deepen-001） |

## 预算与权限边界表（D11-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1556 token / 输出约 396 token | 按示例单价折算 USD 0.000942；种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 44 B，CRC16=0x8A94 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D11-deepen-001）

- **误区 1：** 把「只看跑分不看领域任务」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-deepen-001）。纠正：忽略数据合规（记录 D11-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D11-deepen-001）。纠正：本地硬件不足导致延迟高（记录 D11-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略数据合规，必须保留失败输出与 diff（D11-deepen-001）。纠正：云端价格/条款变化未复查（记录 D11-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1236 示例：帧长 44 B、CRC16=0x8A94、RSSI -66 dBm、退避 2 s、输入约 1556 token/输出约 396 token（示例单价折算 USD 0.000942） 仅作口径说明，上板需仪器与环境记录（D11-deepen-001）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D11-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-deepen-001）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D11-deepen-001）。

## 放行检查（D11-deepen-001）

- [ ] 评估集盲评记录（D11-deepen-001）
- [ ] 数据分级与路由规则（D11-deepen-001）
- [ ] 成本/延迟可接受（D11-deepen-001）
- [ ] 可切换回退（D11-deepen-001）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D11-deepen-001）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D11-deepen-001）
- [ ] 已保存 `ollama list && ollama ps` 的原始输出、退出码与版本/日期（2026-12-16）（D11-deepen-001）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D11-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-deepen-001）

## 关联阅读（D11-deepen-001）

- 基础页：[r05-001-local-vs-cloud-protocol.md](r05-001-local-vs-cloud-protocol.md)
- 同模块关联：[r05-deepen-006-chinese-terminology-model-team-seat.md](r05-deepen-006-chinese-terminology-model-team-seat.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 来源与核验日期（D11-deepen-001）

以下来源用于「深化：本地模型 vs 云端模型协议分析选型：GNSS/NFC…」 口径核对（记录 D11-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-001）

---

**上一篇**：[MQTT/TLS项目模型路由与降级回退指南](./r05-010-model-routing-fallback.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口](./r05-deepen-002-long-context-pcap-egress-offline.md)
