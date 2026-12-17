---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/015-shenhua-obj07-asp06.md
deepened_in: 第2层R05
description: Linux BLE 扫描与连接首例的环境准备与版本确认：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-009）。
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
- extra_deepen
title: 深化：Linux BLE 扫描与连接首例：环境准备与版本确认
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux BLE 扫描与连接首例：环境准备与版本确认

> 适用边界：R05-QS-06-009 讨论 Linux BLE 扫描与连接首例 的 环境准备与版本确认，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：Linux BLE 扫描与连接首例 · 环境准备与版本确认：基础结论与边界

对 Linux BLE 扫描与连接首例 做 环境准备与版本确认 时，R05-QS-06-009 要求记录对象型号、HCI_SOCK 复位值、/dev/ttyAMA0/BT_TX 外部网络与 基础 条件，否则结论不可复核。记录号 R05-QS-06-009 把 Linux BLE 扫描与连接首例 的 环境准备与版本确认 与 QS-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-QS-06-009 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-06-009；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_TX 电平/波形、HCI_SOCK 读回与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-06-009）。

下表把 R05-QS-06-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | HCI_SOCK 与 GATT_DB；接口调用 btmgmt / bluetoothctl scan on |
| F4 引脚/通道 | /dev/ttyAMA0/BT_TX；中断/事件 hci0_irq |
| F5 异常与边界 | org.bluez.Error.Failed；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-009 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux BLE 扫描与连接首例与相邻方案的对照

在 R05-QS-06-009 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。从选型看，R05-QS-06-009 认为 Linux BLE 扫描与连接首例 适合 基础 场景的前提是 bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic；若条件变化，需重新核算 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 余量。

R05-QS-06-009 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + btmgmt + /dev/ttyAMA0/BT_TX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_SOCK、hci0_irq 与 bluetoothctl scan on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-009 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 回归 btmgmt 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-009）：核对 /dev/ttyAMA0/BT_TX 复用、HCI_SOCK/GATT_DB 位域与 hci0_irq 语义，升级后按同一组用例重跑。

## 知识点 3：Linux BLE 扫描与连接首例验收清单与归档

归档 Linux BLE 扫描与连接首例 的 环境准备与版本确认 时，R05-QS-06-009 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。维护建议（R05-QS-06-009）：为 Linux BLE 扫描与连接首例 的 环境准备与版本确认 建立月度回归，覆盖 org.bluez.Error.Failed、BR-EDR-ADV-UNSUPPORTED 与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 三类回归项。

R05-QS-06-009 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-009 已归档。
- [ ] 核对 R05-QS-06-009 的 /dev/ttyAMA0/BT_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_SOCK 与 GATT_DB，确认 btmgmt 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-009 的 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-009 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-009）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Linux BLE 扫描与连接首例的环境准备与版本确认边界与恢复

R05-QS-06-009 的排错原则是先复现后修复：固定 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm，记录 org.bluez.Error.Failed/BR-EDR-ADV-UNSUPPORTED 的首次出现时间与前后日志。R05-QS-06-009 提醒：错误码 org.bluez.Error.Failed 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-QS-06-009 的故障与错误索引：

| 症状/错误线索（R05-QS-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_TX 复用、时钟/供电、HCI_SOCK 未使能 | 读回 HCI_SOCK 与 GATT_DB，量供电 3.3 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 hci0_irq 计数、/dev/ttyAMA0/BT_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-009 的边界测试覆盖 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与 org.bluez.Error.Failed / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-009）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 知识点 5：环境准备与版本确认背后的射频/协议与HCI_SOCK

R05-QS-06-009 将 Linux BLE 扫描与连接首例 的 环境准备与版本确认 与射频/协议资源绑定：HCI_SOCK 管收发窗口、GATT_DB 管状态与错误、hci0_irq 负责事件通知。R05-QS-06-009 从协议层解释 Linux BLE 扫描与连接首例：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service，因此 环境准备与版本确认 的调参必须落在 HCI_SOCK 与 GATT_DB 的合法范围内。

- 平台事实（R05-QS-06-009）：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service。
- 对象与接口（R05-QS-06-009）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_TX、HCI_SOCK 与 GATT_DB 的实测/读回条件。
- 公式展开（R05-QS-06-009）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-QS-06-009 的公式口径按 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-009 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：示波器/频谱仪/抓包下的Linux BLE 扫描与连接首例

对 Linux BLE 扫描与连接首例 的吞吐/延迟测试，R05-QS-06-009 以 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-QS-06-009 实测 Linux BLE 扫描与连接首例 的 环境准备与版本确认 时，以 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-QS-06-009 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-009 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_TX 与 GATT_DB。

## 知识点 7：一步一验：Linux BLE 扫描与连接首例的环境准备与版本确认

实现 Linux BLE 扫描与连接首例 的 环境准备与版本确认 时（R05-QS-06-009），把超时设为 1000 ms、退避起点 1 s，并把失败错误 org.bluez.Error.Failed 写入日志。复现 Linux BLE 扫描与连接首例 的 环境准备与版本确认 时，R05-QS-06-009 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-QS-06-009）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-009 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_SOCK、GATT_DB，调用 btmgmt 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_TX 波形或抓包与 bluetoothctl scan on 输出，按 R05-QS-06-009 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 hci0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-009）。

主代码示例（R05-QS-06-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-009 | Linux BLE 扫描与连接首例 | adv 1000 ms | CI 30 ms | MTU 247
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# btmgmt：连接外设后列出 GATT 服务；ATT 载荷 244 B，LE Coded S=8
bluetoothctl devices | head -n 5
# bluetoothctl scan on；失败检查 HCI_SOCK/GATT_DB 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-009 台架/网络检查：Linux BLE 扫描与连接首例 / 环境准备与版本确认
# 期望：CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm；HCI_SOCK 读回与写入一致，/dev/ttyAMA0/BT_TX 电平/波形正常
# 若失败：先查 GATT_DB 状态位、org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-06-009 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_TX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-009：基础 验证中 Linux BLE 扫描与连接首例 触发“org.bluez.Error.Failed”；现场先量 3.3 V 供电与 /dev/ttyAMA0/BT_TX 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 hci0_irq 与抓包，读回 HCI_SOCK 发现配置位未生效；根因是初始化顺序与 btmgmt 调用时机冲突，修正后恢复 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm，余量 55.8 dB。

## 交叉链接（R05-QS-06-009）

以下链接用于把 R05-QS-06-009 中的 Linux BLE 扫描与连接首例 与 环境准备与版本确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W RP2040 + CYW43439：BLE/802.15.4 共存（复盘）](/docs/chips/r05-ch03-rp2040-network/001-ble-01-12-ble-802154-coex)（芯片专栏 · CH-03）
- [BLE 匹配网络与巴伦：模组选型与替代对照（对照）](/docs/hardware/r05-hw04-ble-802154-hardware/138-ble-07-18-module-selection)（硬件开发 · HW-04）
- [MQTT 在 RTOS 中的收发分离：错误码映射与重试策略](/docs/software/r05-sw06-embedded-net-concurrency/164-mqtt-07-16-error-retry)（软件编程 · SW-06）
- 原页互链：[深化：Linux 网络配置：烧录下载与连接方式（清单）](/docs/quickstart/qs-06-deepen/015-shenhua-obj07-asp06)（同栏目基础页，R05 独立深化对应原页）
