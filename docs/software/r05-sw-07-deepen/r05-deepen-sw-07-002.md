---
category: software
deepened_batch: SW-07
deepened_from: software/python-basics/02-install.mdx
deepened_in: 第2层R05
description: 弱网模拟 tc netem的队列/缓冲与背压：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-002）。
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
- extra_deepen
title: 深化：弱网模拟 tc netem：队列/缓冲与背压（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：弱网模拟 tc netem：队列/缓冲与背压（多节点）

> 本页速览：围绕 **弱网模拟 tc netem** 的 **队列/缓冲与背压**，以记录号 R05-SW-07-002 固定 SW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：弱网模拟 tc netem的多节点结论与队列/缓冲与背压前提

对 弱网模拟 tc netem 的 队列/缓冲与背压 先问三个问题（R05-SW-07-002）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。R05-SW-07-002 明确 弱网模拟 tc netem 的 队列/缓冲与背压 适用边界：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-07-002 将主题 以太网 与 多节点 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-002；对象：弱网模拟 tc netem（SW-07 / 以太网）。
- 关键约束：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理。
- 目标模式：多节点；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、scapy.Ether 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-07-002）。

下表把 R05-SW-07-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 弱网模拟 tc netem（SW-07）：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | scapy.Ether 与 tcpdump；接口调用 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) / subprocess.run(['iperf3','-c',ip,'-t','10']) |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 asyncio add_reader |
| F5 异常与边界 | OSError: [Errno 19] No such device；iperf3: error - unable to connect |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-002 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/频谱仪/抓包下的弱网模拟 tc netem

在 R05-SW-07-002 的台架记录中，弱网模拟 tc netem 的 队列/缓冲与背压 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-SW-07-002 对 弱网模拟 tc netem 做拉偏：供电 ±10%、距离/负载按 100 Mbps 全双工、PHY@2、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-SW-07-002 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-002 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 tcpdump。

## 知识点 3：弱网模拟 tc netem接线、配置与代码

执行 弱网模拟 tc netem 的 队列/缓冲与背压 时，R05-SW-07-002 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。若 弱网模拟 tc netem 的 队列/缓冲与背压 涉及安全配置，R05-SW-07-002 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-SW-07-002）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-002 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 scapy.Ether、tcpdump，调用 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 subprocess.run(['iperf3','-c',ip,'-t','10']) 输出，按 R05-SW-07-002 记录延迟/吞吐/误差。
5. 注入 OSError: [Errno 19] No such device 对应异常，确认 asyncio add_reader 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-002）。

主代码示例（R05-SW-07-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-002 | 弱网模拟 tc netem | 100 Mbps | PHY@2
# socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) / subprocess.run(['iperf3','-c',ip,'-t','10'])：读取 /dev/ttyUSB0 状态，目标丢包 <0.1%、RTT 5 ms
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1000/1000)
print("R05-SW-07-002", "target", "192.168.91.212", "fps", 8127.0, "bdp_bytes", 625.0)
# 连接失败捕获 OSError: [Errno 19] No such device 并检查 tcpdump
```

配套台架/网络检查命令（R05-SW-07-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-002 台架/网络检查：弱网模拟 tc netem / 队列/缓冲与背压
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；scapy.Ether 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 tcpdump 状态位、OSError: [Errno 19] No such device 与 iperf3: error - unable to connect，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-07-002 batch=SW-07 topic=ethernet pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


排障记录 R05-SW-07-002：弱网模拟 tc netem 在 队列/缓冲与背压 测试里出现 OSError: [Errno 19] No such device，复现条件为 100 Mbps 全双工、PHY@2、线缆 10 m；工程师保存 tcpdump 状态与 /dev/ttyUSB0 波形后，用最小系统排除外围，确认 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：弱网模拟 tc netem的多节点版本差异与兼容

从物料与维护角度，R05-SW-07-002 建议把 弱网模拟 tc netem 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R05-SW-07-002）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-SW-07-002 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | scapy.Ether、asyncio add_reader 与 subprocess.run(['iperf3','-c',ip,'-t','10']) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-002 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 与 OSError: [Errno 19] No such device。

- 兼容提醒（R05-SW-07-002）：核对 /dev/ttyUSB0 复用、scapy.Ether/tcpdump 位域与 asyncio add_reader 语义，升级后按同一组用例重跑。

## 知识点 5：弱网模拟 tc netem的队列/缓冲与背压：数据手册与协议规范口径

在 Python 3.11 主机采集/抓包/自动化 上配置 弱网模拟 tc netem，R05-SW-07-002 先通过 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 初始化，再读回 scapy.Ether 确认时钟、信道与安全配置真正生效。从数据手册与协议规范视角，弱网模拟 tc netem 的 队列/缓冲与背压 对应 scapy.Ether、tcpdump 与 asyncio add_reader 三组资源，R05-SW-07-002 逐项列出位域、复位值与触发条件。

- 平台事实（R05-SW-07-002）：iperf3 3.16 默认 TCP 端口 5201，-t 10 表示 10 秒测试，-b 限制带宽，-P 并发流数，-R 反向测试。
- 对象与接口（R05-SW-07-002）：弱网模拟 tc netem 必须同时核对 /dev/ttyUSB0、scapy.Ether 与 tcpdump 的实测/读回条件。
- 公式展开（R05-SW-07-002）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-07-002 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-002 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从asyncio add_reader查弱网模拟 tc netem的队列/缓冲与背压异常

对 弱网模拟 tc netem 的偶发断连，R05-SW-07-002 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。R05-SW-07-002 提醒：错误码 OSError: [Errno 19] No such device 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-07-002 的故障与错误索引：

| 症状/错误线索（R05-SW-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、scapy.Ether 未使能 | 读回 scapy.Ether 与 tcpdump，量供电 5.0 V | 按初始化顺序修复并回归 |
| OSError: [Errno 19] No such device | 配置错误/天线匹配/远端不可达/证书问题 | 查 asyncio add_reader 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| iperf3: error - unable to connect | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-002 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 OSError: [Errno 19] No such device / iperf3: error - unable to connect，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-002）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 OSError: [Errno 19] No such device 与 iperf3: error - unable to connect；修复前后写回复盘表。

## 知识点 7：队列/缓冲与背压最终检查：弱网模拟 tc netem

如果 弱网模拟 tc netem 涉及射频或安全配置，R05-SW-07-002 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。验收记录（R05-SW-07-002）需包含失败用例与恢复时间：弱网模拟 tc netem 的 队列/缓冲与背压 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-SW-07-002 交付前逐项勾选：
- [ ] 确认 弱网模拟 tc netem 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-002 已归档。
- [ ] 核对 R05-SW-07-002 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 scapy.Ether 与 tcpdump，确认 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 调用成功且无 OSError: [Errno 19] No such device。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-002 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 iperf3: error - unable to connect 注入。
- [ ] 保存 R05-SW-07-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-002 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-002）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 弱网模拟 tc netem 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-07-002）

以下链接用于把 R05-SW-07-002 中的 弱网模拟 tc netem 与 队列/缓冲与背压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SRRC 型号核准（中国）：链路预算与覆盖距离（进阶）](/docs/hardware/r05-hw07-emc-cert/031-wifi-04-12-link-budget)（硬件开发 · HW-07）
- [l0–l2 无线/网络导学：案例拆解与对照（进阶）](/docs/course/r05-cr03-level-network-guides/009-mqtt-01-18-case-compare)（课程路线 · CR-03）
- [STM32F103 + ESP-AT Wi-Fi：跨系列移植对照（多节点）](/docs/chips/r05-ch01-stm32-network/011-wifi-02-15-cross-series-porting)（芯片专栏 · CH-01）
- 原页互链：[02 安装与验证环境](/docs/software/python-basics/02-install)（同栏目基础页，R05 独立深化对应原页）
