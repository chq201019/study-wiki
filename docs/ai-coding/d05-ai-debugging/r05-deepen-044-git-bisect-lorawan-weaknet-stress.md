---
title: "深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测"
description: "弱网与并发压测：围绕「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」补充 LoRa/LoRaWAN 入网与距离排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-044-git-bisect-lorawan.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测

「深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-044）。本页按 Git Bisect 二分定位组织：验收命令为 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测」）。」，核验日期 2026-12-16；算例口径种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765）。

## 场景事实卡：深化：LoRa/LoRaWAN…（D05-deepen-044）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D05-deepen-044 |
| 主题焦点 | 弱网与并发压测：围绕「LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册」补充 LoRa/LoRaWAN 入网与距离排错的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-044 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D05-deepen-044 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D05-deepen-044 |
| 主验证命令 | `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` · 记录 D05-deepen-044 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-deepen-044 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D05-deepen-044 |

## 寄存器与命令速查：深化：LoRa/LoRaWAN…（D05-deepen-044）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D05-deepen-044） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-044 的版本、链接与复查周期 |

## 数据与来源事实（D05-deepen-044）

- **事实 1：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D05-deepen-044）
- **事实 2：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D05-deepen-044）
- **事实 3：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D05-deepen-044）
- **事实 4：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D05-deepen-044）
- **事实 5：** LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-deepen-044）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-deepen-044）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-deepen-044）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-deepen-044）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-deepen-044）
- **事实 10：** 种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765）（D05-deepen-044）

## 适用场景与风险边界：深化：LoRa/LoRaWAN…（D05-deepen-044）

本页 D05-deepen-044 处理「深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测」，对象锁定为 LoRa/LoRaWAN 入网与距离排错，方法以 Git Bisect 二分定位为主线，先固定种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765）。（记录 S9326-8207/1） 关键参数包括 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，寄存器/协议字段涉及 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S9326-8207/2）

本页证据要求写明：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测」）。（D05-deepen-044），并据此记录 S9326-8207。记录 D05-deepen-044 的关键前提：LoRaWAN Class A 在每次上行后打开 RX1（1 s）与 RX2（2 s）接收窗口，其他时间不下行。（D05-deepen-044）；对应 S9326-8207 的证据文件。复核清单第 D05-deepen-044 项：自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-deepen-044）（编号 S9326-8207）。

面向 LoRa/LoRaWAN 入网与距离排错，验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-deepen-044）；若偏差超阈值，按 D05-deepen-044 的步骤回退（S9326-8207）。在执行记录中补充：种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765）（D05-deepen-044），并由 D05-deepen-044 的验收清单核对（S9326-8207）。编号 S9326-8207（D05-deepen-044）的算例条件：CRC16=0x2E0E，帧长 94 B，信号 -71 dBm，重试退避 2 s，预算 1246+326 token（USD 0.000765）。

风险前置检查：EU868 频点/占空比与地区参数不匹配；同时避免 AppKey/DevEUI 使用 LSB/MSB 字节序错误（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测」）。两项都要写成失败注入或回归用例（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测」）。（记录 S9326-8207/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LoRa/LoRaWAN 入网与距离排错故障先读本页清单避免重复踩坑。（记录 S9326-8207/4）

检查 D05-deepen-044 时不要漏掉：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；把它对应到编号 S9326-8207 的命令输出。把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack，最终以 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 输出复核（D05-deepen-044 / S9326-8207）。把以下内容写入 D05-deepen-044 的复现记录：典型故障现象：上报距离只有 200 m（S9326-8207）。示例值核对行（D05-deepen-044 / S9326-8207）：94 B、CRC16=0x2E0E、-71 dBm、退避 2 s、token 1246/326、费用 USD 0.000765。

D05-deepen-044 记录的对象为 LoRa/LoRaWAN 入网与距离排错，主验证命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`；本文用 Git Bisect 二分定位组织事实、操作与反例，种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765）。（记录 S9326-8207/5） 记录 D05-deepen-044/S9326-8207 的示例参数：94 B 帧、0x2E0E 校验、-71 dBm、2 s 退避、1246/326 token（USD 0.000765）。本页 D05-deepen-044 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S9326-8207/6）

具体到 D05-deepen-044：日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B。结合 Git Bisect 二分定位，日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)；若与预期不符，按 S9326-8207 回到原始证据定位（D05-deepen-044）。复核清单第 D05-deepen-044 项：AppKey/DevEUI 使用 LSB/MSB 字节序错误（编号 S9326-8207）。

## 关键结论与口径（8 条）（D05-deepen-044）

1. **范围与完成定义。** 「深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测」的第一约束是边界：对象 LoRa/LoRaWAN 入网与距离排错，方法 Git Bisect 二分定位，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-044：对象 LoRa/LoRaWAN 入网与距离排错，方法 Git Bisect 二分定位，验收命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 git-bisect-lorawan-weaknet-stress，来源锚点 Semtech SX1276 产品页，算例/预算种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765） 仅用于说明计算口径。核验口径 D05-deepen-044：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-044：先执行 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-044）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-044）：EU868 频点/占空比与地区参数不匹配；次级风险 AppKey/DevEUI 使用 LSB/MSB 字节序错误。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765） 记录。边界记录（D05-deepen-044）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-044）：下次重跑 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-deepen-044）

以下命令按 LoRa/LoRaWAN 入网与距离排错与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-044）（补充：见「深化：LoRa/LoRaWAN 入网与距离排错：Git Bisect 二分定位排错手册——弱网与并发压测」）。

```bash
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
python3 -c "print((0x1D << 0) | 0x72, hex(0x6C8000))"
west build -b nrf52840dk_nrf52840 && west flash
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765）
sha256sum evidence_D05-deepen-044.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-044）

```text
# 观测点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack
# 假设 1：EU868 频点/占空比与地区参数不匹配
# 假设 2：AppKey/DevEUI 使用 LSB/MSB 字节序错误
# 预期日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B
# 注入/回退：修改 AppKey 一位 → 采集证据 → 恢复环境
# 判定：OTAA 3 次内入网成功且 DevAddr 正确
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 检查维度对照（D05-deepen-044）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-deepen-044） |
| 检查维度 5 | 「深化：LoRa/LoRaWAN 入网与距离排错…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp… | 通过 / 需复核（D05-deepen-044） |

## 成本与时间口径（D05-deepen-044）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1246 token / 输出约 326 token | 按示例单价折算 USD 0.000765；种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -71 dBm，帧长 94 B，CRC16=0x2E0E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-044 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-044）

- **误区 1：** 把「EU868 频点/占空比与地区参数不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-044）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-deepen-044）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D05-deepen-044）。纠正：SX1276 RegOpMode 未进入 LoRa 模式或睡眠退出失败（记录 D05-deepen-044）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AppKey/DevEUI 使用 LSB/MSB 字节序错误，必须保留失败输出与 diff（D05-deepen-044）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-deepen-044）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9326 示例：帧长 94 B、CRC16=0x2E0E、RSSI -71 dBm、退避 2 s、输入约 1246 token/输出约 326 token（示例单价折算 USD 0.000765） 仅作口径说明，上板需仪器与环境记录（D05-deepen-044）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D05-deepen-044）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-044）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D05-deepen-044）。

## 交付前自查（D05-deepen-044）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-deepen-044）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-deepen-044）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-deepen-044）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-deepen-044）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D05-deepen-044）
- [ ] 连续 100 帧上报丢包 <2%（D05-deepen-044）
- [ ] 已保存 `tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-044）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D05-deepen-044）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-044）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-044）

## 相关条目（D05-deepen-044）

- 基础页：[r05-044-git-bisect-lorawan.md](r05-044-git-bisect-lorawan.md)
- 同模块关联：[r05-deepen-087-instrument-capture-ota-update-team-seat.md](r05-deepen-087-instrument-capture-ota-update-team-seat.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-044）

以下来源用于「深化：LoRa/LoRaWAN 入网与距离排错：Git…」 口径核对（记录 D05-deepen-044），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-044）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-044）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-044）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-044）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-044）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错的Core Dump 与回溯分析：AI 辅助调试实](./r05-deepen-043-core-dump-lorawan-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[假设清单与单变量实验：LoRa/LoRaWAN 入网与距离排错场景的操作与验收——自动化脚](./r05-deepen-045-hypothesis-loop-lorawan-automation.md)
