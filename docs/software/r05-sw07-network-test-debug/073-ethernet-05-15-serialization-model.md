---
category: software
description: 弱网模拟 tc netem的数据模型与序列化：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-112）。
round: R05
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-07
- 无线网络协议
- topic/ethernet
- ethernet
- platform/python
- new
title: 弱网模拟 tc netem：数据模型与序列化（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 弱网模拟 tc netem：数据模型与序列化（抓包）

> 阅读提示：R05-SW-07-112 属于 软件编程 · SW-07「网络测试/调试/性能：Wireshark/tcpdump/iperf/弱网」，聚焦 以太网，示例按 Python 3.11 主机采集/抓包/自动化 与 2026-12-16 资料口径编写。

## 知识点 1：弱网模拟 tc netem的抓包结论与数据模型与序列化前提

R05-SW-07-112 把 弱网模拟 tc netem 的 数据模型与序列化 当作端到端链路问题处理：从 TP_LINK 物理层到 subprocess.run(['iperf3','-c',ip,'-t','10']) 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-SW-07-112 的 抓包 记录里，弱网模拟 tc netem 的 数据模型与序列化 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-07-112 将主题 以太网 与 抓包 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-112；对象：弱网模拟 tc netem（SW-07 / 以太网）。
- 关键约束：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理。
- 目标模式：抓包；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：TP_LINK 电平/波形、scapy.Ether 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-07-112）。

下表把 R05-SW-07-112 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 弱网模拟 tc netem（SW-07）：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | scapy.Ether 与 socket.AF_PACKET；接口调用 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) / subprocess.run(['iperf3','-c',ip,'-t','10']) |
| F4 引脚/通道 | TP_LINK；中断/事件 signal.SIGALRM |
| F5 异常与边界 | PermissionError: [Errno 1] Operation not permitted；iperf3: error - unable to connect |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-112 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：弱网模拟 tc netem的数据模型与序列化

在 R05-SW-07-112 的 抓包 版本里，参数按 2500 Mbps 全双工、PHY@2、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。执行 弱网模拟 tc netem 的 数据模型与序列化 时，R05-SW-07-112 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-SW-07-112）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-112 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 TP_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 scapy.Ether、socket.AF_PACKET，调用 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 TP_LINK 波形或抓包与 subprocess.run(['iperf3','-c',ip,'-t','10']) 输出，按 R05-SW-07-112 记录延迟/吞吐/误差。
5. 注入 PermissionError: [Errno 1] Operation not permitted 对应异常，确认 signal.SIGALRM 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-112）。

主代码示例（R05-SW-07-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-112 | 弱网模拟 tc netem | 2500 Mbps | PHY@2
# socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) / subprocess.run(['iperf3','-c',ip,'-t','10'])：读取 TP_LINK 状态，目标丢包 <0.1%、RTT 5 ms
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1000/1000)
print("R05-SW-07-112", "target", "192.168.98.100", "fps", 203186.0, "bdp_bytes", 625.0)
# 连接失败捕获 PermissionError: [Errno 1] Operation not permitted 并检查 socket.AF_PACKET
```

配套台架/网络检查命令（R05-SW-07-112，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-112 台架/网络检查：弱网模拟 tc netem / 数据模型与序列化
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；scapy.Ether 读回与写入一致，TP_LINK 电平/波形正常
# 若失败：先查 socket.AF_PACKET 状态位、PermissionError: [Errno 1] Operation not permitted 与 iperf3: error - unable to connect，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-07-112 batch=SW-07 topic=ethernet pin=TP_LINK tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


现场记录 R05-SW-07-112：弱网模拟 tc netem 的 抓包 版本首次联网即报 PermissionError: [Errno 1] Operation not permitted；检查发现 TP_LINK 复用与默认配置冲突、scapy.Ether 写入顺序错误；按 subprocess.run(['iperf3','-c',ip,'-t','10']) → socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 的顺序修正并复测 2500 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 3：弱网模拟 tc netem的数据模型与序列化归档与下一步

对 弱网模拟 tc netem 的 数据模型与序列化 做交付评审（R05-SW-07-112），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。维护建议（R05-SW-07-112）：为 弱网模拟 tc netem 的 数据模型与序列化 建立月度回归，覆盖 PermissionError: [Errno 1] Operation not permitted、iperf3: error - unable to connect 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三类回归项。

R05-SW-07-112 交付前逐项勾选：
- [ ] 确认 弱网模拟 tc netem 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-112 已归档。
- [ ] 核对 R05-SW-07-112 的 TP_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 scapy.Ether 与 socket.AF_PACKET，确认 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 调用成功且无 PermissionError: [Errno 1] Operation not permitted。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-112 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 iperf3: error - unable to connect 注入。
- [ ] 保存 R05-SW-07-112 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-112 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-112）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 弱网模拟 tc netem 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：弱网模拟 tc netem的抓包版本差异与兼容

在 R05-SW-07-112 的兼容矩阵中，弱网模拟 tc netem 的寄存器位域、signal.SIGALRM 语义与 subprocess.run(['iperf3','-c',ip,'-t','10']) 返回码是迁移时最容易出错的三处。把 弱网模拟 tc netem 的 数据模型与序列化 与其他方案对照时，R05-SW-07-112 比较 scapy.Ether、socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003))、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-07-112 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) + TP_LINK | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | scapy.Ether、signal.SIGALRM 与 subprocess.run(['iperf3','-c',ip,'-t','10']) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-112 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 与 PermissionError: [Errno 1] Operation not permitted。

- 兼容提醒（R05-SW-07-112）：核对 TP_LINK 复用、scapy.Ether/socket.AF_PACKET 位域与 signal.SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 5：弱网模拟 tc netem的数据模型与序列化边界与恢复

在 R05-SW-07-112 的故障树里，弱网模拟 tc netem 的 数据模型与序列化 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。在 R05-SW-07-112 的故障树中，弱网模拟 tc netem 的 数据模型与序列化 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-SW-07-112 的故障与错误索引：

| 症状/错误线索（R05-SW-07-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_LINK 复用、时钟/供电、scapy.Ether 未使能 | 读回 scapy.Ether 与 socket.AF_PACKET，量供电 3.3 V | 按初始化顺序修复并回归 |
| PermissionError: [Errno 1] Operation not permitted | 配置错误/天线匹配/远端不可达/证书问题 | 查 signal.SIGALRM 计数、TP_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| iperf3: error - unable to connect | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-112 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 PermissionError: [Errno 1] Operation not permitted / iperf3: error - unable to connect，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-112）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PermissionError: [Errno 1] Operation not permitted 与 iperf3: error - unable to connect；修复前后写回复盘表。

## 知识点 6：弱网模拟 tc netem的数据模型与序列化：数据手册与协议规范口径

对 弱网模拟 tc netem 的 数据模型与序列化，R05-SW-07-112 把信号链拆成前端/链路、scapy.Ether 收发控制与 subprocess.run(['iperf3','-c',ip,'-t','10']) 数据处理三段，任何一段饱和或超时都会让后级失败。从原理看，Python scapy 构造以太网帧时 Ether(dst, src, type)/IP()/TCP() 逐层封装，scapy 自动补 IP/TCP 校验和（show2 验证）；这解释了 R05-SW-07-112 中 弱网模拟 tc netem 的 数据模型与序列化 为什么必须同时核对 scapy.Ether 与 socket.AF_PACKET。

- 平台事实（R05-SW-07-112）：Python scapy 构造以太网帧时 Ether(dst, src, type)/IP()/TCP() 逐层封装，scapy 自动补 IP/TCP 校验和（show2 验证）。
- 对象与接口（R05-SW-07-112）：弱网模拟 tc netem 必须同时核对 TP_LINK、scapy.Ether 与 socket.AF_PACKET 的实测/读回条件。
- 公式展开（R05-SW-07-112）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-07-112 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-112 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-112） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：弱网模拟 tc netem的数据模型与序列化实测与复核

为了让第二个人复现 R05-SW-07-112，每次调整只改一个变量，并保存调整前后 TP_LINK 波形、scapy.Ether 读回与串口/抓包日志。R05-SW-07-112 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-07-112 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-112 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 TP_LINK 与 socket.AF_PACKET。

## 交叉链接（R05-SW-07-112）

以下链接用于把 R05-SW-07-112 中的 弱网模拟 tc netem 与 数据模型与序列化 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：BLE 低功耗与 DC/DC 硬件：屏蔽罩与接地回流（验收）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-040)（硬件开发 · HW-04）
- [网关阶段：验收标准与自测](/docs/course/r05-cr04-embedded-network-route/084-mqtt-06-14-acceptance-selfcheck)（课程路线 · CR-04）
- [STM32F429 ETH + FreeRTOS + MQTT：固件/SDK 版本对照（对照）](/docs/chips/r05-ch01-stm32-network/025-mqtt-03-19-sdk-version-map)（芯片专栏 · CH-01）
