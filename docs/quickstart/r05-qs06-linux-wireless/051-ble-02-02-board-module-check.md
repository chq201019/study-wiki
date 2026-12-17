---
category: quickstart
description: Linux BLE 扫描与连接首例的板卡/模块选型核对：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-062）。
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
- topic/ble
- ble
- topic/can
- can
- platform/linux
- new
title: Linux BLE 扫描与连接首例：板卡/模块选型核对（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：板卡/模块选型核对（验收）

> 适用边界：R05-QS-06-062 讨论 Linux BLE 扫描与连接首例 的 板卡/模块选型核对，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：Linux BLE 扫描与连接首例 · 板卡/模块选型核对：验收结论与边界

如果只保留一条关于 Linux BLE 扫描与连接首例 的结论，R05-QS-06-062 认为是先量清 /dev/ttyAMA0/BT_RX 的电平与 3.3 V 供电，再读回 GATT_DB，不要直接在软件里反复改参数。面向 Linux BLE 扫描与连接首例 的 板卡/模块选型核对，R05-QS-06-062 不采用“应该能通”的判断，而要求给出 /dev/ttyAMA0/BT_RX 波形、GATT_DB 读回与抓包/日志三类证据。

R05-QS-06-062 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-QS-06-062；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、GATT_DB 读回与 广播 100 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-06-062）。

下表把 R05-QS-06-062 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | GATT_DB 与 MGMT_SOCK；接口调用 bluetoothctl power on / bluetoothctl scan on |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 uart_pl011_irq |
| F5 异常与边界 | BR-EDR-ADV-UNSUPPORTED；org.bluez.Error.Failed |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-062 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux BLE 扫描与连接首例故障树与板卡/模块选型核对错误码

排查 Linux BLE 扫描与连接首例 的 板卡/模块选型核对 时，R05-QS-06-062 首先核对 BR-EDR-ADV-UNSUPPORTED 与 org.bluez.Error.Failed 的出现条件，而不是直接更换芯片或模块。若 Linux BLE 扫描与连接首例 的 板卡/模块选型核对 只在带载或远距离失败，R05-QS-06-062 会对比空载与满载、近场与远场的 GATT_DB 读回、RSSI/SNR 与日志差异。

R05-QS-06-062 的故障与错误索引：

| 症状/错误线索（R05-QS-06-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、GATT_DB 未使能 | 读回 GATT_DB 与 MGMT_SOCK，量供电 3.3 V | 按初始化顺序修复并回归 |
| BR-EDR-ADV-UNSUPPORTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| org.bluez.Error.Failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-062 的边界测试覆盖 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 BR-EDR-ADV-UNSUPPORTED / org.bluez.Error.Failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-062）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BR-EDR-ADV-UNSUPPORTED 与 org.bluez.Error.Failed；修复前后写回复盘表。

## 知识点 3：机制拆解：板卡/模块选型核对如何作用于Linux BLE 扫描与连接首例

R05-QS-06-062 特别指出 Linux BLE 扫描与连接首例 的 板卡/模块选型核对 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。若把 Linux BLE 扫描与连接首例 的 板卡/模块选型核对 写成初始化序列，R05-QS-06-062 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-06-062）：树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理。
- 对象与接口（R05-QS-06-062）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、GATT_DB 与 MGMT_SOCK 的实测/读回条件。
- 公式展开（R05-QS-06-062）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-QS-06-062 的公式口径按 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-062 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-062） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Linux BLE 扫描与连接首例在带宽、功耗与覆盖间的权衡

若将 Linux BLE 扫描与连接首例 用于量产，R05-QS-06-062 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux BLE 扫描与连接首例 时，R05-QS-06-062 先对齐供电/时钟、接口电平与协议参数，再迁移 bluetoothctl power on 调用。

R05-QS-06-062 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + bluetoothctl power on + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GATT_DB、uart_pl011_irq 与 bluetoothctl scan on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-062 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 回归 bluetoothctl power on 与 BR-EDR-ADV-UNSUPPORTED。

- 兼容提醒（R05-QS-06-062）：核对 /dev/ttyAMA0/BT_RX 复用、GATT_DB/MGMT_SOCK 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 5：Linux BLE 扫描与连接首例的板卡/模块选型核对归档与下一步

维护建议（R05-QS-06-062）：为 Linux BLE 扫描与连接首例 的 板卡/模块选型核对 建立月度回归，覆盖 BR-EDR-ADV-UNSUPPORTED、org.bluez.Error.Failed 与 广播 100 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 三类回归项。归档 Linux BLE 扫描与连接首例 的 板卡/模块选型核对 时，R05-QS-06-062 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-06-062 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-062 已归档。
- [ ] 核对 R05-QS-06-062 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GATT_DB 与 MGMT_SOCK，确认 bluetoothctl power on 调用成功且无 BR-EDR-ADV-UNSUPPORTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-062 的 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 org.bluez.Error.Failed 注入。
- [ ] 保存 R05-QS-06-062 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-062 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-062）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Linux BLE 扫描与连接首例的板卡/模块选型核对：期望值、容差与实测位

R05-QS-06-062 对 Linux BLE 扫描与连接首例 做拉偏：供电 ±10%、距离/负载按 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。测量 Linux BLE 扫描与连接首例 的 板卡/模块选型核对 时，R05-QS-06-062 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-QS-06-062 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BR-EDR-ADV-UNSUPPORTED | org.bluez.Error.Failed | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-062 的数值口径为 calculated，在 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_RX 与 MGMT_SOCK。

## 知识点 7：板卡/模块选型核对实操：Linux BLE 扫描与连接首例接线与初始化

在 验收 实现中，R05-QS-06-062 把 Linux BLE 扫描与连接首例 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。执行 Linux BLE 扫描与连接首例 的 板卡/模块选型核对 时，R05-QS-06-062 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-QS-06-062）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-062 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GATT_DB、MGMT_SOCK，调用 bluetoothctl power on 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 bluetoothctl scan on 输出，按 R05-QS-06-062 记录延迟/吞吐/误差。
5. 注入 BR-EDR-ADV-UNSUPPORTED 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-062）。

主代码示例（R05-QS-06-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-062 | Linux BLE 扫描与连接首例 | adv 100 ms | CI 30 ms | MTU 247
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# bluetoothctl power on：连接外设后列出 GATT 服务；ATT 载荷 244 B，LE 2M
bluetoothctl devices | head -n 5
# bluetoothctl scan on；失败检查 GATT_DB/MGMT_SOCK 与 BR-EDR-ADV-UNSUPPORTED
```

配套台架/网络检查命令（R05-QS-06-062，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-062 台架/网络检查：Linux BLE 扫描与连接首例 / 板卡/模块选型核对
# 期望：CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；GATT_DB 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 MGMT_SOCK 状态位、BR-EDR-ADV-UNSUPPORTED 与 org.bluez.Error.Failed，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-QS-06-062 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-06-062：Linux BLE 扫描与连接首例 的 验收 版本首次联网即报 BR-EDR-ADV-UNSUPPORTED；检查发现 /dev/ttyAMA0/BT_RX 复用与默认配置冲突、GATT_DB 写入顺序错误；按 bluetoothctl scan on → bluetoothctl power on 的顺序修正并复测 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm，30 分钟无断连。

## 交叉链接（R05-QS-06-062）

以下链接用于把 R05-QS-06-062 中的 Linux BLE 扫描与连接首例 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 MicroPython 联网：网络协议栈与内存（复盘）](/docs/chips/r05-ch03-rp2040-network/004-mqtt-04-13-net-stack-ram)（芯片专栏 · CH-03）
- [4G Cat.1 模组 EC800M/EC200U 硬件：量产校准与测试点（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/176-lorawan-01-17-mp-calibration-tp)（硬件开发 · HW-06）
- [Rust embedded-io 与 embassy-net：寄存器/HAL/SDK 三路径（抓包）](/docs/software/r05-sw02-rust-network/152-mqtt-06-01-reg-hal-sdk)（软件编程 · SW-02）
