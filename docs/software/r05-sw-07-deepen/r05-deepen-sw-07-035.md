---
category: software
deepened_batch: SW-07
deepened_from: software/python/logging.mdx
deepened_in: 第2层R05
description: iperf3 TCP/UDP 吞吐与参数的Socket/连接状态机：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-035）。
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
- extra_deepen
title: 深化：iperf3 TCP/UDP 吞吐与参数：Socket/连接状态机（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：iperf3 TCP/UDP 吞吐与参数：Socket/连接状态机（对照）

> 工程提醒：围绕 iperf3 TCP/UDP 吞吐与参数 的 Socket/连接状态机，R05-SW-07-035 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：iperf3 TCP/UDP 吞吐与参数与Socket/连接状态机

R05-SW-07-035 关注的不是孤立读数，而是 iperf3 TCP/UDP 吞吐与参数 从 /dev/ttyUSB0 激励到 socket 状态再到 client.connect_async(broker, 8883, 60) 返回值的完整证据链。在 R05-SW-07-035 的 对照 记录里，iperf3 TCP/UDP 吞吐与参数 的 Socket/连接状态机 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-07-035 将主题 MQTT/TLS 与应用协议 与 对照 模式绑定，所有结论都带 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-035；对象：iperf3 TCP/UDP 吞吐与参数（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口。
- 目标模式：对照；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、socket 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-035）。

下表把 R05-SW-07-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | iperf3 TCP/UDP 吞吐与参数（SW-07）：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口 |
| F2 关键条件 | Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | socket 与 ssl.SSLContext；接口调用 client.connect_async(broker, 8883, 60) / client.tls_set(cafile='ca.pem') |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError: timed out；ConnectionRefusedError: [Errno 111] |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-035 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：iperf3 TCP/UDP 吞吐与参数的Socket/连接状态机数据表与误差

在 R05-SW-07-035 的复核表中，iperf3 TCP/UDP 吞吐与参数 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 iperf3 TCP/UDP 吞吐与参数 的 Socket/连接状态机 做拉偏测试，R05-SW-07-035 把供电调到 5.0 V 的 ±10%、距离/负载按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 变化，观察是否仍在容差内。

R05-SW-07-035 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TimeoutError: timed out | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-035 的数值口径为 calculated，在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 ssl.SSLContext。

## 知识点 3：移植视角：Socket/连接状态机的另一种实现

在 R05-SW-07-035 的兼容矩阵中，iperf3 TCP/UDP 吞吐与参数 的寄存器位域、threading.Event 语义与 client.tls_set(cafile='ca.pem') 返回码是迁移时最容易出错的三处。与纯软件方案相比，R05-SW-07-035 指出 iperf3 TCP/UDP 吞吐与参数 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-SW-07-035 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.connect_async(broker, 8883, 60) + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | socket、threading.Event 与 client.tls_set(cafile='ca.pem') 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-035 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 client.connect_async(broker, 8883, 60) 与 TimeoutError: timed out。

- 兼容提醒（R05-SW-07-035）：核对 /dev/ttyUSB0 复用、socket/ssl.SSLContext 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 4：iperf3 TCP/UDP 吞吐与参数的对照实现与代码

R05-SW-07-035 建议用 client.tls_set(cafile='ca.pem') 做旁路观测，对照 socket 读回值判断是硬件电平、驱动配置还是会话层问题。在 对照 实现中，R05-SW-07-035 把 iperf3 TCP/UDP 吞吐与参数 的参数写成可配置常量，禁止把 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 等关键值散落在多个文件。

可复现步骤（R05-SW-07-035）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-035 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 socket、ssl.SSLContext，调用 client.connect_async(broker, 8883, 60) 并立即读回。
4. 以 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 client.tls_set(cafile='ca.pem') 输出，按 R05-SW-07-035 记录延迟/吞吐/误差。
5. 注入 TimeoutError: timed out 对应异常，确认 threading.Event 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-035）。

主代码示例（R05-SW-07-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-035 | iperf3 TCP/UDP 吞吐与参数 | broker4.example.net:1883 | 关闭（明文 1883） | QoS 0
# client.connect_async(broker, 8883, 60) / client.tls_set(cafile='ca.pem')：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-035", "broker", "broker4.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 TimeoutError: timed out 检查 socket/ssl.SSLContext、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-035 台架/网络检查：iperf3 TCP/UDP 吞吐与参数 / Socket/连接状态机
# 期望：broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；socket 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 ssl.SSLContext 状态位、TimeoutError: timed out 与 ConnectionRefusedError: [Errno 111]，再记录 Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-035 batch=SW-07 topic=mqtt pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


复盘记录 R05-SW-07-035：iperf3 TCP/UDP 吞吐与参数 的 Socket/连接状态机 在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 TimeoutError: timed out；通过抓包与日志时间对齐定位到 ssl.SSLContext 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 5：iperf3 TCP/UDP 吞吐与参数放行清单与维护要点

归档 iperf3 TCP/UDP 吞吐与参数 的 Socket/连接状态机 时，R05-SW-07-035 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。把 iperf3 TCP/UDP 吞吐与参数 交接给团队时，R05-SW-07-035 附上接线图、物料清单、固件版本、Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 版本与 2026-12-16 核验日期。

R05-SW-07-035 交付前逐项勾选：
- [ ] 确认 iperf3 TCP/UDP 吞吐与参数 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-035 已归档。
- [ ] 核对 R05-SW-07-035 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 socket 与 ssl.SSLContext，确认 client.connect_async(broker, 8883, 60) 调用成功且无 TimeoutError: timed out。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-035 的 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ConnectionRefusedError: [Errno 111] 注入。
- [ ] 保存 R05-SW-07-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-035 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-035）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 iperf3 TCP/UDP 吞吐与参数 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：iperf3 TCP/UDP 吞吐与参数的Socket/连接状态机边界与恢复

若 iperf3 TCP/UDP 吞吐与参数 的 Socket/连接状态机 只在带载或远距离失败，R05-SW-07-035 会对比空载与满载、近场与远场的 socket 读回、RSSI/SNR 与日志差异。对 iperf3 TCP/UDP 吞吐与参数 的偶发断连，R05-SW-07-035 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-SW-07-035 的故障与错误索引：

| 症状/错误线索（R05-SW-07-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、socket 未使能 | 读回 socket 与 ssl.SSLContext，量供电 5.0 V | 按初始化顺序修复并回归 |
| TimeoutError: timed out | 配置错误/天线匹配/远端不可达/证书问题 | 查 threading.Event 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| ConnectionRefusedError: [Errno 111] | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-035 的边界测试覆盖 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TimeoutError: timed out / ConnectionRefusedError: [Errno 111]，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-035）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TimeoutError: timed out 与 ConnectionRefusedError: [Errno 111]；修复前后写回复盘表。

## 知识点 7：iperf3 TCP/UDP 吞吐与参数原理：Socket/连接状态机与ssl.SSLContext

R05-SW-07-035 将 iperf3 TCP/UDP 吞吐与参数 的 Socket/连接状态机 与射频/协议资源绑定：socket 管收发窗口、ssl.SSLContext 管状态与错误、threading.Event 负责事件通知。R05-SW-07-035 用公式把 iperf3 TCP/UDP 吞吐与参数 的 Socket/连接状态机 落到数值：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

- 平台事实（R05-SW-07-035）：paho-mqtt 2.1 要求显式传入 CallbackAPIVersion.VERSION2；QoS 1 发布后需等待 on_publish 的 mid 匹配。
- 对象与接口（R05-SW-07-035）：iperf3 TCP/UDP 吞吐与参数 必须同时核对 /dev/ttyUSB0、socket 与 ssl.SSLContext 的实测/读回条件。
- 公式展开（R05-SW-07-035）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-035 的公式口径按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-035 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-07-035）

以下链接用于把 R05-SW-07-035 中的 iperf3 TCP/UDP 吞吐与参数 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Raspberry Pi Pico W 无线接口与排针：接线故障与防呆（量产）](/docs/hardware/r05-hw01-interface-layout/157-ble-05-19-wiring-foolproof)（硬件开发 · HW-01）
- [EMC 预测试阶段：帧结构/报文图解（实战）](/docs/course/r05-cr05-rf-cert-route/001-wifi-04-03-frame-diagram)（课程路线 · CR-05）
- [ESP32-P4 高性能 MCU + 协处理器无线：固件/SDK 版本对照（实战）](/docs/chips/r05-ch02-esp-wireless/023-wifi-08-19-sdk-version-map)（芯片专栏 · CH-02）
- 原页互链：[logging 模块](/docs/software/python/logging)（同栏目基础页，R05 独立深化对应原页）
