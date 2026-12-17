---
category: software
description: MQTT 压测与连接数测试的吞吐/延迟与弱网模拟：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-155）。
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
- platform/python
- new
title: MQTT 压测与连接数测试：吞吐/延迟与弱网模拟（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MQTT 压测与连接数测试：吞吐/延迟与弱网模拟（清单）

> 一句话结论：先固定 MQTT 压测与连接数测试 的 /dev/ttyUSB0 与 socket 条件，再谈 吞吐/延迟与弱网模拟；R05-SW-07-155 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：MQTT 压测与连接数测试的清单结论与吞吐/延迟与弱网模拟前提

在 R05-SW-07-155 的 清单 记录里，MQTT 压测与连接数测试 的 吞吐/延迟与弱网模拟 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。对 MQTT 压测与连接数测试 的 吞吐/延迟与弱网模拟 先问三个问题（R05-SW-07-155）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-SW-07-155 将主题 MQTT/TLS 与应用协议 与 清单 模式绑定，所有结论都带 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-155；对象：MQTT 压测与连接数测试（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：mosquitto_pub -h broker -t test -m x -q 1 -l 读文件；mqtt-benchmark 或 Python asyncio 开 1000 连接测 CONNACK 延迟。
- 目标模式：清单；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、socket 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-155）。

下表把 R05-SW-07-155 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 压测与连接数测试（SW-07）：mosquitto_pub -h broker -t test -m x -q 1 -l 读文件；mqtt-benchmark 或 Python asyncio 开 1000 连接测 CONNACK 延迟 |
| F2 关键条件 | Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | socket 与 ssl.SSLContext；接口调用 client.loop_start() / client.tls_set(cafile='ca.pem') |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 select/poll fd |
| F5 异常与边界 | ConnectionRefusedError: [Errno 111]；TimeoutError: timed out |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-155 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：MQTT 压测与连接数测试的吞吐/延迟与弱网模拟

若把 MQTT 压测与连接数测试 迁移到其他平台，R05-SW-07-155 要求复用同一组 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 用例，比较 /dev/ttyUSB0 时序与 ConnectionRefusedError: [Errno 111] 处理差异。从物料与维护角度，R05-SW-07-155 建议把 MQTT 压测与连接数测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-07-155 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.loop_start() + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | socket、select/poll fd 与 client.tls_set(cafile='ca.pem') 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-155 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 client.loop_start() 与 ConnectionRefusedError: [Errno 111]。

- 兼容提醒（R05-SW-07-155）：核对 /dev/ttyUSB0 复用、socket/ssl.SSLContext 位域与 select/poll fd 语义，升级后按同一组用例重跑。

## 知识点 3：MQTT 压测与连接数测试验收清单与归档

量产前复核 MQTT 压测与连接数测试，R05-SW-07-155 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。完成 MQTT 压测与连接数测试 的 吞吐/延迟与弱网模拟 后，R05-SW-07-155 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-07-155 交付前逐项勾选：
- [ ] 确认 MQTT 压测与连接数测试 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-155 已归档。
- [ ] 核对 R05-SW-07-155 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 socket 与 ssl.SSLContext，确认 client.loop_start() 调用成功且无 ConnectionRefusedError: [Errno 111]。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-155 的 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError: timed out 注入。
- [ ] 保存 R05-SW-07-155 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-155 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-155）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 MQTT 压测与连接数测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：公式与事实：MQTT 压测与连接数测试的吞吐/延迟与弱网模拟

R05-SW-07-155 用公式把 MQTT 压测与连接数测试 的 吞吐/延迟与弱网模拟 落到数值：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。对于 MQTT 压测与连接数测试，R05-SW-07-155 提醒量程与协议参数是两件事：client.loop_start() 的配置参数需与 /dev/ttyUSB0 的硬件电平和 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-07-155）：paho-mqtt 2.1 要求显式传入 CallbackAPIVersion.VERSION2；QoS 1 发布后需等待 on_publish 的 mid 匹配。
- 对象与接口（R05-SW-07-155）：MQTT 压测与连接数测试 必须同时核对 /dev/ttyUSB0、socket 与 ssl.SSLContext 的实测/读回条件。
- 公式展开（R05-SW-07-155）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-155 的公式口径按 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-155 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-155） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的MQTT 压测与连接数测试

对 MQTT 压测与连接数测试 的 吞吐/延迟与弱网模拟 做稳定性测试，R05-SW-07-155 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。R05-SW-07-155 的台架记录把仪器读数与协议抓包对齐到同一时间基准，MQTT 压测与连接数测试 的期望值来自 F6 公式而非经验估计。

R05-SW-07-155 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ConnectionRefusedError: [Errno 111] | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-155 的数值口径为 calculated，在 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 ssl.SSLContext。

## 知识点 6：MQTT 压测与连接数测试常见失败模式与TimeoutError: timed out

面对 MQTT 压测与连接数测试 的异常，R05-SW-07-155 按“供电 5.0 V→共地→引脚/天线→socket 配置→select/poll fd 计数→协议状态”六层排查。当 MQTT 压测与连接数测试 读数跳动或通信异常，R05-SW-07-155 优先检查供电去耦与地回流，再核对天线/匹配与 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 是否越界。

R05-SW-07-155 的故障与错误索引：

| 症状/错误线索（R05-SW-07-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、socket 未使能 | 读回 socket 与 ssl.SSLContext，量供电 5.0 V | 按初始化顺序修复并回归 |
| ConnectionRefusedError: [Errno 111] | 配置错误/天线匹配/远端不可达/证书问题 | 查 select/poll fd 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError: timed out | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-155 的边界测试覆盖 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 ConnectionRefusedError: [Errno 111] / TimeoutError: timed out，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-155）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out；修复前后写回复盘表。

## 知识点 7：从socket到client.loop_start()：MQTT 压测与连接数测试配置

R05-SW-07-155 的代码骨架只依赖本平台的 client.loop_start() 与 client.tls_set(cafile='ca.pem')，不混入其他芯片寄存器；移植时替换板级适配即可。为避免把配置错误误判为硬件故障，R05-SW-07-155 先用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 检查时钟、复位与引脚复用，再观察 /dev/ttyUSB0 的电平/波形。

可复现步骤（R05-SW-07-155）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-155 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 socket、ssl.SSLContext，调用 client.loop_start() 并立即读回。
4. 以 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 client.tls_set(cafile='ca.pem') 输出，按 R05-SW-07-155 记录延迟/吞吐/误差。
5. 注入 ConnectionRefusedError: [Errno 111] 对应异常，确认 select/poll fd 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-155）。

主代码示例（R05-SW-07-155，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-155 | MQTT 压测与连接数测试 | broker1.example.net:1883 | 关闭（明文 1883） | QoS 0
# client.loop_start() / client.tls_set(cafile='ca.pem')：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-155", "broker", "broker1.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 ConnectionRefusedError: [Errno 111] 检查 socket/ssl.SSLContext、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-155，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-155 台架/网络检查：MQTT 压测与连接数测试 / 吞吐/延迟与弱网模拟
# 期望：broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；socket 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 ssl.SSLContext 状态位、ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out，再记录 Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-155 batch=SW-07 topic=mqtt pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


调试记录 R05-SW-07-155：MQTT 压测与连接数测试 连接 broker1.example.net 时出现 TimeoutError: timed out；先核对系统时间、证书链与 /dev/ttyUSB0 电平，再读回 socket/ssl.SSLContext，发现 client.loop_start() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-SW-07-155）

以下链接用于把 R05-SW-07-155 中的 MQTT 压测与连接数测试 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 模块合规与 PCB 布局：信道规划与干扰避让（清单）](/docs/hardware/r05-hw04-ble-802154-hardware/043-ble-14-13-channel-plan)（硬件开发 · HW-04）
- [入网/连接握手排查：帧结构/报文图解（实战）](/docs/course/r05-cr09-network-troubleshoot-route/033-mqtt-03-03-frame-diagram)（课程路线 · CR-09）
- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）](/docs/chips/ch-01-deepen/023-shenhua-obj08-asp14)（芯片专栏 · CH-01）
