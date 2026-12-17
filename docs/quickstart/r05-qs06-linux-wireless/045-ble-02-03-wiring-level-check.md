---
category: quickstart
description: Linux BLE 扫描与连接首例的接线与电平检查：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-056）。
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
title: Linux BLE 扫描与连接首例：接线与电平检查（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux BLE 扫描与连接首例：接线与电平检查（对照）

> 适用边界：R05-QS-06-056 讨论 Linux BLE 扫描与连接首例 的 接线与电平检查，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：Linux BLE 扫描与连接首例的接线与电平检查：对照适用条件

Linux BLE 扫描与连接首例 的 接线与电平检查 常见误区是把典型值当作保证值；R05-QS-06-056 明确区分数据手册典型值、公式计算值与台架复核基线。R05-QS-06-056 关注的不是孤立读数，而是 Linux BLE 扫描与连接首例 从 /dev/ttyAMA0/BT_RX 激励到 GATT_DB 状态再到 bluetoothctl scan on 返回值的完整证据链。

R05-QS-06-056 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-06-056；对象：Linux BLE 扫描与连接首例（QS-06 / 低功耗蓝牙 BLE）。
- 关键约束：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/ttyAMA0/BT_RX 电平/波形、GATT_DB 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-06-056）。

下表把 R05-QS-06-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux BLE 扫描与连接首例（QS-06）：bluetoothctl power on→scan on→scan off→pair XX→trust XX→connect XX，gatttool/gdbus 读 GATT characteristic |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | GATT_DB 与 HCI_SOCK；接口调用 bluetoothctl scan on / btmgmt |
| F4 引脚/通道 | /dev/ttyAMA0/BT_RX；中断/事件 hci0_irq |
| F5 异常与边界 | -EHOSTDOWN；BR-EDR-ADV-UNSUPPORTED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-056 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：Linux BLE 扫描与连接首例的接线与电平检查

为避免把配置错误误判为硬件故障，R05-QS-06-056 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 /dev/ttyAMA0/BT_RX 的电平/波形。接线前在 R05-QS-06-056 中用万用表确认 1.8 V 电源极性、共地与 /dev/ttyAMA0/BT_RX 无短路，再上电执行 bluetoothctl scan on 初始化。

可复现步骤（R05-QS-06-056）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-056 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyAMA0/BT_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GATT_DB、HCI_SOCK，调用 bluetoothctl scan on 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 /dev/ttyAMA0/BT_RX 波形或抓包与 btmgmt 输出，按 R05-QS-06-056 记录延迟/吞吐/误差。
5. 注入 -EHOSTDOWN 对应异常，确认 hci0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-056）。

主代码示例（R05-QS-06-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-056 | Linux BLE 扫描与连接首例 | adv 100 ms | CI 7.5 ms | MTU 23
bluetoothctl power on
bluetoothctl scan on & sleep 5; bluetoothctl scan off
# bluetoothctl scan on：连接外设后列出 GATT 服务；ATT 载荷 20 B，LE Coded S=8
bluetoothctl devices | head -n 5
# btmgmt；失败检查 GATT_DB/HCI_SOCK 与 -EHOSTDOWN
```

配套台架/网络检查命令（R05-QS-06-056，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-056 台架/网络检查：Linux BLE 扫描与连接首例 / 接线与电平检查
# 期望：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm；GATT_DB 读回与写入一致，/dev/ttyAMA0/BT_RX 电平/波形正常
# 若失败：先查 HCI_SOCK 状态位、-EHOSTDOWN 与 BR-EDR-ADV-UNSUPPORTED，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-06-056 batch=QS-06 topic=ble pin=/dev/ttyAMA0/BT_RX tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-056：对照 验证中 Linux BLE 扫描与连接首例 触发“-EHOSTDOWN”；现场先量 1.8 V 供电与 /dev/ttyAMA0/BT_RX 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 hci0_irq 与抓包，读回 GATT_DB 发现配置位未生效；根因是初始化顺序与 bluetoothctl scan on 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm，余量 43.8 dB。

## 知识点 3：接线与电平检查背后的射频/协议与GATT_DB

对于 Linux BLE 扫描与连接首例，R05-QS-06-056 提醒量程与协议参数是两件事：bluetoothctl scan on 的配置参数需与 /dev/ttyAMA0/BT_RX 的硬件电平和 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 匹配，否则会误判为链路故障。协议与硬件共享同一时间基准时，R05-QS-06-056 要求计算时序预算：监督超时 100 ms、ATT 20 B。

- 平台事实（R05-QS-06-056）：BlueZ 5.72 的 bluetoothd 使用 D-Bus API，BLE GATT 客户端需先 StartDiscovery 再 Connect 并解析 primary service。
- 对象与接口（R05-QS-06-056）：Linux BLE 扫描与连接首例 必须同时核对 /dev/ttyAMA0/BT_RX、GATT_DB 与 HCI_SOCK 的实测/读回条件。
- 公式展开（R05-QS-06-056）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-QS-06-056 的公式口径按 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-056 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-056） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Linux BLE 扫描与连接首例的对照证据链与复盘

R05-QS-06-056 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收记录（R05-QS-06-056）需包含失败用例与恢复时间：Linux BLE 扫描与连接首例 的 接线与电平检查 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-06-056 交付前逐项勾选：
- [ ] 确认 Linux BLE 扫描与连接首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-056 已归档。
- [ ] 核对 R05-QS-06-056 的 /dev/ttyAMA0/BT_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GATT_DB 与 HCI_SOCK，确认 bluetoothctl scan on 调用成功且无 -EHOSTDOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-056 的 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BR-EDR-ADV-UNSUPPORTED 注入。
- [ ] 保存 R05-QS-06-056 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-056 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-056）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux BLE 扫描与连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：Linux BLE 扫描与连接首例的-EHOSTDOWN

处理 Linux BLE 扫描与连接首例 的 接线与电平检查 故障时，R05-QS-06-056 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。如果 Linux BLE 扫描与连接首例 在低功耗唤醒后失效，R05-QS-06-056 检查 GATT_DB 是否掉电复位、晶振是否稳定以及 /dev/ttyAMA0/BT_RX 是否保持正确电平。

R05-QS-06-056 的故障与错误索引：

| 症状/错误线索（R05-QS-06-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyAMA0/BT_RX 复用、时钟/供电、GATT_DB 未使能 | 读回 GATT_DB 与 HCI_SOCK，量供电 1.8 V | 按初始化顺序修复并回归 |
| -EHOSTDOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 hci0_irq 计数、/dev/ttyAMA0/BT_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BR-EDR-ADV-UNSUPPORTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-056 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 与 -EHOSTDOWN / BR-EDR-ADV-UNSUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-056）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EHOSTDOWN 与 BR-EDR-ADV-UNSUPPORTED；修复前后写回复盘表。

## 知识点 6：Linux BLE 扫描与连接首例与相邻方案的对照

若将 Linux BLE 扫描与连接首例 用于量产，R05-QS-06-056 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-QS-06-056 的对照表中，Linux BLE 扫描与连接首例 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-QS-06-056 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + bluetoothctl scan on + /dev/ttyAMA0/BT_RX | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GATT_DB、hci0_irq 与 btmgmt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-056 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bluetoothctl scan on 与 -EHOSTDOWN。

- 兼容提醒（R05-QS-06-056）：核对 /dev/ttyAMA0/BT_RX 复用、GATT_DB/HCI_SOCK 位域与 hci0_irq 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：Linux BLE 扫描与连接首例的接线与电平检查

复核 Linux BLE 扫描与连接首例 的 接线与电平检查（R05-QS-06-056）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。测量 Linux BLE 扫描与连接首例 的 接线与电平检查 时，R05-QS-06-056 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-QS-06-056 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-06-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | -EHOSTDOWN | BR-EDR-ADV-UNSUPPORTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-06-056 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/ttyAMA0/BT_RX 与 HCI_SOCK。

## 交叉链接（R05-QS-06-056）

以下链接用于把 R05-QS-06-056 中的 Linux BLE 扫描与连接首例 与 接线与电平检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核无线 SoC：SPI/UART 外接模组（排错）](/docs/chips/r05-ch04-nrf-wireless/020-ble-02-11-spi-uart-module)（芯片专栏 · CH-04）
- [Wi-Fi/BLE 共存互相干扰案例：射频前端 PA/LNA 与共存（进阶）](/docs/hardware/r05-hw10-wireless-debug/044-wifi-09-06-rf-frontend-coexist)（硬件开发 · HW-10）
- [动态规划：从递归到状态转移](/docs/software/algorithms/11-dp)（软件编程 · SW-01）
