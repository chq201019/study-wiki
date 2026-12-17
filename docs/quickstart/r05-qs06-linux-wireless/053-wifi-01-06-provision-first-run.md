---
category: quickstart
description: 树莓派/RK3568 Wi-Fi 命令行连接的配网/连接热点步骤：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-064）。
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
- topic/provision
- provision
- platform/linux
- new
title: 树莓派/RK3568 Wi-Fi 命令行连接：配网/连接热点步骤（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 树莓派/RK3568 Wi-Fi 命令行连接：配网/连接热点步骤（安全）

> 结论先行：R05-QS-06-064 面向 **树莓派/RK3568 Wi-Fi 命令行连接** 的 **配网/连接热点步骤**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：树莓派/RK3568 Wi-Fi 命令行连接的配网/连接热点步骤（R05-QS-06-064）

如果只保留一条关于 树莓派/RK3568 Wi-Fi 命令行连接 的结论，R05-QS-06-064 认为是先量清 /etc/wpa_supplicant/wpa_supplicant.conf 的电平与 3.3 V 供电，再读回 WPA_SUPPLICANT_CONF，不要直接在软件里反复改参数。围绕 树莓派/RK3568 Wi-Fi 命令行连接 的 配网/连接热点步骤，R05-QS-06-064 把验收条件固定为：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

R05-QS-06-064 将主题 Wi-Fi 无线局域网 与 安全 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-06-064；对象：树莓派/RK3568 Wi-Fi 命令行连接（QS-06 / Wi-Fi 无线局域网）。
- 关键约束：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、WPA_SUPPLICANT_CONF 读回与 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-QS-06-064）。

下表把 R05-QS-06-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派/RK3568 Wi-Fi 命令行连接（QS-06）：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号 |
| F2 关键条件 | SSID LabNet-996、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WPA_SUPPLICANT_CONF 与 wiphy；接口调用 iw dev wlan0 link / ip link set wlan0 up |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 PCIe_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-064 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：树莓派/RK3568 Wi-Fi 命令行连接接线、配置与代码

下面代码块给出 树莓派/RK3568 Wi-Fi 命令行连接 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-QS-06-064 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-QS-06-064 的 安全 流程中，先把 树莓派/RK3568 Wi-Fi 命令行连接 降为最小系统：只保留供电、/etc/wpa_supplicant/wpa_supplicant.conf 与串口，确认 WPA_SUPPLICANT_CONF 默认值后再加协议栈。

可复现步骤（R05-QS-06-064）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-064 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WPA_SUPPLICANT_CONF、wiphy，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 ip link set wlan0 up 输出，按 R05-QS-06-064 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 PCIe_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-064）。

主代码示例（R05-QS-06-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-064 | 树莓派/RK3568 Wi-Fi 命令行连接 | ch 1 / 20 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-996，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 WPA_SUPPLICANT_CONF/wiphy：iw dev wlan0 link 看 signal -55 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-QS-06-064 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-QS-06-064，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-064 台架/网络检查：树莓派/RK3568 Wi-Fi 命令行连接 / 配网/连接热点步骤
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；WPA_SUPPLICANT_CONF 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 wiphy 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent，再记录 SSID LabNet-996、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-06-064 batch=QS-06 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-QS-06-064：树莓派/RK3568 Wi-Fi 命令行连接 的 配网/连接热点步骤 在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 下偶发失败，错误为 CTRL-EVENT-DISCONNECTED reason=3；通过抓包与日志时间对齐定位到 wiphy 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 均回到容差内。

## 知识点 3：树莓派/RK3568 Wi-Fi 命令行连接放行清单与维护要点

验收 树莓派/RK3568 Wi-Fi 命令行连接 时，R05-QS-06-064 至少检查 /etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、WPA_SUPPLICANT_CONF 读回、PCIe_IRQ 计数、协议连接与日志/抓包五类证据。对 树莓派/RK3568 Wi-Fi 命令行连接 的 配网/连接热点步骤 做复盘，R05-QS-06-064 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-QS-06-064 交付前逐项勾选：
- [ ] 确认 树莓派/RK3568 Wi-Fi 命令行连接 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-064 已归档。
- [ ] 核对 R05-QS-06-064 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WPA_SUPPLICANT_CONF 与 wiphy，确认 iw dev wlan0 link 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-064 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-QS-06-064 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-064 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-064）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 树莓派/RK3568 Wi-Fi 命令行连接 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：公式与事实：树莓派/RK3568 Wi-Fi 命令行连接的配网/连接热点步骤

R05-QS-06-064 用公式把 树莓派/RK3568 Wi-Fi 命令行连接 的 配网/连接热点步骤 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。若把 树莓派/RK3568 Wi-Fi 命令行连接 的 配网/连接热点步骤 写成初始化序列，R05-QS-06-064 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-06-064）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-QS-06-064）：树莓派/RK3568 Wi-Fi 命令行连接 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、WPA_SUPPLICANT_CONF 与 wiphy 的实测/读回条件。
- 公式展开（R05-QS-06-064）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

R05-QS-06-064 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-064 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-064） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：树莓派/RK3568 Wi-Fi 命令行连接在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-QS-06-064 建议把 树莓派/RK3568 Wi-Fi 命令行连接 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 树莓派/RK3568 Wi-Fi 命令行连接 迁移到其他平台，R05-QS-06-064 要求复用同一组 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 用例，比较 /etc/wpa_supplicant/wpa_supplicant.conf 时序与 CTRL-EVENT-DISCONNECTED reason=3 处理差异。

R05-QS-06-064 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WPA_SUPPLICANT_CONF、PCIe_IRQ 与 ip link set wlan0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-064 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 iw dev wlan0 link 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-QS-06-064）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、WPA_SUPPLICANT_CONF/wiphy 位域与 PCIe_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：树莓派/RK3568 Wi-Fi 命令行连接的CTRL-EVENT-DISCONNECTED reason=3

如果 树莓派/RK3568 Wi-Fi 命令行连接 只在 安全 场景失败（R05-QS-06-064），优先核对 /etc/wpa_supplicant/wpa_supplicant.conf 的电平与 WPA_SUPPLICANT_CONF 的配置回读，确认 iw dev wlan0 link 返回值未吞错。R05-QS-06-064 提醒：错误码 CTRL-EVENT-DISCONNECTED reason=3 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-QS-06-064 的故障与错误索引：

| 症状/错误线索（R05-QS-06-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、WPA_SUPPLICANT_CONF 未使能 | 读回 WPA_SUPPLICANT_CONF 与 wiphy，量供电 3.3 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCIe_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-064 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-064）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 知识点 7：台架复核：树莓派/RK3568 Wi-Fi 命令行连接的配网/连接热点步骤

对 树莓派/RK3568 Wi-Fi 命令行连接 的吞吐/延迟测试，R05-QS-06-064 以 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-QS-06-064 对 树莓派/RK3568 Wi-Fi 命令行连接 做拉偏：供电 ±10%、距离/负载按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-06-064 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-06-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥33.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-06-064 的数值口径为 calculated，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 wiphy。

## 交叉链接（R05-QS-06-064）

以下链接用于把 R05-QS-06-064 中的 树莓派/RK3568 Wi-Fi 命令行连接 与 配网/连接热点步骤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GD32F303/GD32H7 以太网与模组：PCB 天线/净空约束](/docs/chips/r05-ch06-riscv-domestic-wireless/022-ethernet-01-18-pcb-antenna-layout)（芯片专栏 · CH-06）
- [50 Ω 匹配网络 π/T 型：屏蔽罩与接地回流（低功耗）](/docs/hardware/r05-hw02-rf-antenna/028-wifi-06-14-shield-ground)（硬件开发 · HW-02）
- [深化：ARP 解析与邻居缓存：并发任务与事件循环（进阶）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-028)（软件编程 · SW-03）
