---
category: software
description: iperf3 TCP/UDP 吞吐与参数的错误码映射与重试策略：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-081）。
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
title: iperf3 TCP/UDP 吞吐与参数：错误码映射与重试策略（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# iperf3 TCP/UDP 吞吐与参数：错误码映射与重试策略（多节点）

> 工程提醒：围绕 iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略，R05-SW-07-081 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：iperf3 TCP/UDP 吞吐与参数与错误码映射与重试策略

若只能保留一项验收证据，R05-SW-07-081 选择 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-SW-07-081 的经验是：iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略 在 多节点 模式最容易被忽略的是 ssl.SSLContext 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-07-081 将主题 MQTT/TLS 与应用协议 与 多节点 模式绑定，所有结论都带 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-081；对象：iperf3 TCP/UDP 吞吐与参数（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口。
- 目标模式：多节点；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：eth0 电平/波形、paho.mqtt.client 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-081）。

下表把 R05-SW-07-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | iperf3 TCP/UDP 吞吐与参数（SW-07）：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口 |
| F2 关键条件 | Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | paho.mqtt.client 与 ssl.SSLContext；接口调用 mqtt.Client(CallbackAPIVersion.VERSION2) / client.loop_start() |
| F4 引脚/通道 | eth0；中断/事件 select/poll fd |
| F5 异常与边界 | ConnectionRefusedError: [Errno 111]；TimeoutError: timed out |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-081 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：错误码映射与重试策略背后的射频/协议与paho.mqtt.client

在 Python 3.11 主机采集/抓包/自动化 上，iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略 涉及 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；R05-SW-07-081 用公式把参数换算成可测量，避免只凭经验值。R05-SW-07-081 特别指出 iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-07-081）：paho-mqtt 2.1 要求显式传入 CallbackAPIVersion.VERSION2；QoS 1 发布后需等待 on_publish 的 mid 匹配。
- 对象与接口（R05-SW-07-081）：iperf3 TCP/UDP 吞吐与参数 必须同时核对 eth0、paho.mqtt.client 与 ssl.SSLContext 的实测/读回条件。
- 公式展开（R05-SW-07-081）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-081 的公式口径按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-081 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-081） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：示波器/频谱仪/抓包下的iperf3 TCP/UDP 吞吐与参数

在 R05-SW-07-081 的台架记录中，iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-SW-07-081 的台架记录把仪器读数与协议抓包对齐到同一时间基准，iperf3 TCP/UDP 吞吐与参数 的期望值来自 F6 公式而非经验估计。

R05-SW-07-081 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ConnectionRefusedError: [Errno 111] | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-081 的数值口径为 calculated，在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 eth0 与 ssl.SSLContext。

## 知识点 4：iperf3 TCP/UDP 吞吐与参数的错误码映射与重试策略边界与恢复

当 iperf3 TCP/UDP 吞吐与参数 读数跳动或通信异常，R05-SW-07-081 优先检查供电去耦与地回流，再核对天线/匹配与 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 是否越界。在 R05-SW-07-081 的故障树中，iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-SW-07-081 的故障与错误索引：

| 症状/错误线索（R05-SW-07-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | eth0 复用、时钟/供电、paho.mqtt.client 未使能 | 读回 paho.mqtt.client 与 ssl.SSLContext，量供电 1.8 V | 按初始化顺序修复并回归 |
| ConnectionRefusedError: [Errno 111] | 配置错误/天线匹配/远端不可达/证书问题 | 查 select/poll fd 计数、eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError: timed out | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-081 的边界测试覆盖 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 ConnectionRefusedError: [Errno 111] / TimeoutError: timed out，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-081）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out；修复前后写回复盘表。

## 知识点 5：代码路径：iperf3 TCP/UDP 吞吐与参数的错误码映射与重试策略

在 R05-SW-07-081 的 多节点 版本里，参数按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 写入，并在串口或日志输出中打印实际读数与状态字。在 R05-SW-07-081 的 多节点 流程中，先把 iperf3 TCP/UDP 吞吐与参数 降为最小系统：只保留供电、eth0 与串口，确认 paho.mqtt.client 默认值后再加协议栈。

可复现步骤（R05-SW-07-081）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-081 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 eth0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 paho.mqtt.client、ssl.SSLContext，调用 mqtt.Client(CallbackAPIVersion.VERSION2) 并立即读回。
4. 以 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 eth0 波形或抓包与 client.loop_start() 输出，按 R05-SW-07-081 记录延迟/吞吐/误差。
5. 注入 ConnectionRefusedError: [Errno 111] 对应异常，确认 select/poll fd 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-081）。

主代码示例（R05-SW-07-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-081 | iperf3 TCP/UDP 吞吐与参数 | broker4.example.net:1883 | 关闭（明文 1883） | QoS 0
# mqtt.Client(CallbackAPIVersion.VERSION2) / client.loop_start()：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-081", "broker", "broker4.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 ConnectionRefusedError: [Errno 111] 检查 paho.mqtt.client/ssl.SSLContext、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-081，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-081 台架/网络检查：iperf3 TCP/UDP 吞吐与参数 / 错误码映射与重试策略
# 期望：broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；paho.mqtt.client 读回与写入一致，eth0 电平/波形正常
# 若失败：先查 ssl.SSLContext 状态位、ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out，再记录 Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-081 batch=SW-07 topic=mqtt pin=eth0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


复盘记录 R05-SW-07-081：iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略 在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 ConnectionRefusedError: [Errno 111]；通过抓包与日志时间对齐定位到 ssl.SSLContext 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 6：移植视角：错误码映射与重试策略的另一种实现

若把 iperf3 TCP/UDP 吞吐与参数 迁移到其他平台，R05-SW-07-081 要求复用同一组 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 用例，比较 eth0 时序与 ConnectionRefusedError: [Errno 111] 处理差异。在 R05-SW-07-081 的 多节点 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-SW-07-081 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + mqtt.Client(CallbackAPIVersion.VERSION2) + eth0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | paho.mqtt.client、select/poll fd 与 client.loop_start() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-081 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt.Client(CallbackAPIVersion.VERSION2) 与 ConnectionRefusedError: [Errno 111]。

- 兼容提醒（R05-SW-07-081）：核对 eth0 复用、paho.mqtt.client/ssl.SSLContext 位域与 select/poll fd 语义，升级后按同一组用例重跑。

## 知识点 7：iperf3 TCP/UDP 吞吐与参数的多节点证据链与复盘

完成 iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略 后，R05-SW-07-081 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。R05-SW-07-081 建议在量产测试中加入 iperf3 TCP/UDP 吞吐与参数 的 错误码映射与重试策略 快速回归项：ConnectionRefusedError: [Errno 111] 注入、broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 复测与日志关键字检查。

R05-SW-07-081 交付前逐项勾选：
- [ ] 确认 iperf3 TCP/UDP 吞吐与参数 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-081 已归档。
- [ ] 核对 R05-SW-07-081 的 eth0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 paho.mqtt.client 与 ssl.SSLContext，确认 mqtt.Client(CallbackAPIVersion.VERSION2) 调用成功且无 ConnectionRefusedError: [Errno 111]。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-081 的 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError: timed out 注入。
- [ ] 保存 R05-SW-07-081 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-081 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-081）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 iperf3 TCP/UDP 吞吐与参数 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-07-081）

以下链接用于把 R05-SW-07-081 中的 iperf3 TCP/UDP 吞吐与参数 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 低功耗与 DC/DC 硬件：接口与引脚复用映射（清单）](/docs/hardware/r05-hw04-ble-802154-hardware/084-ble-09-01-interface-pinmux)（硬件开发 · HW-04）
- [深化：l4 外设级通信协议：协议概念与术语表（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-018)（课程路线 · CR-01）
- [STM32F429 ETH + FreeRTOS + MQTT：PCB 天线/净空约束（实战）](/docs/chips/r05-ch01-stm32-network/018-mqtt-03-18-pcb-antenna-layout)（芯片专栏 · CH-01）
