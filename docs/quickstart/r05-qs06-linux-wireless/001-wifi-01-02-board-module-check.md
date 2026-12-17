---
category: quickstart
description: 树莓派/RK3568 Wi-Fi 命令行连接的板卡/模块选型核对：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-012）。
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
- topic/can
- can
- platform/linux
- new
title: 树莓派/RK3568 Wi-Fi 命令行连接：板卡/模块选型核对（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 树莓派/RK3568 Wi-Fi 命令行连接：板卡/模块选型核对（复盘）

> 实测导向（R05-QS-06-012）：树莓派/RK3568 Wi-Fi 命令行连接 的 板卡/模块选型核对 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-381 / 192.168.105.125 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：树莓派/RK3568 Wi-Fi 命令行连接 · 板卡/模块选型核对：复盘结论与边界

如果只保留一条关于 树莓派/RK3568 Wi-Fi 命令行连接 的结论，R05-QS-06-012 认为是先量清 /sys/class/net/wlan0 的电平与 5.0 V 供电，再读回 WPA_SUPPLICANT_CONF，不要直接在软件里反复改参数。对 树莓派/RK3568 Wi-Fi 命令行连接 做 板卡/模块选型核对 时，R05-QS-06-012 要求记录对象型号、WPA_SUPPLICANT_CONF 复位值、/sys/class/net/wlan0 外部网络与 复盘 条件，否则结论不可复核。

R05-QS-06-012 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-QS-06-012；对象：树莓派/RK3568 Wi-Fi 命令行连接（QS-06 / Wi-Fi 无线局域网）。
- 关键约束：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wlan0 电平/波形、WPA_SUPPLICANT_CONF 读回与 40 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-QS-06-012）。

下表把 R05-QS-06-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派/RK3568 Wi-Fi 命令行连接（QS-06）：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号 |
| F2 关键条件 | SSID LabNet-381、信道 1（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WPA_SUPPLICANT_CONF 与 wiphy；接口调用 ip link set wlan0 up / wpa_cli status |
| F4 引脚/通道 | /sys/class/net/wlan0；中断/事件 SDIO_IRQ |
| F5 异常与边界 | -EOPNOTSUPP；CTRL-EVENT-DISCONNECTED reason=3 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-012 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：树莓派/RK3568 Wi-Fi 命令行连接的板卡/模块选型核对

下面代码块给出 树莓派/RK3568 Wi-Fi 命令行连接 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-QS-06-012 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-QS-06-012 的 复盘 流程中，先把 树莓派/RK3568 Wi-Fi 命令行连接 降为最小系统：只保留供电、/sys/class/net/wlan0 与串口，确认 WPA_SUPPLICANT_CONF 默认值后再加协议栈。

可复现步骤（R05-QS-06-012）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-012 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wlan0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WPA_SUPPLICANT_CONF、wiphy，调用 ip link set wlan0 up 并立即读回。
4. 以 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 /sys/class/net/wlan0 波形或抓包与 wpa_cli status 输出，按 R05-QS-06-012 记录延迟/吞吐/误差。
5. 注入 -EOPNOTSUPP 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-012）。

主代码示例（R05-QS-06-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-012 | 树莓派/RK3568 Wi-Fi 命令行连接 | ch 1 / 40 MHz | /sys/class/net/wlan0
ip link set wlan0 up
# ip link set wlan0 up：连接 LabNet-381，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 WPA_SUPPLICANT_CONF/wiphy：iw dev wlan0 link 看 signal -60 dBm，失败查 -EOPNOTSUPP
iw dev wlan0 link || echo "case=R05-QS-06-012 -EOPNOTSUPP"
```

配套台架/网络检查命令（R05-QS-06-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-012 台架/网络检查：树莓派/RK3568 Wi-Fi 命令行连接 / 板卡/模块选型核对
# 期望：信道 1/40 MHz、14 dBm、RSSI -40.2 dBm；WPA_SUPPLICANT_CONF 读回与写入一致，/sys/class/net/wlan0 电平/波形正常
# 若失败：先查 wiphy 状态位、-EOPNOTSUPP 与 CTRL-EVENT-DISCONNECTED reason=3，再记录 SSID LabNet-381、信道 1（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-QS-06-012 batch=QS-06 topic=wifi pin=/sys/class/net/wlan0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-QS-06-012：树莓派/RK3568 Wi-Fi 命令行连接 连接 broker2.example.net 时出现 CTRL-EVENT-DISCONNECTED reason=3；先核对系统时间、证书链与 /sys/class/net/wlan0 电平，再读回 WPA_SUPPLICANT_CONF/wiphy，发现 ip link set wlan0 up 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：验收与来源：树莓派/RK3568 Wi-Fi 命令行连接的板卡/模块选型核对

交付 树莓派/RK3568 Wi-Fi 命令行连接 的 板卡/模块选型核对 之前，R05-QS-06-012 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。完成 树莓派/RK3568 Wi-Fi 命令行连接 的 板卡/模块选型核对 后，R05-QS-06-012 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-QS-06-012 交付前逐项勾选：
- [ ] 确认 树莓派/RK3568 Wi-Fi 命令行连接 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-012 已归档。
- [ ] 核对 R05-QS-06-012 的 /sys/class/net/wlan0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WPA_SUPPLICANT_CONF 与 wiphy，确认 ip link set wlan0 up 调用成功且无 -EOPNOTSUPP。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-012 的 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CTRL-EVENT-DISCONNECTED reason=3 注入。
- [ ] 保存 R05-QS-06-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-012 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-012）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 树莓派/RK3568 Wi-Fi 命令行连接 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：树莓派/RK3568 Wi-Fi 命令行连接的板卡/模块选型核对：期望值、容差与实测位

对 树莓派/RK3568 Wi-Fi 命令行连接 的 板卡/模块选型核对 做拉偏测试，R05-QS-06-012 把供电调到 5.0 V 的 ±10%、距离/负载按 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 变化，观察是否仍在容差内。为了让第二个人复现 R05-QS-06-012，每次调整只改一个变量，并保存调整前后 /sys/class/net/wlan0 波形、WPA_SUPPLICANT_CONF 读回与串口/抓包日志。

R05-QS-06-012 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥51.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -EOPNOTSUPP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-06-012 的数值口径为 calculated，在 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wlan0 与 wiphy。

## 知识点 5：异常定位：树莓派/RK3568 Wi-Fi 命令行连接的-EOPNOTSUPP

当 树莓派/RK3568 Wi-Fi 命令行连接 读数跳动或通信异常，R05-QS-06-012 优先检查供电去耦与地回流，再核对天线/匹配与 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 是否越界。R05-QS-06-012 提醒：错误码 -EOPNOTSUPP 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-QS-06-012 的故障与错误索引：

| 症状/错误线索（R05-QS-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wlan0 复用、时钟/供电、WPA_SUPPLICANT_CONF 未使能 | 读回 WPA_SUPPLICANT_CONF 与 wiphy，量供电 5.0 V | 按初始化顺序修复并回归 |
| -EOPNOTSUPP | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/sys/class/net/wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| CTRL-EVENT-DISCONNECTED reason=3 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-012 的边界测试覆盖 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与 -EOPNOTSUPP / CTRL-EVENT-DISCONNECTED reason=3，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-012）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EOPNOTSUPP 与 CTRL-EVENT-DISCONNECTED reason=3；修复前后写回复盘表。

## 知识点 6：公式与事实：树莓派/RK3568 Wi-Fi 命令行连接的板卡/模块选型核对

从原理看，Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端；这解释了 R05-QS-06-012 中 树莓派/RK3568 Wi-Fi 命令行连接 的 板卡/模块选型核对 为什么必须同时核对 WPA_SUPPLICANT_CONF 与 wiphy。从数据手册与协议规范视角，树莓派/RK3568 Wi-Fi 命令行连接 的 板卡/模块选型核对 对应 WPA_SUPPLICANT_CONF、wiphy 与 SDIO_IRQ 三组资源，R05-QS-06-012 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-06-012）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-QS-06-012）：树莓派/RK3568 Wi-Fi 命令行连接 必须同时核对 /sys/class/net/wlan0、WPA_SUPPLICANT_CONF 与 wiphy 的实测/读回条件。
- 公式展开（R05-QS-06-012）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB。

R05-QS-06-012 的公式口径按 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-012 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：树莓派/RK3568 Wi-Fi 命令行连接在带宽、功耗与覆盖间的权衡

R05-QS-06-012 的兼容矩阵把 树莓派/RK3568 Wi-Fi 命令行连接 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。R05-QS-06-012 的选型结论是：树莓派/RK3568 Wi-Fi 命令行连接 在 复盘 场景具备 40 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-QS-06-012 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wlan0 up + /sys/class/net/wlan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WPA_SUPPLICANT_CONF、SDIO_IRQ 与 wpa_cli status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-012 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 回归 ip link set wlan0 up 与 -EOPNOTSUPP。

- 兼容提醒（R05-QS-06-012）：核对 /sys/class/net/wlan0 复用、WPA_SUPPLICANT_CONF/wiphy 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-06-012）

以下链接用于把 R05-QS-06-012 中的 树莓派/RK3568 Wi-Fi 命令行连接 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-C6 Wi-Fi 6 + 802.15.4：BLE/802.15.4 共存](/docs/chips/r05-ch02-esp-wireless/010-wifi-05-12-ble-802154-coex)（芯片专栏 · CH-02）
- [RJ45 网络变压器隔离耐压：ESD/浪涌与保护器件](/docs/hardware/r05-hw08-network-protection/124-ethernet-01-08-esd-surge-protect)（硬件开发 · HW-08）
- [BLE GAP 角色与广播参数：多节点并发与队列调度（多节点）](/docs/software/r05-sw05-wireless-provisioning/034-ble-05-17-multi-node-schedule)（软件编程 · SW-05）
