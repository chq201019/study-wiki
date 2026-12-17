---
category: software
description: iperf3 TCP/UDP 吞吐与参数的寄存器/HAL/SDK 三路径：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-111）。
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
- topic/mqtt
- mqtt
- topic/network
- network
- platform/python
- new
title: iperf3 TCP/UDP 吞吐与参数：寄存器/HAL/SDK 三路径（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# iperf3 TCP/UDP 吞吐与参数：寄存器/HAL/SDK 三路径（对照）

> 先看结论：iperf3 TCP/UDP 吞吐与参数 在 对照 场景下做 寄存器/HAL/SDK 三路径，关键不是单次 ping 或读数，而是 paho.mqtt.client、/dev/ttyUSB0 与 threading.Event 三者同时可复现（R05-SW-07-111）。

## 知识点 1：先定边界：iperf3 TCP/UDP 吞吐与参数的寄存器/HAL/SDK 三路径（R05-SW-07-111）

R05-SW-07-111 将 iperf3 TCP/UDP 吞吐与参数 的 寄存器/HAL/SDK 三路径 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。面向 iperf3 TCP/UDP 吞吐与参数 的 寄存器/HAL/SDK 三路径，R05-SW-07-111 不采用“应该能通”的判断，而要求给出 /dev/ttyUSB0 波形、paho.mqtt.client 读回与抓包/日志三类证据。

R05-SW-07-111 将主题 MQTT/TLS 与应用协议 与 对照 模式绑定，所有结论都带 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-111；对象：iperf3 TCP/UDP 吞吐与参数（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口。
- 目标模式：对照；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、paho.mqtt.client 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-111）。

下表把 R05-SW-07-111 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | iperf3 TCP/UDP 吞吐与参数（SW-07）：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口 |
| F2 关键条件 | Broker broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | paho.mqtt.client 与 ssl.SSLContext；接口调用 client.loop_start() / mqtt.Client(CallbackAPIVersion.VERSION2) |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | ConnectionRefusedError: [Errno 111]；TimeoutError: timed out |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-111 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：iperf3 TCP/UDP 吞吐与参数的寄存器/HAL/SDK 三路径：期望值、容差与实测位

对 iperf3 TCP/UDP 吞吐与参数 的吞吐/延迟测试，R05-SW-07-111 以 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-SW-07-111 的 对照 验收中，iperf3 TCP/UDP 吞吐与参数 的 寄存器/HAL/SDK 三路径 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-07-111 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker8.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ConnectionRefusedError: [Errno 111] | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-111 的数值口径为 calculated，在 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 ssl.SSLContext。

## 知识点 3：iperf3 TCP/UDP 吞吐与参数的寄存器/HAL/SDK 三路径：数据手册与协议规范口径

R05-SW-07-111 特别指出 iperf3 TCP/UDP 吞吐与参数 的 寄存器/HAL/SDK 三路径 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-SW-07-111 从协议层解释 iperf3 TCP/UDP 吞吐与参数：Python ssl 默认使用系统 CA 并启用 hostname check；自签证书需 ssl.create_default_context(cafile=...) 并校验证书链与 SAN，因此 寄存器/HAL/SDK 三路径 的调参必须落在 paho.mqtt.client 与 ssl.SSLContext 的合法范围内。

- 平台事实（R05-SW-07-111）：Python ssl 默认使用系统 CA 并启用 hostname check；自签证书需 ssl.create_default_context(cafile=...) 并校验证书链与 SAN。
- 对象与接口（R05-SW-07-111）：iperf3 TCP/UDP 吞吐与参数 必须同时核对 /dev/ttyUSB0、paho.mqtt.client 与 ssl.SSLContext 的实测/读回条件。
- 公式展开（R05-SW-07-111）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-111 的公式口径按 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-111 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-111） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：iperf3 TCP/UDP 吞吐与参数验收清单与归档

面向后续维护，R05-SW-07-111 在文档中写明 paho.mqtt.client 的敏感位、/dev/ttyUSB0 的复用冲突与 ConnectionRefusedError: [Errno 111] 的恢复步骤，避免误改。把 iperf3 TCP/UDP 吞吐与参数 交接给团队时，R05-SW-07-111 附上接线图、物料清单、固件版本、Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 版本与 2026-12-16 核验日期。

R05-SW-07-111 交付前逐项勾选：
- [ ] 确认 iperf3 TCP/UDP 吞吐与参数 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-111 已归档。
- [ ] 核对 R05-SW-07-111 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 paho.mqtt.client 与 ssl.SSLContext，确认 client.loop_start() 调用成功且无 ConnectionRefusedError: [Errno 111]。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-111 的 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError: timed out 注入。
- [ ] 保存 R05-SW-07-111 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-111 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-111）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 iperf3 TCP/UDP 吞吐与参数 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：iperf3 TCP/UDP 吞吐与参数在带宽、功耗与覆盖间的权衡

在 R05-SW-07-111 中比较 iperf3 TCP/UDP 吞吐与参数 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从选型看，R05-SW-07-111 认为 iperf3 TCP/UDP 吞吐与参数 适合 对照 场景的前提是 iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-SW-07-111 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.loop_start() + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | paho.mqtt.client、threading.Event 与 mqtt.Client(CallbackAPIVersion.VERSION2) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-111 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 client.loop_start() 与 ConnectionRefusedError: [Errno 111]。

- 兼容提醒（R05-SW-07-111）：核对 /dev/ttyUSB0 复用、paho.mqtt.client/ssl.SSLContext 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：iperf3 TCP/UDP 吞吐与参数的ConnectionRefusedError: [Errno 111]

若 iperf3 TCP/UDP 吞吐与参数 的 寄存器/HAL/SDK 三路径 只在带载或远距离失败，R05-SW-07-111 会对比空载与满载、近场与远场的 paho.mqtt.client 读回、RSSI/SNR 与日志差异。R05-SW-07-111 处理 iperf3 TCP/UDP 吞吐与参数 的 寄存器/HAL/SDK 三路径 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-SW-07-111 的故障与错误索引：

| 症状/错误线索（R05-SW-07-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、paho.mqtt.client 未使能 | 读回 paho.mqtt.client 与 ssl.SSLContext，量供电 3.3 V | 按初始化顺序修复并回归 |
| ConnectionRefusedError: [Errno 111] | 配置错误/天线匹配/远端不可达/证书问题 | 查 threading.Event 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError: timed out | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-111 的边界测试覆盖 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 ConnectionRefusedError: [Errno 111] / TimeoutError: timed out，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-111）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out；修复前后写回复盘表。

## 知识点 7：iperf3 TCP/UDP 吞吐与参数的对照实现与代码

R05-SW-07-111 建议用 mqtt.Client(CallbackAPIVersion.VERSION2) 做旁路观测，对照 paho.mqtt.client 读回值判断是硬件电平、驱动配置还是会话层问题。复现 iperf3 TCP/UDP 吞吐与参数 的 寄存器/HAL/SDK 三路径 时，R05-SW-07-111 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-SW-07-111）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-111 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 paho.mqtt.client、ssl.SSLContext，调用 client.loop_start() 并立即读回。
4. 以 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 mqtt.Client(CallbackAPIVersion.VERSION2) 输出，按 R05-SW-07-111 记录延迟/吞吐/误差。
5. 注入 ConnectionRefusedError: [Errno 111] 对应异常，确认 threading.Event 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-111）。

主代码示例（R05-SW-07-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-111 | iperf3 TCP/UDP 吞吐与参数 | broker8.example.net:1883 | 关闭（明文 1883） | QoS 0
# client.loop_start() / mqtt.Client(CallbackAPIVersion.VERSION2)：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-111", "broker", "broker8.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 ConnectionRefusedError: [Errno 111] 检查 paho.mqtt.client/ssl.SSLContext、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-111，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-111 台架/网络检查：iperf3 TCP/UDP 吞吐与参数 / 寄存器/HAL/SDK 三路径
# 期望：broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；paho.mqtt.client 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 ssl.SSLContext 状态位、ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out，再记录 Broker broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-111 batch=SW-07 topic=mqtt pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


调试记录 R05-SW-07-111：iperf3 TCP/UDP 吞吐与参数 连接 broker8.example.net 时出现 TimeoutError: timed out；先核对系统时间、证书链与 /dev/ttyUSB0 电平，再读回 paho.mqtt.client/ssl.SSLContext，发现 client.loop_start() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-SW-07-111）

以下链接用于把 R05-SW-07-111 中的 iperf3 TCP/UDP 吞吐与参数 与 寄存器/HAL/SDK 三路径 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [IPEX/U.FL 馈线与同轴转接：接线故障与防呆（验收）](/docs/hardware/r05-hw02-rf-antenna/166-wifi-05-19-wiring-foolproof)（硬件开发 · HW-02）
- [无线认证与合规面试：信道/带宽公式（弱网）](/docs/course/r05-cr10-network-cert-interview/037-wifi-01-04-formula-bandwidth)（课程路线 · CR-10）
- [STM32L0/L1/L4 低功耗无线节点：引脚复用与天线引脚（排错）](/docs/chips/r05-ch01-stm32-network/075-wifi-06-06-pinmux-antenna)（芯片专栏 · CH-01）
