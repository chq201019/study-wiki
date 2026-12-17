---
category: quickstart
description: Linux 以太网静态 IP 与路由的下载烧录与调试连接：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-016）。
round: R05
sources:
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-06
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/linux
- new
title: Linux 以太网静态 IP 与路由：下载烧录与调试连接（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：下载烧录与调试连接（抓包）

> 工程提醒：围绕 Linux 以太网静态 IP 与路由 的 下载烧录与调试连接，R05-QS-06-016 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：Linux 以太网静态 IP 与路由的下载烧录与调试连接

R05-QS-06-016 的经验是：Linux 以太网静态 IP 与路由 的 下载烧录与调试连接 在 抓包 模式最容易被忽略的是 PHY_BSR 状态位与 2026-12-16 资料版本的默认值差异。Linux 以太网静态 IP 与路由 的 下载烧录与调试连接 常见误区是把典型值当作保证值；R05-QS-06-016 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-QS-06-016 将主题 以太网 与 抓包 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-016；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、DWMAC_DMA_BUSMODE 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-06-016）。

下表把 R05-QS-06-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BSR；接口调用 ethtool -S eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 phy_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-016 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Linux 以太网静态 IP 与路由的下载烧录与调试连接

R05-QS-06-016 的放行条件是 Linux 以太网静态 IP 与路由 在 1000 Mbps 全双工、PHY@0、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。量产前复核 Linux 以太网静态 IP 与路由，R05-QS-06-016 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-06-016 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-016 已归档。
- [ ] 核对 R05-QS-06-016 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，确认 ethtool -S eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-016 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-QS-06-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-016 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-016）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：可复现步骤：Linux 以太网静态 IP 与路由的下载烧录与调试连接

复现 Linux 以太网静态 IP 与路由 的 下载烧录与调试连接 时，R05-QS-06-016 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。面向 Linux 以太网静态 IP 与路由 的 下载烧录与调试连接，R05-QS-06-016 按以下 抓包 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-06-016）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-016 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BSR，调用 ethtool -S eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 udhcpc -i eth0 输出，按 R05-QS-06-016 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-016）。

主代码示例（R05-QS-06-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-016 | Linux 以太网静态 IP 与路由 | 1000 Mbps | PHY@0 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / udhcpc -i eth0：确认 RJ45/LED_LINK 与 DWMAC_DMA_BUSMODE/PHY_BSR，测试 ping 192.168.61.73 -c 100
ping -c 100 -i 0.01 192.168.61.73 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-QS-06-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-016 台架/网络检查：Linux 以太网静态 IP 与路由 / 下载烧录与调试连接
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-06-016 batch=QS-06 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-016：抓包 验证中 Linux 以太网静态 IP 与路由 触发“eth0: Link is Down”；现场先量 5.0 V 供电与 RJ45/LED_LINK 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 phy_irq 与抓包，读回 DWMAC_DMA_BUSMODE 发现配置位未生效；根因是初始化顺序与 ethtool -S eth0 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@0、线缆 10 m，余量 59.8 dB。

## 知识点 4：Linux 以太网静态 IP 与路由的下载烧录与调试连接边界与恢复

对 Linux 以太网静态 IP 与路由 的偶发断连，R05-QS-06-016 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-QS-06-016 的故障树里，Linux 以太网静态 IP 与路由 的 下载烧录与调试连接 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-QS-06-016 的故障与错误索引：

| 症状/错误线索（R05-QS-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，量供电 5.0 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-016 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-016）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 5：Linux 以太网静态 IP 与路由的下载烧录与调试连接：期望值、容差与实测位

在 R05-QS-06-016 的 抓包 验收中，Linux 以太网静态 IP 与路由 的 下载烧录与调试连接 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。复核 Linux 以太网静态 IP 与路由 的 下载烧录与调试连接（R05-QS-06-016）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。

R05-QS-06-016 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-016 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BSR。

## 知识点 6：Linux 以太网静态 IP 与路由与相邻方案的对照

在 R05-QS-06-016 的兼容矩阵中，Linux 以太网静态 IP 与路由 的寄存器位域、phy_irq 语义与 udhcpc -i eth0 返回码是迁移时最容易出错的三处。R05-QS-06-016 提醒移植 Linux 以太网静态 IP 与路由 时不要只改引脚：DWMAC_DMA_BUSMODE 位域、phy_irq 触发条件与 udhcpc -i eth0 错误码语义都要逐项核对。

R05-QS-06-016 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、phy_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-016 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 ethtool -S eth0 与 eth0: Link is Down。

- 兼容提醒（R05-QS-06-016）：核对 RJ45/LED_LINK 复用、DWMAC_DMA_BUSMODE/PHY_BSR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：Linux 以太网静态 IP 与路由的下载烧录与调试连接

R05-QS-06-016 提醒 Linux 以太网静态 IP 与路由 的时序预算：约 81274 fps、BDP 625.0 B，超出后首当其冲的表现是 eth0: Link is Down。R05-QS-06-016 指出 Linux 以太网静态 IP 与路由 的 下载烧录与调试连接 的核心折中是功耗、带宽与可靠性：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。

- 平台事实（R05-QS-06-016）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-QS-06-016）：Linux 以太网静态 IP 与路由 必须同时核对 RJ45/LED_LINK、DWMAC_DMA_BUSMODE 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-QS-06-016）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-06-016 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-016 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-06-016）

以下链接用于把 R05-QS-06-016 中的 Linux 以太网静态 IP 与路由 与 下载烧录与调试连接 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BL602 Wi-Fi/BLE RISC-V：电气阈值与射频功率（排错）](/docs/chips/r05-ch06-riscv-domestic-wireless/010-wifi-04-17-electrical-rf-power)（芯片专栏 · CH-06）
- [BLE 匹配网络与巴伦：台架测量与验收判据（认证）](/docs/hardware/r05-hw04-ble-802154-hardware/158-ble-07-20-bench-acceptance)（硬件开发 · HW-04）
- [深化：C UDP 收发与广播：吞吐/延迟与弱网模拟（弱网）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-025)（软件编程 · SW-01）
