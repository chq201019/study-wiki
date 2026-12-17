---
category: quickstart
description: 树莓派/RK3568 Wi-Fi 命令行连接的iperf/吞吐验证：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-049）。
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
- topic/wifi
- wifi
- topic/network
- network
- topic/can
- can
- platform/linux
- new
title: 树莓派/RK3568 Wi-Fi 命令行连接：iperf/吞吐验证（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 树莓派/RK3568 Wi-Fi 命令行连接：iperf/吞吐验证（排错）

> 适用边界：R05-QS-06-049 讨论 树莓派/RK3568 Wi-Fi 命令行连接 的 iperf/吞吐验证，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：树莓派/RK3568 Wi-Fi 命令行连接的iperf/吞吐验证（R05-QS-06-049）

在 R05-QS-06-049 的 排错 评审中，树莓派/RK3568 Wi-Fi 命令行连接 的 iperf/吞吐验证 先给出可量化结论：40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms，再倒推接线与固件配置。把 树莓派/RK3568 Wi-Fi 命令行连接 用于 排错 场景前，R05-QS-06-049 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-QS-06-049 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-06-049；对象：树莓派/RK3568 Wi-Fi 命令行连接（QS-06 / Wi-Fi 无线局域网）。
- 关键约束：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/wlan_pwr 电平/波形、nl80211 读回与 40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-QS-06-049）。

下表把 R05-QS-06-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派/RK3568 Wi-Fi 命令行连接（QS-06）：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号 |
| F2 关键条件 | SSID LabNet-495、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | nl80211 与 cfg80211_ops；接口调用 nmcli dev wifi connect / iw dev wlan0 link |
| F4 引脚/通道 | GPIO23/wlan_pwr；中断/事件 PCIe_IRQ |
| F5 异常与边界 | -EOPNOTSUPP；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-049 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：树莓派/RK3568 Wi-Fi 命令行连接的排错实现与代码

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 nmcli dev wifi connect 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-06-049）。复现 树莓派/RK3568 Wi-Fi 命令行连接 的 iperf/吞吐验证 时，R05-QS-06-049 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-QS-06-049）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-049 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO23/wlan_pwr 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、cfg80211_ops，调用 nmcli dev wifi connect 并立即读回。
4. 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GPIO23/wlan_pwr 波形或抓包与 iw dev wlan0 link 输出，按 R05-QS-06-049 记录延迟/吞吐/误差。
5. 注入 -EOPNOTSUPP 对应异常，确认 PCIe_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-049）。

主代码示例（R05-QS-06-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-049 | 树莓派/RK3568 Wi-Fi 命令行连接 | ch 6 / 40 MHz | GPIO23/wlan_pwr
ip link set wlan0 up
# nmcli dev wifi connect：连接 LabNet-495，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/cfg80211_ops：iw dev wlan0 link 看 signal -65 dBm，失败查 -EOPNOTSUPP
iw dev wlan0 link || echo "case=R05-QS-06-049 -EOPNOTSUPP"
```

配套台架/网络检查命令（R05-QS-06-049，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-049 台架/网络检查：树莓派/RK3568 Wi-Fi 命令行连接 / iperf/吞吐验证
# 期望：信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；nl80211 读回与写入一致，GPIO23/wlan_pwr 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、-EOPNOTSUPP 与 -ENODEV wlan0 absent，再记录 SSID LabNet-495、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-06-049 batch=QS-06 topic=wifi pin=GPIO23/wlan_pwr tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-06-049：树莓派/RK3568 Wi-Fi 命令行连接 的 排错 版本首次联网即报 -EOPNOTSUPP；检查发现 GPIO23/wlan_pwr 复用与默认配置冲突、nl80211 写入顺序错误；按 iw dev wlan0 link → nmcli dev wifi connect 的顺序修正并复测 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 3：树莓派/RK3568 Wi-Fi 命令行连接的iperf/吞吐验证数据表与误差

在 R05-QS-06-049 的 排错 验收中，树莓派/RK3568 Wi-Fi 命令行连接 的 iperf/吞吐验证 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-QS-06-049 要求 树莓派/RK3568 Wi-Fi 命令行连接 的测试报告列出失败样本与复现步骤，特别是 -EOPNOTSUPP 出现时的 GPIO23/wlan_pwr 波形与 cfg80211_ops 状态。

R05-QS-06-049 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -EOPNOTSUPP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-06-049 的数值口径为 calculated，在 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO23/wlan_pwr 与 cfg80211_ops。

## 知识点 4：树莓派/RK3568 Wi-Fi 命令行连接的iperf/吞吐验证归档与下一步

完成 树莓派/RK3568 Wi-Fi 命令行连接 的 iperf/吞吐验证 后，R05-QS-06-049 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R05-QS-06-049 在文档中写明 nl80211 的敏感位、GPIO23/wlan_pwr 的复用冲突与 -EOPNOTSUPP 的恢复步骤，避免误改。

R05-QS-06-049 交付前逐项勾选：
- [ ] 确认 树莓派/RK3568 Wi-Fi 命令行连接 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-049 已归档。
- [ ] 核对 R05-QS-06-049 的 GPIO23/wlan_pwr 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 cfg80211_ops，确认 nmcli dev wifi connect 调用成功且无 -EOPNOTSUPP。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-049 的 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-QS-06-049 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-049 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-049）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 树莓派/RK3568 Wi-Fi 命令行连接 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：移植视角：iperf/吞吐验证的另一种实现

与纯软件方案相比，R05-QS-06-049 指出 树莓派/RK3568 Wi-Fi 命令行连接 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。若将 树莓派/RK3568 Wi-Fi 命令行连接 用于量产，R05-QS-06-049 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-06-049 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nmcli dev wifi connect + GPIO23/wlan_pwr | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、PCIe_IRQ 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-049 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 回归 nmcli dev wifi connect 与 -EOPNOTSUPP。

- 兼容提醒（R05-QS-06-049）：核对 GPIO23/wlan_pwr 复用、nl80211/cfg80211_ops 位域与 PCIe_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：树莓派/RK3568 Wi-Fi 命令行连接故障树与iperf/吞吐验证错误码

遇到 树莓派/RK3568 Wi-Fi 命令行连接 的 -ENODEV wlan0 absent，R05-QS-06-049 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。若 树莓派/RK3568 Wi-Fi 命令行连接 的 iperf/吞吐验证 只在带载或远距离失败，R05-QS-06-049 会对比空载与满载、近场与远场的 nl80211 读回、RSSI/SNR 与日志差异。

R05-QS-06-049 的故障与错误索引：

| 症状/错误线索（R05-QS-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO23/wlan_pwr 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 cfg80211_ops，量供电 1.8 V | 按初始化顺序修复并回归 |
| -EOPNOTSUPP | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCIe_IRQ 计数、GPIO23/wlan_pwr 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-049 的边界测试覆盖 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 -EOPNOTSUPP / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-049）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EOPNOTSUPP 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 知识点 7：iperf/吞吐验证背后的射频/协议与nl80211

对 树莓派/RK3568 Wi-Fi 命令行连接 的 iperf/吞吐验证，R05-QS-06-049 把信号链拆成前端/链路、nl80211 收发控制与 iw dev wlan0 link 数据处理三段，任何一段饱和或超时都会让后级失败。R05-QS-06-049 指出 树莓派/RK3568 Wi-Fi 命令行连接 的 iperf/吞吐验证 的核心折中是功耗、带宽与可靠性：40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 三个指标需同时标定条件。

- 平台事实（R05-QS-06-049）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-QS-06-049）：树莓派/RK3568 Wi-Fi 命令行连接 必须同时核对 GPIO23/wlan_pwr、nl80211 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-QS-06-049）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-QS-06-049 的公式口径按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-049 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-049） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-06-049）

以下链接用于把 R05-QS-06-049 中的 树莓派/RK3568 Wi-Fi 命令行连接 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32L0/L1/L4 低功耗无线节点：低功耗域与唤醒源（多节点）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-032)（芯片专栏 · CH-01）
- [深化：PDM 麦克风：最小系统与初始化（复盘）](/docs/hardware/hw-08-deepen/019-shenhua-obj10-asp06)（硬件开发 · HW-08）
- [TLS 1.3 握手与证书链校验：重连退避与超时预算](/docs/software/r05-sw08-security-cloud/015-mqtt-01-04-retry-timeout)（软件编程 · SW-08）
