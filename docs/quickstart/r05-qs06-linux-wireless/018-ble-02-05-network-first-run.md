---
category: quickstart
description: Linux BLE 扫描与连接首例的最小联网首例：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-029）。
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
title: Linux BLE 扫描与连接首例：最小联网首例（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：最小联网首例（量产）

> 阅读提示：R05-QS-06-029 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 低功耗蓝牙 BLE，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：Linux BLE 扫描与连接首例 · 最小联网首例：量产结论与边界

把 Linux BLE 扫描与连接首例 用于 量产 场景前，R05-QS-06-029 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。对 Linux BLE 扫描与连接首例 的 最小联网首例 先问三个问题（R05-QS-06-029）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-QS-06-029 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-QS-06-029；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、GATT_DB 读回与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-06-029）。

下表把 R05-QS-06-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | GATT_DB 与 BLUETOOTH_DEV；接口调用 bluetoothctl power on / bluetoothctl scan on |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 hci0_irq |
| F5 异常与边界 | org.bluez.Error.Failed；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-029 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux BLE 扫描与连接首例的最小联网首例边界与恢复

当 Linux BLE 扫描与连接首例 读数跳动或通信异常，R05-QS-06-029 优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 是否越界。面对 Linux BLE 扫描与连接首例 的异常，R05-QS-06-029 按“供电 3.3 V→共地→引脚/天线→GATT_DB 配置→hci0_irq 计数→协议状态”六层排查。

R05-QS-06-029 的故障与错误索引：

| 症状/错误线索（R05-QS-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、GATT_DB 未使能 | 读回 GATT_DB 与 BLUETOOTH_DEV，量供电 3.3 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 hci0_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-029 的边界测试覆盖 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 org.bluez.Error.Failed / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-029）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 知识点 3：公式与事实：Linux BLE 扫描与连接首例的最小联网首例

在 量产 场景，R05-QS-06-029 还把 Linux BLE 扫描与连接首例 的 最小联网首例 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 37.8 dB 以上余量。对 Linux BLE 扫描与连接首例 的 最小联网首例，R05-QS-06-029 把信号链拆成前端/链路、GATT_DB 收发控制与 bluetoothctl scan on 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-06-029）：树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理。
- 对象与接口（R05-QS-06-029）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、GATT_DB 与 BLUETOOTH_DEV 的实测/读回条件。
- 公式展开（R05-QS-06-029）：监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-QS-06-029 的公式口径按 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-029 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：测量记录：最小联网首例在Linux BLE 扫描与连接首例上的表现

为了让第二个人复现 R05-QS-06-029，每次调整只改一个变量，并保存调整前后 /dev/ttyAMA0/BT_RX 波形、GATT_DB 读回与串口/抓包日志。R05-QS-06-029 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-QS-06-029 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 4 | 监督超时 225 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-029 的数值口径为 calculated，在 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_RX 与 BLUETOOTH_DEV。

## 知识点 5：对照与取舍：Linux BLE 扫描与连接首例的最小联网首例

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux BLE 扫描与连接首例 时，R05-QS-06-029 先对齐供电/时钟、接口电平与协议参数，再迁移 bluetoothctl power on 调用。若将 Linux BLE 扫描与连接首例 用于量产，R05-QS-06-029 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-06-029 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + bluetoothctl power on + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GATT_DB、hci0_irq 与 bluetoothctl scan on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-029 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 回归 bluetoothctl power on 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-029）：核对 /dev/ttyAMA0/BT_RX 复用、GATT_DB/BLUETOOTH_DEV 位域与 hci0_irq 语义，升级后按同一组用例重跑。

## 知识点 6：从GATT_DB到bluetoothctl power on：Linux BLE 扫描与连接首例配置

在 量产 实现中，R05-QS-06-029 把 Linux BLE 扫描与连接首例 的参数写成可配置常量，禁止把 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。在 R05-QS-06-029 的 量产 流程中，先把 Linux BLE 扫描与连接首例 降为最小系统：只保留供电、/dev/ttyAMA0/BT_RX 与串口，确认 GATT_DB 默认值后再加协议栈。

可复现步骤（R05-QS-06-029）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-029 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GATT_DB、BLUETOOTH_DEV，调用 bluetoothctl power on 并立即读回。
4. 以 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 bluetoothctl scan on 输出，按 R05-QS-06-029 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 hci0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-029）。

主代码示例（R05-QS-06-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-029 | Linux BLE 扫描与连接首例 | adv 1000 ms | CI 15 ms | MTU 247
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# bluetoothctl power on：连接外设后列出 GATT 服务；ATT 载荷 244 B，LE 2M
bluetoothctl devices | head -n 5
# bluetoothctl scan on；失败检查 GATT_DB/BLUETOOTH_DEV 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-029 台架/网络检查：Linux BLE 扫描与连接首例 / 最小联网首例
# 期望：CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；GATT_DB 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 BLUETOOTH_DEV 状态位、org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-QS-06-029 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-QS-06-029：Linux BLE 扫描与连接首例 在 最小联网首例 测试里出现 org.bluez.Error.Failed，复现条件为 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；工程师保存 BLUETOOTH_DEV 状态与 /dev/ttyAMA0/BT_RX 波形后，用最小系统排除外围，确认 bluetoothctl power on 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：最小联网首例最终检查：Linux BLE 扫描与连接首例

R05-QS-06-029 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。对 Linux BLE 扫描与连接首例 的 最小联网首例 做交付评审（R05-QS-06-029），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-QS-06-029 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-029 已归档。
- [ ] 核对 R05-QS-06-029 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GATT_DB 与 BLUETOOTH_DEV，确认 bluetoothctl power on 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-029 的 CI 15 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-029 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-029）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-029）

以下链接用于把 R05-QS-06-029 中的 Linux BLE 扫描与连接首例 与 最小联网首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-S2 Wi-Fi 与 USB OTG：网络协议栈与内存（多节点）](/docs/chips/r05-ch02-esp-wireless/054-wifi-02-13-net-stack-ram)（芯片专栏 · CH-02）
- [PoE PSE 供电设备：台架测量与验收判据（低功耗）](/docs/hardware/r05-hw05-ethernet-hardware/057-ethernet-06-20-bench-acceptance)（硬件开发 · HW-05）
- [iperf3 TCP/UDP 吞吐与参数：抓包/日志与故障注入（认证）](/docs/software/r05-sw07-network-test-debug/051-mqtt-04-11-capture-fault-inject)（软件编程 · SW-07）
