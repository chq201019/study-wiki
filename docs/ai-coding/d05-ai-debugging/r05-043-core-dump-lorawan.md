---
title: "LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战"
description: "LoRa/LoRaWAN 入网与距离排错场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战

「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-043）。本页按 Core Dump 与回溯分析组织：验收命令为 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」）。」，核验日期 2026-12-16；算例口径种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006）。

## 场景锚点与输入事实：LoRa/LoRaWAN 入网与距离排错…（D05-new-043）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D05-new-043 |
| 主题焦点 | LoRa/LoRaWAN 入网与距离排错场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-043 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D05-new-043 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D05-new-043 |
| 主验证命令 | `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` · 记录 D05-new-043 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-new-043 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D05-new-043 |

## 协议参数与错误码速查：LoRa/LoRaWAN 入网与距离排错的C…（D05-new-043）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D05-new-043） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-043 的版本、链接与复查周期 |

## 10 条具体事实（D05-new-043）

- **事实 1：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-new-043）
- **事实 2：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D05-new-043）
- **事实 3：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-new-043）
- **事实 4：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D05-new-043）
- **事实 5：** LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-new-043）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-new-043）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-new-043）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-new-043）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-new-043）
- **事实 10：** 种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006）（D05-new-043）

## 场景说明与限制条件：LoRa/LoRaWAN 入网与距离排错…（D05-new-043）

把「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」当作一次可复跑的小工程（D05-new-043）：对象 LoRa/LoRaWAN 入网与距离排错，关键约束 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，并用 Core Dump 与回溯分析固定变量。（记录 S9216-8206/1） 把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…。（记录 S9216-8206/2）

复核 D05-new-043 时逐字确认：LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-new-043）（S9216-8206）。对 D05-new-043 的验收而言，espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-new-043）；核对通过后登记 S9216-8206。工作底稿里应保留这一条：addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-new-043）（D05-new-043 / S9216-8206）。

把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006）（D05-new-043），最终以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出复核（D05-new-043 / S9216-8206）。在 LoRa/LoRaWAN 入网与距离排错任务里，SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00，随后用 D05-new-043/S9216-8206 的记录对照预期。本页 D05-new-043 的种子算例（S9216-8206）：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（USD 0.0006）（补充：见「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」）。（记录 S9216-8206/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S9216-8206/4）

记录 D05-new-043 的关键前提：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；对应 S9216-8206 的证据文件。把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：典型故障现象：上报距离只有 200 m，最终以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出复核（D05-new-043 / S9216-8206）（补充：见「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」）。围绕 D05-new-043，日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B；该条对应记录编号 S9216-8206。本页 D05-new-043 的种子算例（S9216-8206）：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（USD 0.0006）（补充：见「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」）。

页面 D05-new-043 以 LoRa/LoRaWAN 入网与距离排错为中心，不做范围外改动；主线 Core Dump 与回溯分析，种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006）。（记录 S9216-8206/5） 本页 S9216-8206 复算样例：0xE400（CRC16）、104 B 载荷、-71 dBm、2 s、1136/216 token、USD 0.0006，记录于 D05-new-043。遗留项须写清影响范围、临时绕过方式与到期复查日；D05-new-043 记录不得只留结论。（记录 S9216-8206/6）

复核清单第 D05-new-043 项：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)（编号 S9216-8206）。结合 Core Dump 与回溯分析，AppKey/DevEUI 使用 LSB/MSB 字节序错误；若与预期不符，按 S9216-8206 回到原始证据定位（D05-new-043）。工作底稿里应保留这一条：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（D05-new-043 / S9216-8206）。

## 关键要点（8 条）（D05-new-043）

1. **范围与完成定义。** 「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」的第一约束是边界：对象 LoRa/LoRaWAN 入网与距离排错，方法 Core Dump 与回溯分析，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-043：对象 LoRa/LoRaWAN 入网与距离排错，方法 Core Dump 与回溯分析，验收命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 core-dump-lorawan，来源锚点 Semtech SX1276 产品页，算例/预算种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006） 仅用于说明计算口径。核验口径 D05-new-043：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-043：先执行 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-043）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-043）：EU868 频点/占空比与地区参数不匹配；次级风险 AppKey/DevEUI 使用 LSB/MSB 字节序错误。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-043）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-043）：下次重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D05-new-043）

以下命令按 LoRa/LoRaWAN 入网与距离排错与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-043）（补充：见「LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战」）。

```bash
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
python3 -c "print((0x1D << 0) | 0x72, hex(0x6C8000))"
west build -b nrf52840dk_nrf52840 && west flash
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006）
sha256sum evidence_D05-new-043.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-043）

```text
# 观测点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack
# 假设 1：EU868 频点/占空比与地区参数不匹配
# 假设 2：AppKey/DevEUI 使用 LSB/MSB 字节序错误
# 预期日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B
# 注入/回退：修改 AppKey 一位 → 采集证据 → 恢复环境
# 判定：OTAA 3 次内入网成功且 DevAddr 正确
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 证据与判定表（D05-new-043）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LoRa/LoRaWAN 入网与距离排错的Core…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「LoRa/LoRaWAN 入网与距离排错的Core…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「LoRa/LoRaWAN 入网与距离排错的Core…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「LoRa/LoRaWAN 入网与距离排错的Core…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-new-043） |
| 检查维度 5 | 「LoRa/LoRaWAN 入网与距离排错的Core…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-new-043） |

## 时间窗口与预算（D05-new-043）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1136 token / 输出约 216 token | 按示例单价折算 USD 0.0006；种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -71 dBm，帧长 104 B，CRC16=0xE400 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-043 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-new-043）

- **误区 1：** 把「EU868 频点/占空比与地区参数不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-043）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-new-043）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D05-new-043）。纠正：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败（记录 D05-new-043）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AppKey/DevEUI 使用 LSB/MSB 字节序错误，必须保留失败输出与 diff（D05-new-043）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-new-043）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9216 示例：帧长 104 B、CRC16=0xE400、RSSI -71 dBm、退避 2 s、输入约 1136 token/输出约 216 token（示例单价折算 USD 0.0006） 仅作口径说明，上板需仪器与环境记录（D05-new-043）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D05-new-043）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-043）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-new-043）。

## 签字前检查（D05-new-043）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-new-043）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-new-043）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-new-043）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-new-043）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D05-new-043）
- [ ] 连续 100 帧上报丢包 <2%（D05-new-043）
- [ ] 已保存 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-043）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D05-new-043）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-043）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-043）

## 关联页面（D05-new-043）

- 配套深化页：[r05-deepen-043-core-dump-lorawan-failure-postmortem.md](r05-deepen-043-core-dump-lorawan-failure-postmortem.md)
- 同模块关联：[r05-090-fix-regression-ota-update.md](r05-090-fix-regression-ota-update.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-043）

以下来源用于「LoRa/LoRaWAN 入网与距离排错的Core Dump…」 口径核对（记录 D05-new-043），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-043）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-043）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-043）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-043）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-043）

---

**上一篇**：[面向LoRaWAN的日志分级与断点调试全流程](./r05-042-logs-breakpoints-lorawan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册](./r05-044-git-bisect-lorawan.md)
