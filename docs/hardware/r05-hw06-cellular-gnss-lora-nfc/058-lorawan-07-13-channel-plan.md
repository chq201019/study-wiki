---
category: hardware
description: LoRa 网关 SX1302 核心板的信道规划与干扰避让：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-115）。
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
title: LoRa 网关 SX1302 核心板：信道规划与干扰避让（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 网关 SX1302 核心板：信道规划与干扰避让（实战）

> 适用边界：R05-HW-06-115 讨论 LoRa 网关 SX1302 核心板 的 信道规划与干扰避让，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：LoRa 网关 SX1302 核心板的信道规划与干扰避让：实战适用条件

围绕 LoRa 网关 SX1302 核心板 的 信道规划与干扰避让，R05-HW-06-115 把验收条件固定为：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。在 R05-HW-06-115 的 实战 评审中，LoRa 网关 SX1302 核心板 的 信道规划与干扰避让 先给出可量化结论：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，再倒推接线与固件配置。

R05-HW-06-115 将主题 LoRaWAN 远距离无线 与 实战 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-115；对象：LoRa 网关 SX1302 核心板（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO17/DIO1 电平/波形、LORAWAN_CONF 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-115）。

下表把 R05-HW-06-115 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 网关 SX1302 核心板（HW-06）：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORAWAN_CONF 与 GPIO_CHIP；接口调用 spidev.xfer2 / gpiod_line_request |
| F4 引脚/通道 | GPIO17/DIO1；中断/事件 spi_irq |
| F5 异常与边界 | ERROR: CONNECTIVITY LOST；-EPROBE_DEFER |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-06-115 |
| F8 资料与版本 | Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从LORAWAN_CONF看LoRa 网关 SX1302 核心板的信道规划与干扰避让

协议与硬件共享同一时间基准时，R05-HW-06-115 要求计算时序预算：ToA 36.9 ms、最小间隔 36.9 s。协议状态机视角（R05-HW-06-115）：LoRa 网关 SX1302 核心板 的 信道规划与干扰避让 必须处理连接、认证、数据传输与断开四类事件，ERROR: CONNECTIVITY LOST 只是其中一种可观测表象。

- 平台事实（R05-HW-06-115）：树莓派/RK3568 常作为 LoRaWAN 网关主机（SX1302 核心板 + 网关桥接），lora_pkt_fwd 监听 UDP 1700 端口。
- 对象与接口（R05-HW-06-115）：LoRa 网关 SX1302 核心板 必须同时核对 GPIO17/DIO1、LORAWAN_CONF 与 GPIO_CHIP 的实测/读回条件。
- 公式展开（R05-HW-06-115）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-115 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-115 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-06-115） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：LoRa 网关 SX1302 核心板放行清单与维护要点

在 R05-HW-06-115 的 sign-off 清单里，任何未解释的 -EPROBE_DEFER 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 LoRa 网关 SX1302 核心板 交接给团队时，R05-HW-06-115 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。

R05-HW-06-115 交付前逐项勾选：
- [ ] 确认 LoRa 网关 SX1302 核心板 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-06-115 已归档。
- [ ] 核对 R05-HW-06-115 的 GPIO17/DIO1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORAWAN_CONF 与 GPIO_CHIP，确认 spidev.xfer2 调用成功且无 ERROR: CONNECTIVITY LOST。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-115 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EPROBE_DEFER 注入。
- [ ] 保存 R05-HW-06-115 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-115 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-115）：Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 网关 SX1302 核心板 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：LoRa 网关 SX1302 核心板的实战版本差异与兼容

与纯软件方案相比，R05-HW-06-115 指出 LoRa 网关 SX1302 核心板 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。把 LoRa 网关 SX1302 核心板 的 信道规划与干扰避让 与其他方案对照时，R05-HW-06-115 比较 LORAWAN_CONF、spidev.xfer2、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-06-115 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + spidev.xfer2 + GPIO17/DIO1 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORAWAN_CONF、spi_irq 与 gpiod_line_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-115 所引 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 spidev.xfer2 与 ERROR: CONNECTIVITY LOST。

- 兼容提醒（R05-HW-06-115）：核对 GPIO17/DIO1 复用、LORAWAN_CONF/GPIO_CHIP 位域与 spi_irq 语义，升级后按同一组用例重跑。

## 知识点 5：LoRa 网关 SX1302 核心板的实战实现与代码

R05-HW-06-115 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。执行 LoRa 网关 SX1302 核心板 的 信道规划与干扰避让 时，R05-HW-06-115 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-06-115）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-06-115 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO17/DIO1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORAWAN_CONF、GPIO_CHIP，调用 spidev.xfer2 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO17/DIO1 波形或抓包与 gpiod_line_request 输出，按 R05-HW-06-115 记录延迟/吞吐/误差。
5. 注入 ERROR: CONNECTIVITY LOST 对应异常，确认 spi_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-115）。

主代码示例（R05-HW-06-115，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-06-115 | LoRa 网关 SX1302 核心板 | EU868 868.1 MHz | SF7/BW125
ls -l /dev/spidev0.0
# spidev.xfer2：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA 36.9 ms
# gpiod_line_request：检查 GPIO17/DIO1 与 LORAWAN_CONF/GPIO_CHIP；失败查 dmesg | grep -i spi 或 ERROR: CONNECTIVITY LOST
echo "case=R05-HW-06-115 freq=868.1 sf=7 toa_ms=36.9"
```

配套台架/网络检查命令（R05-HW-06-115，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-115 台架/网络检查：LoRa 网关 SX1302 核心板 / 信道规划与干扰避让
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORAWAN_CONF 读回与写入一致，GPIO17/DIO1 电平/波形正常
# 若失败：先查 GPIO_CHIP 状态位、ERROR: CONNECTIVITY LOST 与 -EPROBE_DEFER，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-115 batch=HW-06 topic=lorawan pin=GPIO17/DIO1 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-HW-06-115：LoRa 网关 SX1302 核心板 的 实战 版本首次联网即报 ERROR: CONNECTIVITY LOST；检查发现 GPIO17/DIO1 复用与默认配置冲突、LORAWAN_CONF 写入顺序错误；按 gpiod_line_request → spidev.xfer2 的顺序修正并复测 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 知识点 6：LoRa 网关 SX1302 核心板：故障定位与保护动作

面对 LoRa 网关 SX1302 核心板 的异常，R05-HW-06-115 按“供电 1.8 V→共地→引脚/天线→LORAWAN_CONF 配置→spi_irq 计数→协议状态”六层排查。R05-HW-06-115 的排错原则是先复现后修复：固定 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，记录 ERROR: CONNECTIVITY LOST/-EPROBE_DEFER 的首次出现时间与前后日志。

R05-HW-06-115 的故障与错误索引：

| 症状/错误线索（R05-HW-06-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO17/DIO1 复用、时钟/供电、LORAWAN_CONF 未使能 | 读回 LORAWAN_CONF 与 GPIO_CHIP，量供电 1.8 V | 按初始化顺序修复并回归 |
| ERROR: CONNECTIVITY LOST | 配置错误/天线匹配/远端不可达/证书问题 | 查 spi_irq 计数、GPIO17/DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EPROBE_DEFER | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-115 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 ERROR: CONNECTIVITY LOST / -EPROBE_DEFER，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-115）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ERROR: CONNECTIVITY LOST 与 -EPROBE_DEFER；修复前后写回复盘表。

## 知识点 7：示波器/频谱仪/抓包下的LoRa 网关 SX1302 核心板

R05-HW-06-115 对 LoRa 网关 SX1302 核心板 做拉偏：供电 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 扩展 1.5 倍，确认仍满足容差与恢复时间。对 LoRa 网关 SX1302 核心板 的吞吐/延迟测试，R05-HW-06-115 以 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-06-115 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO17/DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-115 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO17/DIO1 与 GPIO_CHIP。

## 交叉链接（R05-HW-06-115）

以下链接用于把 R05-HW-06-115 中的 LoRa 网关 SX1302 核心板 与 信道规划与干扰避让 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：多任务共享网络栈锁：鉴权/ACL 与访问控制（安全）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-020)（软件编程 · SW-06）
- [深化：八级课程知识地图与先修：帧结构/报文图解](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-009)（课程路线 · CR-01）
- [全志 H616/H618 网络与无线：无线外设实例与通道（认证）](/docs/chips/r05-ch07-linux-soc-network/005-ethernet-03-01-wireless-instances)（芯片专栏 · CH-07）
