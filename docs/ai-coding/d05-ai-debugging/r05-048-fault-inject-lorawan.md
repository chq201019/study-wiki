---
title: "面向LoRaWAN的故障注入与边界复现全流程"
description: "LoRa/LoRaWAN 入网与距离排错场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 面向LoRaWAN的故障注入与边界复现全流程

「面向LoRaWAN的故障注入与边界复现全流程」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-048）。本页按故障注入与边界复现组织：验收命令为 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，通过标准为「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「面向LoRaWAN的故障注入与边界复现全流程」）。」，核验日期 2026-12-16；算例口径种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751）。

## 场景锚点与输入事实：面向LoRaWAN的故障注入与边界复现全…（D05-new-048）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D05-new-048 |
| 主题焦点 | LoRa/LoRaWAN 入网与距离排错场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-048 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D05-new-048 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D05-new-048 |
| 主验证命令 | `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` · 记录 D05-new-048 |
| 验收指标 | 定义注入矩阵：故障类型 × 强度 × 注入时刻。· 记录 D05-new-048 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D05-new-048 |

## 现场速查卡：面向LoRaWAN的故障注入与边界复现全流程（D05-new-048）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D05-new-048） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-048 的版本、链接与复查周期 |

## 可核验事实清单（D05-new-048）

- **事实 1：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-new-048）
- **事实 2：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D05-new-048）
- **事实 3：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-new-048）
- **事实 4：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D05-new-048）
- **事实 5：** LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-new-048）
- **事实 6：** 故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-new-048）
- **事实 7：** Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-048）
- **事实 8：** 注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-new-048）
- **事实 9：** 每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-048）
- **事实 10：** 种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751）（D05-new-048）

## 适用场景与风险边界：面向LoRaWAN的故障注入与边界复现全…（D05-new-048）

围绕「面向LoRaWAN的故障注入与边界复现全流程」（记录 D05-new-048），工程对象是 LoRa/LoRaWAN 入网与距离排错，本轮用故障注入与边界复现把现象、证据与验收拆成可复跑步骤，种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751）。（记录 S9701-6382/1） 若日志或抓包与预期不符，先复核 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 与版本信息，再调整假设（D05-new-048）。（记录 S9701-6382/2）

围绕 D05-new-048，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；该条对应记录编号 S9701-6382。对 D05-new-048 而言，典型故障现象：上报距离只有 200 m，这是后续判定与回归的依据（S9701-6382）。围绕 D05-new-048，日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B；该条对应记录编号 S9701-6382。

结合 LoRa/LoRaWAN 入网与距离排错的现场条件，日志样例：W (6500) lorawan: JoinAccept not received, retry 1；在 D05-new-048 中以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 复验并登记 S9701-6382。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，EU868 频点/占空比与地区参数不匹配；在 D05-new-048 中以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 复验并登记 S9701-6382。编号 S9701-6382（D05-new-048）的算例条件：CRC16=0x7055，帧长 109 B，信号 -61 dBm，重试退避 2 s，预算 1621+221 token（USD 0.000751）（补充：见「面向LoRaWAN的故障注入与边界复现全流程」）。

团队复用时把本页的检查清单和模板放入 LoRa/LoRaWAN 入网与距离排错的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「面向LoRaWAN的故障注入与边界复现全流程」）。（记录 S9701-6382/3） 最终交付包含：证据包、命令记录、种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751） 的预算说明、风险清单与验收签字。（记录 S9701-6382/4）

对 D05-new-048 的验收而言，SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败；核对通过后登记 S9701-6382。在 LoRa/LoRaWAN 入网与距离排错任务里，定义注入矩阵：故障类型 × 强度 × 注入时刻，随后用 D05-new-048/S9701-6382 的记录对照预期。现场核对项（D05-new-048）：定位失效阈值与错误处理路径，验证超时/重试/回滚，同时保留 S9701-6382 的原始输出。编号 S9701-6382（D05-new-048）的算例条件：CRC16=0x7055，帧长 109 B，信号 -61 dBm，重试退避 2 s，预算 1621+221 token（USD 0.000751）（补充：见「面向LoRaWAN的故障注入与边界复现全流程」）。

页面 D05-new-048 面向需要交付结果的读者：核心是 LoRa/LoRaWAN 入网与距离排错的故障注入与边界复现，参数按 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 核对，种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751）。（记录 S9701-6382/5） 记录 D05-new-048/S9701-6382 的示例参数：109 B 帧、0x7055 校验、-61 dBm、2 s 退避、1621/221 token（USD 0.000751）。遗留项须写清影响范围、临时绕过方式与到期复查日；D05-new-048 记录不得只留结论。（记录 S9701-6382/6）

本页证据要求写明：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms（补充：见「面向LoRaWAN的故障注入与边界复现全流程」）。（D05-new-048），并据此记录 S9701-6382。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能（补充：见「面向LoRaWAN的故障注入与边界复现全流程」）。（D05-new-048）；在 D05-new-048 中以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 复验并登记 S9701-6382。在 D05-new-048 的核查（编号 S9701-6382）中，LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-new-048）。

## 方法要点（8 条）（D05-new-048）

1. **范围与完成定义。** 处理「面向LoRaWAN的故障注入与边界复现全流程」时先固定完成定义：以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 复跑并满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」，改动范围限定在 LoRa/LoRaWAN 入网与距离排错，不顺手修改无关模块。记录 D05-new-048：对象 LoRa/LoRaWAN 入网与距离排错，方法故障注入与边界复现，验收命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fault-inject-lorawan，来源锚点 Semtech SX1276 产品页，算例/预算种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-048：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-048：先执行 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-048）：定义注入矩阵：故障类型 × 强度 × 注入时刻。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：EU868 频点/占空比与地区参数不匹配；次级风险：AppKey/DevEUI 使用 LSB/MSB 字节序错误。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-048）：EU868 频点/占空比与地区参数不匹配；次级风险 AppKey/DevEUI 使用 LSB/MSB 字节序错误。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-048）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-048）：下次重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-new-048）

以下命令按 LoRa/LoRaWAN 入网与距离排错与故障注入与边界复现的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-048）（补充：见「面向LoRaWAN的故障注入与边界复现全流程」）。

```bash
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
python3 -c "print((0x1D << 0) | 0x72, hex(0x6C8000))"
west build -b nrf52840dk_nrf52840 && west flash
# 故障注入与边界复现 记录：定义注入矩阵：故障类型 × 强度 × 注入时刻。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751）
sha256sum evidence_D05-new-048.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-048）

```text
# 观测点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack
# 假设 1：EU868 频点/占空比与地区参数不匹配
# 假设 2：AppKey/DevEUI 使用 LSB/MSB 字节序错误
# 预期日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B
# 注入/回退：修改 AppKey 一位 → 采集证据 → 恢复环境
# 判定：OTAA 3 次内入网成功且 DevAddr 正确
# 方法要点：定义注入矩阵：故障类型 × 强度 × 注入时刻。；记录基线指标后逐项注入并保存日志/抓包。
```

## 证据与判定表（D05-new-048）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向LoRaWAN的故障注入与边界复现全流程」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「面向LoRaWAN的故障注入与边界复现全流程」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「面向LoRaWAN的故障注入与边界复现全流程」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「面向LoRaWAN的故障注入与边界复现全流程」核对：定义注入矩阵：故障类型 × 强度 × 注入时刻。| 是否满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-new-048） |
| 检查维度 5 | 「面向LoRaWAN的故障注入与边界复现全流程」核对：记录基线指标后逐项注入并保存日志/抓包。| 是否满足「记录基线指标后逐项注入并保存日志/抓包。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-new-048） |

## 成本与时间口径（D05-new-048）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1621 token / 输出约 221 token | 按示例单价折算 USD 0.000751；种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -61 dBm，帧长 109 B，CRC16=0x7055 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-048 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-new-048）

- **误区 1：** 把「EU868 频点/占空比与地区参数不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-048）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-new-048）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D05-new-048）。纠正：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败（记录 D05-new-048）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AppKey/DevEUI 使用 LSB/MSB 字节序错误，必须保留失败输出与 diff（D05-new-048）。纠正：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（记录 D05-new-048）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9701 示例：帧长 109 B、CRC16=0x7055、RSSI -61 dBm、退避 2 s、输入约 1621 token/输出约 221 token（示例单价折算 USD 0.000751） 仅作口径说明，上板需仪器与环境记录（D05-new-048）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D05-new-048）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-048）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-new-048）。

## 签字前检查（D05-new-048）

- [ ] 定义注入矩阵：故障类型 × 强度 × 注入时刻。（D05-new-048）
- [ ] 记录基线指标后逐项注入并保存日志/抓包。（D05-new-048）
- [ ] 定位失效阈值与错误处理路径，验证超时/重试/回滚。（D05-new-048）
- [ ] 修复后重复注入矩阵，确保全部通过并更新清单。（D05-new-048）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D05-new-048）
- [ ] 连续 100 帧上报丢包 <2%（D05-new-048）
- [ ] 已保存 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-048）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D05-new-048）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-048）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-048）

## 相关条目（D05-new-048）

- 配套深化页：[r05-deepen-048-fault-inject-lorawan-capture-perm.md](r05-deepen-048-fault-inject-lorawan-capture-perm.md)
- 同模块关联：[r05-105-hypothesis-loop-rtos-net-crash.md](r05-105-hypothesis-loop-rtos-net-crash.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-048）

以下来源用于「面向LoRaWAN的故障注入与边界复现全流程」 口径核对（记录 D05-new-048），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-048）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-048）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-048）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-048）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-048）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错抓包与仪器协作取证：证据、命令与回归](./r05-047-instrument-capture-lorawan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa/LoRaWAN 入网与距离排错的寄存器/配置差异对比：AI 辅助调试实战](./r05-049-register-diff-lorawan.md)
