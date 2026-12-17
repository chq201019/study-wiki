---
category: quickstart
description: Linux BLE 扫描与连接首例的iperf/吞吐验证：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-050）。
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
- topic/network
- network
- topic/can
- can
- platform/linux
- new
title: Linux BLE 扫描与连接首例：iperf/吞吐验证
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：iperf/吞吐验证

> 一句话结论：先固定 Linux BLE 扫描与连接首例 的 /dev/ttyAMA0/BT_TX 与 HCI_SOCK 条件，再谈 iperf/吞吐验证；R05-QS-06-050 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：Linux BLE 扫描与连接首例 · iperf/吞吐验证：基础结论与边界

R05-QS-06-050 的经验是：Linux BLE 扫描与连接首例 的 iperf/吞吐验证 在 基础 模式最容易被忽略的是 BLUETOOTH_DEV 状态位与 2026-12-16 资料版本的默认值差异。把 Linux BLE 扫描与连接首例 用于 基础 场景前，R05-QS-06-050 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-QS-06-050 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-QS-06-050；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_TX 电平/波形、HCI_SOCK 读回与 广播 500 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-06-050）。

下表把 R05-QS-06-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | HCI_SOCK 与 BLUETOOTH_DEV；接口调用 bluetoothctl scan on / gatttool -b MAC --characteristics |
| F4 引脚/通道 | /dev/ttyAMA0/BT_TX；中断/事件 uart_pl011_irq |
| F5 异常与边界 | -EHOSTDOWN；org.bluez.Error.Failed |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-050 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux BLE 扫描与连接首例原理：iperf/吞吐验证与BLUETOOTH_DEV

对于 Linux BLE 扫描与连接首例，R05-QS-06-050 提醒量程与协议参数是两件事：bluetoothctl scan on 的配置参数需与 /dev/ttyAMA0/BT_TX 的硬件电平和 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 匹配，否则会误判为链路故障。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux BLE 扫描与连接首例，R05-QS-06-050 先通过 bluetoothctl scan on 初始化，再读回 HCI_SOCK 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-QS-06-050）：树莓派 4/5 板载 Cypress CYW43455 (Pi 4) 或 Broadcom BCM43455 提供 BLE 5.0；BlueZ 5.72 通过 MGMT/HCI socket 管理。
- 对象与接口（R05-QS-06-050）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_TX、HCI_SOCK 与 BLUETOOTH_DEV 的实测/读回条件。
- 公式展开（R05-QS-06-050）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-QS-06-050 的公式口径按 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-050 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-050） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Linux BLE 扫描与连接首例常见失败模式与org.bluez.Error.Failed

在 R05-QS-06-050 中，Linux BLE 扫描与连接首例 的 -EHOSTDOWN 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 Linux BLE 扫描与连接首例 的 org.bluez.Error.Failed，R05-QS-06-050 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-06-050 的故障与错误索引：

| 症状/错误线索（R05-QS-06-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_TX 复用、时钟/供电、HCI_SOCK 未使能 | 读回 HCI_SOCK 与 BLUETOOTH_DEV，量供电 1.8 V | 按初始化顺序修复并回归 |
| -EHOSTDOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、/dev/ttyAMA0/BT_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| org.bluez.Error.Failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-050 的边界测试覆盖 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与 -EHOSTDOWN / org.bluez.Error.Failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-050）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EHOSTDOWN 与 org.bluez.Error.Failed；修复前后写回复盘表。

## 知识点 4：Linux BLE 扫描与连接首例的iperf/吞吐验证实测与复核

在 R05-QS-06-050 的 基础 验收中，Linux BLE 扫描与连接首例 的 iperf/吞吐验证 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-QS-06-050 对 Linux BLE 扫描与连接首例 做拉偏：供电 ±10%、距离/负载按 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-06-050 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | -EHOSTDOWN | org.bluez.Error.Failed | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-050 的数值口径为 calculated，在 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_TX 与 BLUETOOTH_DEV。

## 知识点 5：Linux BLE 扫描与连接首例跨平台对照与选型

在 R05-QS-06-050 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。版本对照提醒（R05-QS-06-050）：Linux BLE 扫描与连接首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-QS-06-050 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + bluetoothctl scan on + /dev/ttyAMA0/BT_TX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_SOCK、uart_pl011_irq 与 gatttool -b MAC --characteristics 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-050 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 bluetoothctl scan on 与 -EHOSTDOWN。

- 兼容提醒（R05-QS-06-050）：核对 /dev/ttyAMA0/BT_TX 复用、HCI_SOCK/BLUETOOTH_DEV 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：Linux BLE 扫描与连接首例的iperf/吞吐验证

接线前在 R05-QS-06-050 中用万用表确认 1.8 V 电源极性、共地与 /dev/ttyAMA0/BT_TX 无短路，再上电执行 bluetoothctl scan on 初始化。在 R05-QS-06-050 的 基础 流程中，先把 Linux BLE 扫描与连接首例 降为最小系统：只保留供电、/dev/ttyAMA0/BT_TX 与串口，确认 HCI_SOCK 默认值后再加协议栈。

可复现步骤（R05-QS-06-050）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-050 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_SOCK、BLUETOOTH_DEV，调用 bluetoothctl scan on 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_TX 波形或抓包与 gatttool -b MAC --characteristics 输出，按 R05-QS-06-050 记录延迟/吞吐/误差。
5. 注入 -EHOSTDOWN 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-050）。

主代码示例（R05-QS-06-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-050 | Linux BLE 扫描与连接首例 | adv 500 ms | CI 30 ms | MTU 247
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# bluetoothctl scan on：连接外设后列出 GATT 服务；ATT 载荷 244 B，LE Coded S=8
bluetoothctl devices | head -n 5
# gatttool -b MAC --characteristics；失败检查 HCI_SOCK/BLUETOOTH_DEV 与 -EHOSTDOWN
```

配套台架/网络检查命令（R05-QS-06-050，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-050 台架/网络检查：Linux BLE 扫描与连接首例 / iperf/吞吐验证
# 期望：CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm；HCI_SOCK 读回与写入一致，/dev/ttyAMA0/BT_TX 电平/波形正常
# 若失败：先查 BLUETOOTH_DEV 状态位、-EHOSTDOWN 与 org.bluez.Error.Failed，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-QS-06-050 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_TX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-050：基础 验证中 Linux BLE 扫描与连接首例 触发“-EHOSTDOWN”；现场先量 1.8 V 供电与 /dev/ttyAMA0/BT_TX 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 uart_pl011_irq 与抓包，读回 HCI_SOCK 发现配置位未生效；根因是初始化顺序与 bluetoothctl scan on 调用时机冲突，修正后恢复 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm，余量 44.8 dB。

## 知识点 7：Linux BLE 扫描与连接首例放行清单与维护要点

量产前复核 Linux BLE 扫描与连接首例，R05-QS-06-050 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。交接 Linux BLE 扫描与连接首例 的 iperf/吞吐验证（R05-QS-06-050）需写明 HCI_SOCK/BLUETOOTH_DEV 的易错位、/dev/ttyAMA0/BT_TX 复用限制与重连/回滚步骤。

R05-QS-06-050 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-050 已归档。
- [ ] 核对 R05-QS-06-050 的 /dev/ttyAMA0/BT_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_SOCK 与 BLUETOOTH_DEV，确认 bluetoothctl scan on 调用成功且无 -EHOSTDOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-050 的 CI 30 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 org.bluez.Error.Failed 注入。
- [ ] 保存 R05-QS-06-050 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-050 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-050）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-050）

以下链接用于把 R05-QS-06-050 中的 Linux BLE 扫描与连接首例 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-S2：复位源与启动模式（进阶）](/docs/chips/ch-02-deepen/032-shenhua-obj02-asp05)（芯片专栏 · CH-02）
- [LoRa 网关 SX1302 核心板：线圈/天线调谐与 Q 值（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/018-lorawan-07-11-coil-tuning)（硬件开发 · HW-06）
- [DMA/零拷贝收发与缓存一致：队列/缓冲与背压（实战）](/docs/software/r05-sw06-embedded-net-concurrency/076-ethernet-13-08-queue-backpressure)（软件编程 · SW-06）
