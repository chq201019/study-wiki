---
title: "深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册」补充 LoRa/LoRaWAN 入网与距离排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-050-fix-regression-lorawan.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志

「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-050）。本页按修复验证与回归防复发组织：验收命令为 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，通过标准为「保存修复前失败日志与基线指标（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志」）。」，核验日期 2026-12-16；算例口径种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642）。

## 事实与参数锚点：深化：LoRa/LoRaWAN…（D05-deepen-050）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D05-deepen-050 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册」补充 LoRa/LoRaWAN 入网与距离排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-050 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D05-deepen-050 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D05-deepen-050 |
| 主验证命令 | `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` · 记录 D05-deepen-050 |
| 验收指标 | 保存修复前失败日志与基线指标。· 记录 D05-deepen-050 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D05-deepen-050 |

## 硬件/网络参数速查：深化：LoRa/LoRaWAN…（D05-deepen-050）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D05-deepen-050） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-050 的版本、链接与复查周期 |

## 10 条具体事实（D05-deepen-050）

- **事实 1：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-deepen-050）
- **事实 2：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D05-deepen-050）
- **事实 3：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-deepen-050）
- **事实 4：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D05-deepen-050）
- **事实 5：** LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-deepen-050）
- **事实 6：** 修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-deepen-050）
- **事实 7：** 改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-deepen-050）
- **事实 8：** 回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-deepen-050）
- **事实 9：** 验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-deepen-050）
- **事实 10：** 种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642）（D05-deepen-050）

## 场景拆解与适用边界：深化：LoRa/LoRaWAN…（D05-deepen-050）

「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由…」（D05-deepen-050）不假设读者记住手册细节，先把 LoRa/LoRaWAN 入网与距离排错的寄存器/协议字段与修复验证与回归防复发的观测点放到同一证据目录。（记录 S9908-7503/1） 事实依据来自 Semtech SX1276 产品页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…。（记录 S9908-7503/2）

本页证据要求写明：保存修复前失败日志与基线指标，并据此记录 S9908-7503。复核清单第 D05-deepen-050 项：运行复现脚本 + 回归套件 + 压力/弱网测试（编号 S9908-7503）。把以下内容写入 D05-deepen-050 的复现记录：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-deepen-050）（S9908-7503）。

在执行记录中补充：SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志」）。（D05-deepen-050），并由 D05-deepen-050 的验收清单核对（S9908-7503）。在 LoRa/LoRaWAN 入网与距离排错任务里，LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D05-deepen-050），随后用 D05-deepen-050/S9908-7503 的记录对照预期。记录 D05-deepen-050/S9908-7503 的示例参数：76 B 帧、0xD674 校验、-48 dBm、8 s 退避、428/428 token（USD 0.000642）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志」）。（记录 S9908-7503/3） 本页算例/预算口径：种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S9908-7503/4）

检查 D05-deepen-050 时不要漏掉：修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-deepen-050）；把它对应到编号 S9908-7503 的命令输出。执行修复验证与回归防复发时注意：回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-deepen-050）；最终由 D05-deepen-050 的清单核验（S9908-7503）。把以下内容写入 D05-deepen-050 的复现记录：种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642）（D05-deepen-050）（S9908-7503）。本页 S9908-7503 复算样例：0xD674（CRC16）、76 B 载荷、-48 dBm、8 s、428/428 token、USD 0.000642，记录于 D05-deepen-050。

D05-deepen-050 把「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由…」当作可验证工程：对象 LoRa/LoRaWAN 入网与距离排错，方法修复验证与回归防复发，预算口径种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642）。（记录 S9908-7503/5） 本页 D05-deepen-050 的种子算例（S9908-7503）：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（USD 0.000642）。本页算例/预算口径：种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S9908-7503/6）

对 D05-deepen-050 而言，SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00，这是后续判定与回归的依据（S9908-7503）。另一条可核验信息：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；它决定 LoRa/LoRaWAN 入网与距离排错的排错顺序与回退点（D05-deepen-050 / S9908-7503）（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志」）。在 D05-deepen-050 的核查（编号 S9908-7503）中，典型故障现象：上报距离只有 200 m。

## 核心操作要点（8 条）（D05-deepen-050）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-050：对象 LoRa/LoRaWAN 入网与距离排错，方法修复验证与回归防复发，验收命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fix-regression-lorawan-routing-context，来源锚点 Semtech SX1276 产品页，算例/预算种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-050：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-050：先执行 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-050）：保存修复前失败日志与基线指标。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-050）：EU868 频点/占空比与地区参数不匹配；次级风险 AppKey/DevEUI 使用 LSB/MSB 字节序错误。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-050）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-050）：下次重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-deepen-050）

以下命令按 LoRa/LoRaWAN 入网与距离排错与修复验证与回归防复发的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-050）（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志」）。

```bash
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
python3 -c "print((0x1D << 0) | 0x72, hex(0x6C8000))"
west build -b nrf52840dk_nrf52840 && west flash
# 修复验证与回归防复发 记录：保存修复前失败日志与基线指标。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642）
sha256sum evidence_D05-deepen-050.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-050）

```text
# 观测点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack
# 假设 1：EU868 频点/占空比与地区参数不匹配
# 假设 2：AppKey/DevEUI 使用 LSB/MSB 字节序错误
# 预期日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B
# 注入/回退：修改 AppKey 一位 → 采集证据 → 恢复环境
# 判定：OTAA 3 次内入网成功且 DevAddr 正确
# 方法要点：保存修复前失败日志与基线指标。；实施最小修复，逐行审查 diff 与副作用。
```

## 检查维度对照（D05-deepen-050）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：保存修复前失败日志与基线指标。| 是否满足「保存修复前失败日志与基线指标。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-deepen-050） |
| 检查维度 5 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：实施最小修复，逐行审查 diff 与副作用。| 是否满足「实施最小修复，逐行审查 diff 与副作用。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-deepen-050） |

## 预算与权限边界表（D05-deepen-050）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 428 token / 输出约 428 token | 按示例单价折算 USD 0.000642；种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 76 B，CRC16=0xD674 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-050 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-050）

- **误区 1：** 把「EU868 频点/占空比与地区参数不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-050）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-deepen-050）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D05-deepen-050）。纠正：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败（记录 D05-deepen-050）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AppKey/DevEUI 使用 LSB/MSB 字节序错误，必须保留失败输出与 diff（D05-deepen-050）。纠正：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发（记录 D05-deepen-050）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9908 示例：帧长 76 B、CRC16=0xD674、RSSI -48 dBm、退避 8 s、输入约 428 token/输出约 428 token（示例单价折算 USD 0.000642） 仅作口径说明，上板需仪器与环境记录（D05-deepen-050）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D05-deepen-050）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-050）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-deepen-050）。

## 验收核对表（D05-deepen-050）

- [ ] 保存修复前失败日志与基线指标。（D05-deepen-050）
- [ ] 实施最小修复，逐行审查 diff 与副作用。（D05-deepen-050）
- [ ] 运行复现脚本 + 回归套件 + 压力/弱网测试。（D05-deepen-050）
- [ ] 记录根因、修复与复查日期，更新知识库与检查清单。（D05-deepen-050）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D05-deepen-050）
- [ ] 连续 100 帧上报丢包 <2%（D05-deepen-050）
- [ ] 已保存 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-050）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D05-deepen-050）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-050）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-050）

## 关联阅读（D05-deepen-050）

- 基础页：[r05-050-fix-regression-lorawan.md](r05-050-fix-regression-lorawan.md)
- 同模块关联：[r05-deepen-005-hypothesis-loop-wifi-provision-upgrade-regression.md](r05-deepen-005-hypothesis-loop-wifi-provision-upgrade-regression.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-050）

以下来源用于「深化：LoRa/LoRaWAN 入网与距离排错…」 口径核对（记录 D05-deepen-050），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：修复验证与回归防复发排错手册——模型路由、上下文窗口与长日志」）。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-050）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-050）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-050）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-050）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-050）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错的寄存器/配置差异对比：AI 辅助调试实战——MC](./r05-deepen-049-register-diff-lorawan-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[最小可复现构建：LwIP/TCP 协议栈与 Socket 排错场景的操作与验收——团队席位](./r05-deepen-051-min-repro-lwip-tcp-team-seat.md)
