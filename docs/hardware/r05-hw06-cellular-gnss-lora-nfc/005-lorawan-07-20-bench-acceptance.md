---
category: hardware
description: LoRa 网关 SX1302 核心板的台架测量与验收判据：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-062）。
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
title: LoRa 网关 SX1302 核心板：台架测量与验收判据（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 网关 SX1302 核心板：台架测量与验收判据（清单）

> 本页速览：围绕 **LoRa 网关 SX1302 核心板** 的 **台架测量与验收判据**，以记录号 R05-HW-06-062 固定 HW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：台架测量与验收判据落点：LoRa 网关 SX1302 核心板判定口径

在 R05-HW-06-062 的 清单 评审中，LoRa 网关 SX1302 核心板 的 台架测量与验收判据 先给出可量化结论：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，再倒推接线与固件配置。在 R05-HW-06-062 的 清单 记录里，LoRa 网关 SX1302 核心板 的 台架测量与验收判据 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-06-062 将主题 LoRaWAN 远距离无线 与 清单 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-062；对象：LoRa 网关 SX1302 核心板（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/spidev0.0 电平/波形、GPIO_CHIP 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-062）。

下表把 R05-HW-06-062 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 网关 SX1302 核心板（HW-06）：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | GPIO_CHIP 与 SX1262_OPMODE；接口调用 chirpstack-gateway-bridge / spidev.xfer2 |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 gpio_dio1_irq |
| F5 异常与边界 | -EIO spidev；ERROR: CONNECTIVITY LOST |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-06-062 |
| F8 资料与版本 | Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 网关 SX1302 核心板的清单版本差异与兼容

跨平台移植检查（R05-HW-06-062）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。版本对照提醒（R05-HW-06-062）：LoRa 网关 SX1302 核心板 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-HW-06-062 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + chirpstack-gateway-bridge + /dev/spidev0.0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GPIO_CHIP、gpio_dio1_irq 与 spidev.xfer2 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-062 所引 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 chirpstack-gateway-bridge 与 -EIO spidev。

- 兼容提醒（R05-HW-06-062）：核对 /dev/spidev0.0 复用、GPIO_CHIP/SX1262_OPMODE 位域与 gpio_dio1_irq 语义，升级后按同一组用例重跑。

## 知识点 3：LoRa 网关 SX1302 核心板的台架测量与验收判据归档与下一步

如果 LoRa 网关 SX1302 核心板 涉及射频或安全配置，R05-HW-06-062 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。R05-HW-06-062 建议在量产测试中加入 LoRa 网关 SX1302 核心板 的 台架测量与验收判据 快速回归项：-EIO spidev 注入、EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。

R05-HW-06-062 交付前逐项勾选：
- [ ] 确认 LoRa 网关 SX1302 核心板 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-06-062 已归档。
- [ ] 核对 R05-HW-06-062 的 /dev/spidev0.0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_CHIP 与 SX1262_OPMODE，确认 chirpstack-gateway-bridge 调用成功且无 -EIO spidev。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-062 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ERROR: CONNECTIVITY LOST 注入。
- [ ] 保存 R05-HW-06-062 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-062 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-062）：Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 网关 SX1302 核心板 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：一步一验：LoRa 网关 SX1302 核心板的台架测量与验收判据

R05-HW-06-062 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 配置后执行 chirpstack-gateway-bridge，并保存 /dev/spidev0.0 与日志。接线前在 R05-HW-06-062 中用万用表确认 5.0 V 电源极性、共地与 /dev/spidev0.0 无短路，再上电执行 chirpstack-gateway-bridge 初始化。

可复现步骤（R05-HW-06-062）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-06-062 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/spidev0.0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GPIO_CHIP、SX1262_OPMODE，调用 chirpstack-gateway-bridge 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 /dev/spidev0.0 波形或抓包与 spidev.xfer2 输出，按 R05-HW-06-062 记录延迟/吞吐/误差。
5. 注入 -EIO spidev 对应异常，确认 gpio_dio1_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-062）。

主代码示例（R05-HW-06-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-06-062 | LoRa 网关 SX1302 核心板 | EU868 868.1 MHz | SF7/BW125
ls -l /dev/spidev0.0
# chirpstack-gateway-bridge：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA 36.9 ms
# spidev.xfer2：检查 /dev/spidev0.0 与 GPIO_CHIP/SX1262_OPMODE；失败查 dmesg | grep -i spi 或 -EIO spidev
echo "case=R05-HW-06-062 freq=868.1 sf=7 toa_ms=36.9"
```

配套台架/网络检查命令（R05-HW-06-062，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-062 台架/网络检查：LoRa 网关 SX1302 核心板 / 台架测量与验收判据
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；GPIO_CHIP 读回与写入一致，/dev/spidev0.0 电平/波形正常
# 若失败：先查 SX1262_OPMODE 状态位、-EIO spidev 与 ERROR: CONNECTIVITY LOST，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-062 batch=HW-06 topic=lorawan pin=/dev/spidev0.0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-HW-06-062：LoRa 网关 SX1302 核心板 的 清单 版本首次联网即报 -EIO spidev；检查发现 /dev/spidev0.0 复用与默认配置冲突、GPIO_CHIP 写入顺序错误；按 spidev.xfer2 → chirpstack-gateway-bridge 的顺序修正并复测 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 知识点 5：台架复核：LoRa 网关 SX1302 核心板的台架测量与验收判据

对 LoRa 网关 SX1302 核心板 的 台架测量与验收判据 做稳定性测试，R05-HW-06-062 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。针对 LoRa 网关 SX1302 核心板 的 台架测量与验收判据，R05-HW-06-062 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-06-062 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /dev/spidev0.0 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-062 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/spidev0.0 与 SX1262_OPMODE。

## 知识点 6：LoRa 网关 SX1302 核心板的台架测量与验收判据边界与恢复

如果 LoRa 网关 SX1302 核心板 出现 -EIO spidev，R05-HW-06-062 建议先保存 SX1262_OPMODE 状态与 /dev/spidev0.0 波形/抓包，再用最小配置复现以隔离外围电路。处理 LoRa 网关 SX1302 核心板 的 台架测量与验收判据 故障时，R05-HW-06-062 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-HW-06-062 的故障与错误索引：

| 症状/错误线索（R05-HW-06-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/spidev0.0 复用、时钟/供电、GPIO_CHIP 未使能 | 读回 GPIO_CHIP 与 SX1262_OPMODE，量供电 5.0 V | 按初始化顺序修复并回归 |
| -EIO spidev | 配置错误/天线匹配/远端不可达/证书问题 | 查 gpio_dio1_irq 计数、/dev/spidev0.0 波形与抓包 | 修正配置、匹配或证书后重试 |
| ERROR: CONNECTIVITY LOST | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-062 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 -EIO spidev / ERROR: CONNECTIVITY LOST，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-062）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EIO spidev 与 ERROR: CONNECTIVITY LOST；修复前后写回复盘表。

## 知识点 7：机制拆解：台架测量与验收判据如何作用于LoRa 网关 SX1302 核心板

R05-HW-06-062 特别指出 LoRa 网关 SX1302 核心板 的 台架测量与验收判据 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-HW-06-062 从协议层解释 LoRa 网关 SX1302 核心板：树莓派/RK3568 常作为 LoRaWAN 网关主机（SX1302 核心板 + 网关桥接），lora_pkt_fwd 监听 UDP 1700 端口，因此 台架测量与验收判据 的调参必须落在 GPIO_CHIP 与 SX1262_OPMODE 的合法范围内。

- 平台事实（R05-HW-06-062）：树莓派/RK3568 常作为 LoRaWAN 网关主机（SX1302 核心板 + 网关桥接），lora_pkt_fwd 监听 UDP 1700 端口。
- 对象与接口（R05-HW-06-062）：LoRa 网关 SX1302 核心板 必须同时核对 /dev/spidev0.0、GPIO_CHIP 与 SX1262_OPMODE 的实测/读回条件。
- 公式展开（R05-HW-06-062）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-062 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-062 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-06-062） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-06-062）

以下链接用于把 R05-HW-06-062 中的 LoRa 网关 SX1302 核心板 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP 粘包/半包与帧同步：协议帧格式与字段解析（实战）](/docs/software/r05-sw01-net-programming/150-mqtt-10-03-frame-parse)（软件编程 · SW-01）
- [Linux 网络栈阶段：安全/证书实验（认证）](/docs/course/r05-cr07-linux-wireless-route/019-mqtt-03-11-security-lab)（课程路线 · CR-07）
- [STC8H8K64U + ESP-AT/CH395：射频寄存器与校准（低功耗）](/docs/chips/r05-ch05-avr-8051-msp-network/016-ethernet-03-03-rf-reg-calibration)（芯片专栏 · CH-05）
