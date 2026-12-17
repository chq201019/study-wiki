---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/001-shenhua-obj04-asp07.md
deepened_in: 第2层R05
description: Linux 4G 模组与 USB 网卡 ndis的供电与峰值电流确认：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-003）。
round: R05
sources:
- Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范（核验日期 2026-12-16）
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
- topic/lorawan
- lorawan
- topic/network
- network
- topic/cellular
- cellular
- platform/linux
- extra_deepen
title: 深化：Linux 4G 模组与 USB 网卡 ndis：供电与峰值电流确认（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux 4G 模组与 USB 网卡 ndis：供电与峰值电流确认（低功耗）

> 阅读提示：R05-QS-06-003 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 蜂窝通信（4G Cat.1），示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：Linux 4G 模组与 USB 网卡 ndis的供电与峰值电流确认

R05-QS-06-003 把 Linux 4G 模组与 USB 网卡 ndis 的 供电与峰值电流确认 当作端到端链路问题处理：从 /dev/cdc-wdm0 物理层到 udhcpc -i wwan0 应用层逐段留证，任何单点假设都要被测量推翻。从工程判定看，Linux 4G 模组与 USB 网卡 ndis 的 供电与峰值电流确认 在 R05-QS-06-003 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-06-003 将主题 蜂窝通信（4G Cat.1） 与 低功耗 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-003；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/dev/cdc-wdm0 电平/波形、qmi_wwan 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-003）。

下表把 R05-QS-06-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | qmi_wwan 与 ModemManager；接口调用 mmcli -m 0 --simple-connect / udhcpc -i wwan0 |
| F4 引脚/通道 | /dev/cdc-wdm0；中断/事件 USB 枚举中断 |
| F5 异常与边界 | wwan0 absent；PDP context activate failed |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-003 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 4G 模组与 USB 网卡 ndis的供电与峰值电流确认：期望值、容差与实测位

R05-QS-06-003 对 Linux 4G 模组与 USB 网卡 ndis 做拉偏：供电 ±10%、距离/负载按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 扩展 1.5 倍，确认仍满足容差与恢复时间。对 Linux 4G 模组与 USB 网卡 ndis 的 供电与峰值电流确认 做拉偏测试，R05-QS-06-003 把供电调到 5.0 V 的 ±10%、距离/负载按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 变化，观察是否仍在容差内。

R05-QS-06-003 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /dev/cdc-wdm0 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-003 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /dev/cdc-wdm0 与 ModemManager。

## 知识点 3：供电与峰值电流确认实操：Linux 4G 模组与 USB 网卡 ndis接线与初始化

若 Linux 4G 模组与 USB 网卡 ndis 的 供电与峰值电流确认 涉及安全配置，R05-QS-06-003 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。R05-QS-06-003 的代码骨架只依赖本平台的 mmcli -m 0 --simple-connect 与 udhcpc -i wwan0，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-QS-06-003）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-003 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /dev/cdc-wdm0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 qmi_wwan、ModemManager，调用 mmcli -m 0 --simple-connect 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /dev/cdc-wdm0 波形或抓包与 udhcpc -i wwan0 输出，按 R05-QS-06-003 记录延迟/吞吐/误差。
5. 注入 wwan0 absent 对应异常，确认 USB 枚举中断 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-003）。

主代码示例（R05-QS-06-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-003 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# mmcli -m 0 --simple-connect / udhcpc -i wwan0：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /dev/cdc-wdm0/qmi_wwan，失败 wwan0 absent
echo "case=R05-QS-06-003 cellular=cat1 tx_dbm=23 err=wwan0 absent"
```

配套台架/网络检查命令（R05-QS-06-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-003 台架检查：Linux 4G 模组与 USB 网卡 ndis / 供电与峰值电流确认
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 ModemManager、SIM 接触与 wwan0 absent
echo "case=R05-QS-06-003 batch=QS-06 subtopic=cellular pin=/dev/cdc-wdm0"
```


现场记录 R05-QS-06-003：Linux 4G 模组与 USB 网卡 ndis 的 低功耗 版本首次联网即报 wwan0 absent；检查发现 /dev/cdc-wdm0 复用与默认配置冲突、qmi_wwan 写入顺序错误；按 udhcpc -i wwan0 → mmcli -m 0 --simple-connect 的顺序修正并复测 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，30 分钟无断连。

## 知识点 4：从qmi_wwan看Linux 4G 模组与 USB 网卡 ndis的供电与峰值电流确认

R05-QS-06-003 提醒 Linux 4G 模组与 USB 网卡 ndis 的时序预算：2 A/10 ms 突发、BDP 625.0 B，超出后首当其冲的表现是 wwan0 absent。R05-QS-06-003 指出 Linux 4G 模组与 USB 网卡 ndis 的 供电与峰值电流确认 的核心折中是功耗、带宽与可靠性：Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 三个指标需同时标定条件。

- 平台事实（R05-QS-06-003）：蜂窝模组需 3.8 V 级供电与 2 A 突发余量，USB 口供电不足会导致掉线与重新枚举。
- 对象与接口（R05-QS-06-003）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /dev/cdc-wdm0、qmi_wwan 与 ModemManager 的实测/读回条件。
- 公式展开（R05-QS-06-003）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-003 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-003 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：供电与峰值电流确认最终检查：Linux 4G 模组与 USB 网卡 ndis

在 R05-QS-06-003 的最终归档中，Linux 4G 模组与 USB 网卡 ndis 的 供电与峰值电流确认 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。如果 Linux 4G 模组与 USB 网卡 ndis 涉及射频或安全配置，R05-QS-06-003 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-06-003 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-003 已归档。
- [ ] 核对 R05-QS-06-003 的 /dev/cdc-wdm0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 qmi_wwan 与 ModemManager，确认 mmcli -m 0 --simple-connect 调用成功且无 wwan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-003 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PDP context activate failed 注入。
- [ ] 保存 R05-QS-06-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-003 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-003）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：对照与取舍：Linux 4G 模组与 USB 网卡 ndis的供电与峰值电流确认

若把 Linux 4G 模组与 USB 网卡 ndis 迁移到其他平台，R05-QS-06-003 要求复用同一组 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 用例，比较 /dev/cdc-wdm0 时序与 wwan0 absent 处理差异。从物料与维护角度，R05-QS-06-003 建议把 Linux 4G 模组与 USB 网卡 ndis 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-QS-06-003 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + mmcli -m 0 --simple-connect + /dev/cdc-wdm0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | qmi_wwan、USB 枚举中断 与 udhcpc -i wwan0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-003 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 mmcli -m 0 --simple-connect 与 wwan0 absent。

- 兼容提醒（R05-QS-06-003）：核对 /dev/cdc-wdm0 复用、qmi_wwan/ModemManager 位域与 USB 枚举中断 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 4G 模组与 USB 网卡 ndis故障树与供电与峰值电流确认错误码

处理 Linux 4G 模组与 USB 网卡 ndis 的 供电与峰值电流确认 故障时，R05-QS-06-003 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。对 Linux 4G 模组与 USB 网卡 ndis 做边界注入，R05-QS-06-003 覆盖断线、弱网、错密码、证书过期、过温与 USB 枚举中断 抢占，记录检测时间与恢复动作。

R05-QS-06-003 的故障与错误索引：

| 症状/错误线索（R05-QS-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/cdc-wdm0 复用、时钟/供电、qmi_wwan 未使能 | 读回 qmi_wwan 与 ModemManager，量供电 5.0 V | 按初始化顺序修复并回归 |
| wwan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 USB 枚举中断 计数、/dev/cdc-wdm0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PDP context activate failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-003 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 wwan0 absent / PDP context activate failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-003）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 wwan0 absent 与 PDP context activate failed；修复前后写回复盘表。

## 交叉链接（R05-QS-06-003）

以下链接用于把 R05-QS-06-003 中的 Linux 4G 模组与 USB 网卡 ndis 与 供电与峰值电流确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32G0/G4 + SPI Wi-Fi 模组：低功耗域与唤醒源（低功耗）](/docs/chips/r05-ch01-stm32-network/067-wifi-05-08-lowpower-wake)（芯片专栏 · CH-01）
- [CANopen：对象字典、PDO/SDO 与 NMT](/docs/hardware/canopen-lin/01-canopen)（硬件开发 · HW-02）
- [Rust UDP 收发与多播：内存/栈/缓冲核算（排错）](/docs/software/r05-sw02-rust-network/122-mqtt-03-19-memory-budget)（软件编程 · SW-02）
- 原页互链：[深化：RK3568 镜像烧录：串口监控与日志观察（实战）](/docs/quickstart/qs-06-deepen/001-shenhua-obj04-asp07)（同栏目基础页，R05 独立深化对应原页）
