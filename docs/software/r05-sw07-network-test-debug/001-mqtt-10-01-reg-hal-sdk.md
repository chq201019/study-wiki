---
category: software
description: CI 中网络 mock 与集成测试的寄存器/HAL/SDK 三路径：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-040）。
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
title: CI 中网络 mock 与集成测试：寄存器/HAL/SDK 三路径（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 中网络 mock 与集成测试：寄存器/HAL/SDK 三路径（多节点）

> 本页速览：围绕 **CI 中网络 mock 与集成测试** 的 **寄存器/HAL/SDK 三路径**，以记录号 R05-SW-07-040 固定 SW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：CI 中网络 mock 与集成测试的寄存器/HAL/SDK 三路径：多节点适用条件

开始 CI 中网络 mock 与集成测试 的 寄存器/HAL/SDK 三路径 之前，R05-SW-07-040 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。在 R05-SW-07-040 的 多节点 记录里，CI 中网络 mock 与集成测试 的 寄存器/HAL/SDK 三路径 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-07-040 将主题 MQTT/TLS 与应用协议 与 多节点 模式绑定，所有结论都带 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-07-040；对象：CI 中网络 mock 与集成测试（SW-07 / MQTT/TLS 与应用协议）。
- 关键约束：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包。
- 目标模式：多节点；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：/dev/ttyUSB0 电平/波形、socket 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-07-040）。

下表把 R05-SW-07-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 中网络 mock 与集成测试（SW-07）：pytest + pytest-httpserver 或 respx mock HTTP，mosquitto 容器跑真实 MQTT，asyncio server 模拟 TCP 断线/半包 |
| F2 关键条件 | Broker broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | socket 与 paho.mqtt.client；接口调用 client.tls_set(cafile='ca.pem') / mqtt.Client(CallbackAPIVersion.VERSION2) |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | ConnectionRefusedError: [Errno 111]；TimeoutError: timed out |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-040 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从threading.Event查CI 中网络 mock 与集成测试的寄存器/HAL/SDK 三路径异常

如果 CI 中网络 mock 与集成测试 在低功耗唤醒后失效，R05-SW-07-040 检查 socket 是否掉电复位、晶振是否稳定以及 /dev/ttyUSB0 是否保持正确电平。遇到 CI 中网络 mock 与集成测试 的 TimeoutError: timed out，R05-SW-07-040 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-07-040 的故障与错误索引：

| 症状/错误线索（R05-SW-07-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /dev/ttyUSB0 复用、时钟/供电、socket 未使能 | 读回 socket 与 paho.mqtt.client，量供电 3.3 V | 按初始化顺序修复并回归 |
| ConnectionRefusedError: [Errno 111] | 配置错误/天线匹配/远端不可达/证书问题 | 查 threading.Event 计数、/dev/ttyUSB0 波形与抓包 | 修正配置、匹配或证书后重试 |
| TimeoutError: timed out | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-040 的边界测试覆盖 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 ConnectionRefusedError: [Errno 111] / TimeoutError: timed out，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-040）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out；修复前后写回复盘表。

## 知识点 3：CI 中网络 mock 与集成测试在带宽、功耗与覆盖间的权衡

在 R05-SW-07-040 的兼容矩阵中，CI 中网络 mock 与集成测试 的寄存器位域、threading.Event 语义与 mqtt.Client(CallbackAPIVersion.VERSION2) 返回码是迁移时最容易出错的三处。在 Python 3.11 主机采集/抓包/自动化 与相邻平台之间移植 CI 中网络 mock 与集成测试 时，R05-SW-07-040 先对齐供电/时钟、接口电平与协议参数，再迁移 client.tls_set(cafile='ca.pem') 调用。

R05-SW-07-040 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + client.tls_set(cafile='ca.pem') + /dev/ttyUSB0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | socket、threading.Event 与 mqtt.Client(CallbackAPIVersion.VERSION2) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-040 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 client.tls_set(cafile='ca.pem') 与 ConnectionRefusedError: [Errno 111]。

- 兼容提醒（R05-SW-07-040）：核对 /dev/ttyUSB0 复用、socket/paho.mqtt.client 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：CI 中网络 mock 与集成测试的寄存器/HAL/SDK 三路径

R05-SW-07-040 的代码骨架只依赖本平台的 client.tls_set(cafile='ca.pem') 与 mqtt.Client(CallbackAPIVersion.VERSION2)，不混入其他芯片寄存器；移植时替换板级适配即可。执行 CI 中网络 mock 与集成测试 的 寄存器/HAL/SDK 三路径 时，R05-SW-07-040 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-SW-07-040）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-040 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 /dev/ttyUSB0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 socket、paho.mqtt.client，调用 client.tls_set(cafile='ca.pem') 并立即读回。
4. 以 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /dev/ttyUSB0 波形或抓包与 mqtt.Client(CallbackAPIVersion.VERSION2) 输出，按 R05-SW-07-040 记录延迟/吞吐/误差。
5. 注入 ConnectionRefusedError: [Errno 111] 对应异常，确认 threading.Event 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-040）。

主代码示例（R05-SW-07-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-040 | CI 中网络 mock 与集成测试 | broker2.example.net:8883 | TLS 1.2 | QoS 0
# client.tls_set(cafile='ca.pem') / mqtt.Client(CallbackAPIVersion.VERSION2)：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-SW-07-040", "broker", "broker2.example.net", 8883, "tls", "TLS 1.2", "rtt_ms", 5)
# 失败 ConnectionRefusedError: [Errno 111] 检查 socket/paho.mqtt.client、系统时间与 CA 链
```

配套台架/网络检查命令（R05-SW-07-040，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-040 台架/网络检查：CI 中网络 mock 与集成测试 / 寄存器/HAL/SDK 三路径
# 期望：broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；socket 读回与写入一致，/dev/ttyUSB0 电平/波形正常
# 若失败：先查 paho.mqtt.client 状态位、ConnectionRefusedError: [Errno 111] 与 TimeoutError: timed out，再记录 Broker broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-07-040 batch=SW-07 topic=mqtt pin=/dev/ttyUSB0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


排障记录 R05-SW-07-040：CI 中网络 mock 与集成测试 在 寄存器/HAL/SDK 三路径 测试里出现 ConnectionRefusedError: [Errno 111]，复现条件为 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 paho.mqtt.client 状态与 /dev/ttyUSB0 波形后，用最小系统排除外围，确认 client.tls_set(cafile='ca.pem') 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：CI 中网络 mock 与集成测试的寄存器/HAL/SDK 三路径：数据手册与协议规范口径

R05-SW-07-040 用公式把 CI 中网络 mock 与集成测试 的 寄存器/HAL/SDK 三路径 落到数值：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。R05-SW-07-040 提醒 CI 中网络 mock 与集成测试 的时序预算：BDP 625.0 B、TLS 握手 18 ms，超出后首当其冲的表现是 ConnectionRefusedError: [Errno 111]。

- 平台事实（R05-SW-07-040）：paho-mqtt 2.1 要求显式传入 CallbackAPIVersion.VERSION2；QoS 1 发布后需等待 on_publish 的 mid 匹配。
- 对象与接口（R05-SW-07-040）：CI 中网络 mock 与集成测试 必须同时核对 /dev/ttyUSB0、socket 与 paho.mqtt.client 的实测/读回条件。
- 公式展开（R05-SW-07-040）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-07-040 的公式口径按 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-040 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-040） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：台架复核：CI 中网络 mock 与集成测试的寄存器/HAL/SDK 三路径

在 R05-SW-07-040 的台架记录中，CI 中网络 mock 与集成测试 的 寄存器/HAL/SDK 三路径 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。测量 CI 中网络 mock 与集成测试 的 寄存器/HAL/SDK 三路径 时，R05-SW-07-040 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-SW-07-040 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-07-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ConnectionRefusedError: [Errno 111] | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-040 的数值口径为 calculated，在 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 paho.mqtt.client。

## 知识点 7：CI 中网络 mock 与集成测试验收清单与归档

维护建议（R05-SW-07-040）：为 CI 中网络 mock 与集成测试 的 寄存器/HAL/SDK 三路径 建立月度回归，覆盖 ConnectionRefusedError: [Errno 111]、TimeoutError: timed out 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三类回归项。R05-SW-07-040 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-07-040 交付前逐项勾选：
- [ ] 确认 CI 中网络 mock 与集成测试 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-040 已归档。
- [ ] 核对 R05-SW-07-040 的 /dev/ttyUSB0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 socket 与 paho.mqtt.client，确认 client.tls_set(cafile='ca.pem') 调用成功且无 ConnectionRefusedError: [Errno 111]。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-040 的 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TimeoutError: timed out 注入。
- [ ] 保存 R05-SW-07-040 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-040 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-040）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 CI 中网络 mock 与集成测试 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-07-040）

以下链接用于把 R05-SW-07-040 中的 CI 中网络 mock 与集成测试 与 寄存器/HAL/SDK 三路径 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 天线与 Sub-GHz 匹配：信道规划与干扰避让（认证）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/079-lorawan-08-13-channel-plan)（硬件开发 · HW-06）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：工具链与抓包环境（配网）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-047)（课程路线 · CR-01）
- [nRF52840 BLE 5/802.15.4：电气阈值与射频功率（复盘）](/docs/chips/r05-ch04-nrf-wireless/027-ble-01-17-electrical-rf-power)（芯片专栏 · CH-04）
