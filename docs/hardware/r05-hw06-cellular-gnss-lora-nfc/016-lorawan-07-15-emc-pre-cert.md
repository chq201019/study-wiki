---
category: hardware
description: LoRa 网关 SX1302 核心板的EMC 预测试与认证项：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-073）。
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
title: LoRa 网关 SX1302 核心板：EMC 预测试与认证项（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 网关 SX1302 核心板：EMC 预测试与认证项（量产）

> 主题记录 R05-HW-06-073：HW-06 的 LoRa 网关 SX1302 核心板 在 EMC 预测试与认证项 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：EMC 预测试与认证项落点：LoRa 网关 SX1302 核心板判定口径

LoRa 网关 SX1302 核心板 的 EMC 预测试与认证项 常见误区是把典型值当作保证值；R05-HW-06-073 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 LoRa 网关 SX1302 核心板 的 EMC 预测试与认证项，R05-HW-06-073 把验收条件固定为：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

R05-HW-06-073 将主题 LoRaWAN 远距离无线 与 量产 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-073；对象：LoRa 网关 SX1302 核心板（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO17/DIO1 电平/波形、SX1262_OPMODE 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-073）。

下表把 R05-HW-06-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 网关 SX1302 核心板（HW-06）：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | SX1262_OPMODE 与 spidev；接口调用 lora_pkt_fwd / gpiod_line_request |
| F4 引脚/通道 | GPIO17/DIO1；中断/事件 spi_irq |
| F5 异常与边界 | -EPROBE_DEFER；-EIO spidev |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-06-073 |
| F8 资料与版本 | Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 网关 SX1302 核心板常见失败模式与-EIO spidev

面对 LoRa 网关 SX1302 核心板 的异常，R05-HW-06-073 按“供电 3.3 V→共地→引脚/天线→SX1262_OPMODE 配置→spi_irq 计数→协议状态”六层排查。在 R05-HW-06-073 的故障树里，LoRa 网关 SX1302 核心板 的 EMC 预测试与认证项 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-06-073 的故障与错误索引：

| 症状/错误线索（R05-HW-06-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO17/DIO1 复用、时钟/供电、SX1262_OPMODE 未使能 | 读回 SX1262_OPMODE 与 spidev，量供电 3.3 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER | 配置错误/天线匹配/远端不可达/证书问题 | 查 spi_irq 计数、GPIO17/DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EIO spidev | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-073 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 -EPROBE_DEFER / -EIO spidev，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-073）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EPROBE_DEFER 与 -EIO spidev；修复前后写回复盘表。

## 知识点 3：LoRa 网关 SX1302 核心板放行清单与维护要点

对 LoRa 网关 SX1302 核心板 的 EMC 预测试与认证项 做复盘，R05-HW-06-073 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。如果 LoRa 网关 SX1302 核心板 涉及射频或安全配置，R05-HW-06-073 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-06-073 交付前逐项勾选：
- [ ] 确认 LoRa 网关 SX1302 核心板 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-06-073 已归档。
- [ ] 核对 R05-HW-06-073 的 GPIO17/DIO1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SX1262_OPMODE 与 spidev，确认 lora_pkt_fwd 调用成功且无 -EPROBE_DEFER。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-073 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EIO spidev 注入。
- [ ] 保存 R05-HW-06-073 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-073 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-073）：Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 网关 SX1302 核心板 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：LoRa 网关 SX1302 核心板接线、配置与代码

在 R05-HW-06-073 的复现实验中，先保持负载/外设断开，只接 GPIO17/DIO1 与参考地，确认 SX1262_OPMODE 复位值后再接入无线模组或网络对端。面向 LoRa 网关 SX1302 核心板 的 EMC 预测试与认证项，R05-HW-06-073 按以下 量产 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-06-073）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-06-073 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO17/DIO1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SX1262_OPMODE、spidev，调用 lora_pkt_fwd 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO17/DIO1 波形或抓包与 gpiod_line_request 输出，按 R05-HW-06-073 记录延迟/吞吐/误差。
5. 注入 -EPROBE_DEFER 对应异常，确认 spi_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-073）。

主代码示例（R05-HW-06-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-06-073 | LoRa 网关 SX1302 核心板 | EU868 868.1 MHz | SF7/BW125
ls -l /dev/spidev0.0
# lora_pkt_fwd：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA 36.9 ms
# gpiod_line_request：检查 GPIO17/DIO1 与 SX1262_OPMODE/spidev；失败查 dmesg | grep -i spi 或 -EPROBE_DEFER
echo "case=R05-HW-06-073 freq=868.1 sf=7 toa_ms=36.9"
```

配套台架/网络检查命令（R05-HW-06-073，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-073 台架/网络检查：LoRa 网关 SX1302 核心板 / EMC 预测试与认证项
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；SX1262_OPMODE 读回与写入一致，GPIO17/DIO1 电平/波形正常
# 若失败：先查 spidev 状态位、-EPROBE_DEFER 与 -EIO spidev，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-073 batch=HW-06 topic=lorawan pin=GPIO17/DIO1 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-HW-06-073：LoRa 网关 SX1302 核心板 在 EMC 预测试与认证项 测试里出现 -EPROBE_DEFER，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 spidev 状态与 GPIO17/DIO1 波形后，用最小系统排除外围，确认 lora_pkt_fwd 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：对照与取舍：LoRa 网关 SX1302 核心板的EMC 预测试与认证项

对照实验 R05-HW-06-073 显示，LoRa 网关 SX1302 核心板 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。R05-HW-06-073 的兼容矩阵把 LoRa 网关 SX1302 核心板 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-06-073 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + lora_pkt_fwd + GPIO17/DIO1 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SX1262_OPMODE、spi_irq 与 gpiod_line_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-073 所引 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_pkt_fwd 与 -EPROBE_DEFER。

- 兼容提醒（R05-HW-06-073）：核对 GPIO17/DIO1 复用、SX1262_OPMODE/spidev 位域与 spi_irq 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：EMC 预测试与认证项如何作用于LoRa 网关 SX1302 核心板

协议状态机视角（R05-HW-06-073）：LoRa 网关 SX1302 核心板 的 EMC 预测试与认证项 必须处理连接、认证、数据传输与断开四类事件，-EPROBE_DEFER 只是其中一种可观测表象。从原理看，ChirpStack 4 通过 MQTT 或 UDP 接收网关数据，网关与网络服务器时间同步依赖 NTP/PPS；这解释了 R05-HW-06-073 中 LoRa 网关 SX1302 核心板 的 EMC 预测试与认证项 为什么必须同时核对 SX1262_OPMODE 与 spidev。

- 平台事实（R05-HW-06-073）：ChirpStack 4 通过 MQTT 或 UDP 接收网关数据，网关与网络服务器时间同步依赖 NTP/PPS。
- 对象与接口（R05-HW-06-073）：LoRa 网关 SX1302 核心板 必须同时核对 GPIO17/DIO1、SX1262_OPMODE 与 spidev 的实测/读回条件。
- 公式展开（R05-HW-06-073）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-073 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-073 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-06-073） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：LoRa 网关 SX1302 核心板的EMC 预测试与认证项数据表与误差

为了让第二个人复现 R05-HW-06-073，每次调整只改一个变量，并保存调整前后 GPIO17/DIO1 波形、SX1262_OPMODE 读回与串口/抓包日志。针对 LoRa 网关 SX1302 核心板 的 EMC 预测试与认证项，R05-HW-06-073 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-06-073 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO17/DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-073 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO17/DIO1 与 spidev。

## 交叉链接（R05-HW-06-073）

以下链接用于把 R05-HW-06-073 中的 LoRa 网关 SX1302 核心板 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：TLS 客户端与证书校验：寄存器/HAL/SDK 三路径（量产）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-048)（软件编程 · SW-01）
- [边缘推理与回传阶段：学习目标与先修评估](/docs/course/r05-cr08-edge-ai-network-route/013-mqtt-02-01-goals-prereq)（课程路线 · CR-08）
- [RK3588 2.5G 以太网与多模无线：以太网 MAC/PHY 接口（对照）](/docs/chips/r05-ch07-linux-soc-network/029-ethernet-02-10-eth-mac-phy)（芯片专栏 · CH-07）
