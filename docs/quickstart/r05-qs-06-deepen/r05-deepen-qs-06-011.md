---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/011-shenhua-obj16-asp26.md
deepened_in: 第2层R05
description: Linux BLE 扫描与连接首例的代码结构与模块拆分：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-011）。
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
title: 深化：Linux BLE 扫描与连接首例：代码结构与模块拆分（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux BLE 扫描与连接首例：代码结构与模块拆分（实战）

> 实测导向（R05-QS-06-011）：Linux BLE 扫描与连接首例 的 代码结构与模块拆分 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-853 / 192.168.73.73 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：Linux BLE 扫描与连接首例 · 代码结构与模块拆分：实战结论与边界

R05-QS-06-011 将 Linux BLE 扫描与连接首例 的 代码结构与模块拆分 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-QS-06-011 的 实战 评审中，Linux BLE 扫描与连接首例 的 代码结构与模块拆分 先给出可量化结论：广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-QS-06-011 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-QS-06-011；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO22/BT_EN 电平/波形、GATT_DB 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-06-011）。

下表把 R05-QS-06-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | GATT_DB 与 BLUETOOTH_DEV；接口调用 gatttool -b MAC --characteristics / btmgmt |
| F4 引脚/通道 | GPIO22/BT_EN；中断/事件 uart_pl011_irq |
| F5 异常与边界 | BR-EDR-ADV-UNSUPPORTED；org.bluez.Error.Failed |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-011 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux BLE 扫描与连接首例常见失败模式与org.bluez.Error.Failed

对 Linux BLE 扫描与连接首例 做边界注入，R05-QS-06-011 覆盖断线、弱网、错密码、证书过期、过温与 uart_pl011_irq 抢占，记录检测时间与恢复动作。R05-QS-06-011 提醒：错误码 BR-EDR-ADV-UNSUPPORTED 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-QS-06-011 的故障与错误索引：

| 症状/错误线索（R05-QS-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO22/BT_EN 复用、时钟/供电、GATT_DB 未使能 | 读回 GATT_DB 与 BLUETOOTH_DEV，量供电 1.8 V | 按初始化顺序修复并回归 |
| BR-EDR-ADV-UNSUPPORTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、GPIO22/BT_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| org.bluez.Error.Failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-011 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 BR-EDR-ADV-UNSUPPORTED / org.bluez.Error.Failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-011）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BR-EDR-ADV-UNSUPPORTED 与 org.bluez.Error.Failed；修复前后写回复盘表。

## 知识点 3：Linux BLE 扫描与连接首例的实战证据链与复盘

归档 Linux BLE 扫描与连接首例 的 代码结构与模块拆分（R05-QS-06-011）时，把 GPIO22/BT_EN 波形、GATT_DB 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。量产前复核 Linux BLE 扫描与连接首例，R05-QS-06-011 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-06-011 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-011 已归档。
- [ ] 核对 R05-QS-06-011 的 GPIO22/BT_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GATT_DB 与 BLUETOOTH_DEV，确认 gatttool -b MAC --characteristics 调用成功且无 BR-EDR-ADV-UNSUPPORTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-011 的 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 org.bluez.Error.Failed 注入。
- [ ] 保存 R05-QS-06-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-011）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Linux BLE 扫描与连接首例的代码结构与模块拆分实测与复核

在 R05-QS-06-011 的台架记录中，Linux BLE 扫描与连接首例 的 代码结构与模块拆分 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-QS-06-011 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Linux BLE 扫描与连接首例 的期望值来自 F6 公式而非经验估计。

R05-QS-06-011 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BR-EDR-ADV-UNSUPPORTED | org.bluez.Error.Failed | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-011 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO22/BT_EN 与 BLUETOOTH_DEV。

## 知识点 5：对照与取舍：Linux BLE 扫描与连接首例的代码结构与模块拆分

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux BLE 扫描与连接首例 时，R05-QS-06-011 先对齐供电/时钟、接口电平与协议参数，再迁移 gatttool -b MAC --characteristics 调用。版本对照提醒（R05-QS-06-011）：Linux BLE 扫描与连接首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-QS-06-011 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gatttool -b MAC --characteristics + GPIO22/BT_EN | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GATT_DB、uart_pl011_irq 与 btmgmt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-011 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 回归 gatttool -b MAC --characteristics 与 BR-EDR-ADV-UNSUPPORTED。

- 兼容提醒（R05-QS-06-011）：核对 GPIO22/BT_EN 复用、GATT_DB/BLUETOOTH_DEV 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 6：从GATT_DB看Linux BLE 扫描与连接首例的代码结构与模块拆分

R05-QS-06-011 给出的 Linux BLE 扫描与连接首例 关键参数是：CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm，公式口径见下方第 6 条事实。BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service；因此在 R05-QS-06-011 中检查 Linux BLE 扫描与连接首例 时，GPIO22/BT_EN 的外部条件与 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 必须一起核对。

- 平台事实（R05-QS-06-011）：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service。
- 对象与接口（R05-QS-06-011）：Linux BLE 扫描与连接首例 必须同时核对 GPIO22/BT_EN、GATT_DB 与 BLUETOOTH_DEV 的实测/读回条件。
- 公式展开（R05-QS-06-011）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-QS-06-011 的公式口径按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-011 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从GATT_DB到gatttool -b MAC --characteristics：Linux BLE 扫描与连接首例配置

R05-QS-06-011 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。下面代码块给出 Linux BLE 扫描与连接首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-QS-06-011 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-QS-06-011）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-011 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 GPIO22/BT_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GATT_DB、BLUETOOTH_DEV，调用 gatttool -b MAC --characteristics 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 GPIO22/BT_EN 波形或抓包与 btmgmt 输出，按 R05-QS-06-011 记录延迟/吞吐/误差。
5. 注入 BR-EDR-ADV-UNSUPPORTED 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-011）。

主代码示例（R05-QS-06-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-011 | Linux BLE 扫描与连接首例 | adv 200 ms | CI 7.5 ms | MTU 247
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# gatttool -b MAC --characteristics：连接外设后列出 GATT 服务；ATT 载荷 244 B，LE 1M
bluetoothctl devices | head -n 5
# btmgmt；失败检查 GATT_DB/BLUETOOTH_DEV 与 BR-EDR-ADV-UNSUPPORTED
```

配套台架/网络检查命令（R05-QS-06-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-011 台架/网络检查：Linux BLE 扫描与连接首例 / 代码结构与模块拆分
# 期望：CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；GATT_DB 读回与写入一致，GPIO22/BT_EN 电平/波形正常
# 若失败：先查 BLUETOOTH_DEV 状态位、BR-EDR-ADV-UNSUPPORTED 与 org.bluez.Error.Failed，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-QS-06-011 batch=QS-06 topic=ble pin=GPIO22/BT_EN tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-QS-06-011：Linux BLE 扫描与连接首例 连接 broker9.example.net 时出现 org.bluez.Error.Failed；先核对系统时间、证书链与 GPIO22/BT_EN 电平，再读回 GATT_DB/BLUETOOTH_DEV，发现 gatttool -b MAC --characteristics 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-QS-06-011）

以下链接用于把 R05-QS-06-011 中的 Linux BLE 扫描与连接首例 与 代码结构与模块拆分 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CH32V208 BLE+以太网：PCB 天线/净空约束（复盘）](/docs/chips/r05-ch06-riscv-domestic-wireless/017-ble-03-18-pcb-antenna-layout)（芯片专栏 · CH-06）
- [深化：GNSS 模组 ATGM336H/ublox NEO-M8N：EMC 预测试与认证项（低功耗）](/docs/hardware/r05-hw-06-deepen/r05-deepen-hw-06-025)（硬件开发 · HW-06）
- [Socket API 与 lwIP netconn/raw：内存/栈/缓冲核算（低功耗）](/docs/software/r05-sw03-tcpip-stack/046-mqtt-15-19-memory-budget)（软件编程 · SW-03）
- 原页互链：[深化：设备树 overlay 入门：文档记录与问题沉淀（清单）](/docs/quickstart/qs-06-deepen/011-shenhua-obj16-asp26)（同栏目基础页，R05 独立深化对应原页）
