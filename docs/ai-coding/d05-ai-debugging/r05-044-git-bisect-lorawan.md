---
title: "LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册"
description: "LoRa/LoRaWAN 入网与距离排错场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册

「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-044）。本页按 Git Bisect 二分定位组织：验收命令为 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」）。」，核验日期 2026-12-16；算例口径种子 9313 示例：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（示例单价折算 USD 0.000746）。

## 工程锚点表：LoRa/LoRaWAN 入网与距离排错…（D05-new-044）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D05-new-044 |
| 主题焦点 | LoRa/LoRaWAN 入网与距离排错场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-044 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D05-new-044 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D05-new-044 |
| 主验证命令 | `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` · 记录 D05-new-044 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-new-044 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D05-new-044 |

## 关键字段与命令速查表：LoRa/LoRaWAN 入网与距离排错…（D05-new-044）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D05-new-044） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9313 示例：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（示例单价折算 USD 0.000746） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-044 的版本、链接与复查周期 |

## 本页事实清单（D05-new-044）

- **事实 1：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-new-044）
- **事实 2：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D05-new-044）
- **事实 3：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-new-044）
- **事实 4：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D05-new-044）
- **事实 5：** LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-new-044）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-044）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-044）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-new-044）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-new-044）
- **事实 10：** 种子 9313 示例：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（示例单价折算 USD 0.000746）（D05-new-044）

## 工程边界与上下文：LoRa/LoRaWAN 入网与距离排错…（D05-new-044）

阅读「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」（D05-new-044）前先确认 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，再按 Git Bisect 二分定位收集证据并运行 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`。（记录 S9313-9447/1） 把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…。（记录 S9313-9447/2）

具体到 D05-new-044：日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B。把以下内容写入 D05-new-044 的复现记录：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)（S9313-9447）。对 D05-new-044 的验收而言，AppKey/DevEUI 使用 LSB/MSB 字节序错误；核对通过后登记 S9313-9447。

另一条可核验信息：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败；它决定 LoRa/LoRaWAN 入网与距离排错的排错顺序与回退点（D05-new-044 / S9313-9447）。面向 LoRa/LoRaWAN 入网与距离排错，找到最近可用的 good 标签/提交与当前 bad 提交；若偏差超阈值，按 D05-new-044 的步骤回退（S9313-9447）。本页 D05-new-044 的种子算例（S9313-9447）：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（USD 0.000746）。

每条结论都对应 Semtech SX1276 产品页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-new-044）（补充：见「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」）。（记录 S9313-9447/3） 完成后把本页 D05-new-044 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S9313-9447/4）

检查 D05-new-044 时不要漏掉：运行 git bisect run 自动定位首个坏提交；把它对应到编号 S9313-9447 的命令输出。从 LoRa/LoRaWAN 入网与距离排错的观测点出发，LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-new-044）；D05-new-044 的复跑结果记入 S9313-9447。检查 D05-new-044 时不要漏掉：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-new-044）；把它对应到编号 S9313-9447 的命令输出（补充：见「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」）。本页 S9313-9447 复算样例：0x0011（CRC16）、81 B 载荷、-58 dBm、8 s、1233/313 token、USD 0.000746，记录于 D05-new-044。

把「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」当作一次可复跑的小工程（D05-new-044）：对象 LoRa/LoRaWAN 入网与距离排错，关键约束 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，并用 Git Bisect 二分定位固定变量。（记录 S9313-9447/5） 记录 D05-new-044/S9313-9447 的示例参数：81 B 帧、0x0011 校验、-58 dBm、8 s 退避、1233/313 token（USD 0.000746）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LoRa/LoRaWAN 入网与距离排错故障先读本页清单避免重复踩坑（补充：见「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」）。（记录 S9313-9447/6）

检查 D05-new-044 时不要漏掉：LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-new-044）；把它对应到编号 S9313-9447 的命令输出（补充：见「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」）。结合 Git Bisect 二分定位，自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-044）；若与预期不符，按 S9313-9447 回到原始证据定位（D05-new-044）。检查 D05-new-044 时不要漏掉：二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-new-044）；把它对应到编号 S9313-9447 的命令输出（补充：见「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」）。

## 交付要点（8 条）（D05-new-044）

1. **范围与完成定义。** 处理「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」时先固定完成定义：以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 复跑并满足「找到最近可用的 good 标签/提交与当前 bad 提交。」，改动范围限定在 LoRa/LoRaWAN 入网与距离排错，不顺手修改无关模块。记录 D05-new-044：对象 LoRa/LoRaWAN 入网与距离排错，方法 Git Bisect 二分定位，验收命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Semtech SX1276 产品页，噪声日志先裁剪并保留行号。本页输入标识 git-bisect-lorawan，来源锚点 Semtech SX1276 产品页，算例/预算种子 9313 示例：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（示例单价折算 USD 0.000746）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 9313 示例：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（示例单价折算 USD 0.000746） 仅用于说明计算口径。核验口径 D05-new-044：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-044：先执行 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-044）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：EU868 频点/占空比与地区参数不匹配；次级风险：AppKey/DevEUI 使用 LSB/MSB 字节序错误。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-044）：EU868 频点/占空比与地区参数不匹配；次级风险 AppKey/DevEUI 使用 LSB/MSB 字节序错误。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-044）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-044）：下次重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-new-044）

以下命令按 LoRa/LoRaWAN 入网与距离排错与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-044）（补充：见「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」）。

```bash
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
python3 -c "print((0x1D << 0) | 0x72, hex(0x6C8000))"
west build -b nrf52840dk_nrf52840 && west flash
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 9313 示例：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（示例单价折算 USD 0.000746）
sha256sum evidence_D05-new-044.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-044）

```text
# 观测点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack
# 假设 1：EU868 频点/占空比与地区参数不匹配
# 假设 2：AppKey/DevEUI 使用 LSB/MSB 字节序错误
# 预期日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B
# 注入/回退：修改 AppKey 一位 → 采集证据 → 恢复环境
# 判定：OTAA 3 次内入网成功且 DevAddr 正确
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 风险与证据矩阵（D05-new-044）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LoRa/LoRaWAN 入网与距离排错：Git…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「LoRa/LoRaWAN 入网与距离排错：Git…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「LoRa/LoRaWAN 入网与距离排错：Git…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「LoRa/LoRaWAN 入网与距离排错：Git…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-new-044） |
| 检查维度 5 | 「LoRa/LoRaWAN 入网与距离排错：Git…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-new-044） |

## 时间窗口与预算（D05-new-044）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1233 token / 输出约 313 token | 按示例单价折算 USD 0.000746；种子 9313 示例：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（示例单价折算 USD 0.000746） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -58 dBm，帧长 81 B，CRC16=0x0011 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-044 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-new-044）

- **误区 1：** 把「EU868 频点/占空比与地区参数不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-044）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-new-044）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D05-new-044）。纠正：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败（记录 D05-new-044）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AppKey/DevEUI 使用 LSB/MSB 字节序错误，必须保留失败输出与 diff（D05-new-044）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-new-044）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9313 示例：帧长 81 B、CRC16=0x0011、RSSI -58 dBm、退避 8 s、输入约 1233 token/输出约 313 token（示例单价折算 USD 0.000746） 仅作口径说明，上板需仪器与环境记录（D05-new-044）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D05-new-044）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-044）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-new-044）。

## 验收核对表（D05-new-044）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-new-044）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-new-044）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-new-044）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-new-044）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D05-new-044）
- [ ] 连续 100 帧上报丢包 <2%（D05-new-044）
- [ ] 已保存 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-044）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D05-new-044）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-044）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-044）

## 参考与互链（D05-new-044）

- 配套深化页：[r05-deepen-044-git-bisect-lorawan-weaknet-stress.md](r05-deepen-044-git-bisect-lorawan-weaknet-stress.md)
- 同模块关联：[r05-093-core-dump-at-uart.md](r05-093-core-dump-at-uart.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-044）

以下来源用于「LoRa/LoRaWAN 入网与距离排错：Git Bisect…」 口径核对（记录 D05-new-044），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-044）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-044）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-044）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-044）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-044）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实战](./r05-043-core-dump-lorawan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收](./r05-045-hypothesis-loop-lorawan.md)
