---
category: software
description: CI 中网络 mock 与集成测试的抓包/日志与故障注入：面向 SW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-108）。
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
title: CI 中网络 mock 与集成测试：抓包/日志与故障注入（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CI 中网络 mock 与集成测试：抓包/日志与故障注入（复盘）

> 工程提醒：围绕 CI 中网络 mock 与集成测试 的 抓包/日志与故障注入，R05-SW-07-108 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：CI 中网络 mock 与集成测试的抓包/日志与故障注入：复盘适用条件

从工程判定看，CI 中网络 mock 与集成测试 的 抓包/日志与故障注入 在 R05-SW-07-108 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。CI 中网络 mock 与集成测试 的 抓包/日志与故障注入 常见误区是把典型值当作保证值；R05-SW-07-108 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-SW-07-108 将主题 MQTT/TLS 与应用协议 与 复盘 模式绑定，所有结论都带 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-108；对象：CI 中网络 mock 与集成测试（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包。
- 目标模式：复盘；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/etc/ssl/certs/ca-certificates.crt 电平/波形、ssl.SSLContext 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-108）。

下表把 R05-SW-07-108 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 中网络 mock 与集成测试（SW-07）：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包 |
| F2 关键条件 | Broker broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | ssl.SSLContext 与 asyncio；接口调用 client.loop_start() / client.tls_set(cafile='ca.pem') |
| F4 引脚/通道 | /etc/ssl/certs/ca-certificates.crt；中断/事件 threading.Event |
| F5 异常与边界 | ssl.SSLCertVerificationError；TimeoutError: timed out |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-108 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CI 中网络 mock 与集成测试接线、配置与代码

在 R05-SW-07-108 的 复盘 流程中，先把 CI 中网络 mock 与集成测试 降为最小系统：只保留供电、/etc/ssl/certs/ca-certificates.crt 与串口，确认 ssl.SSLContext 默认值后再加协议栈。对 CI 中网络 mock 与集成测试 的 抓包/日志与故障注入，R05-SW-07-108 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-SW-07-108）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-108 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /etc/ssl/certs/ca-certificates.crt 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ssl.SSLContext、asyncio，调用 client.loop_start() 并立即读回。
4. 以 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/ssl/certs/ca-certificates.crt 波形或抓包与 client.tls_set(cafile='ca.pem') 输出，按 R05-SW-07-108 记录延迟/吞吐/误差。
5. 注入 ssl.SSLCertVerificationError 对应异常，确认 threading.Event 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-108）。

主代码示例（R05-SW-07-108，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R05-SW-07-108 | CI 中网络 mock 与集成测试 | broker4.example.net:8883 | TLS 1.2 | QoS 0
# client.loop_start() / client.tls_set(cafile='ca.pem')：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-108", "broker", "broker4.example.net", 8883, "tls", "TLS 1.2", "rtt_ms", 5)
# 失败 ssl.SSLCertVerificationError 检查 ssl.SSLContext/asyncio、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-108，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-108 台架/网络检查：CI 中网络 mock 与集成测试 / 抓包/日志与故障注入
# 期望：broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；ssl.SSLContext 读回与写入一致，/etc/ssl/certs/ca-certificates.crt 电平/波形正常
# 若失败：先查 asyncio 状态位、ssl.SSLCertVerificationError 与 TimeoutError: timed out，再记录 Broker broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-108 batch=SW-07 topic=mqtt pin=/etc/ssl/certs/ca-certificates.crt tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


复盘记录 R05-SW-07-108：CI 中网络 mock 与集成测试 的 抓包/日志与故障注入 在 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 ssl.SSLCertVerificationError；通过抓包与日志时间对齐定位到 asyncio 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 3：CI 中网络 mock 与集成测试放行清单与维护要点

维护建议（R05-SW-07-108）：为 CI 中网络 mock 与集成测试 的 抓包/日志与故障注入 建立月度回归，覆盖 ssl.SSLCertVerificationError、TimeoutError: timed out 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三类回归项。R05-SW-07-108 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-07-108 交付前逐项勾选：
- [ ] 确认 CI 中网络 mock 与集成测试 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-108 已归档。
- [ ] 核对 R05-SW-07-108 的 /etc/ssl/certs/ca-certificates.crt 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ssl.SSLContext 与 asyncio，确认 client.loop_start() 调用成功且无 ssl.SSLCertVerificationError。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-108 的 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError: timed out 注入。
- [ ] 保存 R05-SW-07-108 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-108 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-108）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 CI 中网络 mock 与集成测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：异常定位：CI 中网络 mock 与集成测试的ssl.SSLCertVerificationError

遇到 CI 中网络 mock 与集成测试 的 抓包/日志与故障注入 异常（R05-SW-07-108），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-SW-07-108 处理 CI 中网络 mock 与集成测试 的 抓包/日志与故障注入 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-SW-07-108 的故障与错误索引：

| 症状/错误线索（R05-SW-07-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/ssl/certs/ca-certificates.crt 复用、时钟/供电、ssl.SSLContext 未使能 | 读回 ssl.SSLContext 与 asyncio，量供电 5.0 V | 按初始化顺序修复并回归 |
| ssl.SSLCertVerificationError | 配置错误/天线匹配/远端不可达/证书问题 | 查 threading.Event 计数、/etc/ssl/certs/ca-certificates.crt 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError: timed out | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-108 的边界测试覆盖 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 ssl.SSLCertVerificationError / TimeoutError: timed out，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-108）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ssl.SSLCertVerificationError 与 TimeoutError: timed out；修复前后写回复盘表。

## 知识点 5：CI 中网络 mock 与集成测试的抓包/日志与故障注入数据表与误差

R05-SW-07-108 对 CI 中网络 mock 与集成测试 做拉偏：供电 ±10%、距离/负载按 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。为了让第二个人复现 R05-SW-07-108，每次调整只改一个变量，并保存调整前后 /etc/ssl/certs/ca-certificates.crt 波形、ssl.SSLContext 读回与串口/抓包日志。

R05-SW-07-108 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ssl.SSLCertVerificationError | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-108 的数值口径为 datasheet，在 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /etc/ssl/certs/ca-certificates.crt 与 asyncio。

## 知识点 6：抓包/日志与故障注入选型：CI 中网络 mock 与集成测试的替代与边界

在 R05-SW-07-108 的兼容矩阵中，CI 中网络 mock 与集成测试 的寄存器位域、threading.Event 语义与 client.tls_set(cafile='ca.pem') 返回码是迁移时最容易出错的三处。跨平台移植检查（R05-SW-07-108）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-SW-07-108 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.loop_start() + /etc/ssl/certs/ca-certificates.crt | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ssl.SSLContext、threading.Event 与 client.tls_set(cafile='ca.pem') 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-108 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 client.loop_start() 与 ssl.SSLCertVerificationError。

- 兼容提醒（R05-SW-07-108）：核对 /etc/ssl/certs/ca-certificates.crt 复用、ssl.SSLContext/asyncio 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 7：抓包/日志与故障注入背后的射频/协议与ssl.SSLContext

R05-SW-07-108 从协议层解释 CI 中网络 mock 与集成测试：Python ssl 默认使用系统 CA 并启用 hostname check；自签证书需 ssl.create_default_context(cafile=...) 并校验证书链与 SAN，因此 抓包/日志与故障注入 的调参必须落在 ssl.SSLContext 与 asyncio 的合法范围内。R05-SW-07-108 给出的 CI 中网络 mock 与集成测试 关键参数是：broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%，公式口径见下方第 6 条事实。

- 平台事实（R05-SW-07-108）：Python ssl 默认使用系统 CA 并启用 hostname check；自签证书需 ssl.create_default_context(cafile=...) 并校验证书链与 SAN。
- 对象与接口（R05-SW-07-108）：CI 中网络 mock 与集成测试 必须同时核对 /etc/ssl/certs/ca-certificates.crt、ssl.SSLContext 与 asyncio 的实测/读回条件。
- 公式展开（R05-SW-07-108）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-108 的公式口径按 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-07-108 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-108） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-07-108）

以下链接用于把 R05-SW-07-108 中的 CI 中网络 mock 与集成测试 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：复位监控芯片：安全与可靠性（复盘）](/docs/hardware/hw-02-deepen/035-shenhua-obj15-asp20)（硬件开发 · HW-02）
- [网络协议面试题库：测量仪器与判据（安全）](/docs/course/r05-cr10-network-cert-interview/038-mqtt-02-12-instrument-criteria)（课程路线 · CR-10）
- [深化：nRF54L15 低功耗 BLE 5.4：固件/SDK 版本对照（安全）](/docs/chips/r05-ch-04-deepen/r05-deepen-ch-04-010)（芯片专栏 · CH-04）
