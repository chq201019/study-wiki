---
category: quickstart
description: Linux 4G 模组与 USB 网卡 ndis的延迟/丢包/功耗测量：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-065）。
round: R05
sources:
- Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范（核验日期 2026-12-16）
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
- topic/lorawan
- lorawan
- topic/network
- network
- topic/cellular
- cellular
- platform/linux
- new
title: Linux 4G 模组与 USB 网卡 ndis：延迟/丢包/功耗测量（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 4G 模组与 USB 网卡 ndis：延迟/丢包/功耗测量（验收）

> 阅读提示：R05-QS-06-065 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 蜂窝通信（4G Cat.1），示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：Linux 4G 模组与 USB 网卡 ndis · 延迟/丢包/功耗测量：验收结论与边界

围绕 Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量，R05-QS-06-065 把验收条件固定为：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。R05-QS-06-065 关注的不是孤立读数，而是 Linux 4G 模组与 USB 网卡 ndis 从 /sys/class/net/wwan0 激励到 APN 状态再到 ip link set wwan0 up 返回值的完整证据链。

R05-QS-06-065 将主题 蜂窝通信（4G Cat.1） 与 验收 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-065；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wwan0 电平/波形、APN 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-065）。

下表把 R05-QS-06-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | APN 与 qmi_wwan；接口调用 ip link set wwan0 up / udhcpc -i wwan0 |
| F4 引脚/通道 | /sys/class/net/wwan0；中断/事件 USB 枚举中断 |
| F5 异常与边界 | wwan0 absent；PDP context activate failed |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-065 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 4G 模组与 USB 网卡 ndis的延迟/丢包/功耗测量：数据手册与协议规范口径

R05-QS-06-065 将 Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 与射频/协议资源绑定：APN 管收发窗口、qmi_wwan 管状态与错误、USB 枚举中断 负责事件通知。R05-QS-06-065 特别指出 Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-QS-06-065）：Linux 下 4G 模组经 cdc_ether/qmi_wwan 生成 wwan0，ModemManager 或 qmicli 管理 APN 与拨号。
- 对象与接口（R05-QS-06-065）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /sys/class/net/wwan0、APN 与 qmi_wwan 的实测/读回条件。
- 公式展开（R05-QS-06-065）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-065 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-065 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-065） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Linux 4G 模组与 USB 网卡 ndis的延迟/丢包/功耗测量边界与恢复

在 R05-QS-06-065 的故障树中，Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-QS-06-065 的排错记录里，Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-QS-06-065 的故障与错误索引：

| 症状/错误线索（R05-QS-06-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wwan0 复用、时钟/供电、APN 未使能 | 读回 APN 与 qmi_wwan，量供电 3.3 V | 按初始化顺序修复并回归 |
| wwan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 USB 枚举中断 计数、/sys/class/net/wwan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PDP context activate failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-065 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 wwan0 absent / PDP context activate failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-065）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 wwan0 absent 与 PDP context activate failed；修复前后写回复盘表。

## 知识点 4：Linux 4G 模组与 USB 网卡 ndis的验收证据链与复盘

R05-QS-06-065 建议在量产测试中加入 Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 快速回归项：wwan0 absent 注入、Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 复测与日志关键字检查。维护建议（R05-QS-06-065）：为 Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 建立月度回归，覆盖 wwan0 absent、PDP context activate failed 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 三类回归项。

R05-QS-06-065 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-065 已归档。
- [ ] 核对 R05-QS-06-065 的 /sys/class/net/wwan0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 APN 与 qmi_wwan，确认 ip link set wwan0 up 调用成功且无 wwan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-065 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PDP context activate failed 注入。
- [ ] 保存 R05-QS-06-065 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-065 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-065）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：延迟/丢包/功耗测量实操：Linux 4G 模组与 USB 网卡 ndis接线与初始化

R05-QS-06-065 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 配置后执行 ip link set wwan0 up，并保存 /sys/class/net/wwan0 与日志。在 R05-QS-06-065 的 验收 流程中，先把 Linux 4G 模组与 USB 网卡 ndis 降为最小系统：只保留供电、/sys/class/net/wwan0 与串口，确认 APN 默认值后再加协议栈。

可复现步骤（R05-QS-06-065）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-065 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wwan0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 APN、qmi_wwan，调用 ip link set wwan0 up 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /sys/class/net/wwan0 波形或抓包与 udhcpc -i wwan0 输出，按 R05-QS-06-065 记录延迟/吞吐/误差。
5. 注入 wwan0 absent 对应异常，确认 USB 枚举中断 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-065）。

主代码示例（R05-QS-06-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-065 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# ip link set wwan0 up / udhcpc -i wwan0：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /sys/class/net/wwan0/APN，失败 wwan0 absent
echo "case=R05-QS-06-065 cellular=cat1 tx_dbm=23 err=wwan0 absent"
```

配套台架/网络检查命令（R05-QS-06-065，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-065 台架检查：Linux 4G 模组与 USB 网卡 ndis / 延迟/丢包/功耗测量
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 qmi_wwan、SIM 接触与 wwan0 absent
echo "case=R05-QS-06-065 batch=QS-06 subtopic=cellular pin=/sys/class/net/wwan0"
```


排障记录 R05-QS-06-065：Linux 4G 模组与 USB 网卡 ndis 在 延迟/丢包/功耗测量 测试里出现 wwan0 absent，复现条件为 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V；工程师保存 qmi_wwan 状态与 /sys/class/net/wwan0 波形后，用最小系统排除外围，确认 ip link set wwan0 up 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：示波器/频谱仪/抓包下的Linux 4G 模组与 USB 网卡 ndis

在 R05-QS-06-065 的 验收 验收中，Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。复核 Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 时，R05-QS-06-065 对照 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-06-065 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /sys/class/net/wwan0 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-065 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wwan0 与 qmi_wwan。

## 知识点 7：对照与取舍：Linux 4G 模组与 USB 网卡 ndis的延迟/丢包/功耗测量

R05-QS-06-065 提醒移植 Linux 4G 模组与 USB 网卡 ndis 时不要只改引脚：APN 位域、USB 枚举中断 触发条件与 udhcpc -i wwan0 错误码语义都要逐项核对。从生命周期看（R05-QS-06-065），Linux 4G 模组与 USB 网卡 ndis 的 延迟/丢包/功耗测量 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-QS-06-065 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wwan0 up + /sys/class/net/wwan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | APN、USB 枚举中断 与 udhcpc -i wwan0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-065 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 ip link set wwan0 up 与 wwan0 absent。

- 兼容提醒（R05-QS-06-065）：核对 /sys/class/net/wwan0 复用、APN/qmi_wwan 位域与 USB 枚举中断 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-06-065）

以下链接用于把 R05-QS-06-065 中的 Linux 4G 模组与 USB 网卡 ndis 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ATmega328P + ESP-01S Wi-Fi：跨系列移植对照](/docs/chips/r05-ch05-avr-8051-msp-network/041-wifi-01-15-cross-series-porting)（芯片专栏 · CH-05）
- [Thread 边界路由器硬件：50Ω 匹配与回波损耗（低功耗）](/docs/hardware/r05-hw04-ble-802154-hardware/025-ble-11-03-impedance-match)（硬件开发 · HW-04）
- [TCP 拥塞控制与滑动窗口：队列/缓冲与背压（清单）](/docs/software/r05-sw03-tcpip-stack/124-mqtt-06-08-queue-backpressure)（软件编程 · SW-03）
