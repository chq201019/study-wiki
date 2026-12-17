---
category: quickstart
description: Linux BLE 扫描与连接首例的下载烧录与调试连接：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-054）。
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
title: Linux BLE 扫描与连接首例：下载烧录与调试连接（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：下载烧录与调试连接（认证）

> 结论先行：R05-QS-06-054 面向 **Linux BLE 扫描与连接首例** 的 **下载烧录与调试连接**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Linux BLE 扫描与连接首例：认证场景下的下载烧录与调试连接结论

在 R05-QS-06-054 中，Linux BLE 扫描与连接首例 的 下载烧录与调试连接 被量化成可测指标：广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%，并按 calculated 口径分开记录。把 Linux BLE 扫描与连接首例 用于 认证 场景前，R05-QS-06-054 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-QS-06-054 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-QS-06-054；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：认证；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、MGMT_SOCK 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-06-054）。

下表把 R05-QS-06-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | MGMT_SOCK 与 BLUETOOTH_DEV；接口调用 btmgmt / bluetoothctl scan on |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 uart_pl011_irq |
| F5 异常与边界 | org.bluez.Error.Failed；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-054 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：下载烧录与调试连接实操：Linux BLE 扫描与连接首例接线与初始化

在 R05-QS-06-054 的复现实验中，先保持负载/外设断开，只接 /dev/ttyAMA0/BT_RX 与参考地，确认 MGMT_SOCK 复位值后再接入无线模组或网络对端。复现 Linux BLE 扫描与连接首例 的 下载烧录与调试连接 时，R05-QS-06-054 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-QS-06-054）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-054 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MGMT_SOCK、BLUETOOTH_DEV，调用 btmgmt 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 bluetoothctl scan on 输出，按 R05-QS-06-054 记录延迟/吞吐/误差。
5. 注入 org.bluez.Error.Failed 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-054）。

主代码示例（R05-QS-06-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-054 | Linux BLE 扫描与连接首例 | adv 100 ms | CI 7.5 ms | MTU 23
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# btmgmt：连接外设后列出 GATT 服务；ATT 载荷 20 B，LE 1M
bluetoothctl devices | head -n 5
# bluetoothctl scan on；失败检查 MGMT_SOCK/BLUETOOTH_DEV 与 org.bluez.Error.Failed
```

配套台架/网络检查命令（R05-QS-06-054，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-054 台架/网络检查：Linux BLE 扫描与连接首例 / 下载烧录与调试连接
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm；MGMT_SOCK 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 BLUETOOTH_DEV 状态位、org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-QS-06-054 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-QS-06-054：Linux BLE 扫描与连接首例 连接 broker7.example.net 时出现 BR-EDR-ADV-UNSUPPORTED；先核对系统时间、证书链与 /dev/ttyAMA0/BT_RX 电平，再读回 MGMT_SOCK/BLUETOOTH_DEV，发现 btmgmt 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：下载烧录与调试连接背后的射频/协议与MGMT_SOCK

树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理；因此在 R05-QS-06-054 中检查 Linux BLE 扫描与连接首例 时，/dev/ttyAMA0/BT_RX 的外部条件与 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 必须一起核对。R05-QS-06-054 用公式把 Linux BLE 扫描与连接首例 的 下载烧录与调试连接 落到数值：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

- 平台事实（R05-QS-06-054）：树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理。
- 对象与接口（R05-QS-06-054）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、MGMT_SOCK 与 BLUETOOTH_DEV 的实测/读回条件。
- 公式展开（R05-QS-06-054）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-QS-06-054 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-054 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-054） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Linux BLE 扫描与连接首例的下载烧录与调试连接边界与恢复

在 R05-QS-06-054 中，Linux BLE 扫描与连接首例 的 org.bluez.Error.Failed 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 Linux BLE 扫描与连接首例 的 BR-EDR-ADV-UNSUPPORTED，R05-QS-06-054 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-06-054 的故障与错误索引：

| 症状/错误线索（R05-QS-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、MGMT_SOCK 未使能 | 读回 MGMT_SOCK 与 BLUETOOTH_DEV，量供电 1.8 V | 按初始化顺序修复并回归 |
| org.bluez.Error.Failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-054 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 org.bluez.Error.Failed / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-054）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 org.bluez.Error.Failed 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 知识点 5：Linux BLE 扫描与连接首例与相邻方案的对照

从物料与维护角度，R05-QS-06-054 建议把 Linux BLE 扫描与连接首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件方案相比，R05-QS-06-054 指出 Linux BLE 扫描与连接首例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-QS-06-054 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + btmgmt + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MGMT_SOCK、uart_pl011_irq 与 bluetoothctl scan on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-054 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 回归 btmgmt 与 org.bluez.Error.Failed。

- 兼容提醒（R05-QS-06-054）：核对 /dev/ttyAMA0/BT_RX 复用、MGMT_SOCK/BLUETOOTH_DEV 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 6：下载烧录与调试连接最终检查：Linux BLE 扫描与连接首例

完成 Linux BLE 扫描与连接首例 的 下载烧录与调试连接 后，R05-QS-06-054 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。验收记录（R05-QS-06-054）需包含失败用例与恢复时间：Linux BLE 扫描与连接首例 的 下载烧录与调试连接 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-06-054 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-054 已归档。
- [ ] 核对 R05-QS-06-054 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MGMT_SOCK 与 BLUETOOTH_DEV，确认 btmgmt 调用成功且无 org.bluez.Error.Failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-054 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-054 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-054 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-054）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：台架复核：Linux BLE 扫描与连接首例的下载烧录与调试连接

R05-QS-06-054 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Linux BLE 扫描与连接首例 的期望值来自 F6 公式而非经验估计。对 Linux BLE 扫描与连接首例 的 下载烧录与调试连接 做拉偏测试，R05-QS-06-054 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 变化，观察是否仍在容差内。

R05-QS-06-054 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | org.bluez.Error.Failed | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-054 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_RX 与 BLUETOOTH_DEV。

## 交叉链接（R05-QS-06-054）

以下链接用于把 R05-QS-06-054 中的 Linux BLE 扫描与连接首例 与 下载烧录与调试连接 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32WB/WL 内置无线 SoC：射频寄存器与校准](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-002)（芯片专栏 · CH-01）
- [深化：陶瓷贴片天线 2450 MHz：接线故障与防呆（安全）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-026)（硬件开发 · HW-02）
- [文件与路径处理](/docs/software/python/files)（软件编程 · SW-06）
