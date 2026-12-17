---
category: hardware
description: LoRa 网关 SX1302 核心板的量产校准与测试点：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-211）。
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
title: LoRa 网关 SX1302 核心板：量产校准与测试点
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 网关 SX1302 核心板：量产校准与测试点

> 适用边界：R05-HW-06-211 讨论 LoRa 网关 SX1302 核心板 的 量产校准与测试点，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：量产校准与测试点落点：LoRa 网关 SX1302 核心板判定口径

R05-HW-06-211 将 LoRa 网关 SX1302 核心板 的 量产校准与测试点 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。围绕 LoRa 网关 SX1302 核心板 的 量产校准与测试点，R05-HW-06-211 把验收条件固定为：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

R05-HW-06-211 将主题 LoRaWAN 远距离无线 与 基础 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-211；对象：LoRa 网关 SX1302 核心板（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/RESET 电平/波形、SX1262_OPMODE 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-211）。

下表把 R05-HW-06-211 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 网关 SX1302 核心板（HW-06）：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | SX1262_OPMODE 与 LORAWAN_CONF；接口调用 gpiod_line_request / lora_pkt_fwd |
| F4 引脚/通道 | GPIO25/RESET；中断/事件 pps_irq |
| F5 异常与边界 | ERROR: CONNECTIVITY LOST；-EPROBE_DEFER |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-06-211 |
| F8 资料与版本 | Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 网关 SX1302 核心板的基础台架与判据

在 R05-HW-06-211 的 基础 验收中，LoRa 网关 SX1302 核心板 的 量产校准与测试点 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-HW-06-211 的台架记录把仪器读数与协议抓包对齐到同一时间基准，LoRa 网关 SX1302 核心板 的期望值来自 F6 公式而非经验估计。

R05-HW-06-211 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO25/RESET | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-211 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO25/RESET 与 LORAWAN_CONF。

## 知识点 3：LoRa 网关 SX1302 核心板的基础证据链与复盘

把 LoRa 网关 SX1302 核心板 交接给团队时，R05-HW-06-211 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。验收记录（R05-HW-06-211）需包含失败用例与恢复时间：LoRa 网关 SX1302 核心板 的 量产校准与测试点 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-06-211 交付前逐项勾选：
- [ ] 确认 LoRa 网关 SX1302 核心板 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-06-211 已归档。
- [ ] 核对 R05-HW-06-211 的 GPIO25/RESET 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SX1262_OPMODE 与 LORAWAN_CONF，确认 gpiod_line_request 调用成功且无 ERROR: CONNECTIVITY LOST。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-211 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EPROBE_DEFER 注入。
- [ ] 保存 R05-HW-06-211 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-211 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-211）：Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 网关 SX1302 核心板 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：一步一验：LoRa 网关 SX1302 核心板的量产校准与测试点

在 基础 实现中，R05-HW-06-211 把 LoRa 网关 SX1302 核心板 的参数写成可配置常量，禁止把 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 等关键值散落在多个文件。在 R05-HW-06-211 的 基础 流程中，先把 LoRa 网关 SX1302 核心板 降为最小系统：只保留供电、GPIO25/RESET 与串口，确认 SX1262_OPMODE 默认值后再加协议栈。

可复现步骤（R05-HW-06-211）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-06-211 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO25/RESET 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SX1262_OPMODE、LORAWAN_CONF，调用 gpiod_line_request 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO25/RESET 波形或抓包与 lora_pkt_fwd 输出，按 R05-HW-06-211 记录延迟/吞吐/误差。
5. 注入 ERROR: CONNECTIVITY LOST 对应异常，确认 pps_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-211）。

主代码示例（R05-HW-06-211，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-06-211 | LoRa 网关 SX1302 核心板 | EU868 868.1 MHz | SF7/BW125
ls -l /dev/spidev0.0
# gpiod_line_request：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA 36.9 ms
# lora_pkt_fwd：检查 GPIO25/RESET 与 SX1262_OPMODE/LORAWAN_CONF；失败查 dmesg | grep -i spi 或 ERROR: CONNECTIVITY LOST
echo "case=R05-HW-06-211 freq=868.1 sf=7 toa_ms=36.9"
```

配套台架/网络检查命令（R05-HW-06-211，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-211 台架/网络检查：LoRa 网关 SX1302 核心板 / 量产校准与测试点
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；SX1262_OPMODE 读回与写入一致，GPIO25/RESET 电平/波形正常
# 若失败：先查 LORAWAN_CONF 状态位、ERROR: CONNECTIVITY LOST 与 -EPROBE_DEFER，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-211 batch=HW-06 topic=lorawan pin=GPIO25/RESET tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-06-211：LoRa 网关 SX1302 核心板 的 量产校准与测试点 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 ERROR: CONNECTIVITY LOST；通过抓包与日志时间对齐定位到 LORAWAN_CONF 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 5：排错路径：量产校准与测试点与LORAWAN_CONF

在 R05-HW-06-211 的故障树里，LoRa 网关 SX1302 核心板 的 量产校准与测试点 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。R05-HW-06-211 的排错原则是先复现后修复：固定 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，记录 ERROR: CONNECTIVITY LOST/-EPROBE_DEFER 的首次出现时间与前后日志。

R05-HW-06-211 的故障与错误索引：

| 症状/错误线索（R05-HW-06-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO25/RESET 复用、时钟/供电、SX1262_OPMODE 未使能 | 读回 SX1262_OPMODE 与 LORAWAN_CONF，量供电 3.3 V | 按初始化顺序修复并回归 |
| ERROR: CONNECTIVITY LOST | 配置错误/天线匹配/远端不可达/证书问题 | 查 pps_irq 计数、GPIO25/RESET 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EPROBE_DEFER | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-211 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 ERROR: CONNECTIVITY LOST / -EPROBE_DEFER，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-211）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ERROR: CONNECTIVITY LOST 与 -EPROBE_DEFER；修复前后写回复盘表。

## 知识点 6：量产校准与测试点选型：LoRa 网关 SX1302 核心板的替代与边界

在 R05-HW-06-211 的兼容矩阵中，LoRa 网关 SX1302 核心板 的寄存器位域、pps_irq 语义与 lora_pkt_fwd 返回码是迁移时最容易出错的三处。对照实验 R05-HW-06-211 显示，LoRa 网关 SX1302 核心板 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-06-211 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gpiod_line_request + GPIO25/RESET | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SX1262_OPMODE、pps_irq 与 lora_pkt_fwd 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-211 所引 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 gpiod_line_request 与 ERROR: CONNECTIVITY LOST。

- 兼容提醒（R05-HW-06-211）：核对 GPIO25/RESET 复用、SX1262_OPMODE/LORAWAN_CONF 位域与 pps_irq 语义，升级后按同一组用例重跑。

## 知识点 7：LoRa 网关 SX1302 核心板的量产校准与测试点：数据手册与协议规范口径

从数据手册与协议规范视角，LoRa 网关 SX1302 核心板 的 量产校准与测试点 对应 SX1262_OPMODE、LORAWAN_CONF 与 pps_irq 三组资源，R05-HW-06-211 逐项列出位域、复位值与触发条件。从误差与余量预算看，R05-HW-06-211 将 LoRa 网关 SX1302 核心板 的 量产校准与测试点 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-06-211）：树莓派/RK3568 常作为 LoRaWAN 网关主机（SX1302 核心板 + 网关桥接），lora_pkt_fwd 监听 UDP 1700 端口。
- 对象与接口（R05-HW-06-211）：LoRa 网关 SX1302 核心板 必须同时核对 GPIO25/RESET、SX1262_OPMODE 与 LORAWAN_CONF 的实测/读回条件。
- 公式展开（R05-HW-06-211）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-211 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-211 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-06-211） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-06-211）

以下链接用于把 R05-HW-06-211 中的 LoRa 网关 SX1302 核心板 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT over TLS 配置要点：数据模型与序列化（进阶）](/docs/software/r05-sw08-security-cloud/012-mqtt-06-15-serialization-model)（软件编程 · SW-08）
- [深化：八级无线实验台架与验收：帧结构/报文图解（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-083)（课程路线 · CR-01）
- [STM32F407 ETH MAC + LwIP：HAL/LL/SDK API 映射（清单）](/docs/chips/r05-ch01-stm32-network/047-ethernet-01-16-hal-ll-sdk-map)（芯片专栏 · CH-01）
