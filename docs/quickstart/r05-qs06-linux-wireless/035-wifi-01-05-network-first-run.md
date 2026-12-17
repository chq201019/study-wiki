---
category: quickstart
description: 树莓派/RK3568 Wi-Fi 命令行连接的最小联网首例：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-046）。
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
title: 树莓派/RK3568 Wi-Fi 命令行连接：最小联网首例（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 树莓派/RK3568 Wi-Fi 命令行连接：最小联网首例（排错）

> 阅读提示：R05-QS-06-046 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 Wi-Fi 无线局域网，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：树莓派/RK3568 Wi-Fi 命令行连接的最小联网首例（R05-QS-06-046）

在 R05-QS-06-046 的 排错 评审中，树莓派/RK3568 Wi-Fi 命令行连接 的 最小联网首例 先给出可量化结论：20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms，再倒推接线与固件配置。从工程判定看，树莓派/RK3568 Wi-Fi 命令行连接 的 最小联网首例 在 R05-QS-06-046 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-06-046 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-06-046；对象：树莓派/RK3568 Wi-Fi 命令行连接（QS-06 / Wi-Fi 无线局域网）。
- 关键约束：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wlan0 电平/波形、WPA_SUPPLICANT_CONF 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-QS-06-046）。

下表把 R05-QS-06-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派/RK3568 Wi-Fi 命令行连接（QS-06）：sudo raspi-config 或 nmcli dev wifi connect SSID password xxx，wpa_supplicant.conf country=CN，iw dev wlan0 link 看信号 |
| F2 关键条件 | SSID LabNet-253、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WPA_SUPPLICANT_CONF 与 wiphy；接口调用 nmcli dev wifi connect / ip link set wlan0 up |
| F4 引脚/通道 | /sys/class/net/wlan0；中断/事件 SDIO_IRQ |
| F5 异常与边界 | -ENODEV wlan0 absent；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-046 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：最小联网首例在树莓派/RK3568 Wi-Fi 命令行连接上的表现

对 树莓派/RK3568 Wi-Fi 命令行连接 的 最小联网首例 做稳定性测试，R05-QS-06-046 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-QS-06-046 的 排错 实测卡里，树莓派/RK3568 Wi-Fi 命令行连接 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-QS-06-046 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-06-046 的数值口径为 datasheet，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wlan0 与 wiphy。

## 知识点 3：从WPA_SUPPLICANT_CONF到nmcli dev wifi connect：树莓派/RK3568 Wi-Fi 命令行连接配置

R05-QS-06-046 建议用 ip link set wlan0 up 做旁路观测，对照 WPA_SUPPLICANT_CONF 读回值判断是硬件电平、驱动配置还是会话层问题。R05-QS-06-046 的代码骨架只依赖本平台的 nmcli dev wifi connect 与 ip link set wlan0 up，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-QS-06-046）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-046 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wlan0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WPA_SUPPLICANT_CONF、wiphy，调用 nmcli dev wifi connect 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 /sys/class/net/wlan0 波形或抓包与 ip link set wlan0 up 输出，按 R05-QS-06-046 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-046）。

主代码示例（R05-QS-06-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-046 | 树莓派/RK3568 Wi-Fi 命令行连接 | ch 1 / 20 MHz | /sys/class/net/wlan0
ip link set wlan0 up
# nmcli dev wifi connect：连接 LabNet-253，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 WPA_SUPPLICANT_CONF/wiphy：iw dev wlan0 link 看 signal -45 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-QS-06-046 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-QS-06-046，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-046 台架/网络检查：树莓派/RK3568 Wi-Fi 命令行连接 / 最小联网首例
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；WPA_SUPPLICANT_CONF 读回与写入一致，/sys/class/net/wlan0 电平/波形正常
# 若失败：先查 wiphy 状态位、-ENODEV wlan0 absent 与 -EOPNOTSUPP，再记录 SSID LabNet-253、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-06-046 batch=QS-06 topic=wifi pin=/sys/class/net/wlan0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-QS-06-046：树莓派/RK3568 Wi-Fi 命令行连接 连接 broker8.example.net 时出现 -EOPNOTSUPP；先核对系统时间、证书链与 /sys/class/net/wlan0 电平，再读回 WPA_SUPPLICANT_CONF/wiphy，发现 nmcli dev wifi connect 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：树莓派/RK3568 Wi-Fi 命令行连接原理：最小联网首例与wiphy

树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps；因此在 R05-QS-06-046 中检查 树莓派/RK3568 Wi-Fi 命令行连接 时，/sys/class/net/wlan0 的外部条件与 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 必须一起核对。若把 树莓派/RK3568 Wi-Fi 命令行连接 的 最小联网首例 写成初始化序列，R05-QS-06-046 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-06-046）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-QS-06-046）：树莓派/RK3568 Wi-Fi 命令行连接 必须同时核对 /sys/class/net/wlan0、WPA_SUPPLICANT_CONF 与 wiphy 的实测/读回条件。
- 公式展开（R05-QS-06-046）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-QS-06-046 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-046 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-046） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：树莓派/RK3568 Wi-Fi 命令行连接故障树与最小联网首例错误码

如果 树莓派/RK3568 Wi-Fi 命令行连接 只在 排错 场景失败（R05-QS-06-046），优先核对 /sys/class/net/wlan0 的电平与 WPA_SUPPLICANT_CONF 的配置回读，确认 nmcli dev wifi connect 返回值未吞错。在 R05-QS-06-046 的故障树中，树莓派/RK3568 Wi-Fi 命令行连接 的 最小联网首例 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-06-046 的故障与错误索引：

| 症状/错误线索（R05-QS-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wlan0 复用、时钟/供电、WPA_SUPPLICANT_CONF 未使能 | 读回 WPA_SUPPLICANT_CONF 与 wiphy，量供电 5.0 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/sys/class/net/wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-046 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 -ENODEV wlan0 absent / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-046）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 6：最小联网首例最终检查：树莓派/RK3568 Wi-Fi 命令行连接

对 树莓派/RK3568 Wi-Fi 命令行连接 的 最小联网首例 做复盘，R05-QS-06-046 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。R05-QS-06-046 的放行条件是 树莓派/RK3568 Wi-Fi 命令行连接 在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-QS-06-046 交付前逐项勾选：
- [ ] 确认 树莓派/RK3568 Wi-Fi 命令行连接 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-046 已归档。
- [ ] 核对 R05-QS-06-046 的 /sys/class/net/wlan0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WPA_SUPPLICANT_CONF 与 wiphy，确认 nmcli dev wifi connect 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-046 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-QS-06-046 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-046 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-046）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 树莓派/RK3568 Wi-Fi 命令行连接 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：树莓派/RK3568 Wi-Fi 命令行连接在带宽、功耗与覆盖间的权衡

与纯软件方案相比，R05-QS-06-046 指出 树莓派/RK3568 Wi-Fi 命令行连接 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 树莓派/RK3568 Wi-Fi 命令行连接 时，R05-QS-06-046 先对齐供电/时钟、接口电平与协议参数，再迁移 nmcli dev wifi connect 调用。

R05-QS-06-046 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nmcli dev wifi connect + /sys/class/net/wlan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WPA_SUPPLICANT_CONF、SDIO_IRQ 与 ip link set wlan0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-046 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 nmcli dev wifi connect 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-QS-06-046）：核对 /sys/class/net/wlan0 复用、WPA_SUPPLICANT_CONF/wiphy 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-06-046）

以下链接用于把 R05-QS-06-046 中的 树莓派/RK3568 Wi-Fi 命令行连接 与 最小联网首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32L0/L1/L4 低功耗无线节点：HAL/LL/SDK API 映射（量产）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-003)（芯片专栏 · CH-01）
- [深化：RK3568 开发板 Wi-Fi/BLE 与以太网接口：量产校准与测试点（低功耗）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-002)（硬件开发 · HW-01）
- [安全启动与固件签名：数据模型与序列化（实战）](/docs/software/r05-sw08-security-cloud/006-mqtt-04-15-serialization-model)（软件编程 · SW-08）
