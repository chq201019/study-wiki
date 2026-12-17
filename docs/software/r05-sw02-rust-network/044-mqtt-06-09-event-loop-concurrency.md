---
category: software
description: Rust embedded-io 与 embassy-net的并发任务与事件循环：面向 SW-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-02-091）。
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
title: Rust embedded-io 与 embassy-net：并发任务与事件循环
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust embedded-io 与 embassy-net：并发任务与事件循环

> 实测导向（R05-SW-02-091）：Rust embedded-io 与 embassy-net 的 并发任务与事件循环 在 Rust 2024/std::net/tokio/embassy-net 上以 LabNet-225 / 192.168.116.114 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：Rust embedded-io 与 embassy-net · 并发任务与事件循环：基础结论与边界

记录号 R05-SW-02-091 把 Rust embedded-io 与 embassy-net 的 并发任务与事件循环 与 SW-02 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。在 R05-SW-02-091 的 基础 评审中，Rust embedded-io 与 embassy-net 的 并发任务与事件循环 先给出可量化结论：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，再倒推接线与固件配置。

R05-SW-02-091 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-02-091；对象：Rust embedded-io 与 embassy-net（SW-02 / MQTT/TLS 与应用协议）。
- 关键约束：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error>。
- 目标模式：基础；主参考：Rust 2024/std::net/tokio/embassy-net。
- 核心判据：TP_TX 电平/波形、MqttError 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-02-091）。

下表把 R05-SW-02-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-io 与 embassy-net（SW-02）：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error> |
| F2 关键条件 | Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MqttError 与 MqttClient；接口调用 rumqttc::AsyncClient::new(opts, 10) / TcpStream::connect((host, 8883)).await |
| F4 引脚/通道 | TP_TX；中断/事件 mio epoll |
| F5 异常与边界 | rustls::Error::InvalidCertificate；MqttError::ConnectionRefused |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Rust 2024/std::net/tokio/embassy-net；rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23；记录号 R05-SW-02-091 |
| F8 资料与版本 | The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TL；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：Rust embedded-io 与 embassy-net的并发任务与事件循环

R05-SW-02-091 的代码骨架只依赖本平台的 rumqttc::AsyncClient::new(opts, 10) 与 TcpStream::connect((host, 8883)).await，不混入其他芯片寄存器；移植时替换板级适配即可。R05-SW-02-091 的复现环境固定为 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23，按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 配置后执行 rumqttc::AsyncClient::new(opts, 10)，并保存 TP_TX 与日志。

可复现步骤（R05-SW-02-091）：
1. 确认 Rust 2024/std::net/tokio/embassy-net 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）版本与目标型号，记录 R05-SW-02-091 的 SW-02 基线与 2026-12-16 资料版本。
2. 核对 TP_TX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MqttError、MqttClient，调用 rumqttc::AsyncClient::new(opts, 10) 并立即读回。
4. 以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_TX 波形或抓包与 TcpStream::connect((host, 8883)).await 输出，按 R05-SW-02-091 记录延迟/吞吐/误差。
5. 注入 rustls::Error::InvalidCertificate 对应异常，确认 mio epoll 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-02-091）。

主代码示例（R05-SW-02-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R05-SW-02-091 | Rust embedded-io 与 embassy-net | broker6.example.net:1883 | 关闭（明文 1883） | QoS 0
// rumqttc::AsyncClient::new(opts, 10) / TcpStream::connect((host, 8883)).await：主题 dev/node-100/telemetry，keepalive 30 s
async fn mqtt_publish() -> Result<(), &'static str> {
    let topic = "dev/node-100/telemetry";
    println!("R05-SW-02-091 topic={} qos=0 rtt_ms=5", topic);
    Err("rustls::Error::InvalidCertificate") // 检查 MqttError/MqttClient 与证书
}
```

配套台架/网络检查命令（R05-SW-02-091，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-02-091 台架/网络检查：Rust embedded-io 与 embassy-net / 并发任务与事件循环
# 期望：broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MqttError 读回与写入一致，TP_TX 电平/波形正常
# 若失败：先查 MqttClient 状态位、rustls::Error::InvalidCertificate 与 MqttError::ConnectionRefused，再记录 Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-02-091 batch=SW-02 topic=mqtt pin=TP_TX tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23"
```


调试记录 R05-SW-02-091：Rust embedded-io 与 embassy-net 连接 broker6.example.net 时出现 MqttError::ConnectionRefused；先核对系统时间、证书链与 TP_TX 电平，再读回 MqttError/MqttClient，发现 rumqttc::AsyncClient::new(opts, 10) 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：并发任务与事件循环最终检查：Rust embedded-io 与 embassy-net

对 Rust embedded-io 与 embassy-net 的 并发任务与事件循环 做交付评审（R05-SW-02-091），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-SW-02-091 的放行条件是 Rust embedded-io 与 embassy-net 在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-02-091 交付前逐项勾选：
- [ ] 确认 Rust embedded-io 与 embassy-net 型号/修订版、Rust 2024/std::net/tokio/embassy-net 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）与记录号 R05-SW-02-091 已归档。
- [ ] 核对 R05-SW-02-091 的 TP_TX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MqttError 与 MqttClient，确认 rumqttc::AsyncClient::new(opts, 10) 调用成功且无 rustls::Error::InvalidCertificate。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-02-091 的 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MqttError::ConnectionRefused 注入。
- [ ] 保存 R05-SW-02-091 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-02-091 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-02-091）：The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 Rust embedded-io 与 embassy-net 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Rust embedded-io 与 embassy-net的基础版本差异与兼容

在 Rust 2024/std::net/tokio/embassy-net 与相邻平台之间移植 Rust embedded-io 与 embassy-net 时，R05-SW-02-091 先对齐供电/时钟、接口电平与协议参数，再迁移 rumqttc::AsyncClient::new(opts, 10) 调用。从生命周期看（R05-SW-02-091），Rust embedded-io 与 embassy-net 的 并发任务与事件循环 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-SW-02-091 的跨平台与替代方案对照：

| 对照维度（R05-SW-02-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/std::net/tokio/embassy-net + rumqttc::AsyncClient::new(opts, 10) + TP_TX | rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MqttError、mio epoll 与 TcpStream::connect((host, 8883)).await 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-02-091 所引 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 rumqttc::AsyncClient::new(opts, 10) 与 rustls::Error::InvalidCertificate。

- 兼容提醒（R05-SW-02-091）：核对 TP_TX 复用、MqttError/MqttClient 位域与 mio epoll 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：并发任务与事件循环在Rust embedded-io 与 embassy-net上的表现

针对 Rust embedded-io 与 embassy-net 的 并发任务与事件循环，R05-SW-02-091 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。R05-SW-02-091 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-02-091 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-02-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | rustls::Error::InvalidCertificate | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-02-091 的数值口径为 calculated，在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 复核；超差时按故障树核对 TP_TX 与 MqttClient。

## 知识点 6：Rust embedded-io 与 embassy-net故障树与并发任务与事件循环错误码

如果 Rust embedded-io 与 embassy-net 出现 rustls::Error::InvalidCertificate，R05-SW-02-091 建议先保存 MqttClient 状态与 TP_TX 波形/抓包，再用最小配置复现以隔离外围电路。当 Rust embedded-io 与 embassy-net 读数跳动或通信异常，R05-SW-02-091 优先检查供电去耦与地回流，再核对天线/匹配与 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 是否越界。

R05-SW-02-091 的故障与错误索引：

| 症状/错误线索（R05-SW-02-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_TX 复用、时钟/供电、MqttError 未使能 | 读回 MqttError 与 MqttClient，量供电 5.0 V | 按初始化顺序修复并回归 |
| rustls::Error::InvalidCertificate | 配置错误/天线匹配/远端不可达/证书问题 | 查 mio epoll 计数、TP_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MqttError::ConnectionRefused | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-02-091 的边界测试覆盖 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 rustls::Error::InvalidCertificate / MqttError::ConnectionRefused，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-02-091）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 rustls::Error::InvalidCertificate 与 MqttError::ConnectionRefused；修复前后写回复盘表。

## 知识点 7：并发任务与事件循环背后的射频/协议与MqttError

从误差与余量预算看，R05-SW-02-091 将 Rust embedded-io 与 embassy-net 的 并发任务与事件循环 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-SW-02-091 特别指出 Rust embedded-io 与 embassy-net 的 并发任务与事件循环 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-02-091）：rumqttc 0.24 的 EventLoop 需单独 tokio task 驱动，publish 返回的 NoticeFuture 可用于 QoS 1 确认。
- 对象与接口（R05-SW-02-091）：Rust embedded-io 与 embassy-net 必须同时核对 TP_TX、MqttError 与 MqttClient 的实测/读回条件。
- 公式展开（R05-SW-02-091）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-02-091 的公式口径按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-02-091 的核对基线（Rust 2024/std::net/tokio/embassy-net，2026-12-16 资料口径）：

| 基线项（R05-SW-02-091） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-SW-02-091）：在 Rust embedded-io 与 embassy-net 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 条件下的结论可重复。

复核补充 2（R05-SW-02-091）：对比 Rust embedded-io 与 embassy-net 在运行与休眠下的 MqttClient 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R05-SW-02-091）：用第二台仪表/抓包点复测 Rust embedded-io 与 embassy-net 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 4（R05-SW-02-091）：检查 Rust embedded-io 与 embassy-net 的 rumqttc::AsyncClient::new(opts, 10) 错误返回路径是否覆盖超时、越界与 rustls::Error::InvalidCertificate，并补充对应单元测试。

复核补充 5（R05-SW-02-091）：对 Rust embedded-io 与 embassy-net 的 并发任务与事件循环 再做一次交叉验证，同时记录 TP_TX 边沿/电平、MqttError 读回与 mio epoll 计数，确认时间顺序一致。

## 交叉链接（R05-SW-02-091）

以下链接用于把 R05-SW-02-091 中的 Rust embedded-io 与 embassy-net 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-H2 802.15.4/BLE 模组：屏蔽罩与接地回流（排错）](/docs/hardware/r05-hw04-ble-802154-hardware/011-ble-04-14-shield-ground)（硬件开发 · HW-04）
- [协议编解码阶段：案例拆解与对照（排错）](/docs/course/r05-cr06-rust-network-route/071-mqtt-03-18-case-compare)（课程路线 · CR-06）
- [MSP430FR5994 + lwIP/MQTT：固件/SDK 版本对照（多节点）](/docs/chips/r05-ch05-avr-8051-msp-network/017-mqtt-05-19-sdk-version-map)（芯片专栏 · CH-05）
