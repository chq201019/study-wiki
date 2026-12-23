---
title: "深化：GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket API——弱网与并发压测"
description: "弱网与并发压测：围绕「GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket API」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d08-ai-refactoring/r05-002-raw-to-socket-lwip.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket API——弱网与并发压测

「深化：GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket API——弱网与并发压测」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-deepen-002）。本页按弱网与并发压测组织：验收命令为 `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap`，通过标准为「并发连接压测通过」，核验日期 2026-12-16；算例口径种子 8279 示例：帧长 127 B、CRC16=0x7B27、RSSI -69 dBm、退避 16 s、输入约 1599 token/输出约 239 token（示例单价折算 USD 0.000766）。

## 事实速查与参数表：深化：GNSS/NFC/ESP-NOW…（D08-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D08-deepen-002 |
| 主题焦点 | 弱网与并发压测：围绕「GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket API」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度… · 记录 D08-deepen-002 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D08-deepen-002 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D08-deepen-002 |
| 主验证命令 | `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap` · 记录 D08-deepen-002 |
| 验收指标 | 并发连接压测通过 · 记录 D08-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D08-deepen-002 |

## 参数、时序与日志速查：深化：GNSS/NFC/ESP-NOW…（D08-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D08-deepen-002） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8279 示例：帧长 127 B、CRC16=0x7B27、RSSI -69 dBm、退避 16 s、输入约 1599 token/输出约 239 token（示例单价折算 USD 0.000766） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-deepen-002 的版本、链接与复查周期 |

## 数据与来源事实（D08-deepen-002）

- **事实 1：** Raw API 在 tcpip_thread 回调上下文运行，socket API 可在应用线程阻塞，需重新设计任务与超时。（D08-deepen-002）
- **事实 2：** socket 默认占用更多 PCB/内存，需核对 MEMP_NUM_TCP_PCB 与最大并发连接。（D08-deepen-002）
- **事实 3：** Raw 的 tcp_err/tcp_recv 回调迁移为线程内错误码与返回 0/EAGAIN 处理。（D08-deepen-002）
- **事实 4：** 对性能敏感路径保留 raw 或使用 zero-copy，其他业务迁 socket 提升可维护性。（D08-deepen-002）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D08-deepen-002）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D08-deepen-002）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D08-deepen-002）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D08-deepen-002）
- **事实 9：** 把 LwIP raw 回调迁移到 socket 线程模型，明确线程边界与内存占用：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D08-deepen-002）
- **事实 10：** 种子 8279 示例：帧长 127 B、CRC16=0x7B27、RSSI -69 dBm、退避 16 s、输入约 1599 token/输出约 239 token（示例单价折算 USD 0.000766）（D08-deepen-002）

## 适用场景与风险边界：深化：GNSS/NFC/ESP-NOW…（D08-deepen-002）

阅读「深化：GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket…」（D08-deepen-002）前先确认 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，再按弱网与并发压测收集证据并运行 `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap`。（记录 S8279-8684/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 NMEA 0183 标准说明的版本与访问日期。（记录 S8279-8684/2）

本页证据要求写明：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t，并据此记录 S8279-8684。复核 D08-deepen-002 时逐字确认：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端（S8279-8684）。检查 D08-deepen-002 时不要漏掉：典型故障现象：NMEA 校验和错误被丢弃；把它对应到编号 S8279-8684 的命令输出。

面向 GNSS/NFC/ESP-NOW 外设联调，典型故障现象：NFC 手机读不到标签；若偏差超阈值，按 D08-deepen-002 的步骤回退（S8279-8684）。执行弱网与并发压测时注意：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A；最终由 D08-deepen-002 的清单核验（S8279-8684）。对 D08-deepen-002 的预算口径（S8279-8684）：输入 1599 token、输出 239 token、折算 USD 0.000766；伴随 0x7B27/127 B/-69 dBm/16 s 的复算参数。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket API——弱网与并发压测」）。（记录 S8279-8684/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S8279-8684/4）

工作底稿里应保留这一条：阻塞线程拖垮实时任务优先级（D08-deepen-002 / S8279-8684）。从风险控制角度，吞吐/延迟不退化 >10%；在 D08-deepen-002 中把它写成失败注入或回归用例（S8279-8684）。工作底稿里应保留这一条：用 socket 重写并加超时/select/poll（D08-deepen-002 / S8279-8684）。本页 S8279-8684 复算样例：0x7B27（CRC16）、127 B 载荷、-69 dBm、16 s、1599/239 token、USD 0.000766，记录于 D08-deepen-002。

「深化：GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket…」（D08-deepen-002）不假设读者记住手册细节，先把 GNSS/NFC/ESP-NOW 外设联调的寄存器/协议字段与弱网与并发压测的观测点放到同一证据目录。（记录 S8279-8684/5） 编号 S8279-8684（D08-deepen-002）的算例条件：CRC16=0x7B27，帧长 127 B，信号 -69 dBm，重试退避 16 s，预算 1599+239 token（USD 0.000766）。遗留项须写清影响范围、临时绕过方式与到期复查日；D08-deepen-002 记录不得只留结论。（记录 S8279-8684/6）

具体到 D08-deepen-002：Raw API 在 tcpip_thread 回调上下文运行，socket API 可在应用线程阻塞，需重新设计任务与超时。（D08-deepen-002）。在执行记录中补充：Raw 的 tcp_err/tcp_recv 回调迁移为线程内错误码与返回 0/EAGAIN 处理。（D08-deepen-002），并由 D08-deepen-002 的验收清单核对（S8279-8684）。检查 D08-deepen-002 时不要漏掉：NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D08-deepen-002）；把它对应到编号 S8279-8684 的命令输出。

## 操作要点（8 条）（D08-deepen-002）

1. **范围与完成定义。** 处理「深化：GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket…」时先固定完成定义：以 `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap` 复跑并满足「并发连接压测通过」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D08-deepen-002：对象 GNSS/NFC/ESP-NOW 外设联调，方法弱网与并发压测，验收命令 `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap`。
2. **输入证据与上下文。** 把 NMEA 0183 标准说明的适用版本、章节与本地 `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 raw-to-socket-lwip-weaknet-stress，来源锚点 NMEA 0183 标准说明，算例/预算种子 8279 示例：帧长 127 B、CRC16=0x7B27、RSSI -69 dBm、退避 16 s、输入约 1599 token/输出约 239 token（示例单价折算 USD 0.000766）。
3. **事实参数与口径。** 参数与寄存器以 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 为准，写清单位、位宽与条件（如 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…）；涉及写 1 清除/只读位需回读确认。核验口径 D08-deepen-002：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D08-deepen-002：先执行 `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D08-deepen-002）：并发连接压测通过；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D08-deepen-002）：阻塞线程拖垮实时任务优先级；次级风险内存占用增加导致 TLS 握手失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D08-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D08-deepen-002）：下次重跑 `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D08-deepen-002）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与弱网与并发压测的路径改写后执行，输出与版本需保存到证据目录（记录 D08-deepen-002）（补充：见「深化：GNSS/NFC/ESP-NOW 外设联调场景下的LwIP Raw API 迁移到 Socket API——弱网与并发压测」）。

```bash
tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap
idf.py menuconfig  # LWIP
pytest tests/lwip_integration.py -q
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 8279 示例：帧长 127 B、CRC16=0x7B27、RSSI -69 dBm、退避 16 s、输入约 1599 token/输出约 239 token（示例单价折算 USD 0.000766）
sha256sum evidence_D08-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-deepen-002）

```json
{
  "topic": "raw-to-socket-lwip",
  "domain": "gnss-nfc",
  "steps": [
    "列出 raw 回调与连接状态机。",
    "用 socket 重写并加超时/select/poll。"
  ],
  "checks": [
    "并发连接压测通过",
    "吞吐/延迟不退化 >10%",
    "错误处理用例覆盖"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D08-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：GNSS/NFC/ESP-NOW…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：GNSS/NFC/ESP-NOW…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：GNSS/NFC/ESP-NOW…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：GNSS/NFC/ESP-NOW…」核对：并发连接压测通过 | 是否满足「并发连接压测通过」 | 命令 `tcpdump -i any -nn 'tcp port 8080' -w… | 通过 / 需复核（D08-deepen-002） |
| 检查维度 5 | 「深化：GNSS/NFC/ESP-NOW…」核对：吞吐/延迟不退化 >10% | 是否满足「吞吐/延迟不退化 >10%」 | 命令 `tcpdump -i any -nn 'tcp port 8080' -w… | 通过 / 需复核（D08-deepen-002） |

## 成本与时间口径（D08-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1599 token / 输出约 239 token | 按示例单价折算 USD 0.000766；种子 8279 示例：帧长 127 B、CRC16=0x7B27、RSSI -69 dBm、退避 16 s、输入约 1599 token/输出约 239 token（示例单价折算 USD 0.000766） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 127 B，CRC16=0x7B27 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D08-deepen-002）

- **误区 1：** 把「阻塞线程拖垮实时任务优先级」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-deepen-002）。纠正：内存占用增加导致 TLS 握手失败（记录 D08-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D08-deepen-002）。纠正：错误回调语义遗漏（记录 D08-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖内存占用增加导致 TLS 握手失败，必须保留失败输出与 diff（D08-deepen-002）。纠正：半关闭状态处理不一致（记录 D08-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8279 示例：帧长 127 B、CRC16=0x7B27、RSSI -69 dBm、退避 16 s、输入约 1599 token/输出约 239 token（示例单价折算 USD 0.000766） 仅作口径说明，上板需仪器与环境记录（D08-deepen-002）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D08-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-deepen-002）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D08-deepen-002）。

## 验收核对表（D08-deepen-002）

- [ ] 并发连接压测通过（D08-deepen-002）
- [ ] 吞吐/延迟不退化 >10%（D08-deepen-002）
- [ ] 错误处理用例覆盖（D08-deepen-002）
- [ ] 内存水位可接受（D08-deepen-002）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D08-deepen-002）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D08-deepen-002）
- [ ] 已保存 `tcpdump -i any -nn 'tcp port 8080' -w lwip.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D08-deepen-002）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D08-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-deepen-002）

## 相关页面（D08-deepen-002）

- 基础页：[r05-002-raw-to-socket-lwip.md](r05-002-raw-to-socket-lwip.md)
- 同模块关联：[r05-deepen-006-global-state-to-context-capture-perm.md](r05-deepen-006-global-state-to-context-capture-perm.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与核验日期（D08-deepen-002）

以下来源用于「深化：GNSS/NFC/ESP-NOW 外设联调场景下的LwIP…」 口径核对（记录 D08-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-002）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-002）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-002）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-002）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-002）

---

**上一篇**：[AT 指令迁移到原生 SDK：OTA 升级实战——失败案例复盘](./r05-deepen-001-migrate-at-to-sdk-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 客户端库替换与兼容层——面向MQTT/TLS的操作与验收——自动化脚本与批处理](./r05-deepen-003-mqtt-lib-swap-automation.md)
