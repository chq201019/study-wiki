---
title: " 专题：Wi-Fi 重连退避与事件审查（LoRaWAN）"
description: "审查 Wi-Fi STA 状态机、断开原因处理、扫描与重连退避；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：Wi-Fi 重连退避与事件审查（LoRaWAN）

「 专题：Wi-Fi 重连退避与事件审查（LoRaWAN）」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-004）。本页按 Wi-Fi 重连退避与事件审查组织：验收命令为 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap`，通过标准为「退避间隔可测递增」，核验日期 2026-12-16；算例口径种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677）。

## 场景事实卡：专题：Wi-Fi 重连退避与事件…（D07-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D07-new-004 |
| 主题焦点 | 审查 Wi-Fi STA 状态机、断开原因处理、扫描与重连退避；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) /… · 记录 D07-new-004 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D07-new-004 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D07-new-004 |
| 主验证命令 | `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` · 记录 D07-new-004 |
| 验收指标 | 退避间隔可测递增 · 记录 D07-new-004 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D07-new-004 |

## 硬件/网络参数速查：专题：Wi-Fi 重连退避与事件审查…（D07-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D07-new-004） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-004 的版本、链接与复查周期 |

## 本页事实清单（D07-new-004）

- **事实 1：** 检查 WIFI_EVENT_STA_DISCONNECTED 是否记录 reason（201/202/203/204/15）并区分认证失败与 AP 丢失。（D07-new-004）
- **事实 2：** 重连使用退避定时器而非回调内 while/tight loop；连续失败达到阈值后重新扫描。（D07-new-004）
- **事实 3：** 配网参数写入 NVS 要检查返回值；测试用 WIFI_STORAGE_RAM 防止污染出厂配置。（D07-new-004）
- **事实 4：** 睡眠唤醒后检查 esp_wifi_start 与重连流程，避免默认 modem sleep 造成长延迟误判离线。（D07-new-004）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D07-new-004）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D07-new-004）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D07-new-004）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D07-new-004）
- **事实 9：** 审查 Wi-Fi STA 状态机、断开原因处理、扫描与重连退避：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D07-new-004）
- **事实 10：** 种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677）（D07-new-004）

## 工程边界与上下文：专题：Wi-Fi 重连退避与事件…（D07-new-004）

「 专题：Wi-Fi 重连退避与事件审查（LoRaWAN）」（D07-new-004）不假设读者记住手册细节，先把 LoRa/LoRaWAN 入网与距离排错的寄存器/协议字段与 Wi-Fi 重连退避与事件审查的观测点放到同一证据目录。（记录 S7451-5588/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Semtech SX1276 产品页的版本与访问日期。（记录 S7451-5588/2）

检查 D07-new-004 时不要漏掉：模拟 AP 关闭、密码错误、隐藏 SSID 与弱信号；把它对应到编号 S7451-5588 的命令输出。现场核对项（D07-new-004）：检查 WIFI_EVENT_STA_DISCONNECTED 是否记录 reason（201/202/203/204/15）并区分认证失败与 AP 丢失。（D07-new-004），同时保留 S7451-5588 的原始输出。对 D07-new-004 的验收而言，配网参数写入 NVS 要检查返回值；测试用 WIFI_STORAGE_RAM 防止污染出厂配置。（D07-new-004）；核对通过后登记 S7451-5588。

结合 Wi-Fi 重连退避与事件审查，睡眠唤醒后检查 esp_wifi_start 与重连流程，避免默认 modem sleep 造成长延迟误判离线。（D07-new-004）；若与预期不符，按 S7451-5588 回到原始证据定位（D07-new-004）。针对 Wi-Fi 重连退避与事件审查的落地：SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D07-new-004）；把 D07-new-004 的判定结果写入 S7451-5588。对 D07-new-004 的预算口径（S7451-5588）：输入 771 token、输出 371 token、折算 USD 0.000677；伴随 0xE2AB/19 B/-66 dBm/2 s 的复算参数。

把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…（补充：见「 专题：Wi-Fi 重连退避与事件审查（LoRaWAN）」）。（记录 S7451-5588/3） 完成后把本页 D07-new-004 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7451-5588/4）

现场记录要点：LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D07-new-004）；填写时附上 D07-new-004 与编号 S7451-5588。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677）（D07-new-004）；在 D07-new-004 中以 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 复验并登记 S7451-5588。现场核对项（D07-new-004）：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00，同时保留 S7451-5588 的原始输出。记录 D07-new-004/S7451-5588 的示例参数：19 B 帧、0xE2AB 校验、-66 dBm、2 s 退避、771/371 token（USD 0.000677）。

本页 D07-new-004 处理「 专题：Wi-Fi 重连退避与事件审查（LoRaWAN）」，对象锁定为 LoRa/LoRaWAN 入网与距离排错，方法以 Wi-Fi 重连退避与事件审查为主线，先固定种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677）。（记录 S7451-5588/5） 编号 S7451-5588（D07-new-004）的算例条件：CRC16=0xE2AB，帧长 19 B，信号 -66 dBm，重试退避 2 s，预算 771+371 token（USD 0.000677）。遗留项须写清影响范围、临时绕过方式与到期复查日；D07-new-004 记录不得只留结论。（记录 S7451-5588/6）

检查 D07-new-004 时不要漏掉：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；把它对应到编号 S7451-5588 的命令输出。结合 Wi-Fi 重连退避与事件审查，典型故障现象：上报距离只有 200 m；若与预期不符，按 S7451-5588 回到原始证据定位（D07-new-004）。对 D07-new-004 而言，日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B，这是后续判定与回归的依据（S7451-5588）。

## 落地步骤要点（8 条）（D07-new-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 的退出码/摘要，再决定是否修改配置或代码。记录 D07-new-004：对象 LoRa/LoRaWAN 入网与距离排错，方法 Wi-Fi 重连退避与事件审查，验收命令 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 review-wifi-reconnect，来源锚点 Semtech SX1276 产品页，算例/预算种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D07-new-004：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D07-new-004：先执行 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖退避间隔可测递增与异常路径；保留 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D07-new-004）：退避间隔可测递增；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D07-new-004）：回调内直接重连形成风暴；次级风险 reason 201 与 202 处理相同导致错误重试。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D07-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D07-new-004）：下次重跑 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D07-new-004）

以下命令按 LoRa/LoRaWAN 入网与距离排错与 Wi-Fi 重连退避与事件审查的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-004）。

```bash
tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap
iw dev wlan0 link
idf.py -p /dev/ttyUSB0 monitor
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677）
sha256sum evidence_D07-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-004）

```json
{
  "topic": "review-wifi-reconnect",
  "domain": "lorawan",
  "steps": [
    "审查 wifi_event_handler 与重连定时器。",
    "模拟 AP 关闭、密码错误、隐藏 SSID 与弱信号。"
  ],
  "checks": [
    "退避间隔可测递增",
    "错误 reason 有区分日志",
    "隐藏 SSID 配网通过"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D07-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：Wi-Fi 重连退避与事件审查…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「 专题：Wi-Fi 重连退避与事件审查…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「 专题：Wi-Fi 重连退避与事件审查…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「 专题：Wi-Fi 重连退避与事件审查…」核对：退避间隔可测递增 | 是否满足「退避间隔可测递增」 | 命令 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 输出… | 通过 / 需复核（D07-new-004） |
| 检查维度 5 | 「 专题：Wi-Fi 重连退避与事件审查…」核对：错误 reason 有区分日志 | 是否满足「错误 reason 有区分日志」 | 命令 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 输出… | 通过 / 需复核（D07-new-004） |

## 预算、重试与时间口径（D07-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 771 token / 输出约 371 token | 按示例单价折算 USD 0.000677；种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 19 B，CRC16=0xE2AB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D07-new-004）

- **误区 1：** 把「回调内直接重连形成风暴」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-004）。纠正：reason 201 与 202 处理相同导致错误重试（记录 D07-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D07-new-004）。纠正：隐藏 SSID 扫描参数未开启（记录 D07-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 reason 201 与 202 处理相同导致错误重试，必须保留失败输出与 diff（D07-new-004）。纠正：NVS 写满/写失败未处理（记录 D07-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7451 示例：帧长 19 B、CRC16=0xE2AB、RSSI -66 dBm、退避 2 s、输入约 771 token/输出约 371 token（示例单价折算 USD 0.000677） 仅作口径说明，上板需仪器与环境记录（D07-new-004）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D07-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-004）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D07-new-004）。

## 核对清单（D07-new-004）

- [ ] 退避间隔可测递增（D07-new-004）
- [ ] 错误 reason 有区分日志（D07-new-004）
- [ ] 隐藏 SSID 配网通过（D07-new-004）
- [ ] 弱信号下不因 busy loop 饿死其他任务（D07-new-004）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D07-new-004）
- [ ] 连续 100 帧上报丢包 <2%（D07-new-004）
- [ ] 已保存 `tcpdump -i wlan0 -nn -e -s0 -w wifi.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D07-new-004）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D07-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-004）

## 关联阅读（D07-new-004）

- 配套深化页：[r05-deepen-004-review-wifi-reconnect-automation.md](r05-deepen-004-review-wifi-reconnect-automation.md)
- 同模块关联：[r05-009-review-isr-dma-race.md](r05-009-review-isr-dma-race.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与口径核对（D07-new-004）

以下来源用于「 专题：Wi-Fi 重连退避与事件审查（LoRaWAN）」 口径核对（记录 D07-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-004）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-004）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-004）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-004）

---

**上一篇**：[BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收](./r05-003-review-ble-lifecycle.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY项目TCP 粘包/半包与长度字段审查指南](./r05-005-review-tcp-framing.md)
