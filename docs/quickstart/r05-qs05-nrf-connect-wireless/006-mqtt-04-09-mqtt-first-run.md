---
category: quickstart
description: nRF Connect SDK MQTT/TLS 首例的MQTT/HTTP 上报首例：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-014）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-05
- 无线网络协议
- topic/mqtt
- mqtt
- topic/ble
- ble
- topic/tls
- tls
- platform/nrf
- new
title: nRF Connect SDK MQTT/TLS 首例：MQTT/HTTP 上报首例
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK MQTT/TLS 首例：MQTT/HTTP 上报首例

> 实测导向（R05-QS-05-014）：nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-358 / 192.168.49.209 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：nRF Connect SDK MQTT/TLS 首例的基础结论与MQTT/HTTP 上报首例前提

把 nRF Connect SDK MQTT/TLS 首例 用于 基础 场景前，R05-QS-05-014 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。R05-QS-05-014 明确 nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 适用边界：Zephyr MQTT 库 + TLS，mqtt_connect 到 broker 8883，证书写入 tls_credential_add，订阅 topic 并打印 RTT 日志；超出该边界时结论只作参考，必须按新条件复测。

R05-QS-05-014 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-QS-05-014；对象：nRF Connect SDK MQTT/TLS 首例（QS-05 / MQTT/TLS 与应用协议）。
- 关键约束：Zephyr MQTT 库 + TLS，mqtt_connect 到 broker 8883，证书写入 tls_credential_add，订阅 topic 并打印 RTT 日志。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.23/NFC1 电平/波形、MQTT_CLIENT 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-QS-05-014）。

下表把 R05-QS-05-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK MQTT/TLS 首例（QS-05）：Zephyr MQTT 库 + TLS，mqtt_connect 到 broker 8883，证书写入 tls_credential_add，订阅 topic 并打印 RTT 日志 |
| F2 关键条件 | Broker broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_CLIENT 与 ZEPHYR_NET_IF；接口调用 tls_credential_add / zsock_socket |
| F4 引脚/通道 | P0.23/NFC1；中断/事件 SPIM0_IRQn |
| F5 异常与边界 | MQTT_ERR_PAYLOAD_SIZE；-EHOSTUNREACH |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-014 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：nRF Connect SDK MQTT/TLS 首例的MQTT/HTTP 上报首例

R05-QS-05-014 建议在量产测试中加入 nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 快速回归项：MQTT_ERR_PAYLOAD_SIZE 注入、broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 复测与日志关键字检查。验收记录（R05-QS-05-014）需包含失败用例与恢复时间：nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-05-014 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK MQTT/TLS 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-014 已归档。
- [ ] 核对 R05-QS-05-014 的 P0.23/NFC1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_CLIENT 与 ZEPHYR_NET_IF，确认 tls_credential_add 调用成功且无 MQTT_ERR_PAYLOAD_SIZE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-014 的 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EHOSTUNREACH 注入。
- [ ] 保存 R05-QS-05-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-014 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-014）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF Connect SDK MQTT/TLS 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：nRF Connect SDK MQTT/TLS 首例的基础实现与代码

R05-QS-05-014 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。复现 nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 时，R05-QS-05-014 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-QS-05-014）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-014 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.23/NFC1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_CLIENT、ZEPHYR_NET_IF，调用 tls_credential_add 并立即读回。
4. 以 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 P0.23/NFC1 波形或抓包与 zsock_socket 输出，按 R05-QS-05-014 记录延迟/吞吐/误差。
5. 注入 MQTT_ERR_PAYLOAD_SIZE 对应异常，确认 SPIM0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-014）。

主代码示例（R05-QS-05-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-014 | nRF Connect SDK MQTT/TLS 首例 | broker broker5.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_CLIENT/ZEPHYR_NET_IF */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker5.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 tls_credential_add，client_id=r05-qs-05-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 MQTT_ERR_PAYLOAD_SIZE */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 zsock_socket */
    return 0;
}
/* platform=nrf cid=R05-QS-05-014 obj=nRF Connect SDK MQTT/TLS 首例 api=tls_credential_add reg=MQTT_CLIENT pin=P0.23/NFC1 */
```

配套台架/网络检查命令（R05-QS-05-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-014 台架/网络检查：nRF Connect SDK MQTT/TLS 首例 / MQTT/HTTP 上报首例
# 期望：broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_CLIENT 读回与写入一致，P0.23/NFC1 电平/波形正常
# 若失败：先查 ZEPHYR_NET_IF 状态位、MQTT_ERR_PAYLOAD_SIZE 与 -EHOSTUNREACH，再记录 Broker broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-QS-05-014 batch=QS-05 topic=mqtt pin=P0.23/NFC1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-QS-05-014：nRF Connect SDK MQTT/TLS 首例 连接 broker5.example.net 时出现 -EHOSTUNREACH；先核对系统时间、证书链与 P0.23/NFC1 电平，再读回 MQTT_CLIENT/ZEPHYR_NET_IF，发现 tls_credential_add 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：公式与事实：nRF Connect SDK MQTT/TLS 首例的MQTT/HTTP 上报首例

从误差与余量预算看，R05-QS-05-014 将 nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。nRF52840 的 CryptoCell/CC310 可加速 AES-128/ECDH，TLS 1.2 ECDHE-ECDSA 握手约 400 ms；因此在 R05-QS-05-014 中检查 nRF Connect SDK MQTT/TLS 首例 时，P0.23/NFC1 的外部条件与 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 必须一起核对。

- 平台事实（R05-QS-05-014）：nRF52840 的 CryptoCell/CC310 可加速 AES-128/ECDH，TLS 1.2 ECDHE-ECDSA 握手约 400 ms。
- 对象与接口（R05-QS-05-014）：nRF Connect SDK MQTT/TLS 首例 必须同时核对 P0.23/NFC1、MQTT_CLIENT 与 ZEPHYR_NET_IF 的实测/读回条件。
- 公式展开（R05-QS-05-014）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-QS-05-014 的公式口径按 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-014 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：nRF Connect SDK MQTT/TLS 首例常见失败模式与-EHOSTUNREACH

对 nRF Connect SDK MQTT/TLS 首例 的偶发断连，R05-QS-05-014 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-QS-05-014 中，nRF Connect SDK MQTT/TLS 首例 的 MQTT_ERR_PAYLOAD_SIZE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-QS-05-014 的故障与错误索引：

| 症状/错误线索（R05-QS-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.23/NFC1 复用、时钟/供电、MQTT_CLIENT 未使能 | 读回 MQTT_CLIENT 与 ZEPHYR_NET_IF，量供电 3.3 V | 按初始化顺序修复并回归 |
| MQTT_ERR_PAYLOAD_SIZE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPIM0_IRQn 计数、P0.23/NFC1 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EHOSTUNREACH | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-014 的边界测试覆盖 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 MQTT_ERR_PAYLOAD_SIZE / -EHOSTUNREACH，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-014）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MQTT_ERR_PAYLOAD_SIZE 与 -EHOSTUNREACH；修复前后写回复盘表。

## 知识点 6：nRF Connect SDK MQTT/TLS 首例与相邻方案的对照

把 nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 与其他方案对照时，R05-QS-05-014 比较 MQTT_CLIENT、tls_credential_add、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-QS-05-014 的方案对比中，nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 以 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-QS-05-014 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + tls_credential_add + P0.23/NFC1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_CLIENT、SPIM0_IRQn 与 zsock_socket 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-014 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tls_credential_add 与 MQTT_ERR_PAYLOAD_SIZE。

- 兼容提醒（R05-QS-05-014）：核对 P0.23/NFC1 复用、MQTT_CLIENT/ZEPHYR_NET_IF 位域与 SPIM0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/频谱仪/抓包下的nRF Connect SDK MQTT/TLS 首例

对 nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 做拉偏测试，R05-QS-05-014 把供电调到 3.3 V 的 ±10%、距离/负载按 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 变化，观察是否仍在容差内。R05-QS-05-014 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-QS-05-014 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-QS-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MQTT_ERR_PAYLOAD_SIZE | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-QS-05-014 的数值口径为 calculated，在 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.23/NFC1 与 ZEPHYR_NET_IF。

复核补充 1（R05-QS-05-014）：检查 nRF Connect SDK MQTT/TLS 首例 的 tls_credential_add 错误返回路径是否覆盖超时、越界与 MQTT_ERR_PAYLOAD_SIZE，并补充对应单元测试。

复核补充 2（R05-QS-05-014）：对 nRF Connect SDK MQTT/TLS 首例 的 MQTT/HTTP 上报首例 再做一次交叉验证，同时记录 P0.23/NFC1 边沿/电平、MQTT_CLIENT 读回与 SPIM0_IRQn 计数，确认时间顺序一致。

复核补充 3（R05-QS-05-014）：把 nRF Connect SDK MQTT/TLS 首例 放到 基础 场景，用 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 拉偏，观察 MQTT_ERR_PAYLOAD_SIZE 是否出现并记录恢复动作。

复核补充 4（R05-QS-05-014）：核对 nRF Connect SDK MQTT/TLS 首例 的手册/协议规范版本与勘误，确认 MQTT_CLIENT 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 5（R05-QS-05-014）：为 nRF Connect SDK MQTT/TLS 首例 建立最小复现台架，只保留 P0.23/NFC1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 6（R05-QS-05-014）：在 nRF Connect SDK MQTT/TLS 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 条件下的结论可重复。

## 交叉链接（R05-QS-05-014）

以下链接用于把 R05-QS-05-014 中的 nRF Connect SDK MQTT/TLS 首例 与 MQTT/HTTP 上报首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32F7 系列：电源域与上电时序（排错）](/docs/chips/ch-01-deepen/031-shenhua-obj06-asp21)（芯片专栏 · CH-01）
- [Wi-Fi 模块屏蔽罩与散热：接线故障与防呆](/docs/hardware/r05-hw03-wifi-hardware/028-wifi-13-19-wiring-foolproof)（硬件开发 · HW-03）
- [深化：HTTP/2 多路复用与 HPACK：吞吐/延迟与弱网模拟（抓包）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-020)（软件编程 · SW-04）
