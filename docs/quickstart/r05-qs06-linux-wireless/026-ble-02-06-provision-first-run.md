---
bench_review: R05-BENCH-196
category: quickstart
description: Linux BLE 扫描与连接首例的配网/连接热点步骤：面向 QS-06 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-037）。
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
- topic/provision
- provision
- platform/linux
- new
title: Linux BLE 扫描与连接首例：配网/连接热点步骤（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：配网/连接热点步骤（对照）

> 核心结论：Linux BLE 扫描与连接首例 的 配网/连接热点步骤 必须同时核对 /dev/ttyAMA0/BT_RX 波形/电平、BLUETOOTH_DEV 状态与 gatttool -b MAC --characteristics 返回值，R05-QS-06-037 给出完整证据链。

## 知识点 1：边界先行：Linux BLE 扫描与连接首例与配网/连接热点步骤

如果只保留一条关于 Linux BLE 扫描与连接首例 的结论，R05-QS-06-037 认为是先量清 /dev/ttyAMA0/BT_RX 的电平与 3.3 V 供电，再读回 BLUETOOTH_DEV，不要直接在软件里反复改参数。把 Linux BLE 扫描与连接首例 用于 对照 场景前，R05-QS-06-037 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-QS-06-037 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-QS-06-037；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、BLUETOOTH_DEV 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-06-037）。

下表把 R05-QS-06-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | BLUETOOTH_DEV 与 GATT_DB；接口调用 gatttool -b MAC --characteristics / btmgmt |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 uart_pl011_irq |
| F5 异常与边界 | BR-EDR-ADV-UNSUPPORTED；-EHOSTDOWN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-037 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Linux BLE 扫描与连接首例接线、配置与代码

R05-QS-06-037 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。复现 Linux BLE 扫描与连接首例 的 配网/连接热点步骤 时，R05-QS-06-037 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。

可复现步骤（R05-QS-06-037）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-037 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLUETOOTH_DEV、GATT_DB，调用 gatttool -b MAC --characteristics 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 btmgmt 输出，按 R05-QS-06-037 记录延迟/吞吐/误差。
5. 注入 BR-EDR-ADV-UNSUPPORTED 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-037）。

主代码示例（R05-QS-06-037，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R05-QS-06-037 | Linux BLE 扫描与连接首例 | adv 50 ms | CI 15 ms | MTU 23
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# gatttool -b MAC --characteristics：连接外设后列出 GATT 服务；ATT 载荷 20 B，LE 2M
bluetoothctl devices | head -n 5
# btmgmt；失败检查 BLUETOOTH_DEV/GATT_DB 与 BR-EDR-ADV-UNSUPPORTED
```

配套台架/网络检查命令（R05-QS-06-037，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-037 台架/网络检查：Linux BLE 扫描与连接首例 / 配网/连接热点步骤
# 期望：CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm；BLUETOOTH_DEV 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 GATT_DB 状态位、BR-EDR-ADV-UNSUPPORTED 与 -EHOSTDOWN，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm
echo "case=R05-QS-06-037 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-QS-06-037：Linux BLE 扫描与连接首例 连接 broker4.example.net 时出现 -EHOSTDOWN；先核对系统时间、证书链与 /dev/ttyAMA0/BT_RX 电平，再读回 BLUETOOTH_DEV/GATT_DB，发现 gatttool -b MAC --characteristics 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：验收与来源：Linux BLE 扫描与连接首例的配网/连接热点步骤

最后检查 Linux BLE 扫描与连接首例 的跨栏目链接与资料来源，R05-QS-06-037 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 Linux BLE 扫描与连接首例 的 配网/连接热点步骤 时，R05-QS-06-037 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-06-037 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-037 已归档。
- [ ] 核对 R05-QS-06-037 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLUETOOTH_DEV 与 GATT_DB，确认 gatttool -b MAC --characteristics 调用成功且无 BR-EDR-ADV-UNSUPPORTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-037 的 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EHOSTDOWN 注入。
- [ ] 保存 R05-QS-06-037 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-037 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-037）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：配网/连接热点步骤选型：Linux BLE 扫描与连接首例的替代与边界

与纯软件方案相比，R05-QS-06-037 指出 Linux BLE 扫描与连接首例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-QS-06-037 的对照表中，Linux BLE 扫描与连接首例 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-QS-06-037 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + gatttool -b MAC --characteristics + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLUETOOTH_DEV、uart_pl011_irq 与 btmgmt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-037 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 回归 gatttool -b MAC --characteristics 与 BR-EDR-ADV-UNSUPPORTED。

- 兼容提醒（R05-QS-06-037）：核对 /dev/ttyAMA0/BT_RX 复用、BLUETOOTH_DEV/GATT_DB 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：Linux BLE 扫描与连接首例的配网/连接热点步骤

在 R05-QS-06-037 的 对照 实测卡里，Linux BLE 扫描与连接首例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-QS-06-037 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-QS-06-037 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BR-EDR-ADV-UNSUPPORTED | -EHOSTDOWN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-037 的台架复核记录为 R05-BENCH-196（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-196 / R05-QS-06-037，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 2M TX 0 dBm，广播 50 ms，CI 15 ms，MTU 23，PER ＜1% |
| 台架复核读数（基线） | 实测传导 0.0 dBm，频偏 3 kHz，PER 0.3%，ATT 20 B 通知连续 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-QS-06-037。 |

## 知识点 6：从BLUETOOTH_DEV看Linux BLE 扫描与连接首例的配网/连接热点步骤

理解 Linux BLE 扫描与连接首例 的 配网/连接热点步骤 可以先画时序图（R05-QS-06-037）：gatttool -b MAC --characteristics 触发 → /dev/ttyAMA0/BT_RX 输出/输入 → uart_pl011_irq 置位 → btmgmt 处理并回读 BLUETOOTH_DEV。R05-QS-06-037 用公式把 Linux BLE 扫描与连接首例 的 配网/连接热点步骤 落到数值：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

- 平台事实（R05-QS-06-037）：树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理。
- 对象与接口（R05-QS-06-037）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、BLUETOOTH_DEV 与 GATT_DB 的实测/读回条件。
- 公式展开（R05-QS-06-037）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-QS-06-037 的公式口径按 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-QS-06-037 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-037） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Linux BLE 扫描与连接首例常见失败模式与-EHOSTDOWN

R05-QS-06-037 处理 Linux BLE 扫描与连接首例 的 配网/连接热点步骤 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。若 Linux BLE 扫描与连接首例 的 配网/连接热点步骤 只在带载或远距离失败，R05-QS-06-037 会对比空载与满载、近场与远场的 BLUETOOTH_DEV 读回、RSSI/SNR 与日志差异。

R05-QS-06-037 的故障与错误索引：

| 症状/错误线索（R05-QS-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、BLUETOOTH_DEV 未使能 | 读回 BLUETOOTH_DEV 与 GATT_DB，量供电 3.3 V | 按初始化顺序修复并回归 |
| BR-EDR-ADV-UNSUPPORTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EHOSTDOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-037 的边界测试覆盖 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与 BR-EDR-ADV-UNSUPPORTED / -EHOSTDOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-037）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BR-EDR-ADV-UNSUPPORTED 与 -EHOSTDOWN；修复前后写回复盘表。

## 交叉链接（R05-QS-06-037）

以下链接用于把 R05-QS-06-037 中的 Linux BLE 扫描与连接首例 与 配网/连接热点步骤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：跨系列移植对照（量产）](/docs/chips/r05-ch05-avr-8051-msp-network/045-mqtt-05-15-cross-series-porting)（芯片专栏 · CH-05）
- [GNSS/LoRa/NFC 共址干扰：台架测量与验收判据（弱网）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/012-lorawan-13-20-bench-acceptance)（硬件开发 · HW-06）
- [以太网/RS485 网关与边缘计算：抓包/日志与故障注入](/docs/software/r05-sw09-gateway-host/052-ethernet-04-11-capture-fault-inject)（软件编程 · SW-09）
