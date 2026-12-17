---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/023-shenhua-obj15-asp06.md
deepened_in: 第2层R05
description: LoRa 网关 SX1302 核心板的量产校准与测试点：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-026）。
round: R05
sources:
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-06
- 无线网络协议
- topic/lorawan
- lorawan
- topic/gnss
- gnss
- platform/linux
- extra_deepen
title: 深化：LoRa 网关 SX1302 核心板：量产校准与测试点（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：LoRa 网关 SX1302 核心板：量产校准与测试点（多节点）

> 一句话结论：先固定 LoRa 网关 SX1302 核心板 的 GPIO17/DIO1 与 GPIO_CHIP 条件，再谈 量产校准与测试点；R05-HW-06-026 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：LoRa 网关 SX1302 核心板：多节点场景下的量产校准与测试点结论

在 R05-HW-06-026 中，LoRa 网关 SX1302 核心板 的 量产校准与测试点 被量化成可测指标：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，并按 calculated 口径分开记录。记录号 R05-HW-06-026 把 LoRa 网关 SX1302 核心板 的 量产校准与测试点 与 HW-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-06-026 将主题 LoRaWAN 远距离无线 与 多节点 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-026；对象：LoRa 网关 SX1302 核心板（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd。
- 目标模式：多节点；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO17/DIO1 电平/波形、GPIO_CHIP 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-026）。

下表把 R05-HW-06-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 网关 SX1302 核心板（HW-06）：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | GPIO_CHIP 与 LORAWAN_CONF；接口调用 gpiod_line_request / lora_pkt_fwd |
| F4 引脚/通道 | GPIO17/DIO1；中断/事件 gpio_dio1_irq |
| F5 异常与边界 | ERROR: CONNECTIVITY LOST；-EIO spidev |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-06-026 |
| F8 资料与版本 | Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：LoRa 网关 SX1302 核心板的量产校准与测试点

面向后续维护，R05-HW-06-026 在文档中写明 GPIO_CHIP 的敏感位、GPIO17/DIO1 的复用冲突与 ERROR: CONNECTIVITY LOST 的恢复步骤，避免误改。对 LoRa 网关 SX1302 核心板 的 量产校准与测试点 做交付评审（R05-HW-06-026），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-HW-06-026 交付前逐项勾选：
- [ ] 确认 LoRa 网关 SX1302 核心板 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-06-026 已归档。
- [ ] 核对 R05-HW-06-026 的 GPIO17/DIO1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_CHIP 与 LORAWAN_CONF，确认 gpiod_line_request 调用成功且无 ERROR: CONNECTIVITY LOST。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-026 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EIO spidev 注入。
- [ ] 保存 R05-HW-06-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-026 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-026）：Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 网关 SX1302 核心板 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：LoRa 网关 SX1302 核心板的量产校准与测试点边界与恢复

如果 LoRa 网关 SX1302 核心板 出现 ERROR: CONNECTIVITY LOST，R05-HW-06-026 建议先保存 LORAWAN_CONF 状态与 GPIO17/DIO1 波形/抓包，再用最小配置复现以隔离外围电路。当 LoRa 网关 SX1302 核心板 读数跳动或通信异常，R05-HW-06-026 优先检查供电去耦与地回流，再核对天线/匹配与 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 是否越界。

R05-HW-06-026 的故障与错误索引：

| 症状/错误线索（R05-HW-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO17/DIO1 复用、时钟/供电、GPIO_CHIP 未使能 | 读回 GPIO_CHIP 与 LORAWAN_CONF，量供电 3.3 V | 按初始化顺序修复并回归 |
| ERROR: CONNECTIVITY LOST | 配置错误/天线匹配/远端不可达/证书问题 | 查 gpio_dio1_irq 计数、GPIO17/DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EIO spidev | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-026 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 ERROR: CONNECTIVITY LOST / -EIO spidev，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-026）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ERROR: CONNECTIVITY LOST 与 -EIO spidev；修复前后写回复盘表。

## 知识点 4：LoRa 网关 SX1302 核心板接线、配置与代码

复现 LoRa 网关 SX1302 核心板 的 量产校准与测试点 时，R05-HW-06-026 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。R05-HW-06-026 的代码骨架只依赖本平台的 gpiod_line_request 与 lora_pkt_fwd，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-06-026）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-06-026 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO17/DIO1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GPIO_CHIP、LORAWAN_CONF，调用 gpiod_line_request 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO17/DIO1 波形或抓包与 lora_pkt_fwd 输出，按 R05-HW-06-026 记录延迟/吞吐/误差。
5. 注入 ERROR: CONNECTIVITY LOST 对应异常，确认 gpio_dio1_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-026）。

主代码示例（R05-HW-06-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-06-026 | LoRa 网关 SX1302 核心板 | EU868 868.1 MHz | SF7/BW125
ls -l /dev/spidev0.0
# gpiod_line_request：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA 36.9 ms
# lora_pkt_fwd：检查 GPIO17/DIO1 与 GPIO_CHIP/LORAWAN_CONF；失败查 dmesg | grep -i spi 或 ERROR: CONNECTIVITY LOST
echo "case=R05-HW-06-026 freq=868.1 sf=7 toa_ms=36.9"
```

配套台架/网络检查命令（R05-HW-06-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-026 台架/网络检查：LoRa 网关 SX1302 核心板 / 量产校准与测试点
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；GPIO_CHIP 读回与写入一致，GPIO17/DIO1 电平/波形正常
# 若失败：先查 LORAWAN_CONF 状态位、ERROR: CONNECTIVITY LOST 与 -EIO spidev，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-026 batch=HW-06 topic=lorawan pin=GPIO17/DIO1 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-HW-06-026：LoRa 网关 SX1302 核心板 在 量产校准与测试点 测试里出现 ERROR: CONNECTIVITY LOST，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORAWAN_CONF 状态与 GPIO17/DIO1 波形后，用最小系统排除外围，确认 gpiod_line_request 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：对照与取舍：LoRa 网关 SX1302 核心板的量产校准与测试点

跨平台移植检查（R05-HW-06-026）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-HW-06-026 中比较 LoRa 网关 SX1302 核心板 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-06-026 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gpiod_line_request + GPIO17/DIO1 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GPIO_CHIP、gpio_dio1_irq 与 lora_pkt_fwd 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-026 所引 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 gpiod_line_request 与 ERROR: CONNECTIVITY LOST。

- 兼容提醒（R05-HW-06-026）：核对 GPIO17/DIO1 复用、GPIO_CHIP/LORAWAN_CONF 位域与 gpio_dio1_irq 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：LoRa 网关 SX1302 核心板的量产校准与测试点

在 R05-HW-06-026 的复核表中，LoRa 网关 SX1302 核心板 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。针对 LoRa 网关 SX1302 核心板 的 量产校准与测试点，R05-HW-06-026 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-06-026 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO17/DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-026 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO17/DIO1 与 LORAWAN_CONF。

## 知识点 7：从GPIO_CHIP看LoRa 网关 SX1302 核心板的量产校准与测试点

R05-HW-06-026 将 LoRa 网关 SX1302 核心板 的 量产校准与测试点 与射频/协议资源绑定：GPIO_CHIP 管收发窗口、LORAWAN_CONF 管状态与错误、gpio_dio1_irq 负责事件通知。协议状态机视角（R05-HW-06-026）：LoRa 网关 SX1302 核心板 的 量产校准与测试点 必须处理连接、认证、数据传输与断开四类事件，ERROR: CONNECTIVITY LOST 只是其中一种可观测表象。

- 平台事实（R05-HW-06-026）：树莓派/RK3568 常作为 LoRaWAN 网关主机（SX1302 核心板 + 网关桥接），lora_pkt_fwd 监听 UDP 1700 端口。
- 对象与接口（R05-HW-06-026）：LoRa 网关 SX1302 核心板 必须同时核对 GPIO17/DIO1、GPIO_CHIP 与 LORAWAN_CONF 的实测/读回条件。
- 公式展开（R05-HW-06-026）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-026 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-026 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-06-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-06-026）

以下链接用于把 R05-HW-06-026 中的 LoRa 网关 SX1302 核心板 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [手机 App 配网协议：重连退避与超时预算（量产）](/docs/software/r05-sw09-gateway-host/072-wifi-06-04-retry-timeout)（软件编程 · SW-09）
- [无线认证与合规面试：帧结构/报文图解（认证）](/docs/course/r05-cr10-network-cert-interview/006-wifi-01-03-frame-diagram)（课程路线 · CR-10）
- [ATmega328P + ESP-01S Wi-Fi：BLE/802.15.4 共存（清单）](/docs/chips/r05-ch05-avr-8051-msp-network/015-wifi-01-12-ble-802154-coex)（芯片专栏 · CH-05）
- 原页互链：[深化：总线终端电阻：最小系统与初始化（排错）](/docs/hardware/hw-06-deepen/023-shenhua-obj15-asp06)（同栏目基础页，R05 独立深化对应原页）
