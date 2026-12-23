---
title: "深化：GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d11-model-selection/r05-005-structured-output-model.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日志

「深化：GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-deepen-005）。本页按模型路由、上下文窗口与长日志组织：验收命令为 `python3 tools/json_bench.py --model modelA --schema schemas/wi…`，通过标准为「3 轮解析通过率 ≥99%」，核验日期 2026-12-16；算例口径种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528）。

## 输入与约束锚点：深化：GNSS/NFC/ESP-NOW项…（D11-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D11-deepen-005 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-005 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D11-deepen-005 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D11-deepen-005 |
| 主验证命令 | `python3 tools/json_bench.py --model modelA --schema schemas/wi…` · 记录 D11-deepen-005 |
| 验收指标 | 3 轮解析通过率 ≥99% · 记录 D11-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D11-deepen-005 |

## 关键字段与命令速查表：深化：GNSS/NFC/ESP-NOW项目结…（D11-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D11-deepen-005） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-deepen-005 的版本、链接与复查周期 |

## 数据与来源事实（D11-deepen-005）

- **事实 1：** 测试指标：json.loads 通过率、字段完整率、枚举合法率、数值单位/范围正确率。（D11-deepen-005）
- **事实 2：** 结构化输出可用服务端 JSON mode/schema 约束或提示+校验重试；记录重试次数。（D11-deepen-005）
- **事实 3：** 复杂嵌套 schema 容易字段缺失，优先扁平、字段少、语义明确的 schema。（D11-deepen-005）
- **事实 4：** 用同一批 30 条任务连续运行 3 次测稳定性而非单次成功。（D11-deepen-005）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D11-deepen-005）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D11-deepen-005）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D11-deepen-005）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D11-deepen-005）
- **事实 9：** 比较模型按 JSON Schema/固定模板输出并保证可解析的能力：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D11-deepen-005）
- **事实 10：** 种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528）（D11-deepen-005）

## 对象拆解与边界：深化：GNSS/NFC/ESP-NOW项…（D11-deepen-005）

面向 GNSS/NFC/ESP-NOW 外设联调的「深化：GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日志」（D11-deepen-005）：先列模型路由、上下文窗口与长日志的输入/输出与判定阈值，再运行 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 对照结果。（记录 S1624-4885/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 NMEA 0183 标准说明的版本与访问日期。（记录 S1624-4885/2）

具体到 D11-deepen-005：典型故障现象：NFC 手机读不到标签。对 D11-deepen-005 而言，日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A，这是后续判定与回归的依据（S1624-4885）。复核清单第 D11-deepen-005 项：3 轮解析通过率 ≥99%（编号 S1624-4885）。

结合模型路由、上下文窗口与长日志，定义 schema 与校验器；若与预期不符，按 S1624-4885 回到原始证据定位（D11-deepen-005）。面向 GNSS/NFC/ESP-NOW 外设联调，对失败输出分类（截断/语法/字段/数值）；若偏差超阈值，按 D11-deepen-005 的步骤回退（S1624-4885）。记录 D11-deepen-005/S1624-4885 的示例参数：72 B 帧、0xFAD8 校验、-69 dBm、16 s 退避、544/304 token（USD 0.000528）（补充：见「深化：GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日志」）。

若日志或抓包与预期不符，先复核 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 与版本信息，再调整假设（D11-deepen-005）（补充：见「深化：GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日志」）。（记录 S1624-4885/3） 完成后把本页 D11-deepen-005 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1624-4885/4）

具体到 D11-deepen-005：结构化输出可用服务端 JSON mode/schema 约束或提示+校验重试；记录重试次数。（D11-deepen-005）。把上述事实落到 GNSS/NFC/ESP-NOW 外设联调场景：用同一批 30 条任务连续运行 3 次测稳定性而非单次成功。（D11-deepen-005），最终以 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 输出复核（D11-deepen-005 / S1624-4885）。在 D11-deepen-005 的核查（编号 S1624-4885）中，NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D11-deepen-005）。记录 D11-deepen-005/S1624-4885 的示例参数：72 B 帧、0xFAD8 校验、-69 dBm、16 s 退避、544/304 token（USD 0.000528）（补充：见「深化：GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日志」）。

D11-deepen-005 把「深化：GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日志」当作可验证工程：对象 GNSS/NFC/ESP-NOW 外设联调，方法模型路由、上下文窗口与长日志，预算口径种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528）。（记录 S1624-4885/5） 本页 D11-deepen-005 的种子算例（S1624-4885）：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（USD 0.000528）。最终交付包含：证据包、命令记录、种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528） 的预算说明、风险清单与验收签字。（记录 S1624-4885/6）

对 D11-deepen-005 而言，NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D11-deepen-005），这是后续判定与回归的依据（S1624-4885）。从风险控制角度，种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528）（D11-deepen-005）；在 D11-deepen-005 中把它写成失败注入或回归用例（S1624-4885）。对 D11-deepen-005 的验收而言，NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t；核对通过后登记 S1624-4885。

## 实践要点速览（8 条）（D11-deepen-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 的退出码/摘要，再决定是否修改配置或代码。记录 D11-deepen-005：对象 GNSS/NFC/ESP-NOW 外设联调，方法模型路由、上下文窗口与长日志，验收命令 `python3 tools/json_bench.py --model modelA --schema schemas/wi…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 NMEA 0183 标准说明，噪声日志先裁剪并保留行号。本页输入标识 structured-output-model-routing-context，来源锚点 NMEA 0183 标准说明，算例/预算种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528）。
3. **事实参数与口径。** 参数与寄存器以 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 为准，写清单位、位宽与条件（如 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…）；涉及写 1 清除/只读位需回读确认。核验口径 D11-deepen-005：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D11-deepen-005：先执行 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D11-deepen-005）：3 轮解析通过率 ≥99%；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D11-deepen-005）：只跑一次偶发成功当稳定；次级风险 schema 过于复杂。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D11-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D11-deepen-005）：下次重跑 `python3 tools/json_bench.py --model modelA --schema schemas/wi…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D11-deepen-005）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与模型路由、上下文窗口与长日志的路径改写后执行，输出与版本需保存到证据目录（记录 D11-deepen-005）。

```bash
python3 tools/json_bench.py --model modelA --schema schemas/wifi_report.json --runs 3
python3 -m jsonschema -i out.json schema.json
pytest tests/test_schema_validation.py -q
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528）
sha256sum evidence_D11-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-deepen-005）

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

## 风险与证据矩阵（D11-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：GNSS/NFC/ESP-NOW项目结构化输出…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：GNSS/NFC/ESP-NOW项目结构化输出…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：GNSS/NFC/ESP-NOW项目结构化输出…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：GNSS/NFC/ESP-NOW项目结构化输出…」核对：3 轮解析通过率 ≥99% | 是否满足「3 轮解析通过率 ≥99%」 | 命令 `python3 tools/json_bench.py --model modelA… | 通过 / 需复核（D11-deepen-005） |
| 检查维度 5 | 「深化：GNSS/NFC/ESP-NOW项目结构化输出…」核对：字段正确率达标 | 是否满足「字段正确率达标」 | 命令 `python3 tools/json_bench.py --model modelA… | 通过 / 需复核（D11-deepen-005） |

## 预算、重试与时间口径（D11-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 544 token / 输出约 304 token | 按示例单价折算 USD 0.000528；种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 72 B，CRC16=0xFAD8 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D11-deepen-005）

- **误区 1：** 把「只跑一次偶发成功当稳定」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-deepen-005）。纠正：schema 过于复杂（记录 D11-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D11-deepen-005）。纠正：未处理截断/尾随逗号（记录 D11-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 schema 过于复杂，必须保留失败输出与 diff（D11-deepen-005）。纠正：数值单位未校验（记录 D11-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1624 示例：帧长 72 B、CRC16=0xFAD8、RSSI -69 dBm、退避 16 s、输入约 544 token/输出约 304 token（示例单价折算 USD 0.000528） 仅作口径说明，上板需仪器与环境记录（D11-deepen-005）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D11-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-deepen-005）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D11-deepen-005）。

## 验收核对表（D11-deepen-005）

- [ ] 3 轮解析通过率 ≥99%（D11-deepen-005）
- [ ] 字段正确率达标（D11-deepen-005）
- [ ] 失败原因有分类（D11-deepen-005）
- [ ] 有重试上限（D11-deepen-005）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D11-deepen-005）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D11-deepen-005）
- [ ] 已保存 `python3 tools/json_bench.py --model modelA --schema schemas/wi…` 的原始输出、退出码与版本/日期（2026-12-16…（D11-deepen-005）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D11-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-deepen-005）

## 延伸阅读（D11-deepen-005）

- 基础页：[r05-005-structured-output-model.md](r05-005-structured-output-model.md)
- 同模块关联：[r05-deepen-001-local-vs-cloud-protocol-handoff.md](r05-deepen-001-local-vs-cloud-protocol-handoff.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 来源与核验日期（D11-deepen-005）

以下来源用于「深化：GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指…」 口径核对（记录 D11-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）

---

**上一篇**：[专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发](./r05-deepen-004-tool-calling-model-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中文术语一致性选型：MQTT/TLS 实战——团队席位、成本与退出迁移](./r05-deepen-006-chinese-terminology-model-team-seat.md)
