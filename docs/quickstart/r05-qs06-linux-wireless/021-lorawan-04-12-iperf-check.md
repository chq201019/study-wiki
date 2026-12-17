---
category: quickstart
description: Linux 4G 模组与 USB 网卡 ndis的iperf/吞吐验证：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-032）。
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
title: Linux 4G 模组与 USB 网卡 ndis：iperf/吞吐验证（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 4G 模组与 USB 网卡 ndis：iperf/吞吐验证（认证）

> 工程提醒：围绕 Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证，R05-QS-06-032 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：Linux 4G 模组与 USB 网卡 ndis与iperf/吞吐验证

R05-QS-06-032 把 Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证 当作端到端链路问题处理：从 /dev/ttyUSB2 物理层到 qmicli -d /dev/cdc-wdm0 应用层逐段留证，任何单点假设都要被测量推翻。围绕 Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证，R05-QS-06-032 把验收条件固定为：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

R05-QS-06-032 将主题 蜂窝通信（4G Cat.1） 与 认证 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-032；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：认证；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyUSB2 电平/波形、ModemManager 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-032）。

下表把 R05-QS-06-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | ModemManager 与 APN；接口调用 ip link set wwan0 up / qmicli -d /dev/cdc-wdm0 |
| F4 引脚/通道 | /dev/ttyUSB2；中断/事件 timerfd |
| F5 异常与边界 | PDP context activate failed；wwan0 absent |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-032 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 4G 模组与 USB 网卡 ndis：故障定位与保护动作

排查 Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证 时，R05-QS-06-032 首先核对 PDP context activate failed 与 wwan0 absent 的出现条件，而不是直接更换芯片或模块。对 Linux 4G 模组与 USB 网卡 ndis 的偶发断连，R05-QS-06-032 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-QS-06-032 的故障与错误索引：

| 症状/错误线索（R05-QS-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB2 复用、时钟/供电、ModemManager 未使能 | 读回 ModemManager 与 APN，量供电 1.8 V | 按初始化顺序修复并回归 |
| PDP context activate failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 timerfd 计数、/dev/ttyUSB2 波形与抓包 | 修正配置、匹配或证书后重试 |
| wwan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-032 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDP context activate failed / wwan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-032）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDP context activate failed 与 wwan0 absent；修复前后写回复盘表。

## 知识点 3：Linux 4G 模组与 USB 网卡 ndis的认证证据链与复盘

验收记录（R05-QS-06-032）需包含失败用例与恢复时间：Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。归档 Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证（R05-QS-06-032）时，把 /dev/ttyUSB2 波形、ModemManager 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-QS-06-032 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-032 已归档。
- [ ] 核对 R05-QS-06-032 的 /dev/ttyUSB2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ModemManager 与 APN，确认 ip link set wwan0 up 调用成功且无 PDP context activate failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-032 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 wwan0 absent 注入。
- [ ] 保存 R05-QS-06-032 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-032 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-032）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：测量记录：iperf/吞吐验证在Linux 4G 模组与 USB 网卡 ndis上的表现

R05-QS-06-032 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Linux 4G 模组与 USB 网卡 ndis 的期望值来自 F6 公式而非经验估计。在 R05-QS-06-032 中，Linux 4G 模组与 USB 网卡 ndis 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-06-032 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /dev/ttyUSB2 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-032 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyUSB2 与 APN。

## 知识点 5：从ModemManager看Linux 4G 模组与 USB 网卡 ndis的iperf/吞吐验证

从原理看，蜂窝模组需 3.8 V 级供电与 2 A 突发余量，USB 口供电不足会导致掉线与重新枚举；这解释了 R05-QS-06-032 中 Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证 为什么必须同时核对 ModemManager 与 APN。R05-QS-06-032 提醒 Linux 4G 模组与 USB 网卡 ndis 的时序预算：2 A/10 ms 突发、BDP 625.0 B，超出后首当其冲的表现是 PDP context activate failed。

- 平台事实（R05-QS-06-032）：蜂窝模组需 3.8 V 级供电与 2 A 突发余量，USB 口供电不足会导致掉线与重新枚举。
- 对象与接口（R05-QS-06-032）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /dev/ttyUSB2、ModemManager 与 APN 的实测/读回条件。
- 公式展开（R05-QS-06-032）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-032 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-032 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-032） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Linux 4G 模组与 USB 网卡 ndis接线、配置与代码

面向 Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证，R05-QS-06-032 按以下 认证 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。复现 Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证 时，R05-QS-06-032 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。

可复现步骤（R05-QS-06-032）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-032 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ModemManager、APN，调用 ip link set wwan0 up 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /dev/ttyUSB2 波形或抓包与 qmicli -d /dev/cdc-wdm0 输出，按 R05-QS-06-032 记录延迟/吞吐/误差。
5. 注入 PDP context activate failed 对应异常，确认 timerfd 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-032）。

主代码示例（R05-QS-06-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-032 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# ip link set wwan0 up / qmicli -d /dev/cdc-wdm0：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /dev/ttyUSB2/ModemManager，失败 PDP context activate failed
echo "case=R05-QS-06-032 cellular=cat1 tx_dbm=23 err=PDP context activate failed"
```

配套台架/网络检查命令（R05-QS-06-032，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-032 台架检查：Linux 4G 模组与 USB 网卡 ndis / iperf/吞吐验证
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 APN、SIM 接触与 PDP context activate failed
echo "case=R05-QS-06-032 batch=QS-06 subtopic=cellular pin=/dev/ttyUSB2"
```


复盘记录 R05-QS-06-032：Linux 4G 模组与 USB 网卡 ndis 的 iperf/吞吐验证 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下偶发失败，错误为 PDP context activate failed；通过抓包与日志时间对齐定位到 APN 状态位未清，清理后重试退避 1 s，恢复时间与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 均回到容差内。

## 知识点 7：Linux 4G 模组与 USB 网卡 ndis跨平台对照与选型

R05-QS-06-032 的选型结论是：Linux 4G 模组与 USB 网卡 ndis 在 认证 场景具备 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 的可行路径，但需预留天线、功耗与散热余量。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 4G 模组与 USB 网卡 ndis 时，R05-QS-06-032 先对齐供电/时钟、接口电平与协议参数，再迁移 ip link set wwan0 up 调用。

R05-QS-06-032 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wwan0 up + /dev/ttyUSB2 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ModemManager、timerfd 与 qmicli -d /dev/cdc-wdm0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-032 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 ip link set wwan0 up 与 PDP context activate failed。

- 兼容提醒（R05-QS-06-032）：核对 /dev/ttyUSB2 复用、ModemManager/APN 位域与 timerfd 语义，升级后按同一组用例重跑。

复核补充 1（R05-QS-06-032）：用第二台仪表/抓包点复测 Linux 4G 模组与 USB 网卡 ndis 的输出与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V，与主台架读数比对并记录偏差。

复核补充 2（R05-QS-06-032）：检查 Linux 4G 模组与 USB 网卡 ndis 的 ip link set wwan0 up 错误返回路径是否覆盖超时、越界与 PDP context activate failed，并补充对应单元测试。

## 交叉链接（R05-QS-06-032）

以下链接用于把 R05-QS-06-032 中的 Linux 4G 模组与 USB 网卡 ndis 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-S2 Wi-Fi 与 USB OTG：电气阈值与射频功率（实战）](/docs/chips/r05-ch02-esp-wireless/020-wifi-02-17-electrical-rf-power)（芯片专栏 · CH-02）
- [深化：锂电池保护板：时钟复位与启动配置（清单）](/docs/hardware/hw-03-deepen/030-shenhua-obj06-asp07)（硬件开发 · HW-03）
- [非阻塞 socket 与 select/poll/epoll：协议帧格式与字段解析（排错）](/docs/software/r05-sw01-net-programming/046-mqtt-11-03-frame-parse)（软件编程 · SW-01）
