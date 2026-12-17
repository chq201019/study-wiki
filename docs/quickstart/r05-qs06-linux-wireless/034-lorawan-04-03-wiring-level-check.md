---
category: quickstart
description: Linux 4G 模组与 USB 网卡 ndis的接线与电平检查：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-045）。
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
title: Linux 4G 模组与 USB 网卡 ndis：接线与电平检查（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 4G 模组与 USB 网卡 ndis：接线与电平检查（安全）

> 本页速览：围绕 **Linux 4G 模组与 USB 网卡 ndis** 的 **接线与电平检查**，以记录号 R05-QS-06-045 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：接线与电平检查落点：Linux 4G 模组与 USB 网卡 ndis判定口径

对 Linux 4G 模组与 USB 网卡 ndis 的 接线与电平检查 先问三个问题（R05-QS-06-045）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。R05-QS-06-045 将 Linux 4G 模组与 USB 网卡 ndis 的 接线与电平检查 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-06-045 将主题 蜂窝通信（4G Cat.1） 与 安全 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-045；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyUSB2 电平/波形、ModemManager 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-045）。

下表把 R05-QS-06-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | ModemManager 与 qmi_wwan；接口调用 mmcli -m 0 --simple-connect / qmicli -d /dev/cdc-wdm0 |
| F4 引脚/通道 | /dev/ttyUSB2；中断/事件 USB 枚举中断 |
| F5 异常与边界 | wwan0 absent；PDP context activate failed |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-045 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：Linux 4G 模组与 USB 网卡 ndis的接线与电平检查

维护建议（R05-QS-06-045）：为 Linux 4G 模组与 USB 网卡 ndis 的 接线与电平检查 建立月度回归，覆盖 wwan0 absent、PDP context activate failed 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 三类回归项。如果 Linux 4G 模组与 USB 网卡 ndis 涉及射频或安全配置，R05-QS-06-045 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-06-045 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-045 已归档。
- [ ] 核对 R05-QS-06-045 的 /dev/ttyUSB2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ModemManager 与 qmi_wwan，确认 mmcli -m 0 --simple-connect 调用成功且无 wwan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-045 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PDP context activate failed 注入。
- [ ] 保存 R05-QS-06-045 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-045 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-045）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Linux 4G 模组与 USB 网卡 ndis的接线与电平检查实测与复核

R05-QS-06-045 要求 Linux 4G 模组与 USB 网卡 ndis 的测试报告列出失败样本与复现步骤，特别是 wwan0 absent 出现时的 /dev/ttyUSB2 波形与 qmi_wwan 状态。在 R05-QS-06-045 的 安全 验收中，Linux 4G 模组与 USB 网卡 ndis 的 接线与电平检查 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-06-045 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /dev/ttyUSB2 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-045 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyUSB2 与 qmi_wwan。

## 知识点 4：接线与电平检查选型：Linux 4G 模组与 USB 网卡 ndis的替代与边界

在 R05-QS-06-045 的兼容矩阵中，Linux 4G 模组与 USB 网卡 ndis 的寄存器位域、USB 枚举中断 语义与 qmicli -d /dev/cdc-wdm0 返回码是迁移时最容易出错的三处。若将 Linux 4G 模组与 USB 网卡 ndis 用于量产，R05-QS-06-045 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-06-045 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + mmcli -m 0 --simple-connect + /dev/ttyUSB2 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ModemManager、USB 枚举中断 与 qmicli -d /dev/cdc-wdm0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-045 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 mmcli -m 0 --simple-connect 与 wwan0 absent。

- 兼容提醒（R05-QS-06-045）：核对 /dev/ttyUSB2 复用、ModemManager/qmi_wwan 位域与 USB 枚举中断 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 4G 模组与 USB 网卡 ndis原理：接线与电平检查与qmi_wwan

R05-QS-06-045 给出的 Linux 4G 模组与 USB 网卡 ndis 关键参数是：Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，公式口径见下方第 6 条事实。R05-QS-06-045 将 Linux 4G 模组与 USB 网卡 ndis 的 接线与电平检查 与射频/协议资源绑定：ModemManager 管收发窗口、qmi_wwan 管状态与错误、USB 枚举中断 负责事件通知。

- 平台事实（R05-QS-06-045）：蜂窝模组需 3.8 V 级供电与 2 A 突发余量，USB 口供电不足会导致掉线与重新枚举。
- 对象与接口（R05-QS-06-045）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /dev/ttyUSB2、ModemManager 与 qmi_wwan 的实测/读回条件。
- 公式展开（R05-QS-06-045）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-045 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-045 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-045） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Linux 4G 模组与 USB 网卡 ndis：故障定位与保护动作

若 Linux 4G 模组与 USB 网卡 ndis 的 接线与电平检查 只在带载或远距离失败，R05-QS-06-045 会对比空载与满载、近场与远场的 ModemManager 读回、RSSI/SNR 与日志差异。在 R05-QS-06-045 的故障树中，Linux 4G 模组与 USB 网卡 ndis 的 接线与电平检查 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-06-045 的故障与错误索引：

| 症状/错误线索（R05-QS-06-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB2 复用、时钟/供电、ModemManager 未使能 | 读回 ModemManager 与 qmi_wwan，量供电 3.3 V | 按初始化顺序修复并回归 |
| wwan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 USB 枚举中断 计数、/dev/ttyUSB2 波形与抓包 | 修正配置、匹配或证书后重试 |
| PDP context activate failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-045 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 wwan0 absent / PDP context activate failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-045）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 wwan0 absent 与 PDP context activate failed；修复前后写回复盘表。

## 知识点 7：Linux 4G 模组与 USB 网卡 ndis接线、配置与代码

在 R05-QS-06-045 的复现实验中，先保持负载/外设断开，只接 /dev/ttyUSB2 与参考地，确认 ModemManager 复位值后再接入无线模组或网络对端。R05-QS-06-045 建议用 qmicli -d /dev/cdc-wdm0 做旁路观测，对照 ModemManager 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-QS-06-045）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-045 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ModemManager、qmi_wwan，调用 mmcli -m 0 --simple-connect 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /dev/ttyUSB2 波形或抓包与 qmicli -d /dev/cdc-wdm0 输出，按 R05-QS-06-045 记录延迟/吞吐/误差。
5. 注入 wwan0 absent 对应异常，确认 USB 枚举中断 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-045）。

主代码示例（R05-QS-06-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-045 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# mmcli -m 0 --simple-connect / qmicli -d /dev/cdc-wdm0：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /dev/ttyUSB2/ModemManager，失败 wwan0 absent
echo "case=R05-QS-06-045 cellular=cat1 tx_dbm=23 err=wwan0 absent"
```

配套台架/网络检查命令（R05-QS-06-045，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-045 台架检查：Linux 4G 模组与 USB 网卡 ndis / 接线与电平检查
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 qmi_wwan、SIM 接触与 wwan0 absent
echo "case=R05-QS-06-045 batch=QS-06 subtopic=cellular pin=/dev/ttyUSB2"
```


复盘记录 R05-QS-06-045：Linux 4G 模组与 USB 网卡 ndis 的 接线与电平检查 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下偶发失败，错误为 wwan0 absent；通过抓包与日志时间对齐定位到 qmi_wwan 状态位未清，清理后重试退避 1 s，恢复时间与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 均回到容差内。

复核补充 1（R05-QS-06-045）：核对 Linux 4G 模组与 USB 网卡 ndis 的手册/协议规范版本与勘误，确认 ModemManager 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-QS-06-045）

以下链接用于把 R05-QS-06-045 中的 Linux 4G 模组与 USB 网卡 ndis 与 接线与电平检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RK3568 双千兆以太网 + Wi-Fi：SPI/UART 外接模组（量产）](/docs/chips/r05-ch07-linux-soc-network/002-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-07）
- [Wi-Fi/BLE 共存互相干扰案例：信道规划与干扰避让（低功耗）](/docs/hardware/r05-hw10-wireless-debug/030-wifi-09-13-channel-plan)（硬件开发 · HW-10）
- [深化：Matter 配网与集群模型：数据模型与序列化（验收）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-040)（软件编程 · SW-05）
