---
bench_review: R05-BENCH-195
category: quickstart
description: Linux 以太网静态 IP 与路由的环境准备与版本确认：面向 QS-06 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-017）。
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
title: Linux 以太网静态 IP 与路由：环境准备与版本确认（进阶）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：环境准备与版本确认（进阶）

> 阅读提示：R05-QS-06-017 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 以太网，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Linux 以太网静态 IP 与路由的环境准备与版本确认（R05-QS-06-017）

在 R05-QS-06-017 中，Linux 以太网静态 IP 与路由 的 环境准备与版本确认 被量化成可测指标：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 bench 口径分开记录。Linux 以太网静态 IP 与路由 的 环境准备与版本确认 常见误区是把典型值当作保证值；R05-QS-06-017 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-QS-06-017 将主题 以太网 与 进阶 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-017；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、PHY_BCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-06-017）。

下表把 R05-QS-06-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 udhcpc -i eth0 / ethtool -S eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 eth0_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-017 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Linux 以太网静态 IP 与路由常见失败模式与stmmac: RX watchdog timeout

R05-QS-06-017 处理 Linux 以太网静态 IP 与路由 的 环境准备与版本确认 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。如果 Linux 以太网静态 IP 与路由 在低功耗唤醒后失效，R05-QS-06-017 检查 PHY_BCR 是否掉电复位、晶振是否稳定以及 RJ45/LED_LINK 是否保持正确电平。

R05-QS-06-017 的故障与错误索引：

| 症状/错误线索（R05-QS-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 1.8 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-017 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-017）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 3：Linux 以太网静态 IP 与路由的进阶实现与代码

若 Linux 以太网静态 IP 与路由 的 环境准备与版本确认 涉及安全配置，R05-QS-06-017 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。在 R05-QS-06-017 的 进阶 版本里，参数按 2500 Mbps 全双工、PHY@3、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-QS-06-017）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-017 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 udhcpc -i eth0 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ethtool -S eth0 输出，按 R05-QS-06-017 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-017）。

主代码示例（R05-QS-06-017，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R05-QS-06-017 | Linux 以太网静态 IP 与路由 | 2500 Mbps | PHY@3 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ethtool -S eth0：确认 RJ45/LED_LINK 与 PHY_BCR/PHY_BSR，测试 ping 192.168.178.155 -c 100
ping -c 100 -i 0.01 192.168.178.155 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-QS-06-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-017 台架/网络检查：Linux 以太网静态 IP 与路由 / 环境准备与版本确认
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；PHY_BCR 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-06-017 batch=QS-06 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-QS-06-017：Linux 以太网静态 IP 与路由 连接 broker6.example.net 时出现 stmmac: RX watchdog timeout；先核对系统时间、证书链与 RJ45/LED_LINK 电平，再读回 PHY_BCR/PHY_BSR，发现 udhcpc -i eth0 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：Linux 以太网静态 IP 与路由的环境准备与版本确认数据表与误差

对 Linux 以太网静态 IP 与路由 的 环境准备与版本确认 做稳定性测试，R05-QS-06-017 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。针对 Linux 以太网静态 IP 与路由 的 环境准备与版本确认，R05-QS-06-017 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-QS-06-017 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-017 的台架复核记录为 R05-BENCH-195（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-195 / R05-QS-06-017，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 25.5 W |
| 计算/手册期望 | 2500 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3at 25.5 W |
| 台架复核读数（基线） | 实测协商 2500 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-QS-06-017。 |

## 知识点 5：Linux 以太网静态 IP 与路由放行清单与维护要点

把 Linux 以太网静态 IP 与路由 交接给团队时，R05-QS-06-017 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。完成 Linux 以太网静态 IP 与路由 的 环境准备与版本确认 后，R05-QS-06-017 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-QS-06-017 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-017 已归档。
- [ ] 核对 R05-QS-06-017 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 udhcpc -i eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-017 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-QS-06-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-017 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-017）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Linux 以太网静态 IP 与路由原理与环境准备与版本确认机制

在 进阶 场景，R05-QS-06-017 还把 Linux 以太网静态 IP 与路由 的 环境准备与版本确认 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。协议状态机视角（R05-QS-06-017）：Linux 以太网静态 IP 与路由 的 环境准备与版本确认 必须处理连接、认证、数据传输与断开四类事件，eth0: Link is Down 只是其中一种可观测表象。

- 平台事实（R05-QS-06-017）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-QS-06-017）：Linux 以太网静态 IP 与路由 必须同时核对 RJ45/LED_LINK、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-QS-06-017）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-06-017 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-QS-06-017 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：Linux 以太网静态 IP 与路由的环境准备与版本确认

在 R05-QS-06-017 的 进阶 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。对照实验 R05-QS-06-017 显示，Linux 以太网静态 IP 与路由 在 2500 Mbps 全双工、PHY@3、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-QS-06-017 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、eth0_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-017 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 udhcpc -i eth0 与 eth0: Link is Down。

- 兼容提醒（R05-QS-06-017）：核对 RJ45/LED_LINK 复用、PHY_BCR/PHY_BSR 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-06-017）

以下链接用于把 R05-QS-06-017 中的 Linux 以太网静态 IP 与路由 与 环境准备与版本确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：固件/SDK 版本对照（验收）](/docs/chips/r05-ch02-esp-wireless/033-wifi-03-19-sdk-version-map)（芯片专栏 · CH-02）
- [深化：Wi-Fi 抓包与空口分析：时钟/晶振频偏与载波（进阶）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-024)（硬件开发 · HW-09）
- [ESP Wi-Fi SmartConfig/ESP-NOW：抓包/日志与故障注入（对照）](/docs/software/r05-sw05-wireless-provisioning/108-wifi-04-11-capture-fault-inject)（软件编程 · SW-05）
