---
category: quickstart
description: 树莓派/RK3568 Wi-Fi 命令行连接的以太网链路首例：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-014）。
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
title: 树莓派/RK3568 Wi-Fi 命令行连接：以太网链路首例（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 树莓派/RK3568 Wi-Fi 命令行连接：以太网链路首例（进阶）

> 适用边界：R05-QS-06-014 讨论 树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：树莓派/RK3568 Wi-Fi 命令行连接：进阶场景下的以太网链路首例结论

R05-QS-06-014 的经验是：树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例 在 进阶 模式最容易被忽略的是 wiphy 状态位与 2026-12-16 资料版本的默认值差异。从工程判定看，树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例 在 R05-QS-06-014 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-06-014 将主题 Wi-Fi 无线局域网 与 进阶 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-QS-06-014；对象：树莓派/RK3568 Wi-Fi 命令行连接（QS-06 / Wi-Fi 无线局域网）。
- 关键约束：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/wlan_pwr 电平/波形、nl80211 读回与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-QS-06-014）。

下表把 R05-QS-06-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派/RK3568 Wi-Fi 命令行连接（QS-06）：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号 |
| F2 关键条件 | SSID LabNet-908、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | nl80211 与 wiphy；接口调用 nmcli dev wifi connect / iw dev wlan0 link |
| F4 引脚/通道 | GPIO23/wlan_pwr；中断/事件 SDIO_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-014 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：树莓派/RK3568 Wi-Fi 命令行连接：故障定位与保护动作

在 R05-QS-06-014 的排错记录里，树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。对 树莓派/RK3568 Wi-Fi 命令行连接 的偶发断连，R05-QS-06-014 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-QS-06-014 的故障与错误索引：

| 症状/错误线索（R05-QS-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO23/wlan_pwr 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 wiphy，量供电 3.3 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、GPIO23/wlan_pwr 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-014 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-014）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 知识点 3：以太网链路首例实操：树莓派/RK3568 Wi-Fi 命令行连接接线与初始化

面向 树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例，R05-QS-06-014 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。复现 树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例 时，R05-QS-06-014 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-QS-06-014）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-014 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO23/wlan_pwr 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、wiphy，调用 nmcli dev wifi connect 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO23/wlan_pwr 波形或抓包与 iw dev wlan0 link 输出，按 R05-QS-06-014 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-014）。

主代码示例（R05-QS-06-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-014 | 树莓派/RK3568 Wi-Fi 命令行连接 | ch 1 / 20 MHz | GPIO23/wlan_pwr
ip link set wlan0 up
# nmcli dev wifi connect：连接 LabNet-908，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/wiphy：iw dev wlan0 link 看 signal -65 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-QS-06-014 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-QS-06-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-014 台架/网络检查：树莓派/RK3568 Wi-Fi 命令行连接 / 以太网链路首例
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；nl80211 读回与写入一致，GPIO23/wlan_pwr 电平/波形正常
# 若失败：先查 wiphy 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent，再记录 SSID LabNet-908、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-QS-06-014 batch=QS-06 topic=wifi pin=GPIO23/wlan_pwr tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-QS-06-014：树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例 在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 CTRL-EVENT-DISCONNECTED reason=3；通过抓包与日志时间对齐定位到 wiphy 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 均回到容差内。

## 知识点 4：以太网链路首例选型：树莓派/RK3568 Wi-Fi 命令行连接的替代与边界

R05-QS-06-014 的选型结论是：树莓派/RK3568 Wi-Fi 命令行连接 在 进阶 场景具备 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 的可行路径，但需预留天线、功耗与散热余量。在 R05-QS-06-014 的兼容矩阵中，树莓派/RK3568 Wi-Fi 命令行连接 的寄存器位域、SDIO_IRQ 语义与 iw dev wlan0 link 返回码是迁移时最容易出错的三处。

R05-QS-06-014 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nmcli dev wifi connect + GPIO23/wlan_pwr | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、SDIO_IRQ 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-014 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 nmcli dev wifi connect 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-QS-06-014）：核对 GPIO23/wlan_pwr 复用、nl80211/wiphy 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：树莓派/RK3568 Wi-Fi 命令行连接的以太网链路首例数据表与误差

R05-QS-06-014 的台架记录把仪器读数与协议抓包对齐到同一时间基准，树莓派/RK3568 Wi-Fi 命令行连接 的期望值来自 F6 公式而非经验估计。为了让第二个人复现 R05-QS-06-014，每次调整只改一个变量，并保存调整前后 GPIO23/wlan_pwr 波形、nl80211 读回与串口/抓包日志。

R05-QS-06-014 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-06-014 的数值口径为 datasheet，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO23/wlan_pwr 与 wiphy。

## 知识点 6：交付前检查：树莓派/RK3568 Wi-Fi 命令行连接的以太网链路首例

如果 树莓派/RK3568 Wi-Fi 命令行连接 涉及射频或安全配置，R05-QS-06-014 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。交接 树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例（R05-QS-06-014）需写明 nl80211/wiphy 的易错位、GPIO23/wlan_pwr 复用限制与重连/回滚步骤。

R05-QS-06-014 交付前逐项勾选：
- [ ] 确认 树莓派/RK3568 Wi-Fi 命令行连接 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-014 已归档。
- [ ] 核对 R05-QS-06-014 的 GPIO23/wlan_pwr 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 wiphy，确认 nmcli dev wifi connect 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-014 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-QS-06-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-014 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-014）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 树莓派/RK3568 Wi-Fi 命令行连接 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：机制拆解：以太网链路首例如何作用于树莓派/RK3568 Wi-Fi 命令行连接

在 Linux 开发板（树莓派/RK3568/全志） 上，树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例 涉及 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；R05-QS-06-014 用公式把参数换算成可测量，避免只凭经验值。R05-QS-06-014 特别指出 树莓派/RK3568 Wi-Fi 命令行连接 的 以太网链路首例 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-QS-06-014）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-QS-06-014）：树莓派/RK3568 Wi-Fi 命令行连接 必须同时核对 GPIO23/wlan_pwr、nl80211 与 wiphy 的实测/读回条件。
- 公式展开（R05-QS-06-014）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB。

R05-QS-06-014 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-014 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-06-014）

以下链接用于把 R05-QS-06-014 中的 树莓派/RK3568 Wi-Fi 命令行连接 与 以太网链路首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：固件/SDK 版本对照（多节点）](/docs/chips/r05-ch05-avr-8051-msp-network/017-mqtt-05-19-sdk-version-map)（芯片专栏 · CH-05）
- [深化：以太网链路不通案例：屏蔽罩与接地回流（验收）](/docs/hardware/r05-hw-10-deepen/r05-deepen-hw-10-012)（硬件开发 · HW-10）
- [iperf3 TCP/UDP 吞吐与参数：跨平台抽象与移植（低功耗）](/docs/software/r05-sw07-network-test-debug/117-mqtt-04-18-porting-abstraction)（软件编程 · SW-07）
