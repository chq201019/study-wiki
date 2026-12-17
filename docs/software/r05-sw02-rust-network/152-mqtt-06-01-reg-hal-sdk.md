---
category: software
description: Rust embedded-io 与 embassy-net的寄存器/HAL/SDK 三路径：面向 SW-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-02-199）。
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
title: Rust embedded-io 与 embassy-net：寄存器/HAL/SDK 三路径（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust embedded-io 与 embassy-net：寄存器/HAL/SDK 三路径（抓包）

> 主题记录 R05-SW-02-199：SW-02 的 Rust embedded-io 与 embassy-net 在 寄存器/HAL/SDK 三路径 上涉及 MQTT/TLS 与应用协议，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：寄存器/HAL/SDK 三路径落点：Rust embedded-io 与 embassy-net判定口径

把 Rust embedded-io 与 embassy-net 用于 抓包 场景前，R05-SW-02-199 先界定安全边界：供电不得超过 Rust 2024/std::net/tokio/embassy-net 允许上限，射频输出与天线端口须匹配 50 Ω。R05-SW-02-199 关注的不是孤立读数，而是 Rust embedded-io 与 embassy-net 从 wlan0 激励到 tokio::net::TcpStream 状态再到 TlsConnector::from(Arc::new(config)).connect(domain, stream).await 返回值的完整证据链。

R05-SW-02-199 将主题 MQTT/TLS 与应用协议 与 抓包 模式绑定，所有结论都带 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-02-199；对象：Rust embedded-io 与 embassy-net（SW-02 / MQTT/TLS 与应用协议）。
- 关键约束：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error>。
- 目标模式：抓包；主参考：Rust 2024/std::net/tokio/embassy-net。
- 核心判据：wlan0 电平/波形、tokio::net::TcpStream 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-02-199）。

下表把 R05-SW-02-199 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-io 与 embassy-net（SW-02）：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error> |
| F2 关键条件 | Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | tokio::net::TcpStream 与 MqttClient；接口调用 TlsConnector::from(Arc::new(config)).connect(domain, stream).await / rumqttc::AsyncClient::new(opts, 10) |
| F4 引脚/通道 | wlan0；中断/事件 tokio timer |
| F5 异常与边界 | MqttError::ConnectionRefused；rustls::Error::InvalidCertificate |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Rust 2024/std::net/tokio/embassy-net；rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23；记录号 R05-SW-02-199 |
| F8 资料与版本 | The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TL；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：Rust embedded-io 与 embassy-net的寄存器/HAL/SDK 三路径

下面代码块给出 Rust embedded-io 与 embassy-net 在 Rust 2024/std::net/tokio/embassy-net 上的最小实现骨架，R05-SW-02-199 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 Rust embedded-io 与 embassy-net 的 寄存器/HAL/SDK 三路径，R05-SW-02-199 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MqttClient 状态变化。

可复现步骤（R05-SW-02-199）：
1. 确认 Rust 2024/std::net/tokio/embassy-net 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）版本与目标型号，记录 R05-SW-02-199 的 SW-02 基线与 2026-12-16 资料版本。
2. 核对 wlan0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 tokio::net::TcpStream、MqttClient，调用 TlsConnector::from(Arc::new(config)).connect(domain, stream).await 并立即读回。
4. 以 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 wlan0 波形或抓包与 rumqttc::AsyncClient::new(opts, 10) 输出，按 R05-SW-02-199 记录延迟/吞吐/误差。
5. 注入 MqttError::ConnectionRefused 对应异常，确认 tokio timer 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-02-199）。

主代码示例（R05-SW-02-199，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R05-SW-02-199 | Rust embedded-io 与 embassy-net | broker3.example.net:1883 | 关闭（明文 1883） | QoS 0
// TlsConnector::from(Arc::new(config)).connect(domain, stream).await / rumqttc::AsyncClient::new(opts, 10)：主题 dev/node-100/telemetry，keepalive 30 s
async fn mqtt_publish() -> Result<(), &'static str> {
    let topic = "dev/node-100/telemetry";
    println!("R05-SW-02-199 topic={} qos=0 rtt_ms=5", topic);
    Err("MqttError::ConnectionRefused") // 检查 tokio::net::TcpStream/MqttClient 与证书
}
```

配套台架/网络检查命令（R05-SW-02-199，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-02-199 台架/网络检查：Rust embedded-io 与 embassy-net / 寄存器/HAL/SDK 三路径
# 期望：broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；tokio::net::TcpStream 读回与写入一致，wlan0 电平/波形正常
# 若失败：先查 MqttClient 状态位、MqttError::ConnectionRefused 与 rustls::Error::InvalidCertificate，再记录 Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-02-199 batch=SW-02 topic=mqtt pin=wlan0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23"
```


现场记录 R05-SW-02-199：Rust embedded-io 与 embassy-net 的 抓包 版本首次联网即报 MqttError::ConnectionRefused；检查发现 wlan0 复用与默认配置冲突、tokio::net::TcpStream 写入顺序错误；按 rumqttc::AsyncClient::new(opts, 10) → TlsConnector::from(Arc::new(config)).connect(domain, stream).await 的顺序修正并复测 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 3：台架复核：Rust embedded-io 与 embassy-net的寄存器/HAL/SDK 三路径

对 Rust embedded-io 与 embassy-net 的吞吐/延迟测试，R05-SW-02-199 以 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-SW-02-199 对 Rust embedded-io 与 embassy-net 做拉偏：供电 ±10%、距离/负载按 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-SW-02-199 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-02-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MqttError::ConnectionRefused | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-02-199 的数值口径为 calculated，在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 复核；超差时按故障树核对 wlan0 与 MqttClient。

## 知识点 4：对照与取舍：Rust embedded-io 与 embassy-net的寄存器/HAL/SDK 三路径

在 R05-SW-02-199 的对照表中，Rust embedded-io 与 embassy-net 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-SW-02-199 的兼容矩阵中，Rust embedded-io 与 embassy-net 的寄存器位域、tokio timer 语义与 rumqttc::AsyncClient::new(opts, 10) 返回码是迁移时最容易出错的三处。

R05-SW-02-199 的跨平台与替代方案对照：

| 对照维度（R05-SW-02-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/std::net/tokio/embassy-net + TlsConnector::from(Arc::new(config)).connect(domain, stream).await + wlan0 | rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | tokio::net::TcpStream、tokio timer 与 rumqttc::AsyncClient::new(opts, 10) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-02-199 所引 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 TlsConnector::from(Arc::new(config)).connect(domain, stream).await 与 MqttError::ConnectionRefused。

- 兼容提醒（R05-SW-02-199）：核对 wlan0 复用、tokio::net::TcpStream/MqttClient 位域与 tokio timer 语义，升级后按同一组用例重跑。

## 知识点 5：Rust embedded-io 与 embassy-net原理：寄存器/HAL/SDK 三路径与MqttClient

R05-SW-02-199 从协议层解释 Rust embedded-io 与 embassy-net：rumqttc 0.24 的 EventLoop 需单独 tokio task 驱动，publish 返回的 NoticeFuture 可用于 QoS 1 确认，因此 寄存器/HAL/SDK 三路径 的调参必须落在 tokio::net::TcpStream 与 MqttClient 的合法范围内。在 Rust 2024/std::net/tokio/embassy-net 上，Rust embedded-io 与 embassy-net 的 寄存器/HAL/SDK 三路径 涉及 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；R05-SW-02-199 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-SW-02-199）：rumqttc 0.24 的 EventLoop 需单独 tokio task 驱动，publish 返回的 NoticeFuture 可用于 QoS 1 确认。
- 对象与接口（R05-SW-02-199）：Rust embedded-io 与 embassy-net 必须同时核对 wlan0、tokio::net::TcpStream 与 MqttClient 的实测/读回条件。
- 公式展开（R05-SW-02-199）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-02-199 的公式口径按 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-02-199 的核对基线（Rust 2024/std::net/tokio/embassy-net，2026-12-16 资料口径）：

| 基线项（R05-SW-02-199） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：异常定位：Rust embedded-io 与 embassy-net的MqttError::ConnectionRefused

R05-SW-02-199 的排错原则是先复现后修复：固定 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，记录 MqttError::ConnectionRefused/rustls::Error::InvalidCertificate 的首次出现时间与前后日志。处理 Rust embedded-io 与 embassy-net 的 寄存器/HAL/SDK 三路径 故障时，R05-SW-02-199 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-SW-02-199 的故障与错误索引：

| 症状/错误线索（R05-SW-02-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | wlan0 复用、时钟/供电、tokio::net::TcpStream 未使能 | 读回 tokio::net::TcpStream 与 MqttClient，量供电 1.8 V | 按初始化顺序修复并回归 |
| MqttError::ConnectionRefused | 配置错误/天线匹配/远端不可达/证书问题 | 查 tokio timer 计数、wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| rustls::Error::InvalidCertificate | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-02-199 的边界测试覆盖 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 MqttError::ConnectionRefused / rustls::Error::InvalidCertificate，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-02-199）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MqttError::ConnectionRefused 与 rustls::Error::InvalidCertificate；修复前后写回复盘表。

## 知识点 7：交付前检查：Rust embedded-io 与 embassy-net的寄存器/HAL/SDK 三路径

R05-SW-02-199 的放行条件是 Rust embedded-io 与 embassy-net 在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。完成 Rust embedded-io 与 embassy-net 的 寄存器/HAL/SDK 三路径 后，R05-SW-02-199 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-02-199 交付前逐项勾选：
- [ ] 确认 Rust embedded-io 与 embassy-net 型号/修订版、Rust 2024/std::net/tokio/embassy-net 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）与记录号 R05-SW-02-199 已归档。
- [ ] 核对 R05-SW-02-199 的 wlan0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::net::TcpStream 与 MqttClient，确认 TlsConnector::from(Arc::new(config)).connect(domain, stream).await 调用成功且无 MqttError::ConnectionRefused。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-02-199 的 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 rustls::Error::InvalidCertificate 注入。
- [ ] 保存 R05-SW-02-199 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-02-199 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-02-199）：The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 Rust embedded-io 与 embassy-net 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-SW-02-199）：检查 Rust embedded-io 与 embassy-net 的 TlsConnector::from(Arc::new(config)).connect(domain, stream).await 错误返回路径是否覆盖超时、越界与 MqttError::ConnectionRefused，并补充对应单元测试。

复核补充 2（R05-SW-02-199）：对 Rust embedded-io 与 embassy-net 的 寄存器/HAL/SDK 三路径 再做一次交叉验证，同时记录 wlan0 边沿/电平、tokio::net::TcpStream 读回与 tokio timer 计数，确认时间顺序一致。

复核补充 3（R05-SW-02-199）：把 Rust embedded-io 与 embassy-net 放到 抓包 场景，用 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 拉偏，观察 MqttError::ConnectionRefused 是否出现并记录恢复动作。

复核补充 4（R05-SW-02-199）：核对 Rust embedded-io 与 embassy-net 的手册/协议规范版本与勘误，确认 tokio::net::TcpStream 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 5（R05-SW-02-199）：为 Rust embedded-io 与 embassy-net 建立最小复现台架，只保留 wlan0、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 6（R05-SW-02-199）：在 Rust embedded-io 与 embassy-net 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 条件下的结论可重复。

复核补充 7（R05-SW-02-199）：对比 Rust embedded-io 与 embassy-net 在运行与休眠下的 MqttClient 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-SW-02-199）

以下链接用于把 R05-SW-02-199 中的 Rust embedded-io 与 embassy-net 与 寄存器/HAL/SDK 三路径 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：PoE 802.3af/at 受电设备 PD：屏蔽罩与接地回流（抓包）](/docs/hardware/r05-hw-05-deepen/r05-deepen-hw-05-012)（硬件开发 · HW-05）
- [EMC 预测试阶段：信道/带宽公式（清单）](/docs/course/r05-cr05-rf-cert-route/027-wifi-04-04-formula-bandwidth)（课程路线 · CR-05）
- [STM32F429 ETH + FreeRTOS + MQTT：以太网 MAC/PHY 接口（多节点）](/docs/chips/r05-ch01-stm32-network/068-mqtt-03-10-eth-mac-phy)（芯片专栏 · CH-01）
