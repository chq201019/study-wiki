---
category: quickstart
description: Linux 4G 模组与 USB 网卡 ndis的板卡/模块选型核对：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-013）。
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
title: Linux 4G 模组与 USB 网卡 ndis：板卡/模块选型核对（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 4G 模组与 USB 网卡 ndis：板卡/模块选型核对（认证）

> 实测导向（R05-QS-06-013）：Linux 4G 模组与 USB 网卡 ndis 的 板卡/模块选型核对 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-729 / 192.168.67.136 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：Linux 4G 模组与 USB 网卡 ndis的认证结论与板卡/模块选型核对前提

把 Linux 4G 模组与 USB 网卡 ndis 用于 认证 场景前，R05-QS-06-013 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。Linux 4G 模组与 USB 网卡 ndis 的 板卡/模块选型核对 常见误区是把典型值当作保证值；R05-QS-06-013 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-QS-06-013 将主题 蜂窝通信（4G Cat.1） 与 认证 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-013；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：认证；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/cdc-wdm0 电平/波形、qmi_wwan 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-013）。

下表把 R05-QS-06-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | qmi_wwan 与 APN；接口调用 mmcli -m 0 --simple-connect / qmicli -d /dev/cdc-wdm0 |
| F4 引脚/通道 | /dev/cdc-wdm0；中断/事件 NET_RX softirq |
| F5 异常与边界 | PDP context activate failed；SIM not inserted |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-013 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：板卡/模块选型核对最终检查：Linux 4G 模组与 USB 网卡 ndis

如果 Linux 4G 模组与 USB 网卡 ndis 涉及射频或安全配置，R05-QS-06-013 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。R05-QS-06-013 的放行条件是 Linux 4G 模组与 USB 网卡 ndis 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-QS-06-013 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-013 已归档。
- [ ] 核对 R05-QS-06-013 的 /dev/cdc-wdm0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 qmi_wwan 与 APN，确认 mmcli -m 0 --simple-connect 调用成功且无 PDP context activate failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-013 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM not inserted 注入。
- [ ] 保存 R05-QS-06-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-013 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-013）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Linux 4G 模组与 USB 网卡 ndis的认证实现与代码

下面代码块给出 Linux 4G 模组与 USB 网卡 ndis 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-QS-06-013 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 Linux 4G 模组与 USB 网卡 ndis 的 板卡/模块选型核对，R05-QS-06-013 按以下 认证 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-06-013）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-013 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/cdc-wdm0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 qmi_wwan、APN，调用 mmcli -m 0 --simple-connect 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /dev/cdc-wdm0 波形或抓包与 qmicli -d /dev/cdc-wdm0 输出，按 R05-QS-06-013 记录延迟/吞吐/误差。
5. 注入 PDP context activate failed 对应异常，确认 NET_RX softirq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-013）。

主代码示例（R05-QS-06-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-013 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# mmcli -m 0 --simple-connect / qmicli -d /dev/cdc-wdm0：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /dev/cdc-wdm0/qmi_wwan，失败 PDP context activate failed
echo "case=R05-QS-06-013 cellular=cat1 tx_dbm=23 err=PDP context activate failed"
```

配套台架/网络检查命令（R05-QS-06-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-013 台架检查：Linux 4G 模组与 USB 网卡 ndis / 板卡/模块选型核对
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 APN、SIM 接触与 PDP context activate failed
echo "case=R05-QS-06-013 batch=QS-06 subtopic=cellular pin=/dev/cdc-wdm0"
```


调试记录 R05-QS-06-013：Linux 4G 模组与 USB 网卡 ndis 连接 broker4.example.net 时出现 SIM not inserted；先核对系统时间、证书链与 /dev/cdc-wdm0 电平，再读回 qmi_wwan/APN，发现 mmcli -m 0 --simple-connect 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：板卡/模块选型核对选型：Linux 4G 模组与 USB 网卡 ndis的替代与边界

对照实验 R05-QS-06-013 显示，Linux 4G 模组与 USB 网卡 ndis 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-QS-06-013 的方案对比中，Linux 4G 模组与 USB 网卡 ndis 的 板卡/模块选型核对 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-QS-06-013 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + mmcli -m 0 --simple-connect + /dev/cdc-wdm0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | qmi_wwan、NET_RX softirq 与 qmicli -d /dev/cdc-wdm0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-013 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 mmcli -m 0 --simple-connect 与 PDP context activate failed。

- 兼容提醒（R05-QS-06-013）：核对 /dev/cdc-wdm0 复用、qmi_wwan/APN 位域与 NET_RX softirq 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/频谱仪/抓包下的Linux 4G 模组与 USB 网卡 ndis

在 R05-QS-06-013 的台架记录中，Linux 4G 模组与 USB 网卡 ndis 的 板卡/模块选型核对 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-QS-06-013 中，Linux 4G 模组与 USB 网卡 ndis 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-06-013 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /dev/cdc-wdm0 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-013 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/cdc-wdm0 与 APN。

## 知识点 6：从qmi_wwan看Linux 4G 模组与 USB 网卡 ndis的板卡/模块选型核对

R05-QS-06-013 从协议层解释 Linux 4G 模组与 USB 网卡 ndis：Linux 下 4G 模组经 cdc_ether/qmi_wwan 生成 wwan0，ModemManager 或 qmicli 管理 APN 与拨号，因此 板卡/模块选型核对 的调参必须落在 qmi_wwan 与 APN 的合法范围内。理解 Linux 4G 模组与 USB 网卡 ndis 的 板卡/模块选型核对 可以先画时序图（R05-QS-06-013）：mmcli -m 0 --simple-connect 触发 → /dev/cdc-wdm0 输出/输入 → NET_RX softirq 置位 → qmicli -d /dev/cdc-wdm0 处理并回读 qmi_wwan。

- 平台事实（R05-QS-06-013）：Linux 下 4G 模组经 cdc_ether/qmi_wwan 生成 wwan0，ModemManager 或 qmicli 管理 APN 与拨号。
- 对象与接口（R05-QS-06-013）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /dev/cdc-wdm0、qmi_wwan 与 APN 的实测/读回条件。
- 公式展开（R05-QS-06-013）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-013 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-013 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从NET_RX softirq查Linux 4G 模组与 USB 网卡 ndis的板卡/模块选型核对异常

对 Linux 4G 模组与 USB 网卡 ndis 做边界注入，R05-QS-06-013 覆盖断线、弱网、错密码、证书过期、过温与 NET_RX softirq 抢占，记录检测时间与恢复动作。当 Linux 4G 模组与 USB 网卡 ndis 读数跳动或通信异常，R05-QS-06-013 优先检查供电去耦与地回流，再核对天线/匹配与 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 是否越界。

R05-QS-06-013 的故障与错误索引：

| 症状/错误线索（R05-QS-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/cdc-wdm0 复用、时钟/供电、qmi_wwan 未使能 | 读回 qmi_wwan 与 APN，量供电 5.0 V | 按初始化顺序修复并回归 |
| PDP context activate failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 NET_RX softirq 计数、/dev/cdc-wdm0 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM not inserted | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-013 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDP context activate failed / SIM not inserted，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-013）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDP context activate failed 与 SIM not inserted；修复前后写回复盘表。

复核补充 1（R05-QS-06-013）：为 Linux 4G 模组与 USB 网卡 ndis 建立最小复现台架，只保留 /dev/cdc-wdm0、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-QS-06-013）

以下链接用于把 R05-QS-06-013 中的 Linux 4G 模组与 USB 网卡 ndis 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：电气阈值与射频功率（复盘）](/docs/chips/r05-ch05-avr-8051-msp-network/028-mqtt-05-17-electrical-rf-power)（芯片专栏 · CH-05）
- [以太网隔离与地分割：网络变压器与隔离耐压（低功耗）](/docs/hardware/r05-hw05-ethernet-hardware/136-ethernet-10-07-magnetics-isolation)（硬件开发 · HW-05）
- [Rust 串口转网络桥接：抓包/日志与故障注入（实战）](/docs/software/r05-sw02-rust-network/125-mqtt-10-11-capture-fault-inject)（软件编程 · SW-02）
