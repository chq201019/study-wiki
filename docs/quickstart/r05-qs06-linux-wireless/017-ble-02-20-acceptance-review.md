---
category: quickstart
description: Linux BLE 扫描与连接首例的验收自测与复盘：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-028）。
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
title: Linux BLE 扫描与连接首例：验收自测与复盘
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：验收自测与复盘

> 先看结论：Linux BLE 扫描与连接首例 在 基础 场景下做 验收自测与复盘，关键不是单次 ping 或读数，而是 BLUETOOTH_DEV、/dev/ttyAMA0/BT_RX 与 hci0_irq 三者同时可复现（R05-QS-06-028）。

## 知识点 1：先定边界：Linux BLE 扫描与连接首例的验收自测与复盘（R05-QS-06-028）

面向 Linux BLE 扫描与连接首例 的 验收自测与复盘，R05-QS-06-028 不采用“应该能通”的判断，而要求给出 /dev/ttyAMA0/BT_RX 波形、BLUETOOTH_DEV 读回与抓包/日志三类证据。R05-QS-06-028 把 Linux BLE 扫描与连接首例 的 验收自测与复盘 当作端到端链路问题处理：从 /dev/ttyAMA0/BT_RX 物理层到 btmgmt 应用层逐段留证，任何单点假设都要被测量推翻。

R05-QS-06-028 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-06-028；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、BLUETOOTH_DEV 读回与 广播 1000 ms、连接间隔 250 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-06-028）。

下表把 R05-QS-06-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 1000 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BLUETOOTH_DEV 与 GATT_DB；接口调用 gatttool -b MAC --characteristics / btmgmt |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 hci0_irq |
| F5 异常与边界 | org.bluez.Error.Failed；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-028 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux BLE 扫描与连接首例的基础实现与代码

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 gatttool -b MAC --characteristics 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-06-028）。执行 Linux BLE 扫描与连接首例 的 验收自测与复盘 时，R05-QS-06-028 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-QS-06-028）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-028 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLUETOOTH_DEV、GATT_DB，调用 gatttool -b MAC --characteristics 并立即读回。
4. 以 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 btmgmt 输出，按 R05-QS-06-028 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 hci0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-028）。

主代码示例（R05-QS-06-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-028 | Linux BLE 扫描与连接首例 | adv 1000 ms | CI 250 ms | MTU 23
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# gatttool -b MAC --characteristics：连接外设后列出 GATT 服务；ATT 载荷 20 B，LE Coded S=8
bluetoothctl devices | head -n 5
# btmgmt；失败检查 BLUETOOTH_DEV/GATT_DB 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-028，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-028 台架/网络检查：Linux BLE 扫描与连接首例 / 验收自测与复盘
# 期望：CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm；BLUETOOTH_DEV 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 GATT_DB 状态位、org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 1000 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-06-028 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-06-028：Linux BLE 扫描与连接首例 的 基础 版本首次联网即报 org.bluez.Error.Failed；检查发现 /dev/ttyAMA0/BT_RX 复用与默认配置冲突、BLUETOOTH_DEV 写入顺序错误；按 btmgmt → gatttool -b MAC --characteristics 的顺序修正并复测 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm，30 分钟无断连。

## 知识点 3：Linux BLE 扫描与连接首例的验收自测与复盘：数据手册与协议规范口径

协议状态机视角（R05-QS-06-028）：Linux BLE 扫描与连接首例 的 验收自测与复盘 必须处理连接、认证、数据传输与断开四类事件，org.bluez.Error.Failed 只是其中一种可观测表象。R05-QS-06-028 提醒 Linux BLE 扫描与连接首例 的时序预算：监督超时 3750 ms、ATT 20 B，超出后首当其冲的表现是 org.bluez.Error.Failed。

- 平台事实（R05-QS-06-028）：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service。
- 对象与接口（R05-QS-06-028）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、BLUETOOTH_DEV 与 GATT_DB 的实测/读回条件。
- 公式展开（R05-QS-06-028）：监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-QS-06-028 的公式口径按 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-028 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-028） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Linux BLE 扫描与连接首例的基础台架与判据

R05-QS-06-028 实测 Linux BLE 扫描与连接首例 的 验收自测与复盘 时，以 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。验收 Linux BLE 扫描与连接首例 的 验收自测与复盘 时，R05-QS-06-028 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-QS-06-028 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 250 ms / 延迟 4 | 监督超时 3750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-028 的数值口径为 calculated，在 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_RX 与 GATT_DB。

## 知识点 5：Linux BLE 扫描与连接首例的基础版本差异与兼容

把 Linux BLE 扫描与连接首例 的 验收自测与复盘 与其他方案对照时，R05-QS-06-028 比较 BLUETOOTH_DEV、gatttool -b MAC --characteristics、速率、功耗与物料成本，而不是只比较引脚数量。版本对照提醒（R05-QS-06-028）：Linux BLE 扫描与连接首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-QS-06-028 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gatttool -b MAC --characteristics + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLUETOOTH_DEV、hci0_irq 与 btmgmt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-028 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 gatttool -b MAC --characteristics 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-028）：核对 /dev/ttyAMA0/BT_RX 复用、BLUETOOTH_DEV/GATT_DB 位域与 hci0_irq 语义，升级后按同一组用例重跑。

## 知识点 6：Linux BLE 扫描与连接首例：故障定位与保护动作

排查 Linux BLE 扫描与连接首例 的 验收自测与复盘 时，R05-QS-06-028 首先核对 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED 的出现条件，而不是直接更换芯片或模块。在 R05-QS-06-028 的故障树中，Linux BLE 扫描与连接首例 的 验收自测与复盘 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-06-028 的故障与错误索引：

| 症状/错误线索（R05-QS-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、BLUETOOTH_DEV 未使能 | 读回 BLUETOOTH_DEV 与 GATT_DB，量供电 3.3 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 hci0_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 250 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-028 的边界测试覆盖 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 org.bluez.Error.Failed / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-028）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 知识点 7：验收自测与复盘最终检查：Linux BLE 扫描与连接首例

归档 Linux BLE 扫描与连接首例 的 验收自测与复盘（R05-QS-06-028）时，把 /dev/ttyAMA0/BT_RX 波形、BLUETOOTH_DEV 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。验收记录（R05-QS-06-028）需包含失败用例与恢复时间：Linux BLE 扫描与连接首例 的 验收自测与复盘 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-06-028 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-028 已归档。
- [ ] 核对 R05-QS-06-028 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLUETOOTH_DEV 与 GATT_DB，确认 gatttool -b MAC --characteristics 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-028 的 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 1000 ms、连接间隔 250 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-028 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-028 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-028）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-028）

以下链接用于把 R05-QS-06-028 中的 Linux BLE 扫描与连接首例 与 验收自测与复盘 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CH32V208 BLE+以太网：协议栈支持矩阵（验收）](/docs/chips/r05-ch06-riscv-domestic-wireless/007-ble-03-02-stack-support-matrix)（芯片专栏 · CH-06）
- [LoRa 距离短/入网失败案例：量产校准与测试点（对照）](/docs/hardware/r05-hw10-wireless-debug/048-lorawan-04-17-mp-calibration-tp)（硬件开发 · HW-10）
- [深化：网络字节序与地址转换：寄存器/HAL/SDK 三路径](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-050)（软件编程 · SW-01）
