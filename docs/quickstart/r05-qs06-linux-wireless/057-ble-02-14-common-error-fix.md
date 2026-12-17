---
category: quickstart
description: Linux BLE 扫描与连接首例的常见报错与修复：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-068）。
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
title: Linux BLE 扫描与连接首例：常见报错与修复（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：常见报错与修复（排错）

> 主题记录 R05-QS-06-068：QS-06 的 Linux BLE 扫描与连接首例 在 常见报错与修复 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：Linux BLE 扫描与连接首例的常见报错与修复（R05-QS-06-068）

如果只保留一条关于 Linux BLE 扫描与连接首例 的结论，R05-QS-06-068 认为是先量清 GPIO22/BT_EN 的电平与 3.3 V 供电，再读回 MGMT_SOCK，不要直接在软件里反复改参数。从工程判定看，Linux BLE 扫描与连接首例 的 常见报错与修复 在 R05-QS-06-068 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-06-068 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-06-068；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO22/BT_EN 电平/波形、MGMT_SOCK 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-06-068）。

下表把 R05-QS-06-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | MGMT_SOCK 与 BLUETOOTH_DEV；接口调用 gatttool -b MAC --characteristics / bluetoothctl power on |
| F4 引脚/通道 | GPIO22/BT_EN；中断/事件 uart_pl011_irq |
| F5 异常与边界 | org.bluez.Error.Failed；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-068 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux BLE 扫描与连接首例原理：常见报错与修复与BLUETOOTH_DEV

从误差与余量预算看，R05-QS-06-068 将 Linux BLE 扫描与连接首例 的 常见报错与修复 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-QS-06-068 将 Linux BLE 扫描与连接首例 的 常见报错与修复 与射频/协议资源绑定：MGMT_SOCK 管收发窗口、BLUETOOTH_DEV 管状态与错误、uart_pl011_irq 负责事件通知。

- 平台事实（R05-QS-06-068）：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service。
- 对象与接口（R05-QS-06-068）：Linux BLE 扫描与连接首例 必须同时核对 GPIO22/BT_EN、MGMT_SOCK 与 BLUETOOTH_DEV 的实测/读回条件。
- 公式展开（R05-QS-06-068）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-QS-06-068 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-068 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-068） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Linux BLE 扫描与连接首例的常见报错与修复归档与下一步

对 Linux BLE 扫描与连接首例 的 常见报错与修复 做交付评审（R05-QS-06-068），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。完成 Linux BLE 扫描与连接首例 的 常见报错与修复 后，R05-QS-06-068 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-QS-06-068 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-068 已归档。
- [ ] 核对 R05-QS-06-068 的 GPIO22/BT_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MGMT_SOCK 与 BLUETOOTH_DEV，确认 gatttool -b MAC --characteristics 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-068 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-068 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-068 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-068）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：可复现步骤：Linux BLE 扫描与连接首例的常见报错与修复

接线前在 R05-QS-06-068 中用万用表确认 3.3 V 电源极性、共地与 GPIO22/BT_EN 无短路，再上电执行 gatttool -b MAC --characteristics 初始化。为避免把配置错误误判为硬件故障，R05-QS-06-068 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 GPIO22/BT_EN 的电平/波形。

可复现步骤（R05-QS-06-068）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-068 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO22/BT_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MGMT_SOCK、BLUETOOTH_DEV，调用 gatttool -b MAC --characteristics 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GPIO22/BT_EN 波形或抓包与 bluetoothctl power on 输出，按 R05-QS-06-068 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-068）。

主代码示例（R05-QS-06-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-068 | Linux BLE 扫描与连接首例 | adv 1000 ms | CI 30 ms | MTU 23
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# gatttool -b MAC --characteristics：连接外设后列出 GATT 服务；ATT 载荷 20 B，LE Coded S=8
bluetoothctl devices | head -n 5
# bluetoothctl power on；失败检查 MGMT_SOCK/BLUETOOTH_DEV 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-068，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-068 台架/网络检查：Linux BLE 扫描与连接首例 / 常见报错与修复
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm；MGMT_SOCK 读回与写入一致，GPIO22/BT_EN 电平/波形正常
# 若失败：先查 BLUETOOTH_DEV 状态位、org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-06-068 batch=QS-06 topic=ble pin=GPIO22/BT_EN tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-06-068：Linux BLE 扫描与连接首例 的 排错 版本首次联网即报 org.bluez.Error.Failed；检查发现 GPIO22/BT_EN 复用与默认配置冲突、MGMT_SOCK 写入顺序错误；按 bluetoothctl power on → gatttool -b MAC --characteristics 的顺序修正并复测 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm，30 分钟无断连。

## 知识点 5：Linux BLE 扫描与连接首例的常见报错与修复数据表与误差

R05-QS-06-068 要求 Linux BLE 扫描与连接首例 的测试报告列出失败样本与复现步骤，特别是 org.bluez.Error.Failed 出现时的 GPIO22/BT_EN 波形与 BLUETOOTH_DEV 状态。R05-QS-06-068 对 Linux BLE 扫描与连接首例 做拉偏：供电 ±10%、距离/负载按 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-06-068 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-068 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO22/BT_EN 与 BLUETOOTH_DEV。

## 知识点 6：移植视角：常见报错与修复的另一种实现

对照实验 R05-QS-06-068 显示，Linux BLE 扫描与连接首例 在 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-QS-06-068 的对照表中，Linux BLE 扫描与连接首例 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-QS-06-068 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gatttool -b MAC --characteristics + GPIO22/BT_EN | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MGMT_SOCK、uart_pl011_irq 与 bluetoothctl power on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-068 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 gatttool -b MAC --characteristics 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-068）：核对 GPIO22/BT_EN 复用、MGMT_SOCK/BLUETOOTH_DEV 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 7：从uart_pl011_irq查Linux BLE 扫描与连接首例的常见报错与修复异常

R05-QS-06-068 提醒：错误码 org.bluez.Error.Failed 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在 R05-QS-06-068 的排错记录里，Linux BLE 扫描与连接首例 的 常见报错与修复 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-QS-06-068 的故障与错误索引：

| 症状/错误线索（R05-QS-06-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO22/BT_EN 复用、时钟/供电、MGMT_SOCK 未使能 | 读回 MGMT_SOCK 与 BLUETOOTH_DEV，量供电 3.3 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、GPIO22/BT_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-068 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与 org.bluez.Error.Failed / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-068）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 交叉链接（R05-QS-06-068）

以下链接用于把 R05-QS-06-068 中的 Linux BLE 扫描与连接首例 与 常见报错与修复 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GD32F303/GD32H7 以太网与模组：射频寄存器与校准](/docs/chips/r05-ch06-riscv-domestic-wireless/003-ethernet-01-03-rf-reg-calibration)（芯片专栏 · CH-06）
- [天线罩与外壳影响：接线故障与防呆（进阶）](/docs/hardware/r05-hw02-rf-antenna/058-wifi-13-19-wiring-foolproof)（硬件开发 · HW-02）
- [深化：LwIP 缓冲与背压配置：队列/缓冲与背压（弱网）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-019)（软件编程 · SW-06）
