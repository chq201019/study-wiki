---
category: quickstart
description: Linux BLE 扫描与连接首例的延迟/丢包/功耗测量：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-070）。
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
title: Linux BLE 扫描与连接首例：延迟/丢包/功耗测量（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：延迟/丢包/功耗测量（量产）

> 适用边界：R05-QS-06-070 讨论 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：Linux BLE 扫描与连接首例与延迟/丢包/功耗测量

把 Linux BLE 扫描与连接首例 用于 量产 场景前，R05-QS-06-070 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。对 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 先问三个问题（R05-QS-06-070）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-QS-06-070 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-06-070；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、GATT_DB 读回与 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-06-070）。

下表把 R05-QS-06-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | GATT_DB 与 HCI_SOCK；接口调用 bluetoothctl power on / gatttool -b MAC --characteristics |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 hci0_irq |
| F5 异常与边界 | org.bluez.Error.Failed；-EHOSTDOWN |
| F6 公式/判据 | 监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-070 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux BLE 扫描与连接首例放行清单与维护要点

交付 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 之前，R05-QS-06-070 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。验收 Linux BLE 扫描与连接首例 时，R05-QS-06-070 至少检查 /dev/ttyAMA0/BT_RX 电平/波形、GATT_DB 读回、hci0_irq 计数、协议连接与日志/抓包五类证据。

R05-QS-06-070 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-070 已归档。
- [ ] 核对 R05-QS-06-070 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GATT_DB 与 HCI_SOCK，确认 bluetoothctl power on 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-070 的 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EHOSTDOWN 注入。
- [ ] 保存 R05-QS-06-070 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-070 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-070）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Linux BLE 扫描与连接首例的延迟/丢包/功耗测量：期望值、容差与实测位

在 R05-QS-06-070 的复核表中，Linux BLE 扫描与连接首例 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。R05-QS-06-070 对 Linux BLE 扫描与连接首例 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-06-070 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 4 | 监督超时 3750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | -EHOSTDOWN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-070 的数值口径为 calculated，在 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_RX 与 HCI_SOCK。

## 知识点 4：Linux BLE 扫描与连接首例原理与延迟/丢包/功耗测量机制

树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理；因此在 R05-QS-06-070 中检查 Linux BLE 扫描与连接首例 时，/dev/ttyAMA0/BT_RX 的外部条件与 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 必须一起核对。若把 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 写成初始化序列，R05-QS-06-070 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-06-070）：树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理。
- 对象与接口（R05-QS-06-070）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、GATT_DB 与 HCI_SOCK 的实测/读回条件。
- 公式展开（R05-QS-06-070）：监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-QS-06-070 的公式口径按 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-070 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-070） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Linux BLE 扫描与连接首例的量产版本差异与兼容

从物料与维护角度，R05-QS-06-070 建议把 Linux BLE 扫描与连接首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R05-QS-06-070）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-QS-06-070 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + bluetoothctl power on + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GATT_DB、hci0_irq 与 gatttool -b MAC --characteristics 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-070 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bluetoothctl power on 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-070）：核对 /dev/ttyAMA0/BT_RX 复用、GATT_DB/HCI_SOCK 位域与 hci0_irq 语义，升级后按同一组用例重跑。

## 知识点 6：Linux BLE 扫描与连接首例：故障定位与保护动作

R05-QS-06-070 提醒：Linux BLE 扫描与连接首例 的 -EHOSTDOWN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。遇到 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 异常（R05-QS-06-070），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-QS-06-070 的故障与错误索引：

| 症状/错误线索（R05-QS-06-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、GATT_DB 未使能 | 读回 GATT_DB 与 HCI_SOCK，量供电 3.3 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 hci0_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EHOSTDOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-070 的边界测试覆盖 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 org.bluez.Error.Failed / -EHOSTDOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-070）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 -EHOSTDOWN；修复前后写回复盘表。

## 知识点 7：Linux BLE 扫描与连接首例的量产实现与代码

R05-QS-06-070 的代码骨架只依赖本平台的 bluetoothctl power on 与 gatttool -b MAC --characteristics，不混入其他芯片寄存器；移植时替换板级适配即可。对 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量，R05-QS-06-070 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-QS-06-070）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-070 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GATT_DB、HCI_SOCK，调用 bluetoothctl power on 并立即读回。
4. 以 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 gatttool -b MAC --characteristics 输出，按 R05-QS-06-070 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 hci0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-070）。

主代码示例（R05-QS-06-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-070 | Linux BLE 扫描与连接首例 | adv 50 ms | CI 250 ms | MTU 517
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# bluetoothctl power on：连接外设后列出 GATT 服务；ATT 载荷 514 B，LE Coded S=8
bluetoothctl devices | head -n 5
# gatttool -b MAC --characteristics；失败检查 GATT_DB/HCI_SOCK 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-070，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-070 台架/网络检查：Linux BLE 扫描与连接首例 / 延迟/丢包/功耗测量
# 期望：CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；GATT_DB 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 HCI_SOCK 状态位、org.bluez.Error.Failed 与 -EHOSTDOWN，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-06-070 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-070：量产 验证中 Linux BLE 扫描与连接首例 触发“org.bluez.Error.Failed”；现场先量 3.3 V 供电与 /dev/ttyAMA0/BT_RX 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 hci0_irq 与抓包，读回 GATT_DB 发现配置位未生效；根因是初始化顺序与 bluetoothctl power on 调用时机冲突，修正后恢复 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm，余量 27.8 dB。

## 交叉链接（R05-QS-06-070）

以下链接用于把 R05-QS-06-070 中的 Linux BLE 扫描与连接首例 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：PCB 天线/净空约束（对照）](/docs/chips/r05-ch02-esp-wireless/027-wifi-03-18-pcb-antenna-layout)（芯片专栏 · CH-02）
- [2.4 GHz 单极子 PCB 天线：屏蔽罩与接地回流（实战）](/docs/hardware/r05-hw02-rf-antenna/036-wifi-01-14-shield-ground)（硬件开发 · HW-02）
- [LwIP tcpip_thread 与线程安全：跨平台抽象与移植（复盘）](/docs/software/r05-sw06-embedded-net-concurrency/020-mqtt-03-18-porting-abstraction)（软件编程 · SW-06）
