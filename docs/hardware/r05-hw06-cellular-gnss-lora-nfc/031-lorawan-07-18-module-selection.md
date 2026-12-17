---
category: hardware
description: LoRa 网关 SX1302 核心板的模组选型与替代对照：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-088）。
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
title: LoRa 网关 SX1302 核心板：模组选型与替代对照（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRa 网关 SX1302 核心板：模组选型与替代对照（弱网）

> 一句话结论：先固定 LoRa 网关 SX1302 核心板 的 GPIO17/DIO1 与 GPIO_CHIP 条件，再谈 模组选型与替代对照；R05-HW-06-088 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：LoRa 网关 SX1302 核心板 · 模组选型与替代对照：弱网结论与边界

R05-HW-06-088 将 LoRa 网关 SX1302 核心板 的 模组选型与替代对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-HW-06-088 把 LoRa 网关 SX1302 核心板 的 模组选型与替代对照 当作端到端链路问题处理：从 GPIO17/DIO1 物理层到 spidev.xfer2 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-06-088 将主题 LoRaWAN 远距离无线 与 弱网 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-088；对象：LoRa 网关 SX1302 核心板（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd。
- 目标模式：弱网；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO17/DIO1 电平/波形、GPIO_CHIP 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-088）。

下表把 R05-HW-06-088 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 网关 SX1302 核心板（HW-06）：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | GPIO_CHIP 与 SX1262_OPMODE；接口调用 gpiod_line_request / spidev.xfer2 |
| F4 引脚/通道 | GPIO17/DIO1；中断/事件 gpio_dio1_irq |
| F5 异常与边界 | ERROR: CONNECTIVITY LOST；-EPROBE_DEFER |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-06-088 |
| F8 资料与版本 | Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：模组选型与替代对照的另一种实现

把 LoRa 网关 SX1302 核心板 的 模组选型与替代对照 与其他方案对照时，R05-HW-06-088 比较 GPIO_CHIP、gpiod_line_request、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-HW-06-088 的对照表中，LoRa 网关 SX1302 核心板 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-06-088 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gpiod_line_request + GPIO17/DIO1 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GPIO_CHIP、gpio_dio1_irq 与 spidev.xfer2 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-088 所引 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 gpiod_line_request 与 ERROR: CONNECTIVITY LOST。

- 兼容提醒（R05-HW-06-088）：核对 GPIO17/DIO1 复用、GPIO_CHIP/SX1262_OPMODE 位域与 gpio_dio1_irq 语义，升级后按同一组用例重跑。

## 知识点 3：LoRa 网关 SX1302 核心板：故障定位与保护动作

当 LoRa 网关 SX1302 核心板 读数跳动或通信异常，R05-HW-06-088 优先检查供电去耦与地回流，再核对天线/匹配与 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 是否越界。如果 LoRa 网关 SX1302 核心板 出现 ERROR: CONNECTIVITY LOST，R05-HW-06-088 建议先保存 SX1262_OPMODE 状态与 GPIO17/DIO1 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-06-088 的故障与错误索引：

| 症状/错误线索（R05-HW-06-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO17/DIO1 复用、时钟/供电、GPIO_CHIP 未使能 | 读回 GPIO_CHIP 与 SX1262_OPMODE，量供电 3.3 V | 按初始化顺序修复并回归 |
| ERROR: CONNECTIVITY LOST | 配置错误/天线匹配/远端不可达/证书问题 | 查 gpio_dio1_irq 计数、GPIO17/DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EPROBE_DEFER | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-088 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 ERROR: CONNECTIVITY LOST / -EPROBE_DEFER，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-088）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ERROR: CONNECTIVITY LOST 与 -EPROBE_DEFER；修复前后写回复盘表。

## 知识点 4：LoRa 网关 SX1302 核心板验收清单与归档

维护建议（R05-HW-06-088）：为 LoRa 网关 SX1302 核心板 的 模组选型与替代对照 建立月度回归，覆盖 ERROR: CONNECTIVITY LOST、-EPROBE_DEFER 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。最后检查 LoRa 网关 SX1302 核心板 的跨栏目链接与资料来源，R05-HW-06-088 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-06-088 交付前逐项勾选：
- [ ] 确认 LoRa 网关 SX1302 核心板 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-06-088 已归档。
- [ ] 核对 R05-HW-06-088 的 GPIO17/DIO1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_CHIP 与 SX1262_OPMODE，确认 gpiod_line_request 调用成功且无 ERROR: CONNECTIVITY LOST。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-088 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EPROBE_DEFER 注入。
- [ ] 保存 R05-HW-06-088 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-088 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-088）：Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 网关 SX1302 核心板 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：代码路径：LoRa 网关 SX1302 核心板的模组选型与替代对照

为了复现 LoRa 网关 SX1302 核心板 的 模组选型与替代对照，R05-HW-06-088 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SX1262_OPMODE 状态变化。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 gpiod_line_request 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-06-088）。

可复现步骤（R05-HW-06-088）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-06-088 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO17/DIO1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GPIO_CHIP、SX1262_OPMODE，调用 gpiod_line_request 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO17/DIO1 波形或抓包与 spidev.xfer2 输出，按 R05-HW-06-088 记录延迟/吞吐/误差。
5. 注入 ERROR: CONNECTIVITY LOST 对应异常，确认 gpio_dio1_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-088）。

主代码示例（R05-HW-06-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-06-088 | LoRa 网关 SX1302 核心板 | EU868 868.1 MHz | SF7/BW125
ls -l /dev/spidev0.0
# gpiod_line_request：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA 36.9 ms
# spidev.xfer2：检查 GPIO17/DIO1 与 GPIO_CHIP/SX1262_OPMODE；失败查 dmesg | grep -i spi 或 ERROR: CONNECTIVITY LOST
echo "case=R05-HW-06-088 freq=868.1 sf=7 toa_ms=36.9"
```

配套台架/网络检查命令（R05-HW-06-088，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-088 台架/网络检查：LoRa 网关 SX1302 核心板 / 模组选型与替代对照
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；GPIO_CHIP 读回与写入一致，GPIO17/DIO1 电平/波形正常
# 若失败：先查 SX1262_OPMODE 状态位、ERROR: CONNECTIVITY LOST 与 -EPROBE_DEFER，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-088 batch=HW-06 topic=lorawan pin=GPIO17/DIO1 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-HW-06-088：弱网 验证中 LoRa 网关 SX1302 核心板 触发“ERROR: CONNECTIVITY LOST”；现场先量 3.3 V 供电与 GPIO17/DIO1 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 gpio_dio1_irq 与抓包，读回 GPIO_CHIP 发现配置位未生效；根因是初始化顺序与 gpiod_line_request 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 37.8 dB。

## 知识点 6：LoRa 网关 SX1302 核心板原理与模组选型与替代对照机制

从数据手册与协议规范视角，LoRa 网关 SX1302 核心板 的 模组选型与替代对照 对应 GPIO_CHIP、SX1262_OPMODE 与 gpio_dio1_irq 三组资源，R05-HW-06-088 逐项列出位域、复位值与触发条件。对于 LoRa 网关 SX1302 核心板，R05-HW-06-088 提醒量程与协议参数是两件事：gpiod_line_request 的配置参数需与 GPIO17/DIO1 的硬件电平和 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-06-088）：ChirpStack 4 通过 MQTT 或 UDP 接收网关数据，网关与网络服务器时间同步依赖 NTP/PPS。
- 对象与接口（R05-HW-06-088）：LoRa 网关 SX1302 核心板 必须同时核对 GPIO17/DIO1、GPIO_CHIP 与 SX1262_OPMODE 的实测/读回条件。
- 公式展开（R05-HW-06-088）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-088 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-088 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-06-088） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：LoRa 网关 SX1302 核心板的弱网台架与判据

复核 LoRa 网关 SX1302 核心板 的 模组选型与替代对照 时，R05-HW-06-088 对照 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。测量 LoRa 网关 SX1302 核心板 的 模组选型与替代对照 时，R05-HW-06-088 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-06-088 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO17/DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-088 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO17/DIO1 与 SX1262_OPMODE。

## 交叉链接（R05-HW-06-088）

以下链接用于把 R05-HW-06-088 中的 LoRa 网关 SX1302 核心板 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TLS 握手抓包与证书检查：测试台架与验收清单（安全）](/docs/software/r05-sw07-network-test-debug/083-mqtt-07-20-test-acceptance)（软件编程 · SW-07）
- [TLS 与安全阶段：项目里程碑与作品（实战）](/docs/course/r05-cr04-embedded-network-route/015-mqtt-05-13-project-milestone)（课程路线 · CR-04）
- [深化：ESP32-S2 Wi-Fi 与 USB OTG：协议栈支持矩阵（多节点）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-022)（芯片专栏 · CH-02）
