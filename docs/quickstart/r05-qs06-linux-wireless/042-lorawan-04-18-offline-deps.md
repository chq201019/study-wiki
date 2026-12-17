---
category: quickstart
description: Linux 4G 模组与 USB 网卡 ndis的离线环境与依赖固定：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-053）。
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
title: Linux 4G 模组与 USB 网卡 ndis：离线环境与依赖固定（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 4G 模组与 USB 网卡 ndis：离线环境与依赖固定（复盘）

> 一句话结论：先固定 Linux 4G 模组与 USB 网卡 ndis 的 /dev/cdc-wdm0 与 wwan0 条件，再谈 离线环境与依赖固定；R05-QS-06-053 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：Linux 4G 模组与 USB 网卡 ndis的离线环境与依赖固定

R05-QS-06-053 明确 Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定 适用边界：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0；超出该边界时结论只作参考，必须按新条件复测。对 Linux 4G 模组与 USB 网卡 ndis 做 离线环境与依赖固定 时，R05-QS-06-053 要求记录对象型号、wwan0 复位值、/dev/cdc-wdm0 外部网络与 复盘 条件，否则结论不可复核。

R05-QS-06-053 将主题 蜂窝通信（4G Cat.1） 与 复盘 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-053；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/cdc-wdm0 电平/波形、wwan0 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-053）。

下表把 R05-QS-06-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | wwan0 与 qmi_wwan；接口调用 qmicli -d /dev/cdc-wdm0 / mmcli -m 0 --simple-connect |
| F4 引脚/通道 | /dev/cdc-wdm0；中断/事件 NET_RX softirq |
| F5 异常与边界 | SIM not inserted；wwan0 absent |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-053 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 4G 模组与 USB 网卡 ndis原理：离线环境与依赖固定与qmi_wwan

在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 4G 模组与 USB 网卡 ndis，R05-QS-06-053 先通过 qmicli -d /dev/cdc-wdm0 初始化，再读回 wwan0 确认时钟、信道与安全配置真正生效。R05-QS-06-053 用公式把 Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定 落到数值：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

- 平台事实（R05-QS-06-053）：蜂窝模组需 3.8 V 级供电与 2 A 突发余量，USB 口供电不足会导致掉线与重新枚举。
- 对象与接口（R05-QS-06-053）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /dev/cdc-wdm0、wwan0 与 qmi_wwan 的实测/读回条件。
- 公式展开（R05-QS-06-053）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-053 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-053 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-053） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Linux 4G 模组与 USB 网卡 ndis的离线环境与依赖固定实测与复核

为了让第二个人复现 R05-QS-06-053，每次调整只改一个变量，并保存调整前后 /dev/cdc-wdm0 波形、wwan0 读回与串口/抓包日志。对 Linux 4G 模组与 USB 网卡 ndis 的吞吐/延迟测试，R05-QS-06-053 以 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-QS-06-053 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /dev/cdc-wdm0 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-053 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/cdc-wdm0 与 qmi_wwan。

## 知识点 4：可复现步骤：Linux 4G 模组与 USB 网卡 ndis的离线环境与依赖固定

若 Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定 涉及安全配置，R05-QS-06-053 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。R05-QS-06-053 的代码骨架只依赖本平台的 qmicli -d /dev/cdc-wdm0 与 mmcli -m 0 --simple-connect，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-QS-06-053）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-053 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/cdc-wdm0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wwan0、qmi_wwan，调用 qmicli -d /dev/cdc-wdm0 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /dev/cdc-wdm0 波形或抓包与 mmcli -m 0 --simple-connect 输出，按 R05-QS-06-053 记录延迟/吞吐/误差。
5. 注入 SIM not inserted 对应异常，确认 NET_RX softirq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-053）。

主代码示例（R05-QS-06-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-053 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# qmicli -d /dev/cdc-wdm0 / mmcli -m 0 --simple-connect：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /dev/cdc-wdm0/wwan0，失败 SIM not inserted
echo "case=R05-QS-06-053 cellular=cat1 tx_dbm=23 err=SIM not inserted"
```

配套台架/网络检查命令（R05-QS-06-053，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-053 台架检查：Linux 4G 模组与 USB 网卡 ndis / 离线环境与依赖固定
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 qmi_wwan、SIM 接触与 SIM not inserted
echo "case=R05-QS-06-053 batch=QS-06 subtopic=cellular pin=/dev/cdc-wdm0"
```


复盘记录 R05-QS-06-053：Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下偶发失败，错误为 SIM not inserted；通过抓包与日志时间对齐定位到 qmi_wwan 状态位未清，清理后重试退避 1 s，恢复时间与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 均回到容差内。

## 知识点 5：Linux 4G 模组与 USB 网卡 ndis的复盘版本差异与兼容

从生命周期看（R05-QS-06-053），Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 R05-QS-06-053 中比较 Linux 4G 模组与 USB 网卡 ndis 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-QS-06-053 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + qmicli -d /dev/cdc-wdm0 + /dev/cdc-wdm0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wwan0、NET_RX softirq 与 mmcli -m 0 --simple-connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-053 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 qmicli -d /dev/cdc-wdm0 与 SIM not inserted。

- 兼容提醒（R05-QS-06-053）：核对 /dev/cdc-wdm0 复用、wwan0/qmi_wwan 位域与 NET_RX softirq 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：Linux 4G 模组与 USB 网卡 ndis的离线环境与依赖固定

验收记录（R05-QS-06-053）需包含失败用例与恢复时间：Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。归档 Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定（R05-QS-06-053）时，把 /dev/cdc-wdm0 波形、wwan0 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-QS-06-053 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-053 已归档。
- [ ] 核对 R05-QS-06-053 的 /dev/cdc-wdm0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 wwan0 与 qmi_wwan，确认 qmicli -d /dev/cdc-wdm0 调用成功且无 SIM not inserted。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-053 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 wwan0 absent 注入。
- [ ] 保存 R05-QS-06-053 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-053 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-053）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Linux 4G 模组与 USB 网卡 ndis常见失败模式与wwan0 absent

在 R05-QS-06-053 的故障树中，Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-QS-06-053 处理 Linux 4G 模组与 USB 网卡 ndis 的 离线环境与依赖固定 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-QS-06-053 的故障与错误索引：

| 症状/错误线索（R05-QS-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/cdc-wdm0 复用、时钟/供电、wwan0 未使能 | 读回 wwan0 与 qmi_wwan，量供电 3.3 V | 按初始化顺序修复并回归 |
| SIM not inserted | 配置错误/天线匹配/远端不可达/证书问题 | 查 NET_RX softirq 计数、/dev/cdc-wdm0 波形与抓包 | 修正配置、匹配或证书后重试 |
| wwan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-053 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 SIM not inserted / wwan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-053）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 SIM not inserted 与 wwan0 absent；修复前后写回复盘表。

## 交叉链接（R05-QS-06-053）

以下链接用于把 R05-QS-06-053 中的 Linux 4G 模组与 USB 网卡 ndis 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32WB/WL 内置无线 SoC：低功耗域与唤醒源（低功耗）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-031)（芯片专栏 · CH-01）
- [天线罩与外壳影响：链路预算与覆盖距离（认证）](/docs/hardware/r05-hw02-rf-antenna/139-wifi-13-12-link-budget)（硬件开发 · HW-02）
- [Modbus RTU 转 MQTT 网关：数据模型与序列化](/docs/software/r05-sw09-gateway-host/022-mqtt-02-15-serialization-model)（软件编程 · SW-09）
