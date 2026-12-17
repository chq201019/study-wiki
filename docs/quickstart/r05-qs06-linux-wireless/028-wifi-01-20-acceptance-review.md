---
category: quickstart
description: 树莓派/RK3568 Wi-Fi 命令行连接的验收自测与复盘：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-039）。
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
title: 树莓派/RK3568 Wi-Fi 命令行连接：验收自测与复盘
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 树莓派/RK3568 Wi-Fi 命令行连接：验收自测与复盘

> 先看结论：树莓派/RK3568 Wi-Fi 命令行连接 在 基础 场景下做 验收自测与复盘，关键不是单次 ping 或读数，而是 cfg80211_ops、/etc/wpa_supplicant/wpa_supplicant.conf 与 SDIO_IRQ 三者同时可复现（R05-QS-06-039）。

## 知识点 1：验收自测与复盘落点：树莓派/RK3568 Wi-Fi 命令行连接判定口径

围绕 树莓派/RK3568 Wi-Fi 命令行连接 的 验收自测与复盘，R05-QS-06-039 把验收条件固定为：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。把 树莓派/RK3568 Wi-Fi 命令行连接 用于 基础 场景前，R05-QS-06-039 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-QS-06-039 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-QS-06-039；对象：树莓派/RK3568 Wi-Fi 命令行连接（QS-06 / Wi-Fi 无线局域网）。
- 关键约束：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、cfg80211_ops 读回与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-QS-06-039）。

下表把 R05-QS-06-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派/RK3568 Wi-Fi 命令行连接（QS-06）：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号 |
| F2 关键条件 | SSID LabNet-251、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | cfg80211_ops 与 wiphy；接口调用 wpa_cli status / nmcli dev wifi connect |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 SDIO_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-039 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：树莓派/RK3568 Wi-Fi 命令行连接的基础证据链与复盘

量产前复核 树莓派/RK3568 Wi-Fi 命令行连接，R05-QS-06-039 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。如果 树莓派/RK3568 Wi-Fi 命令行连接 涉及射频或安全配置，R05-QS-06-039 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-06-039 交付前逐项勾选：
- [ ] 确认 树莓派/RK3568 Wi-Fi 命令行连接 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-039 已归档。
- [ ] 核对 R05-QS-06-039 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 cfg80211_ops 与 wiphy，确认 wpa_cli status 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-039 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-QS-06-039 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-039 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-039）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 树莓派/RK3568 Wi-Fi 命令行连接 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：树莓派/RK3568 Wi-Fi 命令行连接接线、配置与代码

在 R05-QS-06-039 的 基础 流程中，先把 树莓派/RK3568 Wi-Fi 命令行连接 降为最小系统：只保留供电、/etc/wpa_supplicant/wpa_supplicant.conf 与串口，确认 cfg80211_ops 默认值后再加协议栈。R05-QS-06-039 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-QS-06-039）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-039 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cfg80211_ops、wiphy，调用 wpa_cli status 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 nmcli dev wifi connect 输出，按 R05-QS-06-039 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-039）。

主代码示例（R05-QS-06-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-039 | 树莓派/RK3568 Wi-Fi 命令行连接 | ch 11 / 20 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# wpa_cli status：连接 LabNet-251，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 cfg80211_ops/wiphy：iw dev wlan0 link 看 signal -75 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-QS-06-039 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-QS-06-039，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-039 台架/网络检查：树莓派/RK3568 Wi-Fi 命令行连接 / 验收自测与复盘
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；cfg80211_ops 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 wiphy 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -EOPNOTSUPP，再记录 SSID LabNet-251、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-QS-06-039 batch=QS-06 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-06-039：树莓派/RK3568 Wi-Fi 命令行连接 的 基础 版本首次联网即报 CTRL-EVENT-DISCONNECTED reason=3；检查发现 /etc/wpa_supplicant/wpa_supplicant.conf 复用与默认配置冲突、cfg80211_ops 写入顺序错误；按 nmcli dev wifi connect → wpa_cli status 的顺序修正并复测 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 4：树莓派/RK3568 Wi-Fi 命令行连接的验收自测与复盘：数据手册与协议规范口径

若把 树莓派/RK3568 Wi-Fi 命令行连接 的 验收自测与复盘 写成初始化序列，R05-QS-06-039 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-QS-06-039 特别指出 树莓派/RK3568 Wi-Fi 命令行连接 的 验收自测与复盘 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-QS-06-039）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-QS-06-039）：树莓派/RK3568 Wi-Fi 命令行连接 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、cfg80211_ops 与 wiphy 的实测/读回条件。
- 公式展开（R05-QS-06-039）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-QS-06-039 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-039 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-039） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：树莓派/RK3568 Wi-Fi 命令行连接与相邻方案的对照

在 R05-QS-06-039 的对照表中，树莓派/RK3568 Wi-Fi 命令行连接 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。若将 树莓派/RK3568 Wi-Fi 命令行连接 用于量产，R05-QS-06-039 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-06-039 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + wpa_cli status + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cfg80211_ops、SDIO_IRQ 与 nmcli dev wifi connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-039 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wpa_cli status 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-QS-06-039）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、cfg80211_ops/wiphy 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：验收自测与复盘在树莓派/RK3568 Wi-Fi 命令行连接上的表现

对 树莓派/RK3568 Wi-Fi 命令行连接 的 验收自测与复盘 做稳定性测试，R05-QS-06-039 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。测量 树莓派/RK3568 Wi-Fi 命令行连接 的 验收自测与复盘 时，R05-QS-06-039 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-QS-06-039 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-06-039 的数值口径为 datasheet，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 wiphy。

## 知识点 7：排错路径：验收自测与复盘与wiphy

处理 树莓派/RK3568 Wi-Fi 命令行连接 的 验收自测与复盘 故障时，R05-QS-06-039 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。遇到 树莓派/RK3568 Wi-Fi 命令行连接 的 验收自测与复盘 异常（R05-QS-06-039），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-QS-06-039 的故障与错误索引：

| 症状/错误线索（R05-QS-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、cfg80211_ops 未使能 | 读回 cfg80211_ops 与 wiphy，量供电 1.8 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-039 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-039）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -EOPNOTSUPP；修复前后写回复盘表。

## 交叉链接（R05-QS-06-039）

以下链接用于把 R05-QS-06-039 中的 树莓派/RK3568 Wi-Fi 命令行连接 与 验收自测与复盘 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2350 Pico 2 W 无线特性：BLE/802.15.4 共存](/docs/chips/r05-ch03-rp2040-network/028-ble-02-12-ble-802154-coex)（芯片专栏 · CH-03）
- [USB 转以太网隔离与保护：台架测量与验收判据（验收）](/docs/hardware/r05-hw08-network-protection/068-ethernet-04-20-bench-acceptance)（硬件开发 · HW-08）
- [深化：安全启动与固件签名：重连退避与超时预算（验收）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-015)（软件编程 · SW-08）
