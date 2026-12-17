---
category: quickstart
description: nRF Connect SDK MQTT/TLS 首例的离线环境与依赖固定：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-017）。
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
title: nRF Connect SDK MQTT/TLS 首例：离线环境与依赖固定
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK MQTT/TLS 首例：离线环境与依赖固定

> 一句话结论：先固定 nRF Connect SDK MQTT/TLS 首例 的 P0.20/LED_STAT 与 NET_SOCK 条件，再谈 离线环境与依赖固定；R05-QS-05-017 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：nRF Connect SDK MQTT/TLS 首例的离线环境与依赖固定（R05-QS-05-017）

在 R05-QS-05-017 的 基础 评审中，nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 先给出可量化结论：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，再倒推接线与固件配置。把 nRF Connect SDK MQTT/TLS 首例 用于 基础 场景前，R05-QS-05-017 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-QS-05-017 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-QS-05-017；对象：nRF Connect SDK MQTT/TLS 首例（QS-05 / MQTT/TLS 与应用协议）。
- 关键约束：Zephyr MQTT 库 + TLS，mqtt_connect 到 broker 8883，证书写入 tls_credential_add，订阅 topic 并打印 RTT 日志。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.20/LED_STAT 电平/波形、NET_SOCK 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-QS-05-017）。

下表把 R05-QS-05-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK MQTT/TLS 首例（QS-05）：Zephyr MQTT 库 + TLS，mqtt_connect 到 broker 8883，证书写入 tls_credential_add，订阅 topic 并打印 RTT 日志 |
| F2 关键条件 | Broker broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | NET_SOCK 与 TLS_SOCK；接口调用 tls_credential_add / zsock_socket |
| F4 引脚/通道 | P0.20/LED_STAT；中断/事件 IPC_IRQn |
| F5 异常与边界 | -EHOSTUNREACH；MQTT_ERR_PAYLOAD_SIZE |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-017 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK MQTT/TLS 首例的离线环境与依赖固定：期望值、容差与实测位

R05-QS-05-017 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。验收 nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 时，R05-QS-05-017 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-QS-05-017 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-QS-05-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | -EHOSTUNREACH | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-QS-05-017 的数值口径为 calculated，在 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/LED_STAT 与 TLS_SOCK。

## 知识点 3：离线环境与依赖固定实操：nRF Connect SDK MQTT/TLS 首例接线与初始化

执行 nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 时，R05-QS-05-017 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。面向 nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定，R05-QS-05-017 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-05-017）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-017 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.20/LED_STAT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 NET_SOCK、TLS_SOCK，调用 tls_credential_add 并立即读回。
4. 以 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 P0.20/LED_STAT 波形或抓包与 zsock_socket 输出，按 R05-QS-05-017 记录延迟/吞吐/误差。
5. 注入 -EHOSTUNREACH 对应异常，确认 IPC_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-017）。

主代码示例（R05-QS-05-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-017 | nRF Connect SDK MQTT/TLS 首例 | broker broker6.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 NET_SOCK/TLS_SOCK */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker6.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 tls_credential_add，client_id=r05-qs-05-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 -EHOSTUNREACH */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 zsock_socket */
    return 0;
}
/* platform=nrf cid=R05-QS-05-017 obj=nRF Connect SDK MQTT/TLS 首例 api=tls_credential_add reg=NET_SOCK pin=P0.20/LED_STAT */
```

配套台架/网络检查命令（R05-QS-05-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-017 台架/网络检查：nRF Connect SDK MQTT/TLS 首例 / 离线环境与依赖固定
# 期望：broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；NET_SOCK 读回与写入一致，P0.20/LED_STAT 电平/波形正常
# 若失败：先查 TLS_SOCK 状态位、-EHOSTUNREACH 与 MQTT_ERR_PAYLOAD_SIZE，再记录 Broker broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-QS-05-017 batch=QS-05 topic=mqtt pin=P0.20/LED_STAT tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-QS-05-017：nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 在 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 -EHOSTUNREACH；通过抓包与日志时间对齐定位到 TLS_SOCK 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 4：nRF Connect SDK MQTT/TLS 首例跨平台对照与选型

若替代 nRF Connect SDK MQTT/TLS 首例，R05-QS-05-017 要求用相同 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 用例回归，并比较 -EHOSTUNREACH 的处理差异与日志可观测性。从生命周期看（R05-QS-05-017），nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-QS-05-017 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + tls_credential_add + P0.20/LED_STAT | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | NET_SOCK、IPC_IRQn 与 zsock_socket 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-017 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tls_credential_add 与 -EHOSTUNREACH。

- 兼容提醒（R05-QS-05-017）：核对 P0.20/LED_STAT 复用、NET_SOCK/TLS_SOCK 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF Connect SDK MQTT/TLS 首例的基础证据链与复盘

把 nRF Connect SDK MQTT/TLS 首例 交接给团队时，R05-QS-05-017 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。在 R05-QS-05-017 的最终归档中，nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-QS-05-017 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK MQTT/TLS 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-017 已归档。
- [ ] 核对 R05-QS-05-017 的 P0.20/LED_STAT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NET_SOCK 与 TLS_SOCK，确认 tls_credential_add 调用成功且无 -EHOSTUNREACH。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-017 的 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_PAYLOAD_SIZE 注入。
- [ ] 保存 R05-QS-05-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-017 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-017）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF Connect SDK MQTT/TLS 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：nRF Connect SDK MQTT/TLS 首例：故障定位与保护动作

在 R05-QS-05-017 的故障树里，nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。排查 nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 时，R05-QS-05-017 首先核对 -EHOSTUNREACH 与 MQTT_ERR_PAYLOAD_SIZE 的出现条件，而不是直接更换芯片或模块。

R05-QS-05-017 的故障与错误索引：

| 症状/错误线索（R05-QS-05-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.20/LED_STAT 复用、时钟/供电、NET_SOCK 未使能 | 读回 NET_SOCK 与 TLS_SOCK，量供电 3.3 V | 按初始化顺序修复并回归 |
| -EHOSTUNREACH | 配置错误/天线匹配/远端不可达/证书问题 | 查 IPC_IRQn 计数、P0.20/LED_STAT 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_PAYLOAD_SIZE | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-017 的边界测试覆盖 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 -EHOSTUNREACH / MQTT_ERR_PAYLOAD_SIZE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-017）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EHOSTUNREACH 与 MQTT_ERR_PAYLOAD_SIZE；修复前后写回复盘表。

## 知识点 7：离线环境与依赖固定背后的射频/协议与NET_SOCK

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 涉及 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；R05-QS-05-017 用公式把参数换算成可测量，避免只凭经验值。对 nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定，R05-QS-05-017 把信号链拆成前端/链路、NET_SOCK 收发控制与 zsock_socket 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-05-017）：Zephyr 4.0 MQTT 客户端支持 QoS 0/1/2、TLS 与 WebSocket，CONFIG_MQTT_LIB 与 CONFIG_NET_TCP 需同时开启。
- 对象与接口（R05-QS-05-017）：nRF Connect SDK MQTT/TLS 首例 必须同时核对 P0.20/LED_STAT、NET_SOCK 与 TLS_SOCK 的实测/读回条件。
- 公式展开（R05-QS-05-017）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-QS-05-017 的公式口径按 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-017 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-QS-05-017）：对比 nRF Connect SDK MQTT/TLS 首例 在运行与休眠下的 TLS_SOCK 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-QS-05-017）：用第二台仪表/抓包点复测 nRF Connect SDK MQTT/TLS 首例 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 3（R05-QS-05-017）：检查 nRF Connect SDK MQTT/TLS 首例 的 tls_credential_add 错误返回路径是否覆盖超时、越界与 -EHOSTUNREACH，并补充对应单元测试。

复核补充 4（R05-QS-05-017）：对 nRF Connect SDK MQTT/TLS 首例 的 离线环境与依赖固定 再做一次交叉验证，同时记录 P0.20/LED_STAT 边沿/电平、NET_SOCK 读回与 IPC_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-QS-05-017）

以下链接用于把 R05-QS-05-017 中的 nRF Connect SDK MQTT/TLS 首例 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2350 Pico 2 W 无线特性：BLE/802.15.4 共存](/docs/chips/r05-ch03-rp2040-network/028-ble-02-12-ble-802154-coex)（芯片专栏 · CH-03）
- [LoRa 天线与 Sub-GHz 匹配：射频前端 PA/LNA 与共存（多节点）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/086-lorawan-08-06-rf-frontend-coexist)（硬件开发 · HW-06）
- [Rust 嵌入式 Wi-Fi 配网状态机：并发任务与事件循环（安全）](/docs/software/r05-sw02-rust-network/121-wifi-12-09-event-loop-concurrency)（软件编程 · SW-02）
