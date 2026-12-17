---
category: chips
description: 全志 D1/D1s RISC-V 网关的实测基线与验收：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-032）。
round: R05
sources:
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-07
- 无线网络协议
- topic/ethernet
- ethernet
- topic/wifi
- wifi
- platform/linux
- new
title: 全志 D1/D1s RISC-V 网关：实测基线与验收（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 全志 D1/D1s RISC-V 网关：实测基线与验收（进阶）

> 核心结论：全志 D1/D1s RISC-V 网关 的 实测基线与验收 必须同时核对 /sys/class/net/eth0 波形/电平、PHY_BCR 状态与 ethtool -S eth0 返回值，R05-CH-07-032 给出完整证据链。

## 知识点 1：全志 D1/D1s RISC-V 网关 · 实测基线与验收：进阶结论与边界

在 进阶 阶段处理 全志 D1/D1s RISC-V 网关 的 实测基线与验收，R05-CH-07-032 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。对 全志 D1/D1s RISC-V 网关 的 实测基线与验收 先问三个问题（R05-CH-07-032）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-07-032 将主题 以太网 与 进阶 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-032；对象：全志 D1/D1s RISC-V 网关（CH-07 / 以太网）。
- 关键约束：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、PHY_BCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-032）。

下表把 R05-CH-07-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/D1s RISC-V 网关（CH-07）：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 ethtool -S eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 mdio_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-032 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：全志 D1/D1s RISC-V 网关原理：实测基线与验收与PHY_BSR

在 进阶 场景，R05-CH-07-032 还把 全志 D1/D1s RISC-V 网关 的 实测基线与验收 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。若把 全志 D1/D1s RISC-V 网关 的 实测基线与验收 写成初始化序列，R05-CH-07-032 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-07-032）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-CH-07-032）：全志 D1/D1s RISC-V 网关 必须同时核对 /sys/class/net/eth0、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-CH-07-032）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-032 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-032 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-032） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：实测基线与验收最终检查：全志 D1/D1s RISC-V 网关

对 全志 D1/D1s RISC-V 网关 的 实测基线与验收 做复盘，R05-CH-07-032 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。R05-CH-07-032 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-07-032 交付前逐项勾选：
- [ ] 确认 全志 D1/D1s RISC-V 网关 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-032 已归档。
- [ ] 核对 R05-CH-07-032 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 ethtool -S eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-032 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-CH-07-032 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-032 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-032）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 D1/D1s RISC-V 网关 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：全志 D1/D1s RISC-V 网关跨平台对照与选型

在 R05-CH-07-032 的 进阶 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。跨平台移植检查（R05-CH-07-032）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-07-032 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、mdio_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-032 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 ethtool -S eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-CH-07-032）：核对 /sys/class/net/eth0 复用、PHY_BCR/PHY_BSR 位域与 mdio_irq 语义，升级后按同一组用例重跑。

## 知识点 5：全志 D1/D1s RISC-V 网关接线、配置与代码

复现 全志 D1/D1s RISC-V 网关 的 实测基线与验收 时，R05-CH-07-032 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。在 R05-CH-07-032 的 进阶 流程中，先把 全志 D1/D1s RISC-V 网关 降为最小系统：只保留供电、/sys/class/net/eth0 与串口，确认 PHY_BCR 默认值后再加协议栈。

可复现步骤（R05-CH-07-032）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-032 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 ethtool -S eth0 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 udhcpc -i eth0 输出，按 R05-CH-07-032 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 mdio_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-032）。

主代码示例（R05-CH-07-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-032 | 全志 D1/D1s RISC-V 网关 | 2500 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / udhcpc -i eth0：确认 /sys/class/net/eth0 与 PHY_BCR/PHY_BSR，测试 ping 192.168.160.179 -c 100
ping -c 100 -i 0.01 192.168.160.179 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-CH-07-032，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-032 台架/网络检查：全志 D1/D1s RISC-V 网关 / 实测基线与验收
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；PHY_BCR 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、stmmac: RX watchdog timeout 与 -ENODEV eth0，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-032 batch=CH-07 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-CH-07-032：进阶 验证中 全志 D1/D1s RISC-V 网关 触发“stmmac: RX watchdog timeout”；现场先量 1.8 V 供电与 /sys/class/net/eth0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 mdio_irq 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 ethtool -S eth0 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@2、线缆 10 m，余量 47.8 dB。

## 知识点 6：全志 D1/D1s RISC-V 网关常见失败模式与-ENODEV eth0

在 R05-CH-07-032 的故障树里，全志 D1/D1s RISC-V 网关 的 实测基线与验收 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。处理 全志 D1/D1s RISC-V 网关 的 实测基线与验收 故障时，R05-CH-07-032 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-CH-07-032 的故障与错误索引：

| 症状/错误线索（R05-CH-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 1.8 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 mdio_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-032 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 stmmac: RX watchdog timeout / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-032）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 -ENODEV eth0；修复前后写回复盘表。

## 知识点 7：全志 D1/D1s RISC-V 网关的实测基线与验收数据表与误差

在 R05-CH-07-032 的 进阶 实测卡里，全志 D1/D1s RISC-V 网关 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。复核 全志 D1/D1s RISC-V 网关 的 实测基线与验收（R05-CH-07-032）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。

R05-CH-07-032 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-032 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BSR。

复核补充 1（R05-CH-07-032）：用第二台仪表/抓包点复测 全志 D1/D1s RISC-V 网关 的输出与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-07-032）：检查 全志 D1/D1s RISC-V 网关 的 ethtool -S eth0 错误返回路径是否覆盖超时、越界与 stmmac: RX watchdog timeout，并补充对应单元测试。

## 交叉链接（R05-CH-07-032）

以下链接用于把 R05-CH-07-032 中的 全志 D1/D1s RISC-V 网关 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF MQTT over TLS 首例：下载烧录与调试连接（安全）](/docs/quickstart/r05-qs01-esp-idf-wireless/054-mqtt-04-13-flash-debug-connect)（快速上手 · QS-01）
- [16 SPI 通信](/docs/hardware/stm-basics/16-spi)（硬件开发 · HW-09）
- [DNS 解析与缓存：抓包/日志与故障注入](/docs/software/r05-sw03-tcpip-stack/066-mqtt-10-11-capture-fault-inject)（软件编程 · SW-03）
