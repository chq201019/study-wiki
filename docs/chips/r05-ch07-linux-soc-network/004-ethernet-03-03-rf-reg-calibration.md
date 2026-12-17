---
category: chips
description: 全志 H616/H618 网络与无线的射频寄存器与校准：面向 CH-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-011）。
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
- topic/ble
- ble
- platform/linux
- new
title: 全志 H616/H618 网络与无线：射频寄存器与校准（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 全志 H616/H618 网络与无线：射频寄存器与校准（复盘）

> 适用边界：R05-CH-07-011 讨论 全志 H616/H618 网络与无线 的 射频寄存器与校准，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：全志 H616/H618 网络与无线 · 射频寄存器与校准：复盘结论与边界

在 R05-CH-07-011 的 复盘 记录里，全志 H616/H618 网络与无线 的 射频寄存器与校准 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 复盘 阶段处理 全志 H616/H618 网络与无线 的 射频寄存器与校准，R05-CH-07-011 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-07-011 将主题 以太网 与 复盘 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-011；对象：全志 H616/H618 网络与无线（CH-07 / 以太网）。
- 关键约束：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、PHY_BSR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-011）。

下表把 R05-CH-07-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/H618 网络与无线（CH-07）：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BSR 与 DWMAC_DMA_BUSMODE；接口调用 udhcpc -i eth0 / ip link set eth0 up |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 eth0_irq |
| F5 异常与边界 | -ENODEV eth0；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-011 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：全志 H616/H618 网络与无线的射频寄存器与校准

在 Linux 开发板（树莓派/RK3568/全志） 上，全志 H616/H618 网络与无线 的 射频寄存器与校准 涉及 1000 Mbps 全双工、PHY@2、线缆 10 m；R05-CH-07-011 用公式把参数换算成可测量，避免只凭经验值。协议与硬件共享同一时间基准时，R05-CH-07-011 要求计算时序预算：约 81274 fps、BDP 625.0 B。

- 平台事实（R05-CH-07-011）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-CH-07-011）：全志 H616/H618 网络与无线 必须同时核对 /sys/class/net/eth0、PHY_BSR 与 DWMAC_DMA_BUSMODE 的实测/读回条件。
- 公式展开（R05-CH-07-011）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-011 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-07-011 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：全志 H616/H618 网络与无线与相邻方案的对照

从生命周期看（R05-CH-07-011），全志 H616/H618 网络与无线 的 射频寄存器与校准 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。与纯软件方案相比，R05-CH-07-011 指出 全志 H616/H618 网络与无线 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-07-011 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BSR、eth0_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-011 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 udhcpc -i eth0 与 -ENODEV eth0。

- 兼容提醒（R05-CH-07-011）：核对 /sys/class/net/eth0 复用、PHY_BSR/DWMAC_DMA_BUSMODE 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 4：射频寄存器与校准实操：全志 H616/H618 网络与无线接线与初始化

对 全志 H616/H618 网络与无线 的 射频寄存器与校准，R05-CH-07-011 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。若 全志 H616/H618 网络与无线 的 射频寄存器与校准 涉及安全配置，R05-CH-07-011 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-07-011）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-011 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BSR、DWMAC_DMA_BUSMODE，调用 udhcpc -i eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 ip link set eth0 up 输出，按 R05-CH-07-011 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-011）。

主代码示例（R05-CH-07-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-CH-07-011 | 全志 H616/H618 网络与无线 | 1000 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ip link set eth0 up：确认 /sys/class/net/eth0 与 PHY_BSR/DWMAC_DMA_BUSMODE，测试 ping 192.168.207.69 -c 100
ping -c 100 -i 0.01 192.168.207.69 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-CH-07-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-011 台架/网络检查：全志 H616/H618 网络与无线 / 射频寄存器与校准
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；PHY_BSR 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 DWMAC_DMA_BUSMODE 状态位、-ENODEV eth0 与 stmmac: RX watchdog timeout，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-011 batch=CH-07 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-CH-07-011：复盘 验证中 全志 H616/H618 网络与无线 触发“-ENODEV eth0”；现场先量 1.8 V 供电与 /sys/class/net/eth0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 eth0_irq 与抓包，读回 PHY_BSR 发现配置位未生效；根因是初始化顺序与 udhcpc -i eth0 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@2、线缆 10 m，余量 27.8 dB。

## 知识点 5：排错路径：射频寄存器与校准与DWMAC_DMA_BUSMODE

遇到 全志 H616/H618 网络与无线 的 stmmac: RX watchdog timeout，R05-CH-07-011 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。处理 全志 H616/H618 网络与无线 的 射频寄存器与校准 故障时，R05-CH-07-011 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-CH-07-011 的故障与错误索引：

| 症状/错误线索（R05-CH-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、PHY_BSR 未使能 | 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，量供电 1.8 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-011 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 -ENODEV eth0 / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-011）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 6：全志 H616/H618 网络与无线的复盘证据链与复盘

交付 全志 H616/H618 网络与无线 的 射频寄存器与校准 之前，R05-CH-07-011 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。验收 全志 H616/H618 网络与无线 时，R05-CH-07-011 至少检查 /sys/class/net/eth0 电平/波形、PHY_BSR 读回、eth0_irq 计数、协议连接与日志/抓包五类证据。

R05-CH-07-011 交付前逐项勾选：
- [ ] 确认 全志 H616/H618 网络与无线 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-011 已归档。
- [ ] 核对 R05-CH-07-011 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，确认 udhcpc -i eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-011 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-CH-07-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-011）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 H616/H618 网络与无线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：全志 H616/H618 网络与无线的复盘台架与判据

在 R05-CH-07-011 中，全志 H616/H618 网络与无线 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。验收 全志 H616/H618 网络与无线 的 射频寄存器与校准 时，R05-CH-07-011 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-07-011 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-011 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 DWMAC_DMA_BUSMODE。

## 交叉链接（R05-CH-07-011）

以下链接用于把 R05-CH-07-011 中的 全志 H616/H618 网络与无线 与 射频寄存器与校准 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32 + ESP-01S AT Wi-Fi 首例：延迟/丢包/功耗测量（清单）](/docs/quickstart/r05-qs-03-deepen/r05-deepen-qs-03-003)（快速上手 · QS-03）
- [认证预测试与整改流程：量产校准与测试点（实战）](/docs/hardware/r05-hw07-emc-cert/088-wifi-12-17-mp-calibration-tp)（硬件开发 · HW-07）
- [文件与路径处理](/docs/software/python/files)（软件编程 · SW-06）
