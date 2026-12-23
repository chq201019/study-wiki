---
title: "LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归"
description: "LoRa/LoRaWAN 入网与距离排错场景下的抓包与仪器协作取证：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "lorawan", "topic/lorawan"]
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

# LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归

「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-047）。本页按抓包与仪器协作取证组织：验收命令为 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，通过标准为「确定观测点与触发条件，固定信道/波特率/采样率（补充：见「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归」）。」，核验日期 2026-12-16；算例口径种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606）。

## 对象、参数与验收锚点：LoRa/LoRaWAN 入网与距离排错…（D05-new-047）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D05-new-047 |
| 主题焦点 | LoRa/LoRaWAN 入网与距离排错场景下的抓包与仪器协作取证：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-047 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D05-new-047 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D05-new-047 |
| 主验证命令 | `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` · 记录 D05-new-047 |
| 验收指标 | 确定观测点与触发条件，固定信道/波特率/采样率。· 记录 D05-new-047 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D05-new-047 |

## 寄存器与命令速查：LoRa/LoRaWAN 入网与距离排错…（D05-new-047）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D05-new-047） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-047 的版本、链接与复查周期 |

## 事实与参数记录（D05-new-047）

- **事实 1：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-new-047）
- **事实 2：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D05-new-047）
- **事实 3：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-new-047）
- **事实 4：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D05-new-047）
- **事实 5：** LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-new-047）
- **事实 6：** 抓包点覆盖空口、以太网/回环与串口三处，时间基准统一到同一主机或 NTP。（D05-new-047）
- **事实 7：** Wi-Fi 空口需 monitor mode 固定信道；BLE 用 sniffer 跟随连接；以太网用镜像口或 tcpdump -i any。（D05-new-047）
- **事实 8：** 逻辑分析仪用于 SPI/UART/I2C 时序与片选帧边界，示波器用于电源纹波与射频使能时序。（D05-new-047）
- **事实 9：** 抓包过滤器先宽后窄：先不过滤抓 100 包确认流量存在，再加 host/port/display filter。（D05-new-047）
- **事实 10：** 种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606）（D05-new-047）

## 场景拆解与适用边界：LoRa/LoRaWAN 入网与距离排错…（D05-new-047）

把「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归」当作一次可复跑的小工程（D05-new-047）：对象 LoRa/LoRaWAN 入网与距离排错，关键约束 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，并用抓包与仪器协作取证固定变量。（记录 S9604-5940/1） 操作时先读 Semtech SX1276 产品页的版本与章节，再对照本地 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出；若结果不符，回到 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 检查配置差异。（记录 S9604-5940/2）

记录 D05-new-047 的关键前提：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-new-047）；对应 S9604-5940 的证据文件。将 SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能（补充：见「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归」）。（D05-new-047） 列为 D05-new-047 的必填证据（编号 S9604-5940）。在 D05-new-047 的核查（编号 S9604-5940）中，LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-new-047）。

结合 LoRa/LoRaWAN 入网与距离排错的现场条件，抓包点覆盖空口、以太网/回环与串口三处，时间基准统一到同一主机或 NTP。（D05-new-047）；在 D05-new-047 中以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 复验并登记 S9604-5940。结合抓包与仪器协作取证，逻辑分析仪用于 SPI/UART/I2C 时序与片选帧边界，示波器用于电源纹波与射频使能时序。（D05-new-047）；若与预期不符，按 S9604-5940 回到原始证据定位（D05-new-047）。编号 S9604-5940（D05-new-047）的算例条件：CRC16=0x5444，帧长 12 B，信号 -74 dBm，重试退避 16 s，预算 1524+124 token（USD 0.000606）。

若日志或抓包与预期不符，先复核 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 与版本信息，再调整假设（D05-new-047）（补充：见「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归」）。（记录 S9604-5940/3） 完成后把本页 D05-new-047 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S9604-5940/4）

对 D05-new-047 而言，种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606）（D05-new-047），这是后续判定与回归的依据（S9604-5940）。结合抓包与仪器协作取证，SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；若与预期不符，按 S9604-5940 回到原始证据定位（D05-new-047）。现场记录要点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；填写时附上 D05-new-047 与编号 S9604-5940。示例值核对行（D05-new-047 / S9604-5940）：12 B、CRC16=0x5444、-74 dBm、退避 16 s、token 1524/124、费用 USD 0.000606。

页面 D05-new-047 面向需要交付结果的读者：核心是 LoRa/LoRaWAN 入网与距离排错的抓包与仪器协作取证，参数按 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 核对，种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606）。（记录 S9604-5940/5） 对 D05-new-047 的预算口径（S9604-5940）：输入 1524 token、输出 124 token、折算 USD 0.000606；伴随 0x5444/12 B/-74 dBm/16 s 的复算参数。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归」）。（记录 S9604-5940/6）

记录 D05-new-047 的关键前提：典型故障现象：上报距离只有 200 m；对应 S9604-5940 的证据文件。把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B，最终以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出复核（D05-new-047 / S9604-5940）（补充：见「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归」）。复核 D05-new-047 时逐字确认：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)（S9604-5940）。

## 落地步骤要点（8 条）（D05-new-047）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-047：对象 LoRa/LoRaWAN 入网与距离排错，方法抓包与仪器协作取证，验收命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 instrument-capture-lorawan，来源锚点 Semtech SX1276 产品页，算例/预算种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606） 仅用于说明计算口径。核验口径 D05-new-047：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-047：先执行 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-047）：确定观测点与触发条件，固定信道/波特率/采样率。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：EU868 频点/占空比与地区参数不匹配；次级风险：AppKey/DevEUI 使用 LSB/MSB 字节序错误。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-047）：EU868 频点/占空比与地区参数不匹配；次级风险 AppKey/DevEUI 使用 LSB/MSB 字节序错误。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606） 记录。边界记录（D05-new-047）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-new-047）：下次重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-047）

以下命令按 LoRa/LoRaWAN 入网与距离排错与抓包与仪器协作取证的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-047）（补充：见「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归」）。

```bash
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
python3 -c "print((0x1D << 0) | 0x72, hex(0x6C8000))"
west build -b nrf52840dk_nrf52840 && west flash
# 抓包与仪器协作取证 记录：确定观测点与触发条件，固定信道/波特率/采样率。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606）
sha256sum evidence_D05-new-047.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-047）

```text
# 观测点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack
# 假设 1：EU868 频点/占空比与地区参数不匹配
# 假设 2：AppKey/DevEUI 使用 LSB/MSB 字节序错误
# 预期日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B
# 注入/回退：修改 AppKey 一位 → 采集证据 → 恢复环境
# 判定：OTAA 3 次内入网成功且 DevAddr 正确
# 方法要点：确定观测点与触发条件，固定信道/波特率/采样率。；先验证抓包可见性，再执行故障激励并保存原始文件。
```

## 判定矩阵与证据（D05-new-047）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LoRa/LoRaWAN 入网与距离排错…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「LoRa/LoRaWAN 入网与距离排错…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「LoRa/LoRaWAN 入网与距离排错…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「LoRa/LoRaWAN 入网与距离排错…」核对：确定观测点与触发条件，固定信道/波特率/采样率。| 是否满足「确定观测点与触发条件，固定信道/波特率/采样率。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-new-047） |
| 检查维度 5 | 「LoRa/LoRaWAN 入网与距离排错…」核对：先验证抓包可见性，再执行故障激励并保存原始文件。| 是否满足「先验证抓包可见性，再执行故障激励并保存原始文件。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-new-047） |

## 资源与成本口径（D05-new-047）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1524 token / 输出约 124 token | 按示例单价折算 USD 0.000606；种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -74 dBm，帧长 12 B，CRC16=0x5444 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-047 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-new-047）

- **误区 1：** 把「EU868 频点/占空比与地区参数不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-047）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-new-047）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D05-new-047）。纠正：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败（记录 D05-new-047）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AppKey/DevEUI 使用 LSB/MSB 字节序错误，必须保留失败输出与 diff（D05-new-047）。纠正：抓包未开 monitor/选错接口；示波器地线过长引入噪声；大文件未裁剪导致无法复查（记录 D05-new-047）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9604 示例：帧长 12 B、CRC16=0x5444、RSSI -74 dBm、退避 16 s、输入约 1524 token/输出约 124 token（示例单价折算 USD 0.000606） 仅作口径说明，上板需仪器与环境记录（D05-new-047）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D05-new-047）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-047）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-new-047）。

## 签字前检查（D05-new-047）

- [ ] 确定观测点与触发条件，固定信道/波特率/采样率。（D05-new-047）
- [ ] 先验证抓包可见性，再执行故障激励并保存原始文件。（D05-new-047）
- [ ] 用 tshark/逻辑分析仪解码，导出关键字段与时间线。（D05-new-047）
- [ ] 证据与日志对齐，标注时间偏差与丢包/截断情况。（D05-new-047）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D05-new-047）
- [ ] 连续 100 帧上报丢包 <2%（D05-new-047）
- [ ] 已保存 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-047）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D05-new-047）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-047）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-047）

## 关联阅读（D05-new-047）

- 配套深化页：[r05-deepen-047-instrument-capture-lorawan-egress-offline.md](r05-deepen-047-instrument-capture-lorawan-egress-offline.md)
- 同模块关联：[r05-102-logs-breakpoints-rtos-net-crash.md](r05-102-logs-breakpoints-rtos-net-crash.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-047）

以下来源用于「LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证…」 口径核对（记录 D05-new-047），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-047）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-047）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-047）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-047）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-047）

---

**上一篇**：[AI 辅助调试——LoRa/LoRaWAN 入网与距离排错×调试上下文打包与脱敏](./r05-046-context-pack-lorawan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向LoRaWAN的故障注入与边界复现全流程](./r05-048-fault-inject-lorawan.md)
