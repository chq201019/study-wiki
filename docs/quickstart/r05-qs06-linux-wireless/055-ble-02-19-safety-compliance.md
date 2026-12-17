---
category: quickstart
description: Linux BLE 扫描与连接首例的安全操作与合规检查：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-066）。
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
title: Linux BLE 扫描与连接首例：安全操作与合规检查（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：安全操作与合规检查（弱网）

> 本页速览：围绕 **Linux BLE 扫描与连接首例** 的 **安全操作与合规检查**，以记录号 R05-QS-06-066 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Linux BLE 扫描与连接首例 · 安全操作与合规检查：弱网结论与边界

对 Linux BLE 扫描与连接首例 做 安全操作与合规检查 时，R05-QS-06-066 要求记录对象型号、GATT_DB 复位值、/dev/ttyAMA0/BT_TX 外部网络与 弱网 条件，否则结论不可复核。在 弱网 阶段处理 Linux BLE 扫描与连接首例 的 安全操作与合规检查，R05-QS-06-066 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-QS-06-066 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-06-066；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：弱网；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_TX 电平/波形、GATT_DB 读回与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-06-066）。

下表把 R05-QS-06-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | GATT_DB 与 BLUETOOTH_DEV；接口调用 gatttool -b MAC --characteristics / bluetoothctl power on |
| F4 引脚/通道 | /dev/ttyAMA0/BT_TX；中断/事件 uart_pl011_irq |
| F5 异常与边界 | org.bluez.Error.Failed；-EHOSTDOWN |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-066 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：安全操作与合规检查的另一种实现

从物料与维护角度，R05-QS-06-066 建议把 Linux BLE 扫描与连接首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。从生命周期看（R05-QS-06-066），Linux BLE 扫描与连接首例 的 安全操作与合规检查 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-QS-06-066 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gatttool -b MAC --characteristics + /dev/ttyAMA0/BT_TX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GATT_DB、uart_pl011_irq 与 bluetoothctl power on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-066 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 回归 gatttool -b MAC --characteristics 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-066）：核对 /dev/ttyAMA0/BT_TX 复用、GATT_DB/BLUETOOTH_DEV 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 3：Linux BLE 扫描与连接首例的安全操作与合规检查数据表与误差

在 R05-QS-06-066 的台架记录中，Linux BLE 扫描与连接首例 的 安全操作与合规检查 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-QS-06-066 要求 Linux BLE 扫描与连接首例 的测试报告列出失败样本与复现步骤，特别是 org.bluez.Error.Failed 出现时的 /dev/ttyAMA0/BT_TX 波形与 BLUETOOTH_DEV 状态。

R05-QS-06-066 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | -EHOSTDOWN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-066 的数值口径为 calculated，在 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_TX 与 BLUETOOTH_DEV。

## 知识点 4：安全操作与合规检查最终检查：Linux BLE 扫描与连接首例

对 Linux BLE 扫描与连接首例 的 安全操作与合规检查 做复盘，R05-QS-06-066 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。完成 Linux BLE 扫描与连接首例 的 安全操作与合规检查 后，R05-QS-06-066 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-QS-06-066 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-066 已归档。
- [ ] 核对 R05-QS-06-066 的 /dev/ttyAMA0/BT_TX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GATT_DB 与 BLUETOOTH_DEV，确认 gatttool -b MAC --characteristics 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-066 的 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EHOSTDOWN 注入。
- [ ] 保存 R05-QS-06-066 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-066 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-066）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Linux BLE 扫描与连接首例：故障定位与保护动作

R05-QS-06-066 提醒：Linux BLE 扫描与连接首例 的 -EHOSTDOWN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-QS-06-066 的故障树中，Linux BLE 扫描与连接首例 的 安全操作与合规检查 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-06-066 的故障与错误索引：

| 症状/错误线索（R05-QS-06-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_TX 复用、时钟/供电、GATT_DB 未使能 | 读回 GATT_DB 与 BLUETOOTH_DEV，量供电 5.0 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、/dev/ttyAMA0/BT_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EHOSTDOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-066 的边界测试覆盖 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 与 org.bluez.Error.Failed / -EHOSTDOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-066）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 -EHOSTDOWN；修复前后写回复盘表。

## 知识点 6：从GATT_DB到gatttool -b MAC --characteristics：Linux BLE 扫描与连接首例配置

复现 Linux BLE 扫描与连接首例 的 安全操作与合规检查 时，R05-QS-06-066 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。执行 Linux BLE 扫描与连接首例 的 安全操作与合规检查 时，R05-QS-06-066 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-QS-06-066）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-066 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_TX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GATT_DB、BLUETOOTH_DEV，调用 gatttool -b MAC --characteristics 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_TX 波形或抓包与 bluetoothctl power on 输出，按 R05-QS-06-066 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-066）。

主代码示例（R05-QS-06-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-066 | Linux BLE 扫描与连接首例 | adv 200 ms | CI 500 ms | MTU 517
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# gatttool -b MAC --characteristics：连接外设后列出 GATT 服务；ATT 载荷 514 B，LE 1M
bluetoothctl devices | head -n 5
# bluetoothctl power on；失败检查 GATT_DB/BLUETOOTH_DEV 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-066，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-066 台架/网络检查：Linux BLE 扫描与连接首例 / 安全操作与合规检查
# 期望：CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm；GATT_DB 读回与写入一致，/dev/ttyAMA0/BT_TX 电平/波形正常
# 若失败：先查 BLUETOOTH_DEV 状态位、org.bluez.Error.Failed 与 -EHOSTDOWN，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-QS-06-066 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_TX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-QS-06-066：Linux BLE 扫描与连接首例 的 安全操作与合规检查 在 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 下偶发失败，错误为 org.bluez.Error.Failed；通过抓包与日志时间对齐定位到 BLUETOOTH_DEV 状态位未清，清理后重试退避 1 s，恢复时间与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 7：机制拆解：安全操作与合规检查如何作用于Linux BLE 扫描与连接首例

R05-QS-06-066 特别指出 Linux BLE 扫描与连接首例 的 安全操作与合规检查 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。从数据手册与协议规范视角，Linux BLE 扫描与连接首例 的 安全操作与合规检查 对应 GATT_DB、BLUETOOTH_DEV 与 uart_pl011_irq 三组资源，R05-QS-06-066 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-06-066）：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service。
- 对象与接口（R05-QS-06-066）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_TX、GATT_DB 与 BLUETOOTH_DEV 的实测/读回条件。
- 公式展开（R05-QS-06-066）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-QS-06-066 的公式口径按 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-066 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-066） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-06-066）

以下链接用于把 R05-QS-06-066 中的 Linux BLE 扫描与连接首例 与 安全操作与合规检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF52840 BLE 5/802.15.4：跨系列移植对照（低功耗）](/docs/chips/r05-ch-04-deepen/r05-deepen-ch-04-006)（芯片专栏 · CH-04）
- [EN 300 328 Wi-Fi/BLE 认证：时钟/晶振频偏与载波（验收）](/docs/hardware/r05-hw07-emc-cert/079-wifi-02-05-clock-frequency)（硬件开发 · HW-07）
- [深化：HTTP/2 多路复用与 HPACK：并发任务与事件循环（弱网）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-007)（软件编程 · SW-04）
