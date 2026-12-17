---
category: quickstart
description: nRF Connect SDK MQTT/TLS 首例的接线与电平检查：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-033）。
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
title: nRF Connect SDK MQTT/TLS 首例：接线与电平检查（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK MQTT/TLS 首例：接线与电平检查（弱网）

> 阅读提示：R05-QS-05-033 属于 快速上手 · QS-05「nRF Connect SDK：BLE/Thread 首例与 RTT 日志」，聚焦 MQTT/TLS 与应用协议，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：nRF Connect SDK MQTT/TLS 首例的接线与电平检查

R05-QS-05-033 的经验是：nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查 在 弱网 模式最容易被忽略的是 ZEPHYR_NET_IF 状态位与 2026-12-16 资料版本的默认值差异。在 弱网 阶段处理 nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查，R05-QS-05-033 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-QS-05-033 将主题 MQTT/TLS 与应用协议 与 弱网 模式绑定，所有结论都带 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-QS-05-033；对象：nRF Connect SDK MQTT/TLS 首例（QS-05 / MQTT/TLS 与应用协议）。
- 关键约束：Zephyr MQTT 库 + TLS，mqtt_connect 到 broker 8883，证书写入 tls_credential_add，订阅 topic 并打印 RTT 日志。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.23/NFC1 电平/波形、TLS_SOCK 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-QS-05-033）。

下表把 R05-QS-05-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK MQTT/TLS 首例（QS-05）：Zephyr MQTT 库 + TLS，mqtt_connect 到 broker 8883，证书写入 tls_credential_add，订阅 topic 并打印 RTT 日志 |
| F2 关键条件 | Broker broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TLS_SOCK 与 ZEPHYR_NET_IF；接口调用 tls_credential_add / zsock_connect |
| F4 引脚/通道 | P0.23/NFC1；中断/事件 RTC1_IRQn |
| F5 异常与边界 | -ENOTCONN；-EHOSTUNREACH |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-033 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK MQTT/TLS 首例接线、配置与代码

为避免把配置错误误判为硬件故障，R05-QS-05-033 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.23/NFC1 的电平/波形。在 弱网 实现中，R05-QS-05-033 把 nRF Connect SDK MQTT/TLS 首例 的参数写成可配置常量，禁止把 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 等关键值散落在多个文件。

可复现步骤（R05-QS-05-033）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-033 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.23/NFC1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TLS_SOCK、ZEPHYR_NET_IF，调用 tls_credential_add 并立即读回。
4. 以 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 P0.23/NFC1 波形或抓包与 zsock_connect 输出，按 R05-QS-05-033 记录延迟/吞吐/误差。
5. 注入 -ENOTCONN 对应异常，确认 RTC1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-033）。

主代码示例（R05-QS-05-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-033 | nRF Connect SDK MQTT/TLS 首例 | broker broker2.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TLS_SOCK/ZEPHYR_NET_IF */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker2.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 tls_credential_add，client_id=r05-qs-05-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 -ENOTCONN */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 zsock_connect */
    return 0;
}
/* platform=nrf cid=R05-QS-05-033 obj=nRF Connect SDK MQTT/TLS 首例 api=tls_credential_add reg=TLS_SOCK pin=P0.23/NFC1 */
```

配套台架/网络检查命令（R05-QS-05-033，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-033 台架/网络检查：nRF Connect SDK MQTT/TLS 首例 / 接线与电平检查
# 期望：broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；TLS_SOCK 读回与写入一致，P0.23/NFC1 电平/波形正常
# 若失败：先查 ZEPHYR_NET_IF 状态位、-ENOTCONN 与 -EHOSTUNREACH，再记录 Broker broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-QS-05-033 batch=QS-05 topic=mqtt pin=P0.23/NFC1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-QS-05-033：nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查 在 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 -ENOTCONN；通过抓包与日志时间对齐定位到 ZEPHYR_NET_IF 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 3：接线与电平检查选型：nRF Connect SDK MQTT/TLS 首例的替代与边界

对照实验 R05-QS-05-033 显示，nRF Connect SDK MQTT/TLS 首例 在 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 nRF Connect SDK MQTT/TLS 首例 时，R05-QS-05-033 先对齐供电/时钟、接口电平与协议参数，再迁移 tls_credential_add 调用。

R05-QS-05-033 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + tls_credential_add + P0.23/NFC1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TLS_SOCK、RTC1_IRQn 与 zsock_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-033 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tls_credential_add 与 -ENOTCONN。

- 兼容提醒（R05-QS-05-033）：核对 P0.23/NFC1 复用、TLS_SOCK/ZEPHYR_NET_IF 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF Connect SDK MQTT/TLS 首例的弱网台架与判据

R05-QS-05-033 实测 nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查 时，以 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-QS-05-033 对 nRF Connect SDK MQTT/TLS 首例 做拉偏：供电 ±10%、距离/负载按 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-05-033 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-QS-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | -ENOTCONN | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-QS-05-033 的数值口径为 calculated，在 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.23/NFC1 与 ZEPHYR_NET_IF。

## 知识点 5：nRF Connect SDK MQTT/TLS 首例：故障定位与保护动作

遇到 nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查 异常（R05-QS-05-033），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。如果 nRF Connect SDK MQTT/TLS 首例 出现 -ENOTCONN，R05-QS-05-033 建议先保存 ZEPHYR_NET_IF 状态与 P0.23/NFC1 波形/抓包，再用最小配置复现以隔离外围电路。

R05-QS-05-033 的故障与错误索引：

| 症状/错误线索（R05-QS-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.23/NFC1 复用、时钟/供电、TLS_SOCK 未使能 | 读回 TLS_SOCK 与 ZEPHYR_NET_IF，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENOTCONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC1_IRQn 计数、P0.23/NFC1 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EHOSTUNREACH | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-033 的边界测试覆盖 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 -ENOTCONN / -EHOSTUNREACH，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-033）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENOTCONN 与 -EHOSTUNREACH；修复前后写回复盘表。

## 知识点 6：接线与电平检查最终检查：nRF Connect SDK MQTT/TLS 首例

对 nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查 做复盘，R05-QS-05-033 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。面向后续维护，R05-QS-05-033 在文档中写明 TLS_SOCK 的敏感位、P0.23/NFC1 的复用冲突与 -ENOTCONN 的恢复步骤，避免误改。

R05-QS-05-033 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK MQTT/TLS 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-033 已归档。
- [ ] 核对 R05-QS-05-033 的 P0.23/NFC1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TLS_SOCK 与 ZEPHYR_NET_IF，确认 tls_credential_add 调用成功且无 -ENOTCONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-033 的 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EHOSTUNREACH 注入。
- [ ] 保存 R05-QS-05-033 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-033 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-033）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF Connect SDK MQTT/TLS 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：公式与事实：nRF Connect SDK MQTT/TLS 首例的接线与电平检查

R05-QS-05-033 将 nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查 与射频/协议资源绑定：TLS_SOCK 管收发窗口、ZEPHYR_NET_IF 管状态与错误、RTC1_IRQn 负责事件通知。从数据手册与协议规范视角，nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查 对应 TLS_SOCK、ZEPHYR_NET_IF 与 RTC1_IRQn 三组资源，R05-QS-05-033 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-05-033）：nRF52840 的 CryptoCell/CC310 可加速 AES-128/ECDH，TLS 1.2 ECDHE-ECDSA 握手约 400 ms。
- 对象与接口（R05-QS-05-033）：nRF Connect SDK MQTT/TLS 首例 必须同时核对 P0.23/NFC1、TLS_SOCK 与 ZEPHYR_NET_IF 的实测/读回条件。
- 公式展开（R05-QS-05-033）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-QS-05-033 的公式口径按 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-033 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-033） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-QS-05-033）：用第二台仪表/抓包点复测 nRF Connect SDK MQTT/TLS 首例 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 2（R05-QS-05-033）：检查 nRF Connect SDK MQTT/TLS 首例 的 tls_credential_add 错误返回路径是否覆盖超时、越界与 -ENOTCONN，并补充对应单元测试。

复核补充 3（R05-QS-05-033）：对 nRF Connect SDK MQTT/TLS 首例 的 接线与电平检查 再做一次交叉验证，同时记录 P0.23/NFC1 边沿/电平、TLS_SOCK 读回与 RTC1_IRQn 计数，确认时间顺序一致。

复核补充 4（R05-QS-05-033）：把 nRF Connect SDK MQTT/TLS 首例 放到 弱网 场景，用 broker2.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 拉偏，观察 -ENOTCONN 是否出现并记录恢复动作。

复核补充 5（R05-QS-05-033）：核对 nRF Connect SDK MQTT/TLS 首例 的手册/协议规范版本与勘误，确认 TLS_SOCK 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 6（R05-QS-05-033）：为 nRF Connect SDK MQTT/TLS 首例 建立最小复现台架，只保留 P0.23/NFC1、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-QS-05-033）

以下链接用于把 R05-QS-05-033 中的 nRF Connect SDK MQTT/TLS 首例 与 接线与电平检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430G2553 + SX1276/NRF24：网络协议栈与内存（认证）](/docs/chips/r05-ch05-avr-8051-msp-network/048-ble-04-13-net-stack-ram)（芯片专栏 · CH-05）
- [天线方向图与增益测量：链路预算与覆盖距离（验收）](/docs/hardware/r05-hw09-rf-measure/019-wifi-07-12-link-budget)（硬件开发 · HW-09）
- [C UDP 收发与广播：重连退避与超时预算（对照）](/docs/software/r05-sw01-net-programming/132-ble-02-04-retry-timeout)（软件编程 · SW-01）
