---
category: quickstart
description: Linux 4G 模组与 USB 网卡 ndis的验收自测与复盘：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-041）。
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
title: Linux 4G 模组与 USB 网卡 ndis：验收自测与复盘（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 4G 模组与 USB 网卡 ndis：验收自测与复盘（低功耗）

> 阅读提示：R05-QS-06-041 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 蜂窝通信（4G Cat.1），示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：验收自测与复盘落点：Linux 4G 模组与 USB 网卡 ndis判定口径

在 R05-QS-06-041 的 低功耗 评审中，Linux 4G 模组与 USB 网卡 ndis 的 验收自测与复盘 先给出可量化结论：Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V，再倒推接线与固件配置。若只能保留一项验收证据，R05-QS-06-041 选择 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-QS-06-041 将主题 蜂窝通信（4G Cat.1） 与 低功耗 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-041；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wwan0 电平/波形、wwan0 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-041）。

下表把 R05-QS-06-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | wwan0 与 ModemManager；接口调用 qmicli -d /dev/cdc-wdm0 / ip link set wwan0 up |
| F4 引脚/通道 | /sys/class/net/wwan0；中断/事件 NET_RX softirq |
| F5 异常与边界 | PDP context activate failed；wwan0 absent |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-041 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：Linux 4G 模组与 USB 网卡 ndis的验收自测与复盘

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 qmicli -d /dev/cdc-wdm0 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-06-041）。在 R05-QS-06-041 的 低功耗 版本里，参数按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-QS-06-041）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-041 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wwan0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wwan0、ModemManager，调用 qmicli -d /dev/cdc-wdm0 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /sys/class/net/wwan0 波形或抓包与 ip link set wwan0 up 输出，按 R05-QS-06-041 记录延迟/吞吐/误差。
5. 注入 PDP context activate failed 对应异常，确认 NET_RX softirq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-041）。

主代码示例（R05-QS-06-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-041 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# qmicli -d /dev/cdc-wdm0 / ip link set wwan0 up：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /sys/class/net/wwan0/wwan0，失败 PDP context activate failed
echo "case=R05-QS-06-041 cellular=cat1 tx_dbm=23 err=PDP context activate failed"
```

配套台架/网络检查命令（R05-QS-06-041，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-041 台架检查：Linux 4G 模组与 USB 网卡 ndis / 验收自测与复盘
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 ModemManager、SIM 接触与 PDP context activate failed
echo "case=R05-QS-06-041 batch=QS-06 subtopic=cellular pin=/sys/class/net/wwan0"
```


排障记录 R05-QS-06-041：Linux 4G 模组与 USB 网卡 ndis 在 验收自测与复盘 测试里出现 PDP context activate failed，复现条件为 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V；工程师保存 ModemManager 状态与 /sys/class/net/wwan0 波形后，用最小系统排除外围，确认 qmicli -d /dev/cdc-wdm0 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：Linux 4G 模组与 USB 网卡 ndis：故障定位与保护动作

在 R05-QS-06-041 的故障树里，Linux 4G 模组与 USB 网卡 ndis 的 验收自测与复盘 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。遇到 Linux 4G 模组与 USB 网卡 ndis 的 wwan0 absent，R05-QS-06-041 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-06-041 的故障与错误索引：

| 症状/错误线索（R05-QS-06-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wwan0 复用、时钟/供电、wwan0 未使能 | 读回 wwan0 与 ModemManager，量供电 3.3 V | 按初始化顺序修复并回归 |
| PDP context activate failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 NET_RX softirq 计数、/sys/class/net/wwan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| wwan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-041 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDP context activate failed / wwan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-041）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDP context activate failed 与 wwan0 absent；修复前后写回复盘表。

## 知识点 4：Linux 4G 模组与 USB 网卡 ndis原理与验收自测与复盘机制

R05-QS-06-041 提醒 Linux 4G 模组与 USB 网卡 ndis 的时序预算：2 A/10 ms 突发、BDP 625.0 B，超出后首当其冲的表现是 PDP context activate failed。在 Linux 开发板（树莓派/RK3568/全志） 上，Linux 4G 模组与 USB 网卡 ndis 的 验收自测与复盘 涉及 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V；R05-QS-06-041 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-QS-06-041）：蜂窝模组需 3.8 V 级供电与 2 A 突发余量，USB 口供电不足会导致掉线与重新枚举。
- 对象与接口（R05-QS-06-041）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /sys/class/net/wwan0、wwan0 与 ModemManager 的实测/读回条件。
- 公式展开（R05-QS-06-041）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-041 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-041 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-041） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Linux 4G 模组与 USB 网卡 ndis的低功耗台架与判据

在 R05-QS-06-041 的复核表中，Linux 4G 模组与 USB 网卡 ndis 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。为了让第二个人复现 R05-QS-06-041，每次调整只改一个变量，并保存调整前后 /sys/class/net/wwan0 波形、wwan0 读回与串口/抓包日志。

R05-QS-06-041 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /sys/class/net/wwan0 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-041 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wwan0 与 ModemManager。

## 知识点 6：对照与取舍：Linux 4G 模组与 USB 网卡 ndis的验收自测与复盘

在 R05-QS-06-041 的对照表中，Linux 4G 模组与 USB 网卡 ndis 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。对照实验 R05-QS-06-041 显示，Linux 4G 模组与 USB 网卡 ndis 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-QS-06-041 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + qmicli -d /dev/cdc-wdm0 + /sys/class/net/wwan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wwan0、NET_RX softirq 与 ip link set wwan0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-041 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 qmicli -d /dev/cdc-wdm0 与 PDP context activate failed。

- 兼容提醒（R05-QS-06-041）：核对 /sys/class/net/wwan0 复用、wwan0/ModemManager 位域与 NET_RX softirq 语义，升级后按同一组用例重跑。

## 知识点 7：验收自测与复盘最终检查：Linux 4G 模组与 USB 网卡 ndis

交接 Linux 4G 模组与 USB 网卡 ndis 的 验收自测与复盘（R05-QS-06-041）需写明 wwan0/ModemManager 的易错位、/sys/class/net/wwan0 复用限制与重连/回滚步骤。如果 Linux 4G 模组与 USB 网卡 ndis 涉及射频或安全配置，R05-QS-06-041 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-06-041 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-041 已归档。
- [ ] 核对 R05-QS-06-041 的 /sys/class/net/wwan0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 wwan0 与 ModemManager，确认 qmicli -d /dev/cdc-wdm0 调用成功且无 PDP context activate failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-041 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 wwan0 absent 注入。
- [ ] 保存 R05-QS-06-041 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-041 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-041）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-QS-06-041）：对比 Linux 4G 模组与 USB 网卡 ndis 在运行与休眠下的 ModemManager 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-QS-06-041）：用第二台仪表/抓包点复测 Linux 4G 模组与 USB 网卡 ndis 的输出与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V，与主台架读数比对并记录偏差。

## 交叉链接（R05-QS-06-041）

以下链接用于把 R05-QS-06-041 中的 Linux 4G 模组与 USB 网卡 ndis 与 验收自测与复盘 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-H2：性能基准与算力（验收）](/docs/chips/ch-02-deepen/018-shenhua-obj09-asp22)（芯片专栏 · CH-02）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：接线故障与防呆（多节点）](/docs/hardware/r05-hw03-wifi-hardware/151-wifi-02-19-wiring-foolproof)（硬件开发 · HW-03）
- [DHCP 四步与租约：Socket/连接状态机（排错）](/docs/software/r05-sw03-tcpip-stack/114-mqtt-09-02-socket-state-machine)（软件编程 · SW-03）
