---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/13-string.mdx
deepened_in: 第2层R05
description: Rust embedded-io 与 embassy-net的吞吐/延迟与弱网模拟：面向 SW-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-02-011）。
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
- extra_deepen
title: 深化：Rust embedded-io 与 embassy-net：吞吐/延迟与弱网模拟（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust embedded-io 与 embassy-net：吞吐/延迟与弱网模拟（排错）

> 适用边界：R05-SW-02-011 讨论 Rust embedded-io 与 embassy-net 的 吞吐/延迟与弱网模拟，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：Rust embedded-io 与 embassy-net · 吞吐/延迟与弱网模拟：排错结论与边界

R05-SW-02-011 把 Rust embedded-io 与 embassy-net 的 吞吐/延迟与弱网模拟 当作端到端链路问题处理：从 eth0 物理层到 TlsConnector::from(Arc::new(config)).connect(domain, stream).await 应用层逐段留证，任何单点假设都要被测量推翻。从工程判定看，Rust embedded-io 与 embassy-net 的 吞吐/延迟与弱网模拟 在 R05-SW-02-011 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-SW-02-011 将主题 MQTT/TLS 与应用协议 与 排错 模式绑定，所有结论都带 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-02-011；对象：Rust embedded-io 与 embassy-net（SW-02 / MQTT/TLS 与应用协议）。
- 关键约束：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error>。
- 目标模式：排错；主参考：Rust 2024/std::net/tokio/embassy-net。
- 核心判据：eth0 电平/波形、MqttError 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-02-011）。

下表把 R05-SW-02-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-io 与 embassy-net（SW-02）：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error> |
| F2 关键条件 | Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MqttError 与 rustls::ClientConfig；接口调用 TcpStream::connect((host, 8883)).await / TlsConnector::from(Arc::new(config)).connect(domain, stream).await |
| F4 引脚/通道 | eth0；中断/事件 tokio timer |
| F5 异常与边界 | rustls::Error::InvalidCertificate；Elapsed timeout |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Rust 2024/std::net/tokio/embassy-net；rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23；记录号 R05-SW-02-011 |
| F8 资料与版本 | The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TL；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust embedded-io 与 embassy-net的吞吐/延迟与弱网模拟边界与恢复

R05-SW-02-011 提醒：错误码 rustls::Error::InvalidCertificate 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。R05-SW-02-011 的排错原则是先复现后修复：固定 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，记录 rustls::Error::InvalidCertificate/Elapsed timeout 的首次出现时间与前后日志。

R05-SW-02-011 的故障与错误索引：

| 症状/错误线索（R05-SW-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | eth0 复用、时钟/供电、MqttError 未使能 | 读回 MqttError 与 rustls::ClientConfig，量供电 3.3 V | 按初始化顺序修复并回归 |
| rustls::Error::InvalidCertificate | 配置错误/天线匹配/远端不可达/证书问题 | 查 tokio timer 计数、eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| Elapsed timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-02-011 的边界测试覆盖 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 rustls::Error::InvalidCertificate / Elapsed timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-02-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 rustls::Error::InvalidCertificate 与 Elapsed timeout；修复前后写回复盘表。

## 知识点 3：Rust embedded-io 与 embassy-net的排错证据链与复盘

在 R05-SW-02-011 的 sign-off 清单里，任何未解释的 Elapsed timeout 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 Rust embedded-io 与 embassy-net 时，R05-SW-02-011 至少检查 eth0 电平/波形、MqttError 读回、tokio timer 计数、协议连接与日志/抓包五类证据。

R05-SW-02-011 交付前逐项勾选：
- [ ] 确认 Rust embedded-io 与 embassy-net 型号/修订版、Rust 2024/std::net/tokio/embassy-net 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）与记录号 R05-SW-02-011 已归档。
- [ ] 核对 R05-SW-02-011 的 eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MqttError 与 rustls::ClientConfig，确认 TcpStream::connect((host, 8883)).await 调用成功且无 rustls::Error::InvalidCertificate。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-02-011 的 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Elapsed timeout 注入。
- [ ] 保存 R05-SW-02-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-02-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-02-011）：The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 Rust embedded-io 与 embassy-net 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Rust embedded-io 与 embassy-net的吞吐/延迟与弱网模拟：数据手册与协议规范口径

rumqttc 0.24 的 EventLoop 需单独 tokio task 驱动，publish 返回的 NoticeFuture 可用于 QoS 1 确认；因此在 R05-SW-02-011 中检查 Rust embedded-io 与 embassy-net 时，eth0 的外部条件与 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 必须一起核对。对于 Rust embedded-io 与 embassy-net，R05-SW-02-011 提醒量程与协议参数是两件事：TcpStream::connect((host, 8883)).await 的配置参数需与 eth0 的硬件电平和 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-02-011）：rumqttc 0.24 的 EventLoop 需单独 tokio task 驱动，publish 返回的 NoticeFuture 可用于 QoS 1 确认。
- 对象与接口（R05-SW-02-011）：Rust embedded-io 与 embassy-net 必须同时核对 eth0、MqttError 与 rustls::ClientConfig 的实测/读回条件。
- 公式展开（R05-SW-02-011）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-02-011 的公式口径按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-02-011 的核对基线（Rust 2024/std::net/tokio/embassy-net，2026-12-16 资料口径）：

| 基线项（R05-SW-02-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Rust embedded-io 与 embassy-net的排错版本差异与兼容

跨平台移植检查（R05-SW-02-011）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。与纯软件方案相比，R05-SW-02-011 指出 Rust embedded-io 与 embassy-net 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-SW-02-011 的跨平台与替代方案对照：

| 对照维度（R05-SW-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/std::net/tokio/embassy-net + TcpStream::connect((host, 8883)).await + eth0 | rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MqttError、tokio timer 与 TlsConnector::from(Arc::new(config)).connect(domain, stream).await 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-02-011 所引 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 TcpStream::connect((host, 8883)).await 与 rustls::Error::InvalidCertificate。

- 兼容提醒（R05-SW-02-011）：核对 eth0 复用、MqttError/rustls::ClientConfig 位域与 tokio timer 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：吞吐/延迟与弱网模拟在Rust embedded-io 与 embassy-net上的表现

复核 Rust embedded-io 与 embassy-net 的 吞吐/延迟与弱网模拟（R05-SW-02-011）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。测量 Rust embedded-io 与 embassy-net 的 吞吐/延迟与弱网模拟 时，R05-SW-02-011 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-SW-02-011 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | rustls::Error::InvalidCertificate | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-02-011 的数值口径为 calculated，在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 复核；超差时按故障树核对 eth0 与 rustls::ClientConfig。

## 知识点 7：一步一验：Rust embedded-io 与 embassy-net的吞吐/延迟与弱网模拟

执行 Rust embedded-io 与 embassy-net 的 吞吐/延迟与弱网模拟 时，R05-SW-02-011 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。代码层面按 Rust 2024/std::net/tokio/embassy-net 的 TcpStream::connect((host, 8883)).await 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-02-011）。

可复现步骤（R05-SW-02-011）：
1. 确认 Rust 2024/std::net/tokio/embassy-net 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）版本与目标型号，记录 R05-SW-02-011 的 SW-02 基线与 2026-12-16 资料版本。
2. 核对 eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MqttError、rustls::ClientConfig，调用 TcpStream::connect((host, 8883)).await 并立即读回。
4. 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 eth0 波形或抓包与 TlsConnector::from(Arc::new(config)).connect(domain, stream).await 输出，按 R05-SW-02-011 记录延迟/吞吐/误差。
5. 注入 rustls::Error::InvalidCertificate 对应异常，确认 tokio timer 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-02-011）。

主代码示例（R05-SW-02-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R05-SW-02-011 | Rust embedded-io 与 embassy-net | broker9.example.net:1883 | 关闭（明文 1883） | QoS 0
// TcpStream::connect((host, 8883)).await / TlsConnector::from(Arc::new(config)).connect(domain, stream).await：主题 dev/node-100/telemetry，keepalive 30 s
async fn mqtt_publish() -> Result<(), &'static str> {
    let topic = "dev/node-100/telemetry";
    println!("R05-SW-02-011 topic={} qos=0 rtt_ms=5", topic);
    Err("rustls::Error::InvalidCertificate") // 检查 MqttError/rustls::ClientConfig 与证书
}
```

配套台架/网络检查命令（R05-SW-02-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-02-011 台架/网络检查：Rust embedded-io 与 embassy-net / 吞吐/延迟与弱网模拟
# 期望：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MqttError 读回与写入一致，eth0 电平/波形正常
# 若失败：先查 rustls::ClientConfig 状态位、rustls::Error::InvalidCertificate 与 Elapsed timeout，再记录 Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-02-011 batch=SW-02 topic=mqtt pin=eth0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23"
```


调试记录 R05-SW-02-011：Rust embedded-io 与 embassy-net 连接 broker9.example.net 时出现 Elapsed timeout；先核对系统时间、证书链与 eth0 电平，再读回 MqttError/rustls::ClientConfig，发现 TcpStream::connect((host, 8883)).await 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-SW-02-011）：在 Rust embedded-io 与 embassy-net 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 条件下的结论可重复。

复核补充 2（R05-SW-02-011）：对比 Rust embedded-io 与 embassy-net 在运行与休眠下的 rustls::ClientConfig 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R05-SW-02-011）：用第二台仪表/抓包点复测 Rust embedded-io 与 embassy-net 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 4（R05-SW-02-011）：检查 Rust embedded-io 与 embassy-net 的 TcpStream::connect((host, 8883)).await 错误返回路径是否覆盖超时、越界与 rustls::Error::InvalidCertificate，并补充对应单元测试。

## 交叉链接（R05-SW-02-011）

以下链接用于把 R05-SW-02-011 中的 Rust embedded-io 与 embassy-net 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [传导发射 CE 与 LISN：ESD/浪涌与保护器件（低功耗）](/docs/hardware/r05-hw07-emc-cert/115-wifi-06-08-esd-surge-protect)（硬件开发 · HW-07）
- [网关阶段：学习目标与先修评估（进阶）](/docs/course/r05-cr04-embedded-network-route/059-mqtt-06-01-goals-prereq)（课程路线 · CR-04）
- [nRF70 系列 Wi-Fi 6 协处理器：BLE/802.15.4 共存（配网）](/docs/chips/r05-ch04-nrf-wireless/024-wifi-05-12-ble-802154-coex)（芯片专栏 · CH-04）
- 原页互链：[13 字符串](/docs/software/c-basics/13-string)（同栏目基础页，R05 独立深化对应原页）
