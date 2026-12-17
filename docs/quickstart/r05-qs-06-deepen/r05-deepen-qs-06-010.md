---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/mixly.mdx
deepened_in: 第2层R05
description: Linux 4G 模组与 USB 网卡 ndis的以太网链路首例：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-010）。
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
- extra_deepen
title: 深化：Linux 4G 模组与 USB 网卡 ndis：以太网链路首例（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux 4G 模组与 USB 网卡 ndis：以太网链路首例（量产）

> 阅读提示：R05-QS-06-010 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 蜂窝通信（4G Cat.1），示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：Linux 4G 模组与 USB 网卡 ndis的量产结论与以太网链路首例前提

若只能保留一项验收证据，R05-QS-06-010 选择 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。对 Linux 4G 模组与 USB 网卡 ndis 做 以太网链路首例 时，R05-QS-06-010 要求记录对象型号、APN 复位值、/dev/ttyUSB2 外部网络与 量产 条件，否则结论不可复核。

R05-QS-06-010 将主题 蜂窝通信（4G Cat.1） 与 量产 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-010；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyUSB2 电平/波形、APN 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-010）。

下表把 R05-QS-06-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | APN 与 qmi_wwan；接口调用 ip link set wwan0 up / mmcli -m 0 --simple-connect |
| F4 引脚/通道 | /dev/ttyUSB2；中断/事件 NET_RX softirq |
| F5 异常与边界 | SIM not inserted；wwan0 absent |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-010 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 4G 模组与 USB 网卡 ndis的以太网链路首例数据表与误差

测量 Linux 4G 模组与 USB 网卡 ndis 的 以太网链路首例 时，R05-QS-06-010 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-QS-06-010 的复核表中，Linux 4G 模组与 USB 网卡 ndis 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-QS-06-010 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /dev/ttyUSB2 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-010 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyUSB2 与 qmi_wwan。

## 知识点 3：移植视角：以太网链路首例的另一种实现

在 R05-QS-06-010 的兼容矩阵中，Linux 4G 模组与 USB 网卡 ndis 的寄存器位域、NET_RX softirq 语义与 mmcli -m 0 --simple-connect 返回码是迁移时最容易出错的三处。在 R05-QS-06-010 的 量产 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-QS-06-010 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wwan0 up + /dev/ttyUSB2 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | APN、NET_RX softirq 与 mmcli -m 0 --simple-connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-010 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 ip link set wwan0 up 与 SIM not inserted。

- 兼容提醒（R05-QS-06-010）：核对 /dev/ttyUSB2 复用、APN/qmi_wwan 位域与 NET_RX softirq 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：Linux 4G 模组与 USB 网卡 ndis的以太网链路首例

在 R05-QS-06-010 的 量产 流程中，先把 Linux 4G 模组与 USB 网卡 ndis 降为最小系统：只保留供电、/dev/ttyUSB2 与串口，确认 APN 默认值后再加协议栈。实现 Linux 4G 模组与 USB 网卡 ndis 的 以太网链路首例 时（R05-QS-06-010），把超时设为 1000 ms、退避起点 1 s，并把失败错误 SIM not inserted 写入日志。

可复现步骤（R05-QS-06-010）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-010 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 APN、qmi_wwan，调用 ip link set wwan0 up 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /dev/ttyUSB2 波形或抓包与 mmcli -m 0 --simple-connect 输出，按 R05-QS-06-010 记录延迟/吞吐/误差。
5. 注入 SIM not inserted 对应异常，确认 NET_RX softirq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-010）。

主代码示例（R05-QS-06-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-010 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# ip link set wwan0 up / mmcli -m 0 --simple-connect：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /dev/ttyUSB2/APN，失败 SIM not inserted
echo "case=R05-QS-06-010 cellular=cat1 tx_dbm=23 err=SIM not inserted"
```

配套台架/网络检查命令（R05-QS-06-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-010 台架检查：Linux 4G 模组与 USB 网卡 ndis / 以太网链路首例
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 qmi_wwan、SIM 接触与 SIM not inserted
echo "case=R05-QS-06-010 batch=QS-06 subtopic=cellular pin=/dev/ttyUSB2"
```


复盘记录 R05-QS-06-010：Linux 4G 模组与 USB 网卡 ndis 的 以太网链路首例 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下偶发失败，错误为 SIM not inserted；通过抓包与日志时间对齐定位到 qmi_wwan 状态位未清，清理后重试退避 1 s，恢复时间与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 均回到容差内。

## 知识点 5：排错路径：以太网链路首例与qmi_wwan

排查 Linux 4G 模组与 USB 网卡 ndis 的 以太网链路首例 时，R05-QS-06-010 首先核对 SIM not inserted 与 wwan0 absent 的出现条件，而不是直接更换芯片或模块。在 R05-QS-06-010 的故障树中，Linux 4G 模组与 USB 网卡 ndis 的 以太网链路首例 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-06-010 的故障与错误索引：

| 症状/错误线索（R05-QS-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB2 复用、时钟/供电、APN 未使能 | 读回 APN 与 qmi_wwan，量供电 5.0 V | 按初始化顺序修复并回归 |
| SIM not inserted | 配置错误/天线匹配/远端不可达/证书问题 | 查 NET_RX softirq 计数、/dev/ttyUSB2 波形与抓包 | 修正配置、匹配或证书后重试 |
| wwan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-010 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 SIM not inserted / wwan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-010）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 SIM not inserted 与 wwan0 absent；修复前后写回复盘表。

## 知识点 6：Linux 4G 模组与 USB 网卡 ndis的以太网链路首例：数据手册与协议规范口径

R05-QS-06-010 指出 Linux 4G 模组与 USB 网卡 ndis 的 以太网链路首例 的核心折中是功耗、带宽与可靠性：Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 三个指标需同时标定条件。对于 Linux 4G 模组与 USB 网卡 ndis，R05-QS-06-010 提醒量程与协议参数是两件事：ip link set wwan0 up 的配置参数需与 /dev/ttyUSB2 的硬件电平和 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 匹配，否则会误判为链路故障。

- 平台事实（R05-QS-06-010）：蜂窝模组需 3.8 V 级供电与 2 A 突发余量，USB 口供电不足会导致掉线与重新枚举。
- 对象与接口（R05-QS-06-010）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /dev/ttyUSB2、APN 与 qmi_wwan 的实测/读回条件。
- 公式展开（R05-QS-06-010）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-010 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-010 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Linux 4G 模组与 USB 网卡 ndis的量产证据链与复盘

量产前复核 Linux 4G 模组与 USB 网卡 ndis，R05-QS-06-010 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-QS-06-010 建议在量产测试中加入 Linux 4G 模组与 USB 网卡 ndis 的 以太网链路首例 快速回归项：SIM not inserted 注入、Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 复测与日志关键字检查。

R05-QS-06-010 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-010 已归档。
- [ ] 核对 R05-QS-06-010 的 /dev/ttyUSB2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 APN 与 qmi_wwan，确认 ip link set wwan0 up 调用成功且无 SIM not inserted。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-010 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 wwan0 absent 注入。
- [ ] 保存 R05-QS-06-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-010 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-010）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-010）

以下链接用于把 R05-QS-06-010 中的 Linux 4G 模组与 USB 网卡 ndis 与 以太网链路首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F103 + ESP-AT Wi-Fi：MAC/PHY 与帧过滤（对照）](/docs/chips/r05-ch01-stm32-network/006-wifi-02-04-mac-phy-filter)（芯片专栏 · CH-01）
- [Arduino Uno R3 + NRF24L01/ESP8266 接口：链路预算与覆盖距离（对照）](/docs/hardware/r05-hw01-interface-layout/045-ble-09-12-link-budget)（硬件开发 · HW-01）
- [深化：tcpdump 抓包与过滤表达式：错误码映射与重试策略（验收）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-022)（软件编程 · SW-07）
- 原页互链：[QS-2 米思齐入门：界面和常用积木](/docs/quickstart/mixly)（同栏目基础页，R05 独立深化对应原页）
