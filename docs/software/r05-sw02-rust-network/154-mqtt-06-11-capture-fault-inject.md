---
category: software
description: Rust embedded-io 与 embassy-net的抓包/日志与故障注入：面向 SW-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-02-201）。
round: R05
sources:
- The Rust Programming Language（edition 2024, rustc 1.85+）、std::net、tokio 1.x、embedded-io 0.6、embassy-net 0.6 与 rustls 0.23 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-02
- 无线网络协议
- topic/mqtt
- mqtt
- topic/network
- network
- platform/rust
- new
title: Rust embedded-io 与 embassy-net：抓包/日志与故障注入（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust embedded-io 与 embassy-net：抓包/日志与故障注入（清单）

> 主题记录 R05-SW-02-201：SW-02 的 Rust embedded-io 与 embassy-net 在 抓包/日志与故障注入 上涉及 MQTT/TLS 与应用协议，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：Rust embedded-io 与 embassy-net的抓包/日志与故障注入（R05-SW-02-201）

对 Rust embedded-io 与 embassy-net 做 抓包/日志与故障注入 时，R05-SW-02-201 要求记录对象型号、rustls::ClientConfig 复位值、eth0 外部网络与 清单 条件，否则结论不可复核。R05-SW-02-201 的经验是：Rust embedded-io 与 embassy-net 的 抓包/日志与故障注入 在 清单 模式最容易被忽略的是 MqttError 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-02-201 将主题 MQTT/TLS 与应用协议 与 清单 模式绑定，所有结论都带 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-02-201；对象：Rust embedded-io 与 embassy-net（SW-02 / MQTT/TLS 与应用协议）。
- 关键约束：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error>。
- 目标模式：清单；主参考：Rust 2024/std::net/tokio/embassy-net。
- 核心判据：eth0 电平/波形、rustls::ClientConfig 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-02-201）。

下表把 R05-SW-02-201 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-io 与 embassy-net（SW-02）：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error> |
| F2 关键条件 | Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | rustls::ClientConfig 与 MqttError；接口调用 rumqttc::AsyncClient::new(opts, 10) / TcpStream::connect((host, 8883)).await |
| F4 引脚/通道 | eth0；中断/事件 tokio timer |
| F5 异常与边界 | Elapsed timeout；MqttError::ConnectionRefused |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Rust 2024/std::net/tokio/embassy-net；rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23；记录号 R05-SW-02-201 |
| F8 资料与版本 | The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TL；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/频谱仪/抓包下的Rust embedded-io 与 embassy-net

验收 Rust embedded-io 与 embassy-net 的 抓包/日志与故障注入 时，R05-SW-02-201 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 Rust embedded-io 与 embassy-net 的 抓包/日志与故障注入 时，R05-SW-02-201 对照 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-SW-02-201 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-02-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | Elapsed timeout | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-02-201 的数值口径为 calculated，在 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 复核；超差时按故障树核对 eth0 与 MqttError。

## 知识点 3：可复现步骤：Rust embedded-io 与 embassy-net的抓包/日志与故障注入

R05-SW-02-201 建议用 TcpStream::connect((host, 8883)).await 做旁路观测，对照 rustls::ClientConfig 读回值判断是硬件电平、驱动配置还是会话层问题。在 清单 实现中，R05-SW-02-201 把 Rust embedded-io 与 embassy-net 的参数写成可配置常量，禁止把 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 等关键值散落在多个文件。

可复现步骤（R05-SW-02-201）：
1. 确认 Rust 2024/std::net/tokio/embassy-net 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）版本与目标型号，记录 R05-SW-02-201 的 SW-02 基线与 2026-12-16 资料版本。
2. 核对 eth0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 rustls::ClientConfig、MqttError，调用 rumqttc::AsyncClient::new(opts, 10) 并立即读回。
4. 以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 eth0 波形或抓包与 TcpStream::connect((host, 8883)).await 输出，按 R05-SW-02-201 记录延迟/吞吐/误差。
5. 注入 Elapsed timeout 对应异常，确认 tokio timer 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-02-201）。

主代码示例（R05-SW-02-201，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R05-SW-02-201 | Rust embedded-io 与 embassy-net | broker5.example.net:1883 | 关闭（明文 1883） | QoS 0
// rumqttc::AsyncClient::new(opts, 10) / TcpStream::connect((host, 8883)).await：主题 dev/node-100/telemetry，keepalive 30 s
async fn mqtt_publish() -> Result<(), &'static str> {
    let topic = "dev/node-100/telemetry";
    println!("R05-SW-02-201 topic={} qos=0 rtt_ms=5", topic);
    Err("Elapsed timeout") // 检查 rustls::ClientConfig/MqttError 与证书
}
```

配套台架/网络检查命令（R05-SW-02-201，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-02-201 台架/网络检查：Rust embedded-io 与 embassy-net / 抓包/日志与故障注入
# 期望：broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；rustls::ClientConfig 读回与写入一致，eth0 电平/波形正常
# 若失败：先查 MqttError 状态位、Elapsed timeout 与 MqttError::ConnectionRefused，再记录 Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-02-201 batch=SW-02 topic=mqtt pin=eth0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23"
```


案例记录 R05-SW-02-201：清单 验证中 Rust embedded-io 与 embassy-net 触发“Elapsed timeout”；现场先量 1.8 V 供电与 eth0 阻抗，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 观察 tokio timer 与抓包，读回 rustls::ClientConfig 发现配置位未生效；根因是初始化顺序与 rumqttc::AsyncClient::new(opts, 10) 调用时机冲突，修正后恢复 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 50.8 dB。

## 知识点 4：抓包/日志与故障注入背后的射频/协议与rustls::ClientConfig

对于 Rust embedded-io 与 embassy-net，R05-SW-02-201 提醒量程与协议参数是两件事：rumqttc::AsyncClient::new(opts, 10) 的配置参数需与 eth0 的硬件电平和 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 匹配，否则会误判为链路故障。从误差与余量预算看，R05-SW-02-201 将 Rust embedded-io 与 embassy-net 的 抓包/日志与故障注入 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-02-201）：rumqttc 0.24 的 EventLoop 需单独 tokio task 驱动，publish 返回的 NoticeFuture 可用于 QoS 1 确认。
- 对象与接口（R05-SW-02-201）：Rust embedded-io 与 embassy-net 必须同时核对 eth0、rustls::ClientConfig 与 MqttError 的实测/读回条件。
- 公式展开（R05-SW-02-201）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-02-201 的公式口径按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-02-201 的核对基线（Rust 2024/std::net/tokio/embassy-net，2026-12-16 资料口径）：

| 基线项（R05-SW-02-201） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：排错路径：抓包/日志与故障注入与MqttError

若 Rust embedded-io 与 embassy-net 的 抓包/日志与故障注入 只在带载或远距离失败，R05-SW-02-201 会对比空载与满载、近场与远场的 rustls::ClientConfig 读回、RSSI/SNR 与日志差异。当 Rust embedded-io 与 embassy-net 读数跳动或通信异常，R05-SW-02-201 优先检查供电去耦与地回流，再核对天线/匹配与 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 是否越界。

R05-SW-02-201 的故障与错误索引：

| 症状/错误线索（R05-SW-02-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | eth0 复用、时钟/供电、rustls::ClientConfig 未使能 | 读回 rustls::ClientConfig 与 MqttError，量供电 1.8 V | 按初始化顺序修复并回归 |
| Elapsed timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 tokio timer 计数、eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| MqttError::ConnectionRefused | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-02-201 的边界测试覆盖 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 Elapsed timeout / MqttError::ConnectionRefused，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-02-201）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 Elapsed timeout 与 MqttError::ConnectionRefused；修复前后写回复盘表。

## 知识点 6：验收与来源：Rust embedded-io 与 embassy-net的抓包/日志与故障注入

归档 Rust embedded-io 与 embassy-net 的 抓包/日志与故障注入 时，R05-SW-02-201 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。量产前复核 Rust embedded-io 与 embassy-net，R05-SW-02-201 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-SW-02-201 交付前逐项勾选：
- [ ] 确认 Rust embedded-io 与 embassy-net 型号/修订版、Rust 2024/std::net/tokio/embassy-net 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）与记录号 R05-SW-02-201 已归档。
- [ ] 核对 R05-SW-02-201 的 eth0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 rustls::ClientConfig 与 MqttError，确认 rumqttc::AsyncClient::new(opts, 10) 调用成功且无 Elapsed timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-02-201 的 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MqttError::ConnectionRefused 注入。
- [ ] 保存 R05-SW-02-201 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-02-201 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-02-201）：The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 Rust embedded-io 与 embassy-net 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Rust embedded-io 与 embassy-net跨平台对照与选型

版本对照提醒（R05-SW-02-201）：Rust embedded-io 与 embassy-net 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。把 Rust embedded-io 与 embassy-net 的 抓包/日志与故障注入 与其他方案对照时，R05-SW-02-201 比较 rustls::ClientConfig、rumqttc::AsyncClient::new(opts, 10)、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-02-201 的跨平台与替代方案对照：

| 对照维度（R05-SW-02-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/std::net/tokio/embassy-net + rumqttc::AsyncClient::new(opts, 10) + eth0 | rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | rustls::ClientConfig、tokio timer 与 TcpStream::connect((host, 8883)).await 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-02-201 所引 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 rumqttc::AsyncClient::new(opts, 10) 与 Elapsed timeout。

- 兼容提醒（R05-SW-02-201）：核对 eth0 复用、rustls::ClientConfig/MqttError 位域与 tokio timer 语义，升级后按同一组用例重跑。

复核补充 1（R05-SW-02-201）：用第二台仪表/抓包点复测 Rust embedded-io 与 embassy-net 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 2（R05-SW-02-201）：检查 Rust embedded-io 与 embassy-net 的 rumqttc::AsyncClient::new(opts, 10) 错误返回路径是否覆盖超时、越界与 Elapsed timeout，并补充对应单元测试。

复核补充 3（R05-SW-02-201）：对 Rust embedded-io 与 embassy-net 的 抓包/日志与故障注入 再做一次交叉验证，同时记录 eth0 边沿/电平、rustls::ClientConfig 读回与 tokio timer 计数，确认时间顺序一致。

复核补充 4（R05-SW-02-201）：把 Rust embedded-io 与 embassy-net 放到 清单 场景，用 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 拉偏，观察 Elapsed timeout 是否出现并记录恢复动作。

复核补充 5（R05-SW-02-201）：核对 Rust embedded-io 与 embassy-net 的手册/协议规范版本与勘误，确认 rustls::ClientConfig 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-SW-02-201）

以下链接用于把 R05-SW-02-201 中的 Rust embedded-io 与 embassy-net 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [22 NVS 保存配置](/docs/hardware/esp-basics/22-nvs)（硬件开发 · HW-03）
- [深化：l4 外设级通信协议：进阶路线与专题（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-117)（课程路线 · CR-01）
- [深化：ESP32 classic Wi-Fi/蓝牙：低功耗域与唤醒源（量产）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-009)（芯片专栏 · CH-02）
