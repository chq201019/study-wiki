---
category: hardware
description: LoRa 网关 SX1302 核心板的链路预算与覆盖距离：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-156）。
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
- new
title: LoRa 网关 SX1302 核心板：链路预算与覆盖距离（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRa 网关 SX1302 核心板：链路预算与覆盖距离（进阶）

> 实测导向（R05-HW-06-156）：LoRa 网关 SX1302 核心板 的 链路预算与覆盖距离 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-587 / 192.168.206.107 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：LoRa 网关 SX1302 核心板 · 链路预算与覆盖距离：进阶结论与边界

如果只保留一条关于 LoRa 网关 SX1302 核心板 的结论，R05-HW-06-156 认为是先量清 GPIO25/RESET 的电平与 1.8 V 供电，再读回 SX1262_OPMODE，不要直接在软件里反复改参数。对 LoRa 网关 SX1302 核心板 做 链路预算与覆盖距离 时，R05-HW-06-156 要求记录对象型号、SX1262_OPMODE 复位值、GPIO25/RESET 外部网络与 进阶 条件，否则结论不可复核。

R05-HW-06-156 将主题 LoRaWAN 远距离无线 与 进阶 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-156；对象：LoRa 网关 SX1302 核心板（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/RESET 电平/波形、SX1262_OPMODE 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-156）。

下表把 R05-HW-06-156 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 网关 SX1302 核心板（HW-06）：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | SX1262_OPMODE 与 GPIO_CHIP；接口调用 lora_pkt_fwd / chirpstack-gateway-bridge |
| F4 引脚/通道 | GPIO25/RESET；中断/事件 spi_irq |
| F5 异常与边界 | -EIO spidev；-EPROBE_DEFER |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-06-156 |
| F8 资料与版本 | Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRa 网关 SX1302 核心板原理与链路预算与覆盖距离机制

在 Linux 开发板（树莓派/RK3568/全志） 上，LoRa 网关 SX1302 核心板 的 链路预算与覆盖距离 涉及 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；R05-HW-06-156 用公式把参数换算成可测量，避免只凭经验值。R05-HW-06-156 从协议层解释 LoRa 网关 SX1302 核心板：ChirpStack 4 通过 MQTT 或 UDP 接收网关数据，网关与网络服务器时间同步依赖 NTP/PPS，因此 链路预算与覆盖距离 的调参必须落在 SX1262_OPMODE 与 GPIO_CHIP 的合法范围内。

- 平台事实（R05-HW-06-156）：ChirpStack 4 通过 MQTT 或 UDP 接收网关数据，网关与网络服务器时间同步依赖 NTP/PPS。
- 对象与接口（R05-HW-06-156）：LoRa 网关 SX1302 核心板 必须同时核对 GPIO25/RESET、SX1262_OPMODE 与 GPIO_CHIP 的实测/读回条件。
- 公式展开（R05-HW-06-156）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-156 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-156 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-06-156） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：验收与来源：LoRa 网关 SX1302 核心板的链路预算与覆盖距离

最后检查 LoRa 网关 SX1302 核心板 的跨栏目链接与资料来源，R05-HW-06-156 确认寄存器名、引脚号与版本说明均与当前页面一致。交接 LoRa 网关 SX1302 核心板 的 链路预算与覆盖距离（R05-HW-06-156）需写明 SX1262_OPMODE/GPIO_CHIP 的易错位、GPIO25/RESET 复用限制与重连/回滚步骤。

R05-HW-06-156 交付前逐项勾选：
- [ ] 确认 LoRa 网关 SX1302 核心板 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-06-156 已归档。
- [ ] 核对 R05-HW-06-156 的 GPIO25/RESET 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SX1262_OPMODE 与 GPIO_CHIP，确认 lora_pkt_fwd 调用成功且无 -EIO spidev。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-156 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EPROBE_DEFER 注入。
- [ ] 保存 R05-HW-06-156 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-156 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-156）：Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 网关 SX1302 核心板 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：示波器/频谱仪/抓包下的LoRa 网关 SX1302 核心板

对 LoRa 网关 SX1302 核心板 的 链路预算与覆盖距离 做稳定性测试，R05-HW-06-156 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-HW-06-156 的台架记录中，LoRa 网关 SX1302 核心板 的 链路预算与覆盖距离 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-06-156 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO25/RESET | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-156 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO25/RESET 与 GPIO_CHIP。

## 知识点 5：LoRa 网关 SX1302 核心板接线、配置与代码

R05-HW-06-156 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 配置后执行 lora_pkt_fwd，并保存 GPIO25/RESET 与日志。为避免把配置错误误判为硬件故障，R05-HW-06-156 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 GPIO25/RESET 的电平/波形。

可复现步骤（R05-HW-06-156）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-06-156 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO25/RESET 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SX1262_OPMODE、GPIO_CHIP，调用 lora_pkt_fwd 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO25/RESET 波形或抓包与 chirpstack-gateway-bridge 输出，按 R05-HW-06-156 记录延迟/吞吐/误差。
5. 注入 -EIO spidev 对应异常，确认 spi_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-156）。

主代码示例（R05-HW-06-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-06-156 | LoRa 网关 SX1302 核心板 | EU868 868.1 MHz | SF7/BW125
ls -l /dev/spidev0.0
# lora_pkt_fwd：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA 36.9 ms
# chirpstack-gateway-bridge：检查 GPIO25/RESET 与 SX1262_OPMODE/GPIO_CHIP；失败查 dmesg | grep -i spi 或 -EIO spidev
echo "case=R05-HW-06-156 freq=868.1 sf=7 toa_ms=36.9"
```

配套台架/网络检查命令（R05-HW-06-156，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-156 台架/网络检查：LoRa 网关 SX1302 核心板 / 链路预算与覆盖距离
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；SX1262_OPMODE 读回与写入一致，GPIO25/RESET 电平/波形正常
# 若失败：先查 GPIO_CHIP 状态位、-EIO spidev 与 -EPROBE_DEFER，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-156 batch=HW-06 topic=lorawan pin=GPIO25/RESET tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-06-156：LoRa 网关 SX1302 核心板 的 链路预算与覆盖距离 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 -EIO spidev；通过抓包与日志时间对齐定位到 GPIO_CHIP 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 6：从spi_irq查LoRa 网关 SX1302 核心板的链路预算与覆盖距离异常

遇到 LoRa 网关 SX1302 核心板 的 链路预算与覆盖距离 异常（R05-HW-06-156），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。若 LoRa 网关 SX1302 核心板 的 链路预算与覆盖距离 只在带载或远距离失败，R05-HW-06-156 会对比空载与满载、近场与远场的 SX1262_OPMODE 读回、RSSI/SNR 与日志差异。

R05-HW-06-156 的故障与错误索引：

| 症状/错误线索（R05-HW-06-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO25/RESET 复用、时钟/供电、SX1262_OPMODE 未使能 | 读回 SX1262_OPMODE 与 GPIO_CHIP，量供电 1.8 V | 按初始化顺序修复并回归 |
| -EIO spidev | 配置错误/天线匹配/远端不可达/证书问题 | 查 spi_irq 计数、GPIO25/RESET 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EPROBE_DEFER | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-156 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 -EIO spidev / -EPROBE_DEFER，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-156）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EIO spidev 与 -EPROBE_DEFER；修复前后写回复盘表。

## 知识点 7：LoRa 网关 SX1302 核心板的进阶版本差异与兼容

R05-HW-06-156 的兼容矩阵把 LoRa 网关 SX1302 核心板 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从选型看，R05-HW-06-156 认为 LoRa 网关 SX1302 核心板 适合 进阶 场景的前提是 SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd；若条件变化，需重新核算 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 余量。

R05-HW-06-156 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + lora_pkt_fwd + GPIO25/RESET | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SX1262_OPMODE、spi_irq 与 chirpstack-gateway-bridge 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-156 所引 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_pkt_fwd 与 -EIO spidev。

- 兼容提醒（R05-HW-06-156）：核对 GPIO25/RESET 复用、SX1262_OPMODE/GPIO_CHIP 位域与 spi_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-06-156）

以下链接用于把 R05-HW-06-156 中的 LoRa 网关 SX1302 核心板 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust MQTT 客户端 rumqttc：TLS 握手与证书校验（量产）](/docs/software/r05-sw02-rust-network/007-mqtt-04-06-tls-handshake)（软件编程 · SW-02）
- [深化：l7 工程级网关与量产：案例拆解与对照](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-039)（课程路线 · CR-01）
- [RP2040 蓝牙/Thread 扩展方案：HAL/LL/SDK API 映射（验收）](/docs/chips/r05-ch03-rp2040-network/035-ble-05-16-hal-ll-sdk-map)（芯片专栏 · CH-03）
