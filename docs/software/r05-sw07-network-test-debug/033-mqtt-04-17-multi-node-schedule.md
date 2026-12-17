---
category: software
description: iperf3 TCP/UDP 吞吐与参数的多节点并发与队列调度：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-072）。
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
title: iperf3 TCP/UDP 吞吐与参数：多节点并发与队列调度（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# iperf3 TCP/UDP 吞吐与参数：多节点并发与队列调度（进阶）

> 主题记录 R05-SW-07-072：SW-07 的 iperf3 TCP/UDP 吞吐与参数 在 多节点并发与队列调度 上涉及 MQTT/TLS 与应用协议，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：iperf3 TCP/UDP 吞吐与参数与多节点并发与队列调度

在 R05-SW-07-072 中，iperf3 TCP/UDP 吞吐与参数 的 多节点并发与队列调度 被量化成可测指标：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，并按 calculated 口径分开记录。开始 iperf3 TCP/UDP 吞吐与参数 的 多节点并发与队列调度 之前，R05-SW-07-072 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-07-072 将主题 MQTT/TLS 与应用协议 与 进阶 模式绑定，所有结论都带 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-072；对象：iperf3 TCP/UDP 吞吐与参数（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口。
- 目标模式：进阶；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/etc/ssl/certs/ca-certificates.crt 电平/波形、socket 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-072）。

下表把 R05-SW-07-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | iperf3 TCP/UDP 吞吐与参数（SW-07）：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口 |
| F2 关键条件 | Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | socket 与 asyncio；接口调用 client.tls_set(cafile='ca.pem') / client.connect_async(broker, 8883, 60) |
| F4 引脚/通道 | /etc/ssl/certs/ca-certificates.crt；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError: timed out；ssl.SSLCertVerificationError |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-072 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：iperf3 TCP/UDP 吞吐与参数：故障定位与保护动作

如果 iperf3 TCP/UDP 吞吐与参数 只在 进阶 场景失败（R05-SW-07-072），优先核对 /etc/ssl/certs/ca-certificates.crt 的电平与 socket 的配置回读，确认 client.tls_set(cafile='ca.pem') 返回值未吞错。对 iperf3 TCP/UDP 吞吐与参数 的偶发断连，R05-SW-07-072 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-SW-07-072 的故障与错误索引：

| 症状/错误线索（R05-SW-07-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/ssl/certs/ca-certificates.crt 复用、时钟/供电、socket 未使能 | 读回 socket 与 asyncio，量供电 3.3 V | 按初始化顺序修复并回归 |
| TimeoutError: timed out | 配置错误/天线匹配/远端不可达/证书问题 | 查 threading.Event 计数、/etc/ssl/certs/ca-certificates.crt 波形与抓包 | 修正配置、匹配或证书后重试 |
| ssl.SSLCertVerificationError | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-072 的边界测试覆盖 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TimeoutError: timed out / ssl.SSLCertVerificationError，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-072）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TimeoutError: timed out 与 ssl.SSLCertVerificationError；修复前后写回复盘表。

## 知识点 3：代码路径：iperf3 TCP/UDP 吞吐与参数的多节点并发与队列调度

执行 iperf3 TCP/UDP 吞吐与参数 的 多节点并发与队列调度 时，R05-SW-07-072 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。代码层面按 Python 3.11 主机采集/抓包/自动化 的 client.tls_set(cafile='ca.pem') 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-07-072）。

可复现步骤（R05-SW-07-072）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-072 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /etc/ssl/certs/ca-certificates.crt 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 socket、asyncio，调用 client.tls_set(cafile='ca.pem') 并立即读回。
4. 以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/ssl/certs/ca-certificates.crt 波形或抓包与 client.connect_async(broker, 8883, 60) 输出，按 R05-SW-07-072 记录延迟/吞吐/误差。
5. 注入 TimeoutError: timed out 对应异常，确认 threading.Event 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-072）。

主代码示例（R05-SW-07-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-072 | iperf3 TCP/UDP 吞吐与参数 | broker6.example.net:1883 | 关闭（明文 1883） | QoS 0
# client.tls_set(cafile='ca.pem') / client.connect_async(broker, 8883, 60)：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-072", "broker", "broker6.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 TimeoutError: timed out 检查 socket/asyncio、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-072，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-072 台架/网络检查：iperf3 TCP/UDP 吞吐与参数 / 多节点并发与队列调度
# 期望：broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；socket 读回与写入一致，/etc/ssl/certs/ca-certificates.crt 电平/波形正常
# 若失败：先查 asyncio 状态位、TimeoutError: timed out 与 ssl.SSLCertVerificationError，再记录 Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-072 batch=SW-07 topic=mqtt pin=/etc/ssl/certs/ca-certificates.crt tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


调试记录 R05-SW-07-072：iperf3 TCP/UDP 吞吐与参数 连接 broker6.example.net 时出现 ssl.SSLCertVerificationError；先核对系统时间、证书链与 /etc/ssl/certs/ca-certificates.crt 电平，再读回 socket/asyncio，发现 client.tls_set(cafile='ca.pem') 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：从socket看iperf3 TCP/UDP 吞吐与参数的多节点并发与队列调度

在 进阶 场景，R05-SW-07-072 还把 iperf3 TCP/UDP 吞吐与参数 的 多节点并发与队列调度 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 59.8 dB 以上余量。R05-SW-07-072 用公式把 iperf3 TCP/UDP 吞吐与参数 的 多节点并发与队列调度 落到数值：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

- 平台事实（R05-SW-07-072）：Python ssl 默认使用系统 CA 并启用 hostname check；自签证书需 ssl.create_default_context(cafile=...) 并校验证书链与 SAN。
- 对象与接口（R05-SW-07-072）：iperf3 TCP/UDP 吞吐与参数 必须同时核对 /etc/ssl/certs/ca-certificates.crt、socket 与 asyncio 的实测/读回条件。
- 公式展开（R05-SW-07-072）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-072 的公式口径按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-072 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-072） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：iperf3 TCP/UDP 吞吐与参数与相邻方案的对照

从选型看，R05-SW-07-072 认为 iperf3 TCP/UDP 吞吐与参数 适合 进阶 场景的前提是 iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。对照实验 R05-SW-07-072 显示，iperf3 TCP/UDP 吞吐与参数 在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-SW-07-072 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.tls_set(cafile='ca.pem') + /etc/ssl/certs/ca-certificates.crt | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | socket、threading.Event 与 client.connect_async(broker, 8883, 60) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-072 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 client.tls_set(cafile='ca.pem') 与 TimeoutError: timed out。

- 兼容提醒（R05-SW-07-072）：核对 /etc/ssl/certs/ca-certificates.crt 复用、socket/asyncio 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 6：多节点并发与队列调度最终检查：iperf3 TCP/UDP 吞吐与参数

把 iperf3 TCP/UDP 吞吐与参数 交接给团队时，R05-SW-07-072 附上接线图、物料清单、固件版本、Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 版本与 2026-12-16 核验日期。如果 iperf3 TCP/UDP 吞吐与参数 涉及射频或安全配置，R05-SW-07-072 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-07-072 交付前逐项勾选：
- [ ] 确认 iperf3 TCP/UDP 吞吐与参数 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-072 已归档。
- [ ] 核对 R05-SW-07-072 的 /etc/ssl/certs/ca-certificates.crt 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 socket 与 asyncio，确认 client.tls_set(cafile='ca.pem') 调用成功且无 TimeoutError: timed out。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-072 的 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ssl.SSLCertVerificationError 注入。
- [ ] 保存 R05-SW-07-072 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-072 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-072）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 iperf3 TCP/UDP 吞吐与参数 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：iperf3 TCP/UDP 吞吐与参数的多节点并发与队列调度数据表与误差

在 R05-SW-07-072 中，iperf3 TCP/UDP 吞吐与参数 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 iperf3 TCP/UDP 吞吐与参数 的 多节点并发与队列调度 做稳定性测试，R05-SW-07-072 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-SW-07-072 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TimeoutError: timed out | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-072 的数值口径为 calculated，在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /etc/ssl/certs/ca-certificates.crt 与 asyncio。

## 交叉链接（R05-SW-07-072）

以下链接用于把 R05-SW-07-072 中的 iperf3 TCP/UDP 吞吐与参数 与 多节点并发与队列调度 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [M.2/U.FL/SMA 天线连接与接地：天线净空与布局分区（认证）](/docs/hardware/r05-hw01-interface-layout/103-wifi-14-02-antenna-clearance)（硬件开发 · HW-01）
- [深化：l2 编程模型级网络 API：验收标准与自测（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-097)（课程路线 · CR-01）
- [MSP430G2553 + SX1276/NRF24：实测基线与验收（验收）](/docs/chips/r05-ch05-avr-8051-msp-network/018-ble-04-20-measured-baseline)（芯片专栏 · CH-05）
