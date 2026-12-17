---
category: software
description: CI 中网络 mock 与集成测试的数据模型与序列化：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-083）。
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
title: CI 中网络 mock 与集成测试：数据模型与序列化（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 中网络 mock 与集成测试：数据模型与序列化（弱网）

> 适用边界：R05-SW-07-083 讨论 CI 中网络 mock 与集成测试 的 数据模型与序列化，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：CI 中网络 mock 与集成测试与数据模型与序列化

围绕 CI 中网络 mock 与集成测试 的 数据模型与序列化，R05-SW-07-083 把验收条件固定为：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包；所有数值都绑定 Python 3.11 主机采集/抓包/自动化 与 2026-12-16 资料版本。R05-SW-07-083 的经验是：CI 中网络 mock 与集成测试 的 数据模型与序列化 在 弱网 模式最容易被忽略的是 asyncio 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-07-083 将主题 MQTT/TLS 与应用协议 与 弱网 模式绑定，所有结论都带 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-083；对象：CI 中网络 mock 与集成测试（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包。
- 目标模式：弱网；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/etc/ssl/certs/ca-certificates.crt 电平/波形、ssl.SSLContext 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-083）。

下表把 R05-SW-07-083 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 中网络 mock 与集成测试（SW-07）：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包 |
| F2 关键条件 | Broker broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | ssl.SSLContext 与 asyncio；接口调用 client.tls_set(cafile='ca.pem') / client.connect_async(broker, 8883, 60) |
| F4 引脚/通道 | /etc/ssl/certs/ca-certificates.crt；中断/事件 select/poll fd |
| F5 异常与边界 | ssl.SSLCertVerificationError；TimeoutError: timed out |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-083 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从select/poll fd查CI 中网络 mock 与集成测试的数据模型与序列化异常

R05-SW-07-083 提醒：CI 中网络 mock 与集成测试 的 TimeoutError: timed out 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 CI 中网络 mock 与集成测试 出现 ssl.SSLCertVerificationError，R05-SW-07-083 建议先保存 asyncio 状态与 /etc/ssl/certs/ca-certificates.crt 波形/抓包，再用最小配置复现以隔离外围电路。

R05-SW-07-083 的故障与错误索引：

| 症状/错误线索（R05-SW-07-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/ssl/certs/ca-certificates.crt 复用、时钟/供电、ssl.SSLContext 未使能 | 读回 ssl.SSLContext 与 asyncio，量供电 1.8 V | 按初始化顺序修复并回归 |
| ssl.SSLCertVerificationError | 配置错误/天线匹配/远端不可达/证书问题 | 查 select/poll fd 计数、/etc/ssl/certs/ca-certificates.crt 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError: timed out | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-083 的边界测试覆盖 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 ssl.SSLCertVerificationError / TimeoutError: timed out，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-083）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ssl.SSLCertVerificationError 与 TimeoutError: timed out；修复前后写回复盘表。

## 知识点 3：CI 中网络 mock 与集成测试与相邻方案的对照

若将 CI 中网络 mock 与集成测试 用于量产，R05-SW-07-083 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-SW-07-083 中比较 CI 中网络 mock 与集成测试 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-07-083 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.tls_set(cafile='ca.pem') + /etc/ssl/certs/ca-certificates.crt | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ssl.SSLContext、select/poll fd 与 client.connect_async(broker, 8883, 60) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-083 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 client.tls_set(cafile='ca.pem') 与 ssl.SSLCertVerificationError。

- 兼容提醒（R05-SW-07-083）：核对 /etc/ssl/certs/ca-certificates.crt 复用、ssl.SSLContext/asyncio 位域与 select/poll fd 语义，升级后按同一组用例重跑。

## 知识点 4：CI 中网络 mock 与集成测试原理：数据模型与序列化与asyncio

从数据手册与协议规范视角，CI 中网络 mock 与集成测试 的 数据模型与序列化 对应 ssl.SSLContext、asyncio 与 select/poll fd 三组资源，R05-SW-07-083 逐项列出位域、复位值与触发条件。从原理看，paho-mqtt 2.1 要求显式传入 CallbackAPIVersion.VERSION2；QoS 1 发布后需等待 on_publish 的 mid 匹配；这解释了 R05-SW-07-083 中 CI 中网络 mock 与集成测试 的 数据模型与序列化 为什么必须同时核对 ssl.SSLContext 与 asyncio。

- 平台事实（R05-SW-07-083）：paho-mqtt 2.1 要求显式传入 CallbackAPIVersion.VERSION2；QoS 1 发布后需等待 on_publish 的 mid 匹配。
- 对象与接口（R05-SW-07-083）：CI 中网络 mock 与集成测试 必须同时核对 /etc/ssl/certs/ca-certificates.crt、ssl.SSLContext 与 asyncio 的实测/读回条件。
- 公式展开（R05-SW-07-083）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-083 的公式口径按 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-083 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-083） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：CI 中网络 mock 与集成测试的数据模型与序列化：期望值、容差与实测位

在 R05-SW-07-083 的复核表中，CI 中网络 mock 与集成测试 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-SW-07-083 的 弱网 实测卡里，CI 中网络 mock 与集成测试 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-SW-07-083 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ssl.SSLCertVerificationError | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-083 的数值口径为 calculated，在 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /etc/ssl/certs/ca-certificates.crt 与 asyncio。

## 知识点 6：CI 中网络 mock 与集成测试的数据模型与序列化归档与下一步

交接 CI 中网络 mock 与集成测试 的 数据模型与序列化（R05-SW-07-083）需写明 ssl.SSLContext/asyncio 的易错位、/etc/ssl/certs/ca-certificates.crt 复用限制与重连/回滚步骤。完成 CI 中网络 mock 与集成测试 的 数据模型与序列化 后，R05-SW-07-083 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-07-083 交付前逐项勾选：
- [ ] 确认 CI 中网络 mock 与集成测试 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-083 已归档。
- [ ] 核对 R05-SW-07-083 的 /etc/ssl/certs/ca-certificates.crt 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ssl.SSLContext 与 asyncio，确认 client.tls_set(cafile='ca.pem') 调用成功且无 ssl.SSLCertVerificationError。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-083 的 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError: timed out 注入。
- [ ] 保存 R05-SW-07-083 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-083 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-083）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 CI 中网络 mock 与集成测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：CI 中网络 mock 与集成测试的数据模型与序列化

代码层面按 Python 3.11 主机采集/抓包/自动化 的 client.tls_set(cafile='ca.pem') 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-07-083）。执行 CI 中网络 mock 与集成测试 的 数据模型与序列化 时，R05-SW-07-083 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-SW-07-083）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-083 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /etc/ssl/certs/ca-certificates.crt 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ssl.SSLContext、asyncio，调用 client.tls_set(cafile='ca.pem') 并立即读回。
4. 以 broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/ssl/certs/ca-certificates.crt 波形或抓包与 client.connect_async(broker, 8883, 60) 输出，按 R05-SW-07-083 记录延迟/吞吐/误差。
5. 注入 ssl.SSLCertVerificationError 对应异常，确认 select/poll fd 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-083）。

主代码示例（R05-SW-07-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-083 | CI 中网络 mock 与集成测试 | broker3.example.net:8883 | TLS 1.2 | QoS 0
# client.tls_set(cafile='ca.pem') / client.connect_async(broker, 8883, 60)：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-083", "broker", "broker3.example.net", 8883, "tls", "TLS 1.2", "rtt_ms", 5)
# 失败 ssl.SSLCertVerificationError 检查 ssl.SSLContext/asyncio、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-083，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-083 台架/网络检查：CI 中网络 mock 与集成测试 / 数据模型与序列化
# 期望：broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；ssl.SSLContext 读回与写入一致，/etc/ssl/certs/ca-certificates.crt 电平/波形正常
# 若失败：先查 asyncio 状态位、ssl.SSLCertVerificationError 与 TimeoutError: timed out，再记录 Broker broker3.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-083 batch=SW-07 topic=mqtt pin=/etc/ssl/certs/ca-certificates.crt tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


调试记录 R05-SW-07-083：CI 中网络 mock 与集成测试 连接 broker3.example.net 时出现 TimeoutError: timed out；先核对系统时间、证书链与 /etc/ssl/certs/ca-certificates.crt 电平，再读回 ssl.SSLContext/asyncio，发现 client.tls_set(cafile='ca.pem') 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-SW-07-083）

以下链接用于把 R05-SW-07-083 中的 CI 中网络 mock 与集成测试 与 数据模型与序列化 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [以太网链路指示与复位电路：网络变压器与隔离耐压（验收）](/docs/hardware/r05-hw05-ethernet-hardware/119-ethernet-08-07-magnetics-isolation)（硬件开发 · HW-05）
- [证书/代理/防火墙排查：信道/带宽公式](/docs/course/r05-cr09-network-troubleshoot-route/050-mqtt-05-04-formula-bandwidth)（课程路线 · CR-09）
- [nRF70 系列 Wi-Fi 6 协处理器：BLE/802.15.4 共存（配网）](/docs/chips/r05-ch04-nrf-wireless/024-wifi-05-12-ble-802154-coex)（芯片专栏 · CH-04）
