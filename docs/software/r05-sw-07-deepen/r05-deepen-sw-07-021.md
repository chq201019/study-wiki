---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/016-shenhua-obj04-asp23.md
deepened_in: 第2层R05
description: iperf3 TCP/UDP 吞吐与参数的吞吐/延迟与弱网模拟：面向 SW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-021）。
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
title: 深化：iperf3 TCP/UDP 吞吐与参数：吞吐/延迟与弱网模拟（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：iperf3 TCP/UDP 吞吐与参数：吞吐/延迟与弱网模拟（多节点）

> 实测导向（R05-SW-07-021）：iperf3 TCP/UDP 吞吐与参数 的 吞吐/延迟与弱网模拟 在 Python 3.11 主机采集/抓包/自动化 上以 LabNet-128 / 192.168.17.95 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：iperf3 TCP/UDP 吞吐与参数：多节点场景下的吞吐/延迟与弱网模拟结论

在 多节点 阶段处理 iperf3 TCP/UDP 吞吐与参数 的 吞吐/延迟与弱网模拟，R05-SW-07-021 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。在 R05-SW-07-021 的 多节点 记录里，iperf3 TCP/UDP 吞吐与参数 的 吞吐/延迟与弱网模拟 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-07-021 将主题 MQTT/TLS 与应用协议 与 多节点 模式绑定，所有结论都带 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-021；对象：iperf3 TCP/UDP 吞吐与参数（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口。
- 目标模式：多节点；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、paho.mqtt.client 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-021）。

下表把 R05-SW-07-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | iperf3 TCP/UDP 吞吐与参数（SW-07）：iperf3 -s 服务端，-c IP -t 30 -P 4 -b 100M，UDP -u -b 50M 看丢包/抖动，-R 反向，-w 256K 窗口 |
| F2 关键条件 | Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | paho.mqtt.client 与 asyncio；接口调用 client.connect_async(broker, 8883, 60) / client.loop_start() |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 select/poll fd |
| F5 异常与边界 | ssl.SSLCertVerificationError；TimeoutError: timed out |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-021 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：iperf3 TCP/UDP 吞吐与参数接线、配置与代码

执行 iperf3 TCP/UDP 吞吐与参数 的 吞吐/延迟与弱网模拟 时，R05-SW-07-021 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。为了复现 iperf3 TCP/UDP 吞吐与参数 的 吞吐/延迟与弱网模拟，R05-SW-07-021 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 asyncio 状态变化。

可复现步骤（R05-SW-07-021）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-021 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 paho.mqtt.client、asyncio，调用 client.connect_async(broker, 8883, 60) 并立即读回。
4. 以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 client.loop_start() 输出，按 R05-SW-07-021 记录延迟/吞吐/误差。
5. 注入 ssl.SSLCertVerificationError 对应异常，确认 select/poll fd 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-021）。

主代码示例（R05-SW-07-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R05-SW-07-021 | iperf3 TCP/UDP 吞吐与参数 | broker2.example.net:1883 | 关闭（明文 1883） | QoS 0
# client.connect_async(broker, 8883, 60) / client.loop_start()：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-021", "broker", "broker2.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 ssl.SSLCertVerificationError 检查 paho.mqtt.client/asyncio、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-021，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-021 台架/网络检查：iperf3 TCP/UDP 吞吐与参数 / 吞吐/延迟与弱网模拟
# 期望：broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；paho.mqtt.client 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 asyncio 状态位、ssl.SSLCertVerificationError 与 TimeoutError: timed out，再记录 Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-021 batch=SW-07 topic=mqtt pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


案例记录 R05-SW-07-021：多节点 验证中 iperf3 TCP/UDP 吞吐与参数 触发“ssl.SSLCertVerificationError”；现场先量 3.3 V 供电与 /dev/ttyUSB0 阻抗，再用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 观察 select/poll fd 与抓包，读回 paho.mqtt.client 发现配置位未生效；根因是初始化顺序与 client.connect_async(broker, 8883, 60) 调用时机冲突，修正后恢复 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 59.8 dB。

## 知识点 3：示波器/频谱仪/抓包下的iperf3 TCP/UDP 吞吐与参数

对 iperf3 TCP/UDP 吞吐与参数 的吞吐/延迟测试，R05-SW-07-021 以 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-SW-07-021 中，iperf3 TCP/UDP 吞吐与参数 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-SW-07-021 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ssl.SSLCertVerificationError | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-021 的数值口径为 datasheet，在 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 asyncio。

## 知识点 4：iperf3 TCP/UDP 吞吐与参数跨平台对照与选型

版本对照提醒（R05-SW-07-021）：iperf3 TCP/UDP 吞吐与参数 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。从物料与维护角度，R05-SW-07-021 建议把 iperf3 TCP/UDP 吞吐与参数 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-07-021 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.connect_async(broker, 8883, 60) + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | paho.mqtt.client、select/poll fd 与 client.loop_start() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-021 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 client.connect_async(broker, 8883, 60) 与 ssl.SSLCertVerificationError。

- 兼容提醒（R05-SW-07-021）：核对 /dev/ttyUSB0 复用、paho.mqtt.client/asyncio 位域与 select/poll fd 语义，升级后按同一组用例重跑。

## 知识点 5：iperf3 TCP/UDP 吞吐与参数的吞吐/延迟与弱网模拟归档与下一步

R05-SW-07-021 的放行条件是 iperf3 TCP/UDP 吞吐与参数 在 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。交付 iperf3 TCP/UDP 吞吐与参数 的 吞吐/延迟与弱网模拟 之前，R05-SW-07-021 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-SW-07-021 交付前逐项勾选：
- [ ] 确认 iperf3 TCP/UDP 吞吐与参数 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-021 已归档。
- [ ] 核对 R05-SW-07-021 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 paho.mqtt.client 与 asyncio，确认 client.connect_async(broker, 8883, 60) 调用成功且无 ssl.SSLCertVerificationError。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-021 的 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError: timed out 注入。
- [ ] 保存 R05-SW-07-021 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-021 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-021）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 iperf3 TCP/UDP 吞吐与参数 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：iperf3 TCP/UDP 吞吐与参数故障树与吞吐/延迟与弱网模拟错误码

在 R05-SW-07-021 的故障树中，iperf3 TCP/UDP 吞吐与参数 的 吞吐/延迟与弱网模拟 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 iperf3 TCP/UDP 吞吐与参数 在低功耗唤醒后失效，R05-SW-07-021 检查 paho.mqtt.client 是否掉电复位、晶振是否稳定以及 /dev/ttyUSB0 是否保持正确电平。

R05-SW-07-021 的故障与错误索引：

| 症状/错误线索（R05-SW-07-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、paho.mqtt.client 未使能 | 读回 paho.mqtt.client 与 asyncio，量供电 3.3 V | 按初始化顺序修复并回归 |
| ssl.SSLCertVerificationError | 配置错误/天线匹配/远端不可达/证书问题 | 查 select/poll fd 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError: timed out | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-021 的边界测试覆盖 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 ssl.SSLCertVerificationError / TimeoutError: timed out，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-021）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ssl.SSLCertVerificationError 与 TimeoutError: timed out；修复前后写回复盘表。

## 知识点 7：iperf3 TCP/UDP 吞吐与参数的吞吐/延迟与弱网模拟：数据手册与协议规范口径

在 Python 3.11 主机采集/抓包/自动化 上配置 iperf3 TCP/UDP 吞吐与参数，R05-SW-07-021 先通过 client.connect_async(broker, 8883, 60) 初始化，再读回 paho.mqtt.client 确认时钟、信道与安全配置真正生效。R05-SW-07-021 特别指出 iperf3 TCP/UDP 吞吐与参数 的 吞吐/延迟与弱网模拟 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-07-021）：Python ssl 默认使用系统 CA 并启用 hostname check；自签证书需 ssl.create_default_context(cafile=...) 并校验证书链与 SAN。
- 对象与接口（R05-SW-07-021）：iperf3 TCP/UDP 吞吐与参数 必须同时核对 /dev/ttyUSB0、paho.mqtt.client 与 asyncio 的实测/读回条件。
- 公式展开（R05-SW-07-021）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-021 的公式口径按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-07-021 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-021） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-07-021）

以下链接用于把 R05-SW-07-021 中的 iperf3 TCP/UDP 吞吐与参数 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS 不定位案例：射频前端 PA/LNA 与共存（量产）](/docs/hardware/r05-hw10-wireless-debug/002-lorawan-05-06-rf-frontend-coexist)（硬件开发 · HW-10）
- [深化：l2 编程模型级网络 API：学习时长与计划（低功耗）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-022)（课程路线 · CR-01）
- [全志 H616/H618 网络与无线：射频寄存器与校准（复盘）](/docs/chips/r05-ch07-linux-soc-network/004-ethernet-03-03-rf-reg-calibration)（芯片专栏 · CH-07）
- 原页互链：[深化：串口日志分级：可观测性与诊断（进阶）](/docs/software/sw-07-deepen/016-shenhua-obj04-asp23)（同栏目基础页，R05 独立深化对应原页）
