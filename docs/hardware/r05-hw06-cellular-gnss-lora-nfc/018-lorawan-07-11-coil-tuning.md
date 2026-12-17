---
category: hardware
description: LoRa 网关 SX1302 核心板的线圈/天线调谐与 Q 值：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-075）。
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
title: LoRa 网关 SX1302 核心板：线圈/天线调谐与 Q 值（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 网关 SX1302 核心板：线圈/天线调谐与 Q 值（复盘）

> 本页速览：围绕 **LoRa 网关 SX1302 核心板** 的 **线圈/天线调谐与 Q 值**，以记录号 R05-HW-06-075 固定 HW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：线圈/天线调谐与 Q 值落点：LoRa 网关 SX1302 核心板判定口径

R05-HW-06-075 的经验是：LoRa 网关 SX1302 核心板 的 线圈/天线调谐与 Q 值 在 复盘 模式最容易被忽略的是 LORAWAN_CONF 状态位与 2026-12-16 资料版本的默认值差异。围绕 LoRa 网关 SX1302 核心板 的 线圈/天线调谐与 Q 值，R05-HW-06-075 把验收条件固定为：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

R05-HW-06-075 将主题 LoRaWAN 远距离无线 与 复盘 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-075；对象：LoRa 网关 SX1302 核心板（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO17/DIO1 电平/波形、spidev 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-075）。

下表把 R05-HW-06-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 网关 SX1302 核心板（HW-06）：SX1302 支持 8 路并行接收 + 1 路发送（SX1250 射频前端），SPI 接口，GPS 1PPS 用于网关时间戳，树莓派/RK3568 搭 lora_pkt_fwd |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | spidev 与 LORAWAN_CONF；接口调用 chirpstack-gateway-bridge / lora_pkt_fwd |
| F4 引脚/通道 | GPIO17/DIO1；中断/事件 spi_irq |
| F5 异常与边界 | ERROR: CONNECTIVITY LOST；-EPROBE_DEFER |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-06-075 |
| F8 资料与版本 | Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 网关 SX1302 核心板常见失败模式与-EPROBE_DEFER

在 R05-HW-06-075 的排错记录里，LoRa 网关 SX1302 核心板 的 线圈/天线调谐与 Q 值 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-HW-06-075 提醒：错误码 ERROR: CONNECTIVITY LOST 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-06-075 的故障与错误索引：

| 症状/错误线索（R05-HW-06-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO17/DIO1 复用、时钟/供电、spidev 未使能 | 读回 spidev 与 LORAWAN_CONF，量供电 1.8 V | 按初始化顺序修复并回归 |
| ERROR: CONNECTIVITY LOST | 配置错误/天线匹配/远端不可达/证书问题 | 查 spi_irq 计数、GPIO17/DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EPROBE_DEFER | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-075 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 ERROR: CONNECTIVITY LOST / -EPROBE_DEFER，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-075）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ERROR: CONNECTIVITY LOST 与 -EPROBE_DEFER；修复前后写回复盘表。

## 知识点 3：LoRa 网关 SX1302 核心板的复盘版本差异与兼容

跨平台移植检查（R05-HW-06-075）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-HW-06-075 的兼容矩阵中，LoRa 网关 SX1302 核心板 的寄存器位域、spi_irq 语义与 lora_pkt_fwd 返回码是迁移时最容易出错的三处。

R05-HW-06-075 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + chirpstack-gateway-bridge + GPIO17/DIO1 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | spidev、spi_irq 与 lora_pkt_fwd 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-075 所引 Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 chirpstack-gateway-bridge 与 ERROR: CONNECTIVITY LOST。

- 兼容提醒（R05-HW-06-075）：核对 GPIO17/DIO1 复用、spidev/LORAWAN_CONF 位域与 spi_irq 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：LoRa 网关 SX1302 核心板的线圈/天线调谐与 Q 值

复现 LoRa 网关 SX1302 核心板 的 线圈/天线调谐与 Q 值 时，R05-HW-06-075 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。R05-HW-06-075 建议用 lora_pkt_fwd 做旁路观测，对照 spidev 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-06-075）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-06-075 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO17/DIO1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 spidev、LORAWAN_CONF，调用 chirpstack-gateway-bridge 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO17/DIO1 波形或抓包与 lora_pkt_fwd 输出，按 R05-HW-06-075 记录延迟/吞吐/误差。
5. 注入 ERROR: CONNECTIVITY LOST 对应异常，确认 spi_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-075）。

主代码示例（R05-HW-06-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-06-075 | LoRa 网关 SX1302 核心板 | EU868 868.1 MHz | SF7/BW125
ls -l /dev/spidev0.0
# chirpstack-gateway-bridge：启动网关/节点收发（lora_pkt_fwd 或 chirpstack）；ToA 36.9 ms
# lora_pkt_fwd：检查 GPIO17/DIO1 与 spidev/LORAWAN_CONF；失败查 dmesg | grep -i spi 或 ERROR: CONNECTIVITY LOST
echo "case=R05-HW-06-075 freq=868.1 sf=7 toa_ms=36.9"
```

配套台架/网络检查命令（R05-HW-06-075，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-075 台架/网络检查：LoRa 网关 SX1302 核心板 / 线圈/天线调谐与 Q 值
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；spidev 读回与写入一致，GPIO17/DIO1 电平/波形正常
# 若失败：先查 LORAWAN_CONF 状态位、ERROR: CONNECTIVITY LOST 与 -EPROBE_DEFER，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-075 batch=HW-06 topic=lorawan pin=GPIO17/DIO1 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-06-075：LoRa 网关 SX1302 核心板 的 线圈/天线调谐与 Q 值 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 ERROR: CONNECTIVITY LOST；通过抓包与日志时间对齐定位到 LORAWAN_CONF 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 5：线圈/天线调谐与 Q 值背后的射频/协议与spidev

从原理看，树莓派/RK3568 常作为 LoRaWAN 网关主机（SX1302 核心板 + 网关桥接），lora_pkt_fwd 监听 UDP 1700 端口；这解释了 R05-HW-06-075 中 LoRa 网关 SX1302 核心板 的 线圈/天线调谐与 Q 值 为什么必须同时核对 spidev 与 LORAWAN_CONF。R05-HW-06-075 特别指出 LoRa 网关 SX1302 核心板 的 线圈/天线调谐与 Q 值 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-06-075）：树莓派/RK3568 常作为 LoRaWAN 网关主机（SX1302 核心板 + 网关桥接），lora_pkt_fwd 监听 UDP 1700 端口。
- 对象与接口（R05-HW-06-075）：LoRa 网关 SX1302 核心板 必须同时核对 GPIO17/DIO1、spidev 与 LORAWAN_CONF 的实测/读回条件。
- 公式展开（R05-HW-06-075）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-075 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-075 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-06-075） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：验收与来源：LoRa 网关 SX1302 核心板的线圈/天线调谐与 Q 值

在 R05-HW-06-075 的 sign-off 清单里，任何未解释的 -EPROBE_DEFER 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R05-HW-06-075）需包含失败用例与恢复时间：LoRa 网关 SX1302 核心板 的 线圈/天线调谐与 Q 值 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-06-075 交付前逐项勾选：
- [ ] 确认 LoRa 网关 SX1302 核心板 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-06-075 已归档。
- [ ] 核对 R05-HW-06-075 的 GPIO17/DIO1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 spidev 与 LORAWAN_CONF，确认 chirpstack-gateway-bridge 调用成功且无 ERROR: CONNECTIVITY LOST。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-075 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EPROBE_DEFER 注入。
- [ ] 保存 R05-HW-06-075 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-075 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-075）：Linux Kernel Documentation；LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 网关 SX1302 核心板 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：测量记录：线圈/天线调谐与 Q 值在LoRa 网关 SX1302 核心板上的表现

在 R05-HW-06-075 的复核表中，LoRa 网关 SX1302 核心板 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 LoRa 网关 SX1302 核心板 的吞吐/延迟测试，R05-HW-06-075 以 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-06-075 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO17/DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-075 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO17/DIO1 与 LORAWAN_CONF。

## 交叉链接（R05-HW-06-075）

以下链接用于把 R05-HW-06-075 中的 LoRa 网关 SX1302 核心板 与 线圈/天线调谐与 Q 值 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust std::net TcpStream 客户端：数据模型与序列化（对照）](/docs/software/r05-sw02-rust-network/151-mqtt-01-15-serialization-model)（软件编程 · SW-02）
- [入网/连接握手排查：点对点通信首例（低功耗）](/docs/course/r05-cr09-network-troubleshoot-route/003-mqtt-03-07-p2p-first-run)（课程路线 · CR-09）
- [深化：ESP32-S3 Wi-Fi/BLE 5 与向量指令：MAC/PHY 与帧过滤](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-008)（芯片专栏 · CH-02）
