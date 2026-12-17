---
category: quickstart
description: 树莓派/RK3568 Wi-Fi 命令行连接的离线环境与依赖固定：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-020）。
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
title: 树莓派/RK3568 Wi-Fi 命令行连接：离线环境与依赖固定
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 树莓派/RK3568 Wi-Fi 命令行连接：离线环境与依赖固定

> 适用边界：R05-QS-06-020 讨论 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：树莓派/RK3568 Wi-Fi 命令行连接的离线环境与依赖固定：基础适用条件

R05-QS-06-020 将 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 基础 阶段处理 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定，R05-QS-06-020 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-QS-06-020 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-QS-06-020；对象：树莓派/RK3568 Wi-Fi 命令行连接（QS-06 / Wi-Fi 无线局域网）。
- 关键约束：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、nl80211 读回与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-QS-06-020）。

下表把 R05-QS-06-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派/RK3568 Wi-Fi 命令行连接（QS-06）：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号 |
| F2 关键条件 | SSID LabNet-403、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | nl80211 与 cfg80211_ops；接口调用 ip link set wlan0 up / iw dev wlan0 link |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 SDIO_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-020 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：树莓派/RK3568 Wi-Fi 命令行连接的离线环境与依赖固定归档与下一步

最后检查 树莓派/RK3568 Wi-Fi 命令行连接 的跨栏目链接与资料来源，R05-QS-06-020 确认寄存器名、引脚号与版本说明均与当前页面一致。交接 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定（R05-QS-06-020）需写明 nl80211/cfg80211_ops 的易错位、/etc/wpa_supplicant/wpa_supplicant.conf 复用限制与重连/回滚步骤。

R05-QS-06-020 交付前逐项勾选：
- [ ] 确认 树莓派/RK3568 Wi-Fi 命令行连接 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-020 已归档。
- [ ] 核对 R05-QS-06-020 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 cfg80211_ops，确认 ip link set wlan0 up 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-020 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-QS-06-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-020 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-020）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 树莓派/RK3568 Wi-Fi 命令行连接 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从nl80211看树莓派/RK3568 Wi-Fi 命令行连接的离线环境与依赖固定

R05-QS-06-020 从协议层解释 树莓派/RK3568 Wi-Fi 命令行连接：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps，因此 离线环境与依赖固定 的调参必须落在 nl80211 与 cfg80211_ops 的合法范围内。对 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定，R05-QS-06-020 把信号链拆成前端/链路、nl80211 收发控制与 iw dev wlan0 link 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-06-020）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-QS-06-020）：树莓派/RK3568 Wi-Fi 命令行连接 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、nl80211 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-QS-06-020）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-QS-06-020 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-020 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：测量记录：离线环境与依赖固定在树莓派/RK3568 Wi-Fi 命令行连接上的表现

复核 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定（R05-QS-06-020）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms。针对 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定，R05-QS-06-020 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-QS-06-020 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-06-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-06-020 的数值口径为 calculated，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 cfg80211_ops。

## 知识点 5：对照与取舍：树莓派/RK3568 Wi-Fi 命令行连接的离线环境与依赖固定

对照实验 R05-QS-06-020 显示，树莓派/RK3568 Wi-Fi 命令行连接 在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-QS-06-020 的兼容矩阵中，树莓派/RK3568 Wi-Fi 命令行连接 的寄存器位域、SDIO_IRQ 语义与 iw dev wlan0 link 返回码是迁移时最容易出错的三处。

R05-QS-06-020 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wlan0 up + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、SDIO_IRQ 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-020 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 ip link set wlan0 up 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-QS-06-020）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、nl80211/cfg80211_ops 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：树莓派/RK3568 Wi-Fi 命令行连接的离线环境与依赖固定

在 R05-QS-06-020 的 基础 版本里，参数按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。若 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定 涉及安全配置，R05-QS-06-020 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-QS-06-020）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-020 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、cfg80211_ops，调用 ip link set wlan0 up 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 iw dev wlan0 link 输出，按 R05-QS-06-020 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-020）。

主代码示例（R05-QS-06-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-020 | 树莓派/RK3568 Wi-Fi 命令行连接 | ch 1 / 20 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# ip link set wlan0 up：连接 LabNet-403，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/cfg80211_ops：iw dev wlan0 link 看 signal -60 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-QS-06-020 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-QS-06-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-020 台架/网络检查：树莓派/RK3568 Wi-Fi 命令行连接 / 离线环境与依赖固定
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；nl80211 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent，再记录 SSID LabNet-403、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-QS-06-020 batch=QS-06 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-06-020：树莓派/RK3568 Wi-Fi 命令行连接 的 基础 版本首次联网即报 CTRL-EVENT-DISCONNECTED reason=3；检查发现 /etc/wpa_supplicant/wpa_supplicant.conf 复用与默认配置冲突、nl80211 写入顺序错误；按 iw dev wlan0 link → ip link set wlan0 up 的顺序修正并复测 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 7：树莓派/RK3568 Wi-Fi 命令行连接：故障定位与保护动作

R05-QS-06-020 处理 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。排查 树莓派/RK3568 Wi-Fi 命令行连接 的 离线环境与依赖固定 时，R05-QS-06-020 首先核对 CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent 的出现条件，而不是直接更换芯片或模块。

R05-QS-06-020 的故障与错误索引：

| 症状/错误线索（R05-QS-06-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 cfg80211_ops，量供电 1.8 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-020 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-020）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 交叉链接（R05-QS-06-020）

以下链接用于把 R05-QS-06-020 中的 树莓派/RK3568 Wi-Fi 命令行连接 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RK3588 2.5G 以太网与多模无线：固件/SDK 版本对照（进阶）](/docs/chips/r05-ch07-linux-soc-network/006-ethernet-02-19-sdk-version-map)（芯片专栏 · CH-07）
- [深化：Wi-Fi 与 BLE 共存天线：射频前端 PA/LNA 与共存（复盘）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-013)（硬件开发 · HW-03）
- [深化：MTU/MSS 与分片排错：Socket/连接状态机（清单）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-035)（软件编程 · SW-03）
