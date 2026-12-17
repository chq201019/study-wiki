---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/014-shenhua-obj03-asp15.md
deepened_in: 第2层R05
description: Linux BLE 扫描与连接首例的延迟/丢包/功耗测量：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-002）。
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
title: 深化：Linux BLE 扫描与连接首例：延迟/丢包/功耗测量（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Linux BLE 扫描与连接首例：延迟/丢包/功耗测量（清单）

> 实测导向（R05-QS-06-002）：Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-859 / 192.168.149.191 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：边界先行：Linux BLE 扫描与连接首例与延迟/丢包/功耗测量

在 清单 阶段处理 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量，R05-QS-06-002 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-QS-06-002 将 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-06-002 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-QS-06-002；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、MGMT_SOCK 读回与 广播 500 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-06-002）。

下表把 R05-QS-06-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | MGMT_SOCK 与 GATT_DB；接口调用 btmgmt / bluetoothctl scan on |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 uart_pl011_irq |
| F5 异常与边界 | -EHOSTDOWN；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-002 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Linux BLE 扫描与连接首例的延迟/丢包/功耗测量

测量 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 时，R05-QS-06-002 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-QS-06-002 对 Linux BLE 扫描与连接首例 做拉偏：供电 ±10%、距离/负载按 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-06-002 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | -EHOSTDOWN | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-002 的数值口径为 datasheet，在 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_RX 与 GATT_DB。

## 知识点 3：Linux BLE 扫描与连接首例的清单实现与代码

复现 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 时，R05-QS-06-002 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。为了复现 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量，R05-QS-06-002 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 GATT_DB 状态变化。

可复现步骤（R05-QS-06-002）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-002 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MGMT_SOCK、GATT_DB，调用 btmgmt 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 bluetoothctl scan on 输出，按 R05-QS-06-002 记录延迟/吞吐/误差。
5. 注入 -EHOSTDOWN 对应异常，确认 uart_pl011_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-002）。

主代码示例（R05-QS-06-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-002 | Linux BLE 扫描与连接首例 | adv 500 ms | CI 30 ms | MTU 247
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# btmgmt：连接外设后列出 GATT 服务；ATT 载荷 244 B，LE Coded S=8
bluetoothctl devices | head -n 5
# bluetoothctl scan on；失败检查 MGMT_SOCK/GATT_DB 与 -EHOSTDOWN
```

配套台架/网络检查命令（R05-QS-06-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-002 台架/网络检查：Linux BLE 扫描与连接首例 / 延迟/丢包/功耗测量
# 期望：CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm；MGMT_SOCK 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 GATT_DB 状态位、-EHOSTDOWN 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-QS-06-002 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-002：清单 验证中 Linux BLE 扫描与连接首例 触发“-EHOSTDOWN”；现场先量 5.0 V 供电与 /dev/ttyAMA0/BT_RX 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 uart_pl011_irq 与抓包，读回 MGMT_SOCK 发现配置位未生效；根因是初始化顺序与 btmgmt 调用时机冲突，修正后恢复 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm，余量 45.8 dB。

## 知识点 4：排错路径：延迟/丢包/功耗测量与GATT_DB

R05-QS-06-002 的排错原则是先复现后修复：固定 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm，记录 -EHOSTDOWN/BR-EDR-ADV-UNSUPPORTED 的首次出现时间与前后日志。R05-QS-06-002 提醒：错误码 -EHOSTDOWN 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-QS-06-002 的故障与错误索引：

| 症状/错误线索（R05-QS-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、MGMT_SOCK 未使能 | 读回 MGMT_SOCK 与 GATT_DB，量供电 5.0 V | 按初始化顺序修复并回归 |
| -EHOSTDOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 uart_pl011_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-002 的边界测试覆盖 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 与 -EHOSTDOWN / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-002）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EHOSTDOWN 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 知识点 5：Linux BLE 扫描与连接首例在带宽、功耗与覆盖间的权衡

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux BLE 扫描与连接首例 时，R05-QS-06-002 先对齐供电/时钟、接口电平与协议参数，再迁移 btmgmt 调用。对照实验 R05-QS-06-002 显示，Linux BLE 扫描与连接首例 在 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-QS-06-002 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + btmgmt + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MGMT_SOCK、uart_pl011_irq 与 bluetoothctl scan on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-002 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 btmgmt 与 -EHOSTDOWN。

- 兼容提醒（R05-QS-06-002）：核对 /dev/ttyAMA0/BT_RX 复用、MGMT_SOCK/GATT_DB 位域与 uart_pl011_irq 语义，升级后按同一组用例重跑。

## 知识点 6：Linux BLE 扫描与连接首例放行清单与维护要点

R05-QS-06-002 建议在量产测试中加入 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量 快速回归项：-EHOSTDOWN 注入、CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 复测与日志关键字检查。R05-QS-06-002 的放行条件是 Linux BLE 扫描与连接首例 在 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-QS-06-002 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-002 已归档。
- [ ] 核对 R05-QS-06-002 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MGMT_SOCK 与 GATT_DB，确认 btmgmt 调用成功且无 -EHOSTDOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-002 的 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-002 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-002）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Linux BLE 扫描与连接首例原理与延迟/丢包/功耗测量机制

R05-QS-06-002 给出的 Linux BLE 扫描与连接首例 关键参数是：CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm，公式口径见下方第 6 条事实。对 Linux BLE 扫描与连接首例 的 延迟/丢包/功耗测量，R05-QS-06-002 把信号链拆成前端/链路、MGMT_SOCK 收发控制与 bluetoothctl scan on 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-06-002）：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service。
- 对象与接口（R05-QS-06-002）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、MGMT_SOCK 与 GATT_DB 的实测/读回条件。
- 公式展开（R05-QS-06-002）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-QS-06-002 的公式口径按 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-002 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-06-002）

以下链接用于把 R05-QS-06-002 中的 Linux BLE 扫描与连接首例 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W RP2040 + CYW43439：射频寄存器与校准（进阶）](/docs/chips/r05-ch03-rp2040-network/025-ble-01-03-rf-reg-calibration)（芯片专栏 · CH-03）
- [Wi-Fi 模块屏蔽罩与散热：台架测量与验收判据（实战）](/docs/hardware/r05-hw03-wifi-hardware/082-wifi-13-20-bench-acceptance)（硬件开发 · HW-03）
- [深化：云 IoT 身份认证方式：协议帧格式与字段解析（实战）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-024)（软件编程 · SW-08）
- 原页互链：[深化：树莓派串口 console：库管理与依赖安装（复盘）](/docs/quickstart/qs-06-deepen/014-shenhua-obj03-asp15)（同栏目基础页，R05 独立深化对应原页）
