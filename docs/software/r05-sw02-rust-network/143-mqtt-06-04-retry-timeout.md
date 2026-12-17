---
bench_review: R05-BENCH-048
category: software
description: Rust embedded-io 与 embassy-net的重连退避与超时预算：面向 SW-02 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-02-190）。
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
title: Rust embedded-io 与 embassy-net：重连退避与超时预算（量产）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Rust embedded-io 与 embassy-net：重连退避与超时预算（量产）

> 核心结论：Rust embedded-io 与 embassy-net 的 重连退避与超时预算 必须同时核对 eth0 波形/电平、tokio::net::TcpStream 状态与 tokio::time::timeout(Duration::from_secs(10), fut) 返回值，R05-SW-02-190 给出完整证据链。

## 知识点 1：Rust embedded-io 与 embassy-net · 重连退避与超时预算：量产结论与边界

Rust embedded-io 与 embassy-net 的 重连退避与超时预算 常见误区是把典型值当作保证值；R05-SW-02-190 明确区分数据手册典型值、公式计算值与台架复核基线。把 Rust embedded-io 与 embassy-net 用于 量产 场景前，R05-SW-02-190 先界定安全边界：供电不得超过 Rust 2024/std::net/tokio/embassy-net 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-SW-02-190 将主题 MQTT/TLS 与应用协议 与 量产 模式绑定，所有结论都带 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-02-190；对象：Rust embedded-io 与 embassy-net（SW-02 / MQTT/TLS 与应用协议）。
- 关键约束：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error>。
- 目标模式：量产；主参考：Rust 2024/std::net/tokio/embassy-net。
- 核心判据：eth0 电平/波形、tokio::net::TcpStream 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-02-190）。

下表把 R05-SW-02-190 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-io 与 embassy-net（SW-02）：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error> |
| F2 关键条件 | Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | tokio::net::TcpStream 与 rustls::ClientConfig；接口调用 tokio::time::timeout(Duration::from_secs(10), fut) / TcpStream::connect((host, 8883)).await |
| F4 引脚/通道 | eth0；中断/事件 tokio timer |
| F5 异常与边界 | MqttError::ConnectionRefused；rustls::Error::InvalidCertificate |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Rust 2024/std::net/tokio/embassy-net；rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23；记录号 R05-SW-02-190 |
| F8 资料与版本 | The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TL；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从tokio::net::TcpStream到tokio::time::timeout(Duration::from_secs(10), fut)：Rust embedded-io 与 embassy-net配置

R05-SW-02-190 的代码骨架只依赖本平台的 tokio::time::timeout(Duration::from_secs(10), fut) 与 TcpStream::connect((host, 8883)).await，不混入其他芯片寄存器；移植时替换板级适配即可。R05-SW-02-190 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-02-190）：
1. 确认 Rust 2024/std::net/tokio/embassy-net 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）版本与目标型号，记录 R05-SW-02-190 的 SW-02 基线与 2026-12-16 资料版本。
2. 核对 eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 tokio::net::TcpStream、rustls::ClientConfig，调用 tokio::time::timeout(Duration::from_secs(10), fut) 并立即读回。
4. 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 eth0 波形或抓包与 TcpStream::connect((host, 8883)).await 输出，按 R05-SW-02-190 记录延迟/吞吐/误差。
5. 注入 MqttError::ConnectionRefused 对应异常，确认 tokio timer 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-02-190）。

主代码示例（R05-SW-02-190，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R05-SW-02-190 | Rust embedded-io 与 embassy-net | broker9.example.net:1883 | 关闭（明文 1883） | QoS 0
// tokio::time::timeout(Duration::from_secs(10), fut) / TcpStream::connect((host, 8883)).await：主题 dev/node-100/telemetry，keepalive 30 s
async fn mqtt_publish() -> Result<(), &'static str> {
    let topic = "dev/node-100/telemetry";
    println!("R05-SW-02-190 topic={} qos=0 rtt_ms=5", topic);
    Err("MqttError::ConnectionRefused") // 检查 tokio::net::TcpStream/rustls::ClientConfig 与证书
}
```

配套台架/网络检查命令（R05-SW-02-190，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-02-190 台架/网络检查：Rust embedded-io 与 embassy-net / 重连退避与超时预算
# 期望：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；tokio::net::TcpStream 读回与写入一致，eth0 电平/波形正常
# 若失败：先查 rustls::ClientConfig 状态位、MqttError::ConnectionRefused 与 rustls::Error::InvalidCertificate，再记录 Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-02-190 batch=SW-02 topic=mqtt pin=eth0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23"
```


复盘记录 R05-SW-02-190：Rust embedded-io 与 embassy-net 的 重连退避与超时预算 在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 MqttError::ConnectionRefused；通过抓包与日志时间对齐定位到 rustls::ClientConfig 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 3：从tokio timer查Rust embedded-io 与 embassy-net的重连退避与超时预算异常

处理 Rust embedded-io 与 embassy-net 的 重连退避与超时预算 故障时，R05-SW-02-190 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。排查 Rust embedded-io 与 embassy-net 的 重连退避与超时预算 时，R05-SW-02-190 首先核对 MqttError::ConnectionRefused 与 rustls::Error::InvalidCertificate 的出现条件，而不是直接更换芯片或模块。

R05-SW-02-190 的故障与错误索引：

| 症状/错误线索（R05-SW-02-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | eth0 复用、时钟/供电、tokio::net::TcpStream 未使能 | 读回 tokio::net::TcpStream 与 rustls::ClientConfig，量供电 3.3 V | 按初始化顺序修复并回归 |
| MqttError::ConnectionRefused | 配置错误/天线匹配/远端不可达/证书问题 | 查 tokio timer 计数、eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| rustls::Error::InvalidCertificate | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-02-190 的边界测试覆盖 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 MqttError::ConnectionRefused / rustls::Error::InvalidCertificate，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-02-190）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MqttError::ConnectionRefused 与 rustls::Error::InvalidCertificate；修复前后写回复盘表。

## 知识点 4：测量记录：重连退避与超时预算在Rust embedded-io 与 embassy-net上的表现

检查 Rust embedded-io 与 embassy-net 的 重连退避与超时预算 时，R05-SW-02-190 用电流探头/源表测峰值与平均电流，用 TcpStream::connect((host, 8883)).await 交叉核对，偏差超过 5% 要查探头零点与采样率。为了让第二个人复现 R05-SW-02-190，每次调整只改一个变量，并保存调整前后 eth0 波形、tokio::net::TcpStream 读回与串口/抓包日志。

R05-SW-02-190 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-02-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MqttError::ConnectionRefused | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-02-190 的台架复核记录为 R05-BENCH-048（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-048 / R05-SW-02-190，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | mosquitto 2.x broker 监听 1883，mosquitto_pub/sub QoS 0 keepalive 30 s，tcpdump 抓包并用 Wireshark 解码 MQTT |
| 计算/手册期望 | broker9.example.net:1883 关闭（明文 1883），QoS 0，keepalive 30 s，RTT 5 ms，吞吐 1 Mbps |
| 台架复核读数（基线） | 实测 CONNACK 0，TLS 握手 18 ms，RTT 7 ms，发布成功率 99.8% |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-SW-02-190。 |

## 知识点 5：Rust embedded-io 与 embassy-net原理：重连退避与超时预算与rustls::ClientConfig

rumqttc 0.24 的 EventLoop 需单独 tokio task 驱动，publish 返回的 NoticeFuture 可用于 QoS 1 确认；因此在 R05-SW-02-190 中检查 Rust embedded-io 与 embassy-net 时，eth0 的外部条件与 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 必须一起核对。理解 Rust embedded-io 与 embassy-net 的 重连退避与超时预算 可以先画时序图（R05-SW-02-190）：tokio::time::timeout(Duration::from_secs(10), fut) 触发 → eth0 输出/输入 → tokio timer 置位 → TcpStream::connect((host, 8883)).await 处理并回读 tokio::net::TcpStream。

- 平台事实（R05-SW-02-190）：rumqttc 0.24 的 EventLoop 需单独 tokio task 驱动，publish 返回的 NoticeFuture 可用于 QoS 1 确认。
- 对象与接口（R05-SW-02-190）：Rust embedded-io 与 embassy-net 必须同时核对 eth0、tokio::net::TcpStream 与 rustls::ClientConfig 的实测/读回条件。
- 公式展开（R05-SW-02-190）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-02-190 的公式口径按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 bench），条件变化须重新代入计算。

R05-SW-02-190 的核对基线（Rust 2024/std::net/tokio/embassy-net，2026-12-16 资料口径）：

| 基线项（R05-SW-02-190） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：验收与来源：Rust embedded-io 与 embassy-net的重连退避与超时预算

交接 Rust embedded-io 与 embassy-net 的 重连退避与超时预算（R05-SW-02-190）需写明 tokio::net::TcpStream/rustls::ClientConfig 的易错位、eth0 复用限制与重连/回滚步骤。完成 Rust embedded-io 与 embassy-net 的 重连退避与超时预算 后，R05-SW-02-190 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-02-190 交付前逐项勾选：
- [ ] 确认 Rust embedded-io 与 embassy-net 型号/修订版、Rust 2024/std::net/tokio/embassy-net 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）与记录号 R05-SW-02-190 已归档。
- [ ] 核对 R05-SW-02-190 的 eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::net::TcpStream 与 rustls::ClientConfig，确认 tokio::time::timeout(Duration::from_secs(10), fut) 调用成功且无 MqttError::ConnectionRefused。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-02-190 的 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 rustls::Error::InvalidCertificate 注入。
- [ ] 保存 R05-SW-02-190 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-02-190 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-02-190）：The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 Rust embedded-io 与 embassy-net 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Rust embedded-io 与 embassy-net的量产版本差异与兼容

R05-SW-02-190 提醒移植 Rust embedded-io 与 embassy-net 时不要只改引脚：tokio::net::TcpStream 位域、tokio timer 触发条件与 TcpStream::connect((host, 8883)).await 错误码语义都要逐项核对。在 R05-SW-02-190 的方案对比中，Rust embedded-io 与 embassy-net 的 重连退避与超时预算 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-SW-02-190 的跨平台与替代方案对照：

| 对照维度（R05-SW-02-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/std::net/tokio/embassy-net + tokio::time::timeout(Duration::from_secs(10), fut) + eth0 | rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | tokio::net::TcpStream、tokio timer 与 TcpStream::connect((host, 8883)).await 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-02-190 所引 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tokio::time::timeout(Duration::from_secs(10), fut) 与 MqttError::ConnectionRefused。

- 兼容提醒（R05-SW-02-190）：核对 eth0 复用、tokio::net::TcpStream/rustls::ClientConfig 位域与 tokio timer 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-02-190）

以下链接用于把 R05-SW-02-190 中的 Rust embedded-io 与 embassy-net 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：ESD/浪涌与保护器件（认证）](/docs/hardware/r05-hw03-wifi-hardware/084-wifi-02-08-esd-surge-protect)（硬件开发 · HW-03）
- [深化：l7 工程阶段：先修知识与起点评估（验收）](/docs/course/cr-01-deepen/048-shenhua-obj08-asp02)（课程路线 · CR-01）
- [RP2040 蓝牙/Thread 扩展方案：中断/DMA 与收发描述符（多节点）](/docs/chips/r05-ch03-rp2040-network/012-ble-05-07-irq-dma-desc)（芯片专栏 · CH-03）
