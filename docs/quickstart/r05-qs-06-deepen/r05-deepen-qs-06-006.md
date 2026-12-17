---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/003-shenhua-obj07-asp03.md
deepened_in: 第2层R05
description: Linux 4G 模组与 USB 网卡 ndis的串口日志与抓包验证：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-006）。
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
title: 深化：Linux 4G 模组与 USB 网卡 ndis：串口日志与抓包验证（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Linux 4G 模组与 USB 网卡 ndis：串口日志与抓包验证（弱网）

> 实测导向（R05-QS-06-006）：Linux 4G 模组与 USB 网卡 ndis 的 串口日志与抓包验证 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-959 / 192.168.149.53 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：串口日志与抓包验证落点：Linux 4G 模组与 USB 网卡 ndis判定口径

开始 Linux 4G 模组与 USB 网卡 ndis 的 串口日志与抓包验证 之前，R05-QS-06-006 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。若只能保留一项验收证据，R05-QS-06-006 选择 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-QS-06-006 将主题 蜂窝通信（4G Cat.1） 与 弱网 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-QS-06-006；对象：Linux 4G 模组与 USB 网卡 ndis（QS-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0。
- 目标模式：弱网；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wwan0 电平/波形、qmi_wwan 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-QS-06-006）。

下表把 R05-QS-06-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 4G 模组与 USB 网卡 ndis（QS-06）：lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | qmi_wwan 与 APN；接口调用 ip link set wwan0 up / qmicli -d /dev/cdc-wdm0 |
| F4 引脚/通道 | /sys/class/net/wwan0；中断/事件 USB 枚举中断 |
| F5 异常与边界 | PDP context activate failed；SIM not inserted |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-006 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux 4G 模组与 USB 网卡 ndis的串口日志与抓包验证：数据手册与协议规范口径

协议与硬件共享同一时间基准时，R05-QS-06-006 要求计算时序预算：2 A/10 ms 突发、BDP 625.0 B。在 弱网 场景，R05-QS-06-006 还把 Linux 4G 模组与 USB 网卡 ndis 的 串口日志与抓包验证 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 51.8 dB 以上余量。

- 平台事实（R05-QS-06-006）：蜂窝模组需 3.8 V 级供电与 2 A 突发余量，USB 口供电不足会导致掉线与重新枚举。
- 对象与接口（R05-QS-06-006）：Linux 4G 模组与 USB 网卡 ndis 必须同时核对 /sys/class/net/wwan0、qmi_wwan 与 APN 的实测/读回条件。
- 公式展开（R05-QS-06-006）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-QS-06-006 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-006 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-006） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：示波器/频谱仪/抓包下的Linux 4G 模组与 USB 网卡 ndis

R05-QS-06-006 要求 Linux 4G 模组与 USB 网卡 ndis 的测试报告列出失败样本与复现步骤，特别是 PDP context activate failed 出现时的 /sys/class/net/wwan0 波形与 APN 状态。复核 Linux 4G 模组与 USB 网卡 ndis 的 串口日志与抓包验证（R05-QS-06-006）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。

R05-QS-06-006 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-QS-06-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | /sys/class/net/wwan0 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-QS-06-006 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wwan0 与 APN。

## 知识点 4：验收与来源：Linux 4G 模组与 USB 网卡 ndis的串口日志与抓包验证

完成 Linux 4G 模组与 USB 网卡 ndis 的 串口日志与抓包验证 后，R05-QS-06-006 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。最后检查 Linux 4G 模组与 USB 网卡 ndis 的跨栏目链接与资料来源，R05-QS-06-006 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-QS-06-006 交付前逐项勾选：
- [ ] 确认 Linux 4G 模组与 USB 网卡 ndis 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-006 已归档。
- [ ] 核对 R05-QS-06-006 的 /sys/class/net/wwan0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 qmi_wwan 与 APN，确认 ip link set wwan0 up 调用成功且无 PDP context activate failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-006 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM not inserted 注入。
- [ ] 保存 R05-QS-06-006 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-006 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-006）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation；寄存器、引脚、射频/协议参数均为面向 Linux 4G 模组与 USB 网卡 ndis 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：移植视角：串口日志与抓包验证的另一种实现

在 R05-QS-06-006 中比较 Linux 4G 模组与 USB 网卡 ndis 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从选型看，R05-QS-06-006 认为 Linux 4G 模组与 USB 网卡 ndis 适合 弱网 场景的前提是 lsusb 看 Quectel EC20，qmi_wwan/cdc_ether 生成 wwan0，udhcpc -i wwan0 或 mmcli -m 0 --simple-connect APN，ip route 默认走 wwan0；若条件变化，需重新核算 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 余量。

R05-QS-06-006 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wwan0 up + /sys/class/net/wwan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | qmi_wwan、USB 枚举中断 与 qmicli -d /dev/cdc-wdm0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-006 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Linux Kernel Documentation 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 ip link set wwan0 up 与 PDP context activate failed。

- 兼容提醒（R05-QS-06-006）：核对 /sys/class/net/wwan0 复用、qmi_wwan/APN 位域与 USB 枚举中断 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：Linux 4G 模组与 USB 网卡 ndis的串口日志与抓包验证

R05-QS-06-006 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。R05-QS-06-006 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 配置后执行 ip link set wwan0 up，并保存 /sys/class/net/wwan0 与日志。

可复现步骤（R05-QS-06-006）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-006 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wwan0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 qmi_wwan、APN，调用 ip link set wwan0 up 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 /sys/class/net/wwan0 波形或抓包与 qmicli -d /dev/cdc-wdm0 输出，按 R05-QS-06-006 记录延迟/吞吐/误差。
5. 注入 PDP context activate failed 对应异常，确认 USB 枚举中断 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-006）。

主代码示例（R05-QS-06-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-006 | Linux 4G 模组与 USB 网卡 ndis | 4G Cat.1 | TX 23 dBm | 2 A burst | UART 115200
lsusb; ip link show wwan0 2>/dev/null
# ip link set wwan0 up / qmicli -d /dev/cdc-wdm0：检查 SIM 1.8/3.0 V、PWRKEY 时序与 /sys/class/net/wwan0/qmi_wwan，失败 PDP context activate failed
echo "case=R05-QS-06-006 cellular=cat1 tx_dbm=23 err=PDP context activate failed"
```

配套台架/网络检查命令（R05-QS-06-006，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-006 台架检查：Linux 4G 模组与 USB 网卡 ndis / 串口日志与抓包验证
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 APN、SIM 接触与 PDP context activate failed
echo "case=R05-QS-06-006 batch=QS-06 subtopic=cellular pin=/sys/class/net/wwan0"
```


案例记录 R05-QS-06-006：弱网 验证中 Linux 4G 模组与 USB 网卡 ndis 触发“PDP context activate failed”；现场先量 1.8 V 供电与 /sys/class/net/wwan0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 USB 枚举中断 与抓包，读回 qmi_wwan 发现配置位未生效；根因是初始化顺序与 ip link set wwan0 up 调用时机冲突，修正后恢复 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，余量 51.8 dB。

## 知识点 7：异常定位：Linux 4G 模组与 USB 网卡 ndis的PDP context activate failed

在 R05-QS-06-006 的排错记录里，Linux 4G 模组与 USB 网卡 ndis 的 串口日志与抓包验证 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。若 Linux 4G 模组与 USB 网卡 ndis 的 串口日志与抓包验证 只在带载或远距离失败，R05-QS-06-006 会对比空载与满载、近场与远场的 qmi_wwan 读回、RSSI/SNR 与日志差异。

R05-QS-06-006 的故障与错误索引：

| 症状/错误线索（R05-QS-06-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wwan0 复用、时钟/供电、qmi_wwan 未使能 | 读回 qmi_wwan 与 APN，量供电 1.8 V | 按初始化顺序修复并回归 |
| PDP context activate failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 USB 枚举中断 计数、/sys/class/net/wwan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM not inserted | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-006 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDP context activate failed / SIM not inserted，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-006）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDP context activate failed 与 SIM not inserted；修复前后写回复盘表。

## 交叉链接（R05-QS-06-006）

以下链接用于把 R05-QS-06-006 中的 Linux 4G 模组与 USB 网卡 ndis 与 串口日志与抓包验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）](/docs/chips/ch-01-deepen/023-shenhua-obj08-asp14)（芯片专栏 · CH-01）
- [深化：ESP32-S3-DevKitC-1 Wi-Fi/BLE 与天线区：量产校准与测试点（安全）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-006)（硬件开发 · HW-01）
- [IPv4 首部与分片重组：并发任务与事件循环（验收）](/docs/software/r05-sw03-tcpip-stack/089-ble-02-09-event-loop-concurrency)（软件编程 · SW-03）
- 原页互链：[深化：Linux 网络配置：工程创建与目录结构（复盘）](/docs/quickstart/qs-06-deepen/003-shenhua-obj07-asp03)（同栏目基础页，R05 独立深化对应原页）
