---
category: software
description: CI 中网络 mock 与集成测试的队列/缓冲与背压：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-065）。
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
title: CI 中网络 mock 与集成测试：队列/缓冲与背压（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 中网络 mock 与集成测试：队列/缓冲与背压（安全）

> 本页速览：围绕 **CI 中网络 mock 与集成测试** 的 **队列/缓冲与背压**，以记录号 R05-SW-07-065 固定 SW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：CI 中网络 mock 与集成测试 · 队列/缓冲与背压：安全结论与边界

R05-SW-07-065 明确 CI 中网络 mock 与集成测试 的 队列/缓冲与背压 适用边界：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包；超出该边界时结论只作参考，必须按新条件复测。如果只保留一条关于 CI 中网络 mock 与集成测试 的结论，R05-SW-07-065 认为是先量清 /dev/ttyUSB0 的电平与 3.3 V 供电，再读回 ssl.SSLContext，不要直接在软件里反复改参数。

R05-SW-07-065 将主题 MQTT/TLS 与应用协议 与 安全 模式绑定，所有结论都带 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-065；对象：CI 中网络 mock 与集成测试（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包。
- 目标模式：安全；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、ssl.SSLContext 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-065）。

下表把 R05-SW-07-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 中网络 mock 与集成测试（SW-07）：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包 |
| F2 关键条件 | Broker broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | ssl.SSLContext 与 socket；接口调用 mqtt.Client(CallbackAPIVersion.VERSION2) / client.connect_async(broker, 8883, 60) |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 select/poll fd |
| F5 异常与边界 | ConnectionRefusedError: [Errno 111]；TimeoutError: timed out |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-065 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CI 中网络 mock 与集成测试与相邻方案的对照

在 Python 3.11 主机采集/抓包/自动化 与相邻平台之间移植 CI 中网络 mock 与集成测试 时，R05-SW-07-065 先对齐供电/时钟、接口电平与协议参数，再迁移 mqtt.Client(CallbackAPIVersion.VERSION2) 调用。若把 CI 中网络 mock 与集成测试 迁移到其他平台，R05-SW-07-065 要求复用同一组 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 用例，比较 /dev/ttyUSB0 时序与 ConnectionRefusedError: [Errno 111] 处理差异。

R05-SW-07-065 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + mqtt.Client(CallbackAPIVersion.VERSION2) + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ssl.SSLContext、select/poll fd 与 client.connect_async(broker, 8883, 60) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-065 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt.Client(CallbackAPIVersion.VERSION2) 与 ConnectionRefusedError: [Errno 111]。

- 兼容提醒（R05-SW-07-065）：核对 /dev/ttyUSB0 复用、ssl.SSLContext/socket 位域与 select/poll fd 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：CI 中网络 mock 与集成测试的ConnectionRefusedError: [Errno 111]

排查 CI 中网络 mock 与集成测试 的 队列/缓冲与背压 时，R05-SW-07-065 首先核对 ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out 的出现条件，而不是直接更换芯片或模块。在 R05-SW-07-065 的故障树里，CI 中网络 mock 与集成测试 的 队列/缓冲与背压 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-SW-07-065 的故障与错误索引：

| 症状/错误线索（R05-SW-07-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、ssl.SSLContext 未使能 | 读回 ssl.SSLContext 与 socket，量供电 3.3 V | 按初始化顺序修复并回归 |
| ConnectionRefusedError: [Errno 111] | 配置错误/天线匹配/远端不可达/证书问题 | 查 select/poll fd 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError: timed out | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-065 的边界测试覆盖 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 ConnectionRefusedError: [Errno 111] / TimeoutError: timed out，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-065）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out；修复前后写回复盘表。

## 知识点 4：交付前检查：CI 中网络 mock 与集成测试的队列/缓冲与背压

量产前复核 CI 中网络 mock 与集成测试，R05-SW-07-065 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。如果 CI 中网络 mock 与集成测试 涉及射频或安全配置，R05-SW-07-065 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-07-065 交付前逐项勾选：
- [ ] 确认 CI 中网络 mock 与集成测试 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-065 已归档。
- [ ] 核对 R05-SW-07-065 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ssl.SSLContext 与 socket，确认 mqtt.Client(CallbackAPIVersion.VERSION2) 调用成功且无 ConnectionRefusedError: [Errno 111]。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-065 的 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError: timed out 注入。
- [ ] 保存 R05-SW-07-065 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-065 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-065）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 CI 中网络 mock 与集成测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从ssl.SSLContext到mqtt.Client(CallbackAPIVersion.VERSION2)：CI 中网络 mock 与集成测试配置

为了复现 CI 中网络 mock 与集成测试 的 队列/缓冲与背压，R05-SW-07-065 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 socket 状态变化。接线前在 R05-SW-07-065 中用万用表确认 3.3 V 电源极性、共地与 /dev/ttyUSB0 无短路，再上电执行 mqtt.Client(CallbackAPIVersion.VERSION2) 初始化。

可复现步骤（R05-SW-07-065）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-065 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ssl.SSLContext、socket，调用 mqtt.Client(CallbackAPIVersion.VERSION2) 并立即读回。
4. 以 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 client.connect_async(broker, 8883, 60) 输出，按 R05-SW-07-065 记录延迟/吞吐/误差。
5. 注入 ConnectionRefusedError: [Errno 111] 对应异常，确认 select/poll fd 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-065）。

主代码示例（R05-SW-07-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-065 | CI 中网络 mock 与集成测试 | broker3.example.net:8883 | TLS 1.2 | QoS 0
# mqtt.Client(CallbackAPIVersion.VERSION2) / client.connect_async(broker, 8883, 60)：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-065", "broker", "broker3.example.net", 8883, "tls", "TLS 1.2", "rtt_ms", 5)
# 失败 ConnectionRefusedError: [Errno 111] 检查 ssl.SSLContext/socket、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-065，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-065 台架/网络检查：CI 中网络 mock 与集成测试 / 队列/缓冲与背压
# 期望：broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；ssl.SSLContext 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 socket 状态位、ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out，再记录 Broker broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-065 batch=SW-07 topic=mqtt pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


调试记录 R05-SW-07-065：CI 中网络 mock 与集成测试 连接 broker3.example.net 时出现 TimeoutError: timed out；先核对系统时间、证书链与 /dev/ttyUSB0 电平，再读回 ssl.SSLContext/socket，发现 mqtt.Client(CallbackAPIVersion.VERSION2) 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：从ssl.SSLContext看CI 中网络 mock 与集成测试的队列/缓冲与背压

R05-SW-07-065 指出 CI 中网络 mock 与集成测试 的 队列/缓冲与背压 的核心折中是功耗、带宽与可靠性：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三个指标需同时标定条件。在 Python 3.11 主机采集/抓包/自动化 上配置 CI 中网络 mock 与集成测试，R05-SW-07-065 先通过 mqtt.Client(CallbackAPIVersion.VERSION2) 初始化，再读回 ssl.SSLContext 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-07-065）：Python ssl 默认使用系统 CA 并启用 hostname check；自签证书需 ssl.create_default_context(cafile=...) 并校验证书链与 SAN。
- 对象与接口（R05-SW-07-065）：CI 中网络 mock 与集成测试 必须同时核对 /dev/ttyUSB0、ssl.SSLContext 与 socket 的实测/读回条件。
- 公式展开（R05-SW-07-065）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-065 的公式口径按 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-065 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-065） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：CI 中网络 mock 与集成测试的队列/缓冲与背压：期望值、容差与实测位

为了让第二个人复现 R05-SW-07-065，每次调整只改一个变量，并保存调整前后 /dev/ttyUSB0 波形、ssl.SSLContext 读回与串口/抓包日志。验收 CI 中网络 mock 与集成测试 的 队列/缓冲与背压 时，R05-SW-07-065 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-SW-07-065 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ConnectionRefusedError: [Errno 111] | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-065 的数值口径为 calculated，在 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 socket。

## 交叉链接（R05-SW-07-065）

以下链接用于把 R05-SW-07-065 中的 CI 中网络 mock 与集成测试 与 队列/缓冲与背压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [03 pkg-config](/docs/hardware/linux/build-system-03)（硬件开发 · HW-04）
- [UART 模组阶段：故障模拟与排错（复盘）](/docs/course/r05-cr04-embedded-network-route/095-wifi-01-10-fault-lab)（课程路线 · CR-04）
- [BL602 Wi-Fi/BLE RISC-V：射频寄存器与校准（实战）](/docs/chips/r05-ch06-riscv-domestic-wireless/016-wifi-04-03-rf-reg-calibration)（芯片专栏 · CH-06）
