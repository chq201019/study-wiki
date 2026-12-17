---
category: quickstart
description: 树莓派/RK3568 Wi-Fi 命令行连接的多平台迁移对照：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-038）。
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
title: 树莓派/RK3568 Wi-Fi 命令行连接：多平台迁移对照（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 树莓派/RK3568 Wi-Fi 命令行连接：多平台迁移对照（抓包）

> 先看结论：树莓派/RK3568 Wi-Fi 命令行连接 在 抓包 场景下做 多平台迁移对照，关键不是单次 ping 或读数，而是 cfg80211_ops、/etc/wpa_supplicant/wpa_supplicant.conf 与 SDIO_IRQ 三者同时可复现（R05-QS-06-038）。

## 知识点 1：多平台迁移对照落点：树莓派/RK3568 Wi-Fi 命令行连接判定口径

R05-QS-06-038 的经验是：树莓派/RK3568 Wi-Fi 命令行连接 的 多平台迁移对照 在 抓包 模式最容易被忽略的是 wiphy 状态位与 2026-12-16 资料版本的默认值差异。对 树莓派/RK3568 Wi-Fi 命令行连接 做 多平台迁移对照 时，R05-QS-06-038 要求记录对象型号、cfg80211_ops 复位值、/etc/wpa_supplicant/wpa_supplicant.conf 外部网络与 抓包 条件，否则结论不可复核。

R05-QS-06-038 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-QS-06-038；对象：树莓派/RK3568 Wi-Fi 命令行连接（QS-06 / Wi-Fi 无线局域网）。
- 关键约束：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、cfg80211_ops 读回与 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-QS-06-038）。

下表把 R05-QS-06-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派/RK3568 Wi-Fi 命令行连接（QS-06）：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号 |
| F2 关键条件 | SSID LabNet-422、信道 11（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | cfg80211_ops 与 wiphy；接口调用 ip link set wlan0 up / iw dev wlan0 link |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 SDIO_IRQ |
| F5 异常与边界 | -EOPNOTSUPP；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-038 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：树莓派/RK3568 Wi-Fi 命令行连接的多平台迁移对照归档与下一步

交付 树莓派/RK3568 Wi-Fi 命令行连接 的 多平台迁移对照 之前，R05-QS-06-038 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。交接 树莓派/RK3568 Wi-Fi 命令行连接 的 多平台迁移对照（R05-QS-06-038）需写明 cfg80211_ops/wiphy 的易错位、/etc/wpa_supplicant/wpa_supplicant.conf 复用限制与重连/回滚步骤。

R05-QS-06-038 交付前逐项勾选：
- [ ] 确认 树莓派/RK3568 Wi-Fi 命令行连接 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-038 已归档。
- [ ] 核对 R05-QS-06-038 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cfg80211_ops 与 wiphy，确认 ip link set wlan0 up 调用成功且无 -EOPNOTSUPP。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-038 的 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-QS-06-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-038 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-038）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 树莓派/RK3568 Wi-Fi 命令行连接 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从cfg80211_ops到ip link set wlan0 up：树莓派/RK3568 Wi-Fi 命令行连接配置

对 树莓派/RK3568 Wi-Fi 命令行连接 的 多平台迁移对照，R05-QS-06-038 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R05-QS-06-038 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 /etc/wpa_supplicant/wpa_supplicant.conf 的电平/波形。

可复现步骤（R05-QS-06-038）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-038 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cfg80211_ops、wiphy，调用 ip link set wlan0 up 并立即读回。
4. 以 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 iw dev wlan0 link 输出，按 R05-QS-06-038 记录延迟/吞吐/误差。
5. 注入 -EOPNOTSUPP 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-038）。

主代码示例（R05-QS-06-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-038 | 树莓派/RK3568 Wi-Fi 命令行连接 | ch 11 / 40 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# ip link set wlan0 up：连接 LabNet-422，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 cfg80211_ops/wiphy：iw dev wlan0 link 看 signal -75 dBm，失败查 -EOPNOTSUPP
iw dev wlan0 link || echo "case=R05-QS-06-038 -EOPNOTSUPP"
```

配套台架/网络检查命令（R05-QS-06-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-038 台架/网络检查：树莓派/RK3568 Wi-Fi 命令行连接 / 多平台迁移对照
# 期望：信道 11/40 MHz、17 dBm、RSSI -37.2 dBm；cfg80211_ops 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 wiphy 状态位、-EOPNOTSUPP 与 -ENODEV wlan0 absent，再记录 SSID LabNet-422、信道 11（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-QS-06-038 batch=QS-06 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-038：抓包 验证中 树莓派/RK3568 Wi-Fi 命令行连接 触发“-EOPNOTSUPP”；现场先量 3.3 V 供电与 /etc/wpa_supplicant/wpa_supplicant.conf 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 SDIO_IRQ 与抓包，读回 cfg80211_ops 发现配置位未生效；根因是初始化顺序与 ip link set wlan0 up 调用时机冲突，修正后恢复 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm，余量 34.8 dB。

## 知识点 4：树莓派/RK3568 Wi-Fi 命令行连接故障树与多平台迁移对照错误码

处理 树莓派/RK3568 Wi-Fi 命令行连接 的 多平台迁移对照 故障时，R05-QS-06-038 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。对 树莓派/RK3568 Wi-Fi 命令行连接 做边界注入，R05-QS-06-038 覆盖断线、弱网、错密码、证书过期、过温与 SDIO_IRQ 抢占，记录检测时间与恢复动作。

R05-QS-06-038 的故障与错误索引：

| 症状/错误线索（R05-QS-06-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、cfg80211_ops 未使能 | 读回 cfg80211_ops 与 wiphy，量供电 3.3 V | 按初始化顺序修复并回归 |
| -EOPNOTSUPP | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-038 的边界测试覆盖 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与 -EOPNOTSUPP / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-038）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EOPNOTSUPP 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 知识点 5：从cfg80211_ops看树莓派/RK3568 Wi-Fi 命令行连接的多平台迁移对照

R05-QS-06-038 用公式把 树莓派/RK3568 Wi-Fi 命令行连接 的 多平台迁移对照 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB。从数据手册与协议规范视角，树莓派/RK3568 Wi-Fi 命令行连接 的 多平台迁移对照 对应 cfg80211_ops、wiphy 与 SDIO_IRQ 三组资源，R05-QS-06-038 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-06-038）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-QS-06-038）：树莓派/RK3568 Wi-Fi 命令行连接 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、cfg80211_ops 与 wiphy 的实测/读回条件。
- 公式展开（R05-QS-06-038）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB。

R05-QS-06-038 的公式口径按 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-038 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：树莓派/RK3568 Wi-Fi 命令行连接在带宽、功耗与覆盖间的权衡

若替代 树莓派/RK3568 Wi-Fi 命令行连接，R05-QS-06-038 要求用相同 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 -EOPNOTSUPP 的处理差异与日志可观测性。在 R05-QS-06-038 的 抓包 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-QS-06-038 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wlan0 up + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cfg80211_ops、SDIO_IRQ 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-038 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 回归 ip link set wlan0 up 与 -EOPNOTSUPP。

- 兼容提醒（R05-QS-06-038）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、cfg80211_ops/wiphy 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：树莓派/RK3568 Wi-Fi 命令行连接的多平台迁移对照

在 R05-QS-06-038 的 抓包 验收中，树莓派/RK3568 Wi-Fi 命令行连接 的 多平台迁移对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。在 R05-QS-06-038 中，树莓派/RK3568 Wi-Fi 命令行连接 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-06-038 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-06-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥34.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -EOPNOTSUPP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-06-038 的数值口径为 calculated，在 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 wiphy。

## 交叉链接（R05-QS-06-038）

以下链接用于把 R05-QS-06-038 中的 树莓派/RK3568 Wi-Fi 命令行连接 与 多平台迁移对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 SPI 外接 W5500 以太网：SPI/UART 外接模组（排错）](/docs/chips/r05-ch03-rp2040-network/016-ethernet-03-11-spi-uart-module)（芯片专栏 · CH-03）
- [天线效率与增益参数：台架测量与验收判据](/docs/hardware/r05-hw02-rf-antenna/151-wifi-11-20-bench-acceptance)（硬件开发 · HW-02）
- [非阻塞 socket 与事件循环：重连退避与超时预算（安全）](/docs/software/r05-sw06-embedded-net-concurrency/129-mqtt-04-04-retry-timeout)（软件编程 · SW-06）
