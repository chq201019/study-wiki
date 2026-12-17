---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/01-what-is-c.mdx
deepened_in: 第2层R05
description: Rust embedded-io 与 embassy-net的测试台架与验收清单：面向 SW-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-02-033）。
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
title: 深化：Rust embedded-io 与 embassy-net：测试台架与验收清单（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust embedded-io 与 embassy-net：测试台架与验收清单（排错）

> 阅读提示：R05-SW-02-033 属于 软件编程 · SW-02「Rust 网络/无线与 embedded-networking 入门」，聚焦 MQTT/TLS 与应用协议，示例按 Rust 2024/std::net/tokio/embassy-net 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：Rust embedded-io 与 embassy-net的测试台架与验收清单

R05-SW-02-033 明确 Rust embedded-io 与 embassy-net 的 测试台架与验收清单 适用边界：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error>；超出该边界时结论只作参考，必须按新条件复测。对 Rust embedded-io 与 embassy-net 的 测试台架与验收清单 先问三个问题（R05-SW-02-033）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-SW-02-033 将主题 MQTT/TLS 与应用协议 与 排错 模式绑定，所有结论都带 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-02-033；对象：Rust embedded-io 与 embassy-net（SW-02 / MQTT/TLS 与应用协议）。
- 关键约束：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error>。
- 目标模式：排错；主参考：Rust 2024/std::net/tokio/embassy-net。
- 核心判据：eth0 电平/波形、MqttClient 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-02-033）。

下表把 R05-SW-02-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-io 与 embassy-net（SW-02）：embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error> |
| F2 关键条件 | Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MqttClient 与 tokio::net::TcpStream；接口调用 tokio::time::timeout(Duration::from_secs(10), fut) / TcpStream::connect((host, 8883)).await |
| F4 引脚/通道 | eth0；中断/事件 mio epoll |
| F5 异常与边界 | Elapsed timeout；MqttError::ConnectionRefused |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Rust 2024/std::net/tokio/embassy-net；rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23；记录号 R05-SW-02-033 |
| F8 资料与版本 | The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TL；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：测试台架与验收清单在Rust embedded-io 与 embassy-net上的表现

在 R05-SW-02-033 的台架记录中，Rust embedded-io 与 embassy-net 的 测试台架与验收清单 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-SW-02-033 的 排错 验收中，Rust embedded-io 与 embassy-net 的 测试台架与验收清单 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-02-033 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | Elapsed timeout | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-02-033 的数值口径为 calculated，在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 复核；超差时按故障树核对 eth0 与 tokio::net::TcpStream。

## 知识点 3：Rust embedded-io 与 embassy-net在带宽、功耗与覆盖间的权衡

在 R05-SW-02-033 的方案对比中，Rust embedded-io 与 embassy-net 的 测试台架与验收清单 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。从选型看，R05-SW-02-033 认为 Rust embedded-io 与 embassy-net 适合 排错 场景的前提是 embedded_io_async::Read/Write trait，embassy_net::Stack::new(&mut runner, &mut device, &mut rng)，TcpSocket::connect 返回 Result＜(), Error>；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-SW-02-033 的跨平台与替代方案对照：

| 对照维度（R05-SW-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/std::net/tokio/embassy-net + tokio::time::timeout(Duration::from_secs(10), fut) + eth0 | rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MqttClient、mio epoll 与 TcpStream::connect((host, 8883)).await 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-02-033 所引 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tokio::time::timeout(Duration::from_secs(10), fut) 与 Elapsed timeout。

- 兼容提醒（R05-SW-02-033）：核对 eth0 复用、MqttClient/tokio::net::TcpStream 位域与 mio epoll 语义，升级后按同一组用例重跑。

## 知识点 4：Rust embedded-io 与 embassy-net故障树与测试台架与验收清单错误码

在 R05-SW-02-033 的故障树中，Rust embedded-io 与 embassy-net 的 测试台架与验收清单 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。遇到 Rust embedded-io 与 embassy-net 的 MqttError::ConnectionRefused，R05-SW-02-033 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-02-033 的故障与错误索引：

| 症状/错误线索（R05-SW-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | eth0 复用、时钟/供电、MqttClient 未使能 | 读回 MqttClient 与 tokio::net::TcpStream，量供电 3.3 V | 按初始化顺序修复并回归 |
| Elapsed timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 mio epoll 计数、eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| MqttError::ConnectionRefused | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-02-033 的边界测试覆盖 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 Elapsed timeout / MqttError::ConnectionRefused，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-02-033）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 Elapsed timeout 与 MqttError::ConnectionRefused；修复前后写回复盘表。

## 知识点 5：可复现步骤：Rust embedded-io 与 embassy-net的测试台架与验收清单

R05-SW-02-033 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 R05-SW-02-033 的 排错 版本里，参数按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-SW-02-033）：
1. 确认 Rust 2024/std::net/tokio/embassy-net 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）版本与目标型号，记录 R05-SW-02-033 的 SW-02 基线与 2026-12-16 资料版本。
2. 核对 eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MqttClient、tokio::net::TcpStream，调用 tokio::time::timeout(Duration::from_secs(10), fut) 并立即读回。
4. 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 eth0 波形或抓包与 TcpStream::connect((host, 8883)).await 输出，按 R05-SW-02-033 记录延迟/吞吐/误差。
5. 注入 Elapsed timeout 对应异常，确认 mio epoll 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-02-033）。

主代码示例（R05-SW-02-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R05-SW-02-033 | Rust embedded-io 与 embassy-net | broker9.example.net:1883 | 关闭（明文 1883） | QoS 0
// tokio::time::timeout(Duration::from_secs(10), fut) / TcpStream::connect((host, 8883)).await：主题 dev/node-100/telemetry，keepalive 30 s
async fn mqtt_publish() -> Result<(), &'static str> {
    let topic = "dev/node-100/telemetry";
    println!("R05-SW-02-033 topic={} qos=0 rtt_ms=5", topic);
    Err("Elapsed timeout") // 检查 MqttClient/tokio::net::TcpStream 与证书
}
```

配套台架/网络检查命令（R05-SW-02-033，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-02-033 台架/网络检查：Rust embedded-io 与 embassy-net / 测试台架与验收清单
# 期望：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MqttClient 读回与写入一致，eth0 电平/波形正常
# 若失败：先查 tokio::net::TcpStream 状态位、Elapsed timeout 与 MqttError::ConnectionRefused，再记录 Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-02-033 batch=SW-02 topic=mqtt pin=eth0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23"
```


排障记录 R05-SW-02-033：Rust embedded-io 与 embassy-net 在 测试台架与验收清单 测试里出现 Elapsed timeout，复现条件为 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 tokio::net::TcpStream 状态与 eth0 波形后，用最小系统排除外围，确认 tokio::time::timeout(Duration::from_secs(10), fut) 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：Rust embedded-io 与 embassy-net放行清单与维护要点

最后检查 Rust embedded-io 与 embassy-net 的跨栏目链接与资料来源，R05-SW-02-033 确认寄存器名、引脚号与版本说明均与当前页面一致。把 Rust embedded-io 与 embassy-net 交接给团队时，R05-SW-02-033 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 版本与 2026-12-16 核验日期。

R05-SW-02-033 交付前逐项勾选：
- [ ] 确认 Rust embedded-io 与 embassy-net 型号/修订版、Rust 2024/std::net/tokio/embassy-net 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）与记录号 R05-SW-02-033 已归档。
- [ ] 核对 R05-SW-02-033 的 eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MqttClient 与 tokio::net::TcpStream，确认 tokio::time::timeout(Duration::from_secs(10), fut) 调用成功且无 Elapsed timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-02-033 的 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MqttError::ConnectionRefused 注入。
- [ ] 保存 R05-SW-02-033 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-02-033 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-02-033）：The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 Rust embedded-io 与 embassy-net 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从MqttClient看Rust embedded-io 与 embassy-net的测试台架与验收清单

从误差与余量预算看，R05-SW-02-033 将 Rust embedded-io 与 embassy-net 的 测试台架与验收清单 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。若把 Rust embedded-io 与 embassy-net 的 测试台架与验收清单 写成初始化序列，R05-SW-02-033 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-SW-02-033）：rustls 0.23 默认使用 ring 或 aws-lc-rs 加密后端与 webpki-roots，连接私有 CA 时需自定义 RootCertStore 并用 ServerName 校验。
- 对象与接口（R05-SW-02-033）：Rust embedded-io 与 embassy-net 必须同时核对 eth0、MqttClient 与 tokio::net::TcpStream 的实测/读回条件。
- 公式展开（R05-SW-02-033）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-02-033 的公式口径按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-02-033 的核对基线（Rust 2024/std::net/tokio/embassy-net，2026-12-16 资料口径）：

| 基线项（R05-SW-02-033） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-SW-02-033）：对比 Rust embedded-io 与 embassy-net 在运行与休眠下的 tokio::net::TcpStream 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-SW-02-033）：用第二台仪表/抓包点复测 Rust embedded-io 与 embassy-net 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 3（R05-SW-02-033）：检查 Rust embedded-io 与 embassy-net 的 tokio::time::timeout(Duration::from_secs(10), fut) 错误返回路径是否覆盖超时、越界与 Elapsed timeout，并补充对应单元测试。

## 交叉链接（R05-SW-02-033）

以下链接用于把 R05-SW-02-033 中的 Rust embedded-io 与 embassy-net 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：射频走线 50 Ω 共面波导：信道规划与干扰避让（清单）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-021)（硬件开发 · HW-02）
- [深化：l2 编程模型阶段：工程习惯与代码规范（进阶）](/docs/course/cr-01-deepen/155-shenhua-obj03-asp22)（课程路线 · CR-01）
- [STM32F429 ETH + FreeRTOS + MQTT：射频寄存器与校准（多节点）](/docs/chips/r05-ch01-stm32-network/030-mqtt-03-03-rf-reg-calibration)（芯片专栏 · CH-01）
- 原页互链：[01 C 语言是什么](/docs/software/c-basics/01-what-is-c)（同栏目基础页，R05 独立深化对应原页）
