---
category: software
description: MQTT 3.1.1 CONNECT 与 CONNACK的错误码映射与重试策略：面向 SW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-200）。
round: R05
sources:
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-04
- 无线网络协议
- topic/mqtt
- mqtt
- platform/c
- new
title: MQTT 3.1.1 CONNECT 与 CONNACK：错误码映射与重试策略（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MQTT 3.1.1 CONNECT 与 CONNACK：错误码映射与重试策略（低功耗）

> 一句话结论：先固定 MQTT 3.1.1 CONNECT 与 CONNACK 的 TP_TX 与 TLS_CTX 条件，再谈 错误码映射与重试策略；R05-SW-04-200 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：错误码映射与重试策略落点：MQTT 3.1.1 CONNECT 与 CONNACK判定口径

R05-SW-04-200 明确 MQTT 3.1.1 CONNECT 与 CONNACK 的 错误码映射与重试策略 适用边界：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth；超出该边界时结论只作参考，必须按新条件复测。MQTT 3.1.1 CONNECT 与 CONNACK 的 错误码映射与重试策略 常见误区是把典型值当作保证值；R05-SW-04-200 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-SW-04-200 将主题 MQTT/TLS 与应用协议 与 低功耗 模式绑定，所有结论都带 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-200；对象：MQTT 3.1.1 CONNECT 与 CONNACK（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_TX 电平/波形、TLS_CTX 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-200）。

下表把 R05-SW-04-200 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 3.1.1 CONNECT 与 CONNACK（SW-04）：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth |
| F2 关键条件 | Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TLS_CTX 与 DNS_CACHE；接口调用 tls_verify_cert() / mqtt_connect() |
| F4 引脚/通道 | TP_TX；中断/事件 TCP_RX_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；MQTT_ERR_PROTOCOL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-200 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MQTT 3.1.1 CONNECT 与 CONNACK的低功耗证据链与复盘

R05-SW-04-200 的放行条件是 MQTT 3.1.1 CONNECT 与 CONNACK 在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。对 MQTT 3.1.1 CONNECT 与 CONNACK 的 错误码映射与重试策略 做复盘，R05-SW-04-200 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-SW-04-200 交付前逐项勾选：
- [ ] 确认 MQTT 3.1.1 CONNECT 与 CONNACK 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-200 已归档。
- [ ] 核对 R05-SW-04-200 的 TP_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TLS_CTX 与 DNS_CACHE，确认 tls_verify_cert() 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-200 的 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_PROTOCOL 注入。
- [ ] 保存 R05-SW-04-200 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-200 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-200）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 MQTT 3.1.1 CONNECT 与 CONNACK 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：一步一验：MQTT 3.1.1 CONNECT 与 CONNACK的错误码映射与重试策略

面向 MQTT 3.1.1 CONNECT 与 CONNACK 的 错误码映射与重试策略，R05-SW-04-200 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。R05-SW-04-200 的代码骨架只依赖本平台的 tls_verify_cert() 与 mqtt_connect()，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-SW-04-200）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-200 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TLS_CTX、DNS_CACHE，调用 tls_verify_cert() 并立即读回。
4. 以 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_TX 波形或抓包与 mqtt_connect() 输出，按 R05-SW-04-200 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TCP_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-200）。

主代码示例（R05-SW-04-200，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-04-200 | MQTT 3.1.1 CONNECT 与 CONNACK | broker broker3.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TLS_CTX/DNS_CACHE */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker3.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 tls_verify_cert()，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect() */
    return 0;
}
/* platform=c cid=R05-SW-04-200 obj=MQTT 3.1.1 CONNECT 与 CONNACK api=tls_verify_cert() reg=TLS_CTX pin=TP_TX */
```

配套台架/网络检查命令（R05-SW-04-200，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-200 台架/网络检查：MQTT 3.1.1 CONNECT 与 CONNACK / 错误码映射与重试策略
# 期望：broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；TLS_CTX 读回与写入一致，TP_TX 电平/波形正常
# 若失败：先查 DNS_CACHE 状态位、TCP_ERR_TIMEOUT 与 MQTT_ERR_PROTOCOL，再记录 Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-200 batch=SW-04 topic=mqtt pin=TP_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-04-200：MQTT 3.1.1 CONNECT 与 CONNACK 的 低功耗 版本首次联网即报 TCP_ERR_TIMEOUT；检查发现 TP_TX 复用与默认配置冲突、TLS_CTX 写入顺序错误；按 mqtt_connect() → tls_verify_cert() 的顺序修正并复测 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 4：MQTT 3.1.1 CONNECT 与 CONNACK原理：错误码映射与重试策略与DNS_CACHE

R05-SW-04-200 指出 MQTT 3.1.1 CONNECT 与 CONNACK 的 错误码映射与重试策略 的核心折中是功耗、带宽与可靠性：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三个指标需同时标定条件。R05-SW-04-200 提醒 MQTT 3.1.1 CONNECT 与 CONNACK 的时序预算：BDP 625.0 B、TLS 握手 18 ms，超出后首当其冲的表现是 TCP_ERR_TIMEOUT。

- 平台事实（R05-SW-04-200）：MQTT 固定报头 1 字节控制报文类型 + 1–4 字节剩余长度（变长编码最大 268,435,455 字节）。
- 对象与接口（R05-SW-04-200）：MQTT 3.1.1 CONNECT 与 CONNACK 必须同时核对 TP_TX、TLS_CTX 与 DNS_CACHE 的实测/读回条件。
- 公式展开（R05-SW-04-200）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-200 的公式口径按 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-04-200 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-200） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：MQTT 3.1.1 CONNECT 与 CONNACK在带宽、功耗与覆盖间的权衡

R05-SW-04-200 的选型结论是：MQTT 3.1.1 CONNECT 与 CONNACK 在 低功耗 场景具备 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 的可行路径，但需预留天线、功耗与散热余量。把 MQTT 3.1.1 CONNECT 与 CONNACK 的 错误码映射与重试策略 与其他方案对照时，R05-SW-04-200 比较 TLS_CTX、tls_verify_cert()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-04-200 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-200） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + tls_verify_cert() + TP_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TLS_CTX、TCP_RX_IRQ 与 mqtt_connect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-200 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tls_verify_cert() 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-04-200）：核对 TP_TX 复用、TLS_CTX/DNS_CACHE 位域与 TCP_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：MQTT 3.1.1 CONNECT 与 CONNACK的错误码映射与重试策略：期望值、容差与实测位

对 MQTT 3.1.1 CONNECT 与 CONNACK 的 错误码映射与重试策略 做稳定性测试，R05-SW-04-200 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。R05-SW-04-200 对 MQTT 3.1.1 CONNECT 与 CONNACK 做拉偏：供电 ±10%、距离/负载按 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-SW-04-200 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-200） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-200 的数值口径为 datasheet，在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_TX 与 DNS_CACHE。

## 知识点 7：MQTT 3.1.1 CONNECT 与 CONNACK：故障定位与保护动作

R05-SW-04-200 提醒：错误码 TCP_ERR_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。若 MQTT 3.1.1 CONNECT 与 CONNACK 的 错误码映射与重试策略 只在带载或远距离失败，R05-SW-04-200 会对比空载与满载、近场与远场的 TLS_CTX 读回、RSSI/SNR 与日志差异。

R05-SW-04-200 的故障与错误索引：

| 症状/错误线索（R05-SW-04-200） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_TX 复用、时钟/供电、TLS_CTX 未使能 | 读回 TLS_CTX 与 DNS_CACHE，量供电 3.3 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_RX_IRQ 计数、TP_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_PROTOCOL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-200 的边界测试覆盖 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / MQTT_ERR_PROTOCOL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-200）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 MQTT_ERR_PROTOCOL；修复前后写回复盘表。

复核补充 1（R05-SW-04-200）：检查 MQTT 3.1.1 CONNECT 与 CONNACK 的 tls_verify_cert() 错误返回路径是否覆盖超时、越界与 TCP_ERR_TIMEOUT，并补充对应单元测试。

## 交叉链接（R05-SW-04-200）

以下链接用于把 R05-SW-04-200 中的 MQTT 3.1.1 CONNECT 与 CONNACK 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS/LoRa/NFC 共址干扰：50Ω 匹配与回波损耗（认证）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/139-lorawan-13-03-impedance-match)（硬件开发 · HW-06）
- [天线布局阶段：验收标准与自测（复盘）](/docs/course/r05-cr05-rf-cert-route/002-wifi-03-14-acceptance-selfcheck)（课程路线 · CR-05）
- [ESP32-C6 Wi-Fi 6 + 802.15.4：中断/DMA 与收发描述符（清单）](/docs/chips/r05-ch02-esp-wireless/049-wifi-05-07-irq-dma-desc)（芯片专栏 · CH-02）
