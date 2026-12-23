---
title: "深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收」补充 LoRa/LoRaWAN 入网与距离排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-045-hypothesis-loop-lorawan.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处理

「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-045）。本页按假设清单与单变量实验组织：验收命令为 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，通过标准为「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）（补充：见「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处理」）。」，核验日期 2026-12-16；算例口径种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091）。

## 对象、参数与验收锚点：深化：假设清单与单变量实验：LoRa…（D05-deepen-045）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D05-deepen-045 |
| 主题焦点 | 自动化脚本与批处理：围绕「假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收」补充 LoRa/LoRaWAN 入网与距离排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-045 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D05-deepen-045 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D05-deepen-045 |
| 主验证命令 | `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` · 记录 D05-deepen-045 |
| 验收指标 | 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。· 记录 D05-deepen-045 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D05-deepen-045 |

## 故障现象与参数对照：深化：假设清单与单变量实验：LoRa…（D05-deepen-045）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D05-deepen-045） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-045 的版本、链接与复查周期 |

## 核验事实列表（D05-deepen-045）

- **事实 1：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-deepen-045）
- **事实 2：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D05-deepen-045）
- **事实 3：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-deepen-045）
- **事实 4：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D05-deepen-045）
- **事实 5：** LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-deepen-045）
- **事实 6：** 每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-deepen-045）
- **事实 7：** 实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-deepen-045）
- **事实 8：** 优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-deepen-045）
- **事实 9：** 连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-deepen-045）
- **事实 10：** 种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091）（D05-deepen-045）

## 场景拆解与适用边界：深化：假设清单与单变量实验：LoRa…（D05-deepen-045）

D05-deepen-045 把「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处…」当作可验证工程：对象 LoRa/LoRaWAN 入网与距离排错，方法假设清单与单变量实验，预算口径种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091）。（记录 S9423-5207/1） 执行顺序采用单变量：先记录基线 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S9423-5207/2）

检查 D05-deepen-045 时不要漏掉：典型故障现象：上报距离只有 200 m；把它对应到编号 S9423-5207 的命令输出。围绕 D05-deepen-045，日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B；该条对应记录编号 S9423-5207。将日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) 列为 D05-deepen-045 的必填证据（编号 S9423-5207）。

从 LoRa/LoRaWAN 入网与距离排错的观测点出发，EU868 频点/占空比与地区参数不匹配；D05-deepen-045 的复跑结果记入 S9423-5207。针对假设清单与单变量实验的落地：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败；把 D05-deepen-045 的判定结果写入 S9423-5207。编号 S9423-5207（D05-deepen-045）的算例条件：CRC16=0x4A1F，帧长 71 B，信号 -58 dBm，重试退避 8 s，预算 1343+423 token（USD 0.00091）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处理」）。（记录 S9423-5207/3） 最终交付包含：证据包、命令记录、种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091） 的预算说明、风险清单与验收签字。（记录 S9423-5207/4）

对 D05-deepen-045 而言，列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序），这是后续判定与回归的依据（S9423-5207）。在 LoRa/LoRaWAN 入网与距离排错任务里，执行实验并记录预测 vs 实际；淘汰被证伪假设，随后用 D05-deepen-045/S9423-5207 的记录对照预期。复核清单第 D05-deepen-045 项：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-deepen-045）（编号 S9423-5207）（补充：见「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处理」）。本页 S9423-5207 复算样例：0x4A1F（CRC16）、71 B 载荷、-58 dBm、8 s、1343/423 token、USD 0.00091，记录于 D05-deepen-045。

「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处…」是 D05-deepen-045 的核心记录：对象 LoRa/LoRaWAN 入网与距离排错，方法假设清单与单变量实验，所有数值均标注来源/测试条件，种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091）。（记录 S9423-5207/5） 对 D05-deepen-045 的预算口径（S9423-5207）：输入 1343 token、输出 423 token、折算 USD 0.00091；伴随 0x4A1F/71 B/-58 dBm/8 s 的复算参数。记录 D05-deepen-045 的下一步：按 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 复跑并保存输出；若仍失败，把 EU868 频点/占空比与地区参数不匹配写成最小反例。（记录 S9423-5207/6）

对 D05-deepen-045 的验收而言，SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-deepen-045）；核对通过后登记 S9423-5207。从 LoRa/LoRaWAN 入网与距离排错的观测点出发，LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-deepen-045）；D05-deepen-045 的复跑结果记入 S9423-5207。在 D05-deepen-045 的证据表中补一行：实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-deepen-045）（编号 S9423-5207）（补充：见「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处理」）。

## 方法要点（8 条）（D05-deepen-045）

1. **范围与完成定义。** 「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处…」的第一约束是边界：对象 LoRa/LoRaWAN 入网与距离排错，方法假设清单与单变量实验，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-045：对象 LoRa/LoRaWAN 入网与距离排错，方法假设清单与单变量实验，验收命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 hypothesis-loop-lorawan-automation，来源锚点 Semtech SX1276 产品页，算例/预算种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-045：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-045：先执行 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。与异常路径；保留 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-045）：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-045）：EU868 频点/占空比与地区参数不匹配；次级风险 AppKey/DevEUI 使用 LSB/MSB 字节序错误。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-045）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-deepen-045）：下次重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-deepen-045）

以下命令按 LoRa/LoRaWAN 入网与距离排错与假设清单与单变量实验的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-045）（补充：见「深化：假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚本与批处理」）。

```bash
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
python3 -c "print((0x1D << 0) | 0x72, hex(0x6C8000))"
west build -b nrf52840dk_nrf52840 && west flash
# 假设清单与单变量实验 记录：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091）
sha256sum evidence_D05-deepen-045.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-045）

```text
# 观测点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack
# 假设 1：EU868 频点/占空比与地区参数不匹配
# 假设 2：AppKey/DevEUI 使用 LSB/MSB 字节序错误
# 预期日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B
# 注入/回退：修改 AppKey 一位 → 采集证据 → 恢复环境
# 判定：OTAA 3 次内入网成功且 DevAddr 正确
# 方法要点：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；为每个假设设计单变量实验与观测指标（日志/抓包/电流）。
```

## 判定矩阵与证据（D05-deepen-045）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：假设清单与单变量实验：LoRa/LoRaWAN…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：假设清单与单变量实验：LoRa/LoRaWAN…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：假设清单与单变量实验：LoRa/LoRaWAN…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：假设清单与单变量实验：LoRa/LoRaWAN…」核对：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。| 是否满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-deepen-045） |
| 检查维度 5 | 「深化：假设清单与单变量实验：LoRa/LoRaWAN…」核对：为每个假设设计单变量实验与观测指标（日志/抓包/电流）。| 是否满足「为每个假设设计单变量实验与观测指标（日志/抓包/电流）。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-deepen-045） |

## token/重试预算表（D05-deepen-045）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1343 token / 输出约 423 token | 按示例单价折算 USD 0.00091；种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -58 dBm，帧长 71 B，CRC16=0x4A1F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-045 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-045）

- **误区 1：** 把「EU868 频点/占空比与地区参数不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-045）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-deepen-045）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D05-deepen-045）。纠正：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败（记录 D05-deepen-045）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AppKey/DevEUI 使用 LSB/MSB 字节序错误，必须保留失败输出与 diff（D05-deepen-045）。纠正：同时改多个变量导致无法归因；凭直觉直接改代码不记录假设（记录 D05-deepen-045）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9423 示例：帧长 71 B、CRC16=0x4A1F、RSSI -58 dBm、退避 8 s、输入约 1343 token/输出约 423 token（示例单价折算 USD 0.00091） 仅作口径说明，上板需仪器与环境记录（D05-deepen-045）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D05-deepen-045）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-045）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-deepen-045）。

## 签字前检查（D05-deepen-045）

- [ ] 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。（D05-deepen-045）
- [ ] 为每个假设设计单变量实验与观测指标（日志/抓包/电流）。（D05-deepen-045）
- [ ] 执行实验并记录预测 vs 实际；淘汰被证伪假设。（D05-deepen-045）
- [ ] 收敛到根因后补回归用例，并更新排查手册。（D05-deepen-045）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D05-deepen-045）
- [ ] 连续 100 帧上报丢包 <2%（D05-deepen-045）
- [ ] 已保存 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-045）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D05-deepen-045）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-045）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-045）

## 关联阅读（D05-deepen-045）

- 基础页：[r05-045-hypothesis-loop-lorawan.md](r05-045-hypothesis-loop-lorawan.md)
- 同模块关联：[r05-deepen-090-fix-regression-ota-update-cross-tool.md](r05-deepen-090-fix-regression-ota-update-cross-tool.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-deepen-045）

以下来源用于「深化：假设清单与单变量实验：LoRa/LoRaWAN…」 口径核对（记录 D05-deepen-045），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-045）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-045）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-045）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-045）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-045）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与](./r05-deepen-044-git-bisect-lorawan-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——LoRa/LoRaWAN 入网与距离排错×调试上下文打包与脱敏——团队交](./r05-deepen-046-context-pack-lorawan-handoff.md)
