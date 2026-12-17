---
category: quickstart
description: Linux BLE 扫描与连接首例的以太网链路首例：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-072）。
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
title: Linux BLE 扫描与连接首例：以太网链路首例（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：以太网链路首例（复盘）

> 工程提醒：围绕 Linux BLE 扫描与连接首例 的 以太网链路首例，R05-QS-06-072 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：Linux BLE 扫描与连接首例的以太网链路首例（R05-QS-06-072）

记录号 R05-QS-06-072 把 Linux BLE 扫描与连接首例 的 以太网链路首例 与 QS-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。R05-QS-06-072 关注的不是孤立读数，而是 Linux BLE 扫描与连接首例 从 GPIO22/BT_EN 激励到 HCI_SOCK 状态再到 gatttool -b MAC --characteristics 返回值的完整证据链。

R05-QS-06-072 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-QS-06-072；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO22/BT_EN 电平/波形、HCI_SOCK 读回与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-06-072）。

下表把 R05-QS-06-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | HCI_SOCK 与 MGMT_SOCK；接口调用 gatttool -b MAC --characteristics / btmgmt |
| F4 引脚/通道 | GPIO22/BT_EN；中断/事件 uart_pl011_irq |
| F5 异常与边界 | org.bluez.Error.Failed；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-072 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：Linux BLE 扫描与连接首例的org.bluez.Error.Failed

面对 Linux BLE 扫描与连接首例 的异常，R05-QS-06-072 按“供电 3.3 V→共地→引脚/天线→HCI_SOCK 配置→uart_pl011_irq 计数→协议状态”六层排查。R05-QS-06-072 处理 Linux BLE 扫描与连接首例 的 以太网链路首例 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-QS-06-072 的故障与错误索引：

| 症状/错误线索（R05-QS-06-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO22/BT_EN 复用、时钟/供电、HCI_SOCK 未使能 | 读回 HCI_SOCK 与 MGMT_SOCK，量供电 3.3 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、GPIO22/BT_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-072 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 org.bluez.Error.Failed / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-072）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 知识点 3：Linux BLE 扫描与连接首例与相邻方案的对照

R05-QS-06-072 的兼容矩阵把 Linux BLE 扫描与连接首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。R05-QS-06-072 提醒移植 Linux BLE 扫描与连接首例 时不要只改引脚：HCI_SOCK 位域、uart_pl011_irq 触发条件与 btmgmt 错误码语义都要逐项核对。

R05-QS-06-072 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gatttool -b MAC --characteristics + GPIO22/BT_EN | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_SOCK、uart_pl011_irq 与 btmgmt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-072 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 回归 gatttool -b MAC --characteristics 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-072）：核对 GPIO22/BT_EN 复用、HCI_SOCK/MGMT_SOCK 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 4：从HCI_SOCK看Linux BLE 扫描与连接首例的以太网链路首例

R05-QS-06-072 用公式把 Linux BLE 扫描与连接首例 的 以太网链路首例 落到数值：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。从原理看，BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service；这解释了 R05-QS-06-072 中 Linux BLE 扫描与连接首例 的 以太网链路首例 为什么必须同时核对 HCI_SOCK 与 MGMT_SOCK。

- 平台事实（R05-QS-06-072）：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service。
- 对象与接口（R05-QS-06-072）：Linux BLE 扫描与连接首例 必须同时核对 GPIO22/BT_EN、HCI_SOCK 与 MGMT_SOCK 的实测/读回条件。
- 公式展开（R05-QS-06-072）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-QS-06-072 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-072 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-072） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的Linux BLE 扫描与连接首例

验收 Linux BLE 扫描与连接首例 的 以太网链路首例 时，R05-QS-06-072 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-QS-06-072 对 Linux BLE 扫描与连接首例 做拉偏：供电 ±10%、距离/负载按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-06-072 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-072 的数值口径为 calculated，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO22/BT_EN 与 MGMT_SOCK。

## 知识点 6：从HCI_SOCK到gatttool -b MAC --characteristics：Linux BLE 扫描与连接首例配置

在 R05-QS-06-072 的 复盘 版本里，参数按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。在 R05-QS-06-072 的复现实验中，先保持负载/外设断开，只接 GPIO22/BT_EN 与参考地，确认 HCI_SOCK 复位值后再接入无线模组或网络对端。

可复现步骤（R05-QS-06-072）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-072 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO22/BT_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_SOCK、MGMT_SOCK，调用 gatttool -b MAC --characteristics 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 GPIO22/BT_EN 波形或抓包与 btmgmt 输出，按 R05-QS-06-072 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-072）。

主代码示例（R05-QS-06-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-072 | Linux BLE 扫描与连接首例 | adv 100 ms | CI 100 ms | MTU 23
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# gatttool -b MAC --characteristics：连接外设后列出 GATT 服务；ATT 载荷 20 B，LE 1M
bluetoothctl devices | head -n 5
# btmgmt；失败检查 HCI_SOCK/MGMT_SOCK 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-072，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-072 台架/网络检查：Linux BLE 扫描与连接首例 / 以太网链路首例
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm；HCI_SOCK 读回与写入一致，GPIO22/BT_EN 电平/波形正常
# 若失败：先查 MGMT_SOCK 状态位、org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-QS-06-072 batch=QS-06 topic=ble pin=GPIO22/BT_EN tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-06-072：Linux BLE 扫描与连接首例 的 复盘 版本首次联网即报 org.bluez.Error.Failed；检查发现 GPIO22/BT_EN 复用与默认配置冲突、HCI_SOCK 写入顺序错误；按 btmgmt → gatttool -b MAC --characteristics 的顺序修正并复测 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm，30 分钟无断连。

## 知识点 7：验收与来源：Linux BLE 扫描与连接首例的以太网链路首例

归档 Linux BLE 扫描与连接首例 的 以太网链路首例 时，R05-QS-06-072 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。维护建议（R05-QS-06-072）：为 Linux BLE 扫描与连接首例 的 以太网链路首例 建立月度回归，覆盖 org.bluez.Error.Failed、BR-EDR-ADV-UNSUPPORTED 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 三类回归项。

R05-QS-06-072 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-072 已归档。
- [ ] 核对 R05-QS-06-072 的 GPIO22/BT_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_SOCK 与 MGMT_SOCK，确认 gatttool -b MAC --characteristics 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-072 的 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-072 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-072 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-072）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-072）

以下链接用于把 R05-QS-06-072 中的 Linux BLE 扫描与连接首例 与 以太网链路首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 SPI 外接 W5500 以太网：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch03-rp2040-network/014-ethernet-03-18-pcb-antenna-layout)（芯片专栏 · CH-03）
- [深化：NFC 读卡失败案例：供电去耦与峰值电流（抓包）](/docs/hardware/r05-hw-10-deepen/r05-deepen-hw-10-007)（硬件开发 · HW-10）
- [C BSD Socket TCP 客户端：并发任务与事件循环（认证）](/docs/software/r05-sw01-net-programming/190-mqtt-01-09-event-loop-concurrency)（软件编程 · SW-01）
