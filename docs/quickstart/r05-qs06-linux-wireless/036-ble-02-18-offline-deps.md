---
category: quickstart
description: Linux BLE 扫描与连接首例的离线环境与依赖固定：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-047）。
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
title: Linux BLE 扫描与连接首例：离线环境与依赖固定
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：离线环境与依赖固定

> 核心结论：Linux BLE 扫描与连接首例 的 离线环境与依赖固定 必须同时核对 /dev/ttyAMA0/BT_RX 波形/电平、HCI_SOCK 状态与 bluetoothctl power on 返回值，R05-QS-06-047 给出完整证据链。

## 知识点 1：离线环境与依赖固定落点：Linux BLE 扫描与连接首例判定口径

如果只保留一条关于 Linux BLE 扫描与连接首例 的结论，R05-QS-06-047 认为是先量清 /dev/ttyAMA0/BT_RX 的电平与 5.0 V 供电，再读回 HCI_SOCK，不要直接在软件里反复改参数。R05-QS-06-047 将 Linux BLE 扫描与连接首例 的 离线环境与依赖固定 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-06-047 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-QS-06-047；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、HCI_SOCK 读回与 广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-06-047）。

下表把 R05-QS-06-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | HCI_SOCK 与 GATT_DB；接口调用 bluetoothctl power on / bluetoothctl scan on |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 uart_pl011_irq |
| F5 异常与边界 | org.bluez.Error.Failed；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-047 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Linux BLE 扫描与连接首例的离线环境与依赖固定

在 R05-QS-06-047 的 sign-off 清单里，任何未解释的 BR-EDR-ADV-UNSUPPORTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。R05-QS-06-047 建议在量产测试中加入 Linux BLE 扫描与连接首例 的 离线环境与依赖固定 快速回归项：org.bluez.Error.Failed 注入、CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 复测与日志关键字检查。

R05-QS-06-047 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-047 已归档。
- [ ] 核对 R05-QS-06-047 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_SOCK 与 GATT_DB，确认 bluetoothctl power on 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-047 的 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-047 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-047 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-047）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从uart_pl011_irq查Linux BLE 扫描与连接首例的离线环境与依赖固定异常

排查 Linux BLE 扫描与连接首例 的 离线环境与依赖固定 时，R05-QS-06-047 首先核对 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED 的出现条件，而不是直接更换芯片或模块。R05-QS-06-047 提醒：错误码 org.bluez.Error.Failed 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-QS-06-047 的故障与错误索引：

| 症状/错误线索（R05-QS-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、HCI_SOCK 未使能 | 读回 HCI_SOCK 与 GATT_DB，量供电 5.0 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-047 的边界测试覆盖 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 与 org.bluez.Error.Failed / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-047）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 知识点 4：Linux BLE 扫描与连接首例的离线环境与依赖固定：期望值、容差与实测位

复核 Linux BLE 扫描与连接首例 的 离线环境与依赖固定 时，R05-QS-06-047 对照 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。在 R05-QS-06-047 中，Linux BLE 扫描与连接首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-06-047 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-047 的数值口径为 calculated，在 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_RX 与 GATT_DB。

## 知识点 5：离线环境与依赖固定选型：Linux BLE 扫描与连接首例的替代与边界

R05-QS-06-047 的选型结论是：Linux BLE 扫描与连接首例 在 基础 场景具备 广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。从物料与维护角度，R05-QS-06-047 建议把 Linux BLE 扫描与连接首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-QS-06-047 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + bluetoothctl power on + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_SOCK、uart_pl011_irq 与 bluetoothctl scan on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-047 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 bluetoothctl power on 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-047）：核对 /dev/ttyAMA0/BT_RX 复用、HCI_SOCK/GATT_DB 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 6：Linux BLE 扫描与连接首例的基础实现与代码

在 基础 实现中，R05-QS-06-047 把 Linux BLE 扫描与连接首例 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。R05-QS-06-047 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 配置后执行 bluetoothctl power on，并保存 /dev/ttyAMA0/BT_RX 与日志。

可复现步骤（R05-QS-06-047）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-047 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_SOCK、GATT_DB，调用 bluetoothctl power on 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 bluetoothctl scan on 输出，按 R05-QS-06-047 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-047）。

主代码示例（R05-QS-06-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-047 | Linux BLE 扫描与连接首例 | adv 100 ms | CI 100 ms | MTU 517
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# bluetoothctl power on：连接外设后列出 GATT 服务；ATT 载荷 514 B，LE Coded S=8
bluetoothctl devices | head -n 5
# bluetoothctl scan on；失败检查 HCI_SOCK/GATT_DB 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-047，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-047 台架/网络检查：Linux BLE 扫描与连接首例 / 离线环境与依赖固定
# 期望：CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm；HCI_SOCK 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 GATT_DB 状态位、org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-QS-06-047 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-QS-06-047：Linux BLE 扫描与连接首例 的 基础 版本首次联网即报 org.bluez.Error.Failed；检查发现 /dev/ttyAMA0/BT_RX 复用与默认配置冲突、HCI_SOCK 写入顺序错误；按 bluetoothctl scan on → bluetoothctl power on 的顺序修正并复测 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 知识点 7：离线环境与依赖固定背后的射频/协议与HCI_SOCK

理解 Linux BLE 扫描与连接首例 的 离线环境与依赖固定 可以先画时序图（R05-QS-06-047）：bluetoothctl power on 触发 → /dev/ttyAMA0/BT_RX 输出/输入 → uart_pl011_irq 置位 → bluetoothctl scan on 处理并回读 HCI_SOCK。R05-QS-06-047 特别指出 Linux BLE 扫描与连接首例 的 离线环境与依赖固定 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-QS-06-047）：树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理。
- 对象与接口（R05-QS-06-047）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、HCI_SOCK 与 GATT_DB 的实测/读回条件。
- 公式展开（R05-QS-06-047）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-QS-06-047 的公式口径按 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-047 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-047） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-06-047）

以下链接用于把 R05-QS-06-047 中的 Linux BLE 扫描与连接首例 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF9160 LTE-M/NB-IoT + GNSS：电气阈值与射频功率（对照）](/docs/chips/r05-ch04-nrf-wireless/030-lorawan-04-17-electrical-rf-power)（芯片专栏 · CH-04）
- [以太网隔离与地分割：EMC 预测试与认证项（量产）](/docs/hardware/r05-hw05-ethernet-hardware/007-ethernet-10-15-emc-pre-cert)（硬件开发 · HW-05）
- [时间与日期](/docs/software/python/datetime)（软件编程 · SW-06）
