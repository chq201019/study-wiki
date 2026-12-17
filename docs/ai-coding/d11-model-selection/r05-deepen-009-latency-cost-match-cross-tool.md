---
title: "深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照"
description: "跨工具同任务对照：围绕「R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）」补充 GNSS/NFC/ESP-NOW 外设联调 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r05", "本地与云端模型选型", "深化", "r05-独立深化", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d11-model-selection/r05-009-latency-cost-match.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照

「深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-deepen-009）。 本页按 跨工具同任务对照 组织：验收命令为 `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…`，通过标准为「p95 延迟达标」，核验日期 2026-12-16；算例口径 种子 2012 示例：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（示例单价折算 USD 0.000534）。

## 场景事实卡：深化：R05 专题：延迟/吞吐/成本匹配…（D11-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D11-deepen-009 |
| 主题焦点 | 跨工具同任务对照：围绕「R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）」补充 GNSS/NFC/ESP-NOW 外设联调 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-009 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D11-deepen-009 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D11-deepen-009 |
| 主验证命令 | `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…` · 记录 D11-deepen-009 |
| 验收指标 | p95 延迟达标 · 记录 D11-deepen-009 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D11-deepen-009 |

## 故障现象与参数对照：深化：R05 专题：延迟/吞吐/成本匹配…（D11-deepen-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D11-deepen-009） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2012 示例：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（示例单价折算 USD 0.000534） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-deepen-009 的版本、链接与复查周期 |

## 10 条具体事实（D11-deepen-009）

- **事实 1：** 交互式调试关注首 token 延迟与工具调用往返（目标 <2–5 s），批处理关注吞吐/单价。（D11-deepen-009）
- **事实 2：** 记录 p50/p95 延迟、tokens/s、上下文长度与并发下的退化曲线。（D11-deepen-009）
- **事实 3：** 混合路由：简单分类/抽取用小模型，复杂根因分析用强模型。（D11-deepen-009）
- **事实 4：** 成本按任务而非仅按 token 评估，计入重试与人工返工。（D11-deepen-009）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D11-deepen-009）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D11-deepen-009）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D11-deepen-009）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D11-deepen-009）
- **事实 9：** 按交互式调试与批处理场景选择模型规模与推理配置：本页采用 GNSS/NFC/ESP-NOW 外设联调 作为落地对象，示例值均标注条件（D11-deepen-009）
- **事实 10：** 种子 2012 示例：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（示例单价折算 USD 0.000534）（D11-deepen-009）

## 对象拆解与边界：深化：R05 专题：延迟/吞吐/成本匹配…（D11-deepen-009）

面向 GNSS/NFC/ESP-NOW 外设联调 的「深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照」（D11-deepen-009）：先列 跨工具同任务对照 的输入/输出与判定阈值，再运行 `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…` 对照结果。（记录 S2012-8491/1） 关键参数包括 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，寄存器/协议字段涉及 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S2012-8491/2）

工作底稿里应保留这一条：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t（D11-deepen-009 / S2012-8491）。 围绕 D11-deepen-009，GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端；该条对应记录编号 S2012-8491。 记录 D11-deepen-009 的关键前提：典型故障现象：NMEA 校验和错误被丢弃；对应 S2012-8491 的证据文件。

在 GNSS/NFC/ESP-NOW 外设联调 任务里，典型故障现象：NFC 手机读不到标签，随后用 D11-deepen-009/S2012-8491 的记录对照预期。 把上述事实落到 GNSS/NFC/ESP-NOW 外设联调 场景：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A，最终以 `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…` 输出复核（D11-deepen-009 / S2012-8491）。 编号 S2012-8491（D11-deepen-009）的算例条件：CRC16=0x6B1C，帧长 100 B，信号 -72 dBm，重试退避 4 s，预算 932+212 token（USD 0.000534）。

风险前置检查：只看单价不看重试/返工；同时避免 高并发下延迟爆炸（补充：见「深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照」）。两项都要写成失败注入或回归用例（补充：见「深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照」）。（记录 S2012-8491/3） 验收以「p95 延迟达标」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S2012-8491/4）

将 小模型做复杂推理失败率高 列为 D11-deepen-009 的必填证据（编号 S2012-8491）。 从 GNSS/NFC/ESP-NOW 外设联调 的观测点出发，计算每任务总成本与成功率；D11-deepen-009 的复跑结果记入 S2012-8491。 复核 D11-deepen-009 时逐字确认：记录 p50/p95 延迟、tokens/s、上下文长度与并发下的退化曲线。（D11-deepen-009）（S2012-8491）。 本页 D11-deepen-009 的种子算例（S2012-8491）：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（USD 0.000534）。

D11-deepen-009 把「深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照」当作可验证工程：对象 GNSS/NFC/ESP-NOW 外设联调，方法 跨工具同任务对照，预算口径 种子 2012 示例：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（示例单价折算 USD 0.000534）。（记录 S2012-8491/5） 对 D11-deepen-009 的预算口径（S2012-8491）：输入 932 token、输出 212 token、折算 USD 0.000534；伴随 0x6B1C/100 B/-72 dBm/4 s 的复算参数。 遗留项须写清影响范围、临时绕过方式与到期复查日；D11-deepen-009 记录不得只留结论。（记录 S2012-8491/6）

工作底稿里应保留这一条：成本按任务而非仅按 token 评估，计入重试与人工返工。（D11-deepen-009）（D11-deepen-009 / S2012-8491）。 另一条可核验信息：NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D11-deepen-009）；它决定 GNSS/NFC/ESP-NOW 外设联调 的排错顺序与回退点（D11-deepen-009 / S2012-8491）（补充：见「深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照」）。 复核 D11-deepen-009 时逐字确认：NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D11-deepen-009）（S2012-8491）。

## 交付要点（8 条）（D11-deepen-009）

1. **范围与完成定义。** 处理「深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）——跨工具同任务对照」时先固定完成定义：以 `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…` 复跑并满足「p95 延迟达标」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。 记录 D11-deepen-009：对象 GNSS/NFC/ESP-NOW 外设联调，方法 跨工具同任务对照，验收命令 `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 latency-cost-match-cross-tool，来源锚点 NMEA 0183 标准说明，算例/预算 种子 2012 示例：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（示例单价折算 USD 0.000534）。
3. **事实参数与口径。** 引用官方来源 NMEA 0183 标准说明 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D11-deepen-009：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D11-deepen-009：先执行 `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D11-deepen-009）：p95 延迟达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D11-deepen-009）：只看单价不看重试/返工；次级风险 高并发下延迟爆炸。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D11-deepen-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D11-deepen-009）：下次重跑 `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D11-deepen-009）

以下命令按 GNSS/NFC/ESP-NOW 外设联调 与 跨工具同任务对照 的路径改写后执行，输出与版本需保存到证据目录（记录 D11-deepen-009）。

```bash
python3 tools/latency_bench.py --concurrency 1,4,8 --model modelA
python3 tools/cost_model.py --tasks 1000 --in 1500 --out 300
curl -w '%{time_total}' -o /dev/null -s ...
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 2012 示例：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（示例单价折算 USD 0.000534）
sha256sum evidence_D11-deepen-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-deepen-009）

```json
{
  "topic": "latency-cost-match",
  "domain": "gnss-nfc",
  "steps": [
    "定义延迟/吞吐/成本指标。",
    "压测不同模型/并发配置。"
  ],
  "checks": [
    "p95 延迟达标",
    "并发退化曲线有记录",
    "每任务成本可计算"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D11-deepen-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：R05 专题：延迟/吞吐/成本匹配（GNSS…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：R05 专题：延迟/吞吐/成本匹配（GNSS…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：R05 专题：延迟/吞吐/成本匹配（GNSS…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：R05 专题：延迟/吞吐/成本匹配（GNSS…」核对：p95 延迟达标 | 是否满足「p95 延迟达标」 | 命令 `python3 tools/latency_bench.py --concurrency… | 通过 / 需复核（D11-deepen-009） |
| 检查维度 5 | 「深化：R05 专题：延迟/吞吐/成本匹配（GNSS…」核对：并发退化曲线有记录 | 是否满足「并发退化曲线有记录」 | 命令 `python3 tools/latency_bench.py --concurrency… | 通过 / 需复核（D11-deepen-009） |

## 成本与时间口径（D11-deepen-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 932 token / 输出约 212 token | 按示例单价折算 USD 0.000534；种子 2012 示例：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（示例单价折算 USD 0.000534） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -72 dBm，帧长 100 B，CRC16=0x6B1C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-deepen-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D11-deepen-009）

- **误区 1：** 把「只看单价不看重试/返工」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-deepen-009）。 纠正：高并发下延迟爆炸（记录 D11-deepen-009）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明 的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调 匹配（D11-deepen-009）。 纠正：小模型做复杂推理失败率高（记录 D11-deepen-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 高并发下延迟爆炸，必须保留失败输出与 diff（D11-deepen-009）。 纠正：未监控实际路由比例（记录 D11-deepen-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2012 示例：帧长 100 B、CRC16=0x6B1C、RSSI -72 dBm、退避 4 s、输入约 932 token/输出约 212 token（示例单价折算 USD 0.000534） 仅作口径说明，上板需仪器与环境记录（D11-deepen-009）。 纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D11-deepen-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-deepen-009）。 纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D11-deepen-009）。

## 签字前检查（D11-deepen-009）

- [ ] p95 延迟达标（D11-deepen-009）
- [ ] 并发退化曲线有记录（D11-deepen-009）
- [ ] 每任务成本可计算（D11-deepen-009）
- [ ] 路由规则可审计（D11-deepen-009）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D11-deepen-009）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D11-deepen-009）
- [ ] 已保存 `python3 tools/latency_bench.py --concurrency 1,4,8 --model mod…` 的原始输出、退出码与版本/日期（2026-12-16…（D11-deepen-009）
- [ ] 已核对 NMEA 0183 标准说明 的适用版本/章节并标注来源（D11-deepen-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-deepen-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-deepen-009）

## 参考与互链（D11-deepen-009）

- R05 基础页：[r05-009-latency-cost-match.md](r05-009-latency-cost-match.md)
- 同模块关联：[r05-deepen-005-structured-output-model-routing-context.md](r05-deepen-005-structured-output-model-routing-context.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 引用来源与核验（D11-deepen-009）

以下来源用于「深化：R05 专题：延迟/吞吐/成本匹配（GNSS/NFC…」R05 口径核对（记录 D11-deepen-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-009）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-009）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-009）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-009）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-009）
