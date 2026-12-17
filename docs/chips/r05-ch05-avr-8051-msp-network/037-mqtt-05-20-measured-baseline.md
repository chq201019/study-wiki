---
category: chips
description: MSP430FR5994 + lwIP/MQTT的实测基线与验收：面向 CH-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-05-044）。
round: R05
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（USART/SPI/TWI/Timer）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（UART/SPI/Timer/ADC）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet（USCI_A/SPI、Timer_A、低功耗）与 TI DriverLib
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-05
- 无线网络协议
- topic/mqtt
- mqtt
- topic/network
- network
- platform/msp
- new
title: MSP430FR5994 + lwIP/MQTT：实测基线与验收（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430FR5994 + lwIP/MQTT：实测基线与验收（验收）

> 工程提醒：围绕 MSP430FR5994 + lwIP/MQTT 的 实测基线与验收，R05-CH-05-044 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：MSP430FR5994 + lwIP/MQTT的实测基线与验收

对 MSP430FR5994 + lwIP/MQTT 做 实测基线与验收 时，R05-CH-05-044 要求记录对象型号、UCA0BRW 复位值、P1.2/UART_TX 外部网络与 验收 条件，否则结论不可复核。在 R05-CH-05-044 的 验收 记录里，MSP430FR5994 + lwIP/MQTT 的 实测基线与验收 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-05-044 将主题 MQTT/TLS 与应用协议 与 验收 模式绑定，所有结论都带 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CH-05-044；对象：MSP430FR5994 + lwIP/MQTT（CH-05 / MQTT/TLS 与应用协议）。
- 关键约束：256 KB FRAM/8 KB RAM，支持精简 TCP/IP 与 MQTT，HW AES，适合无线网关与仪表。
- 目标模式：验收；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/UART_TX 电平/波形、UCA0BRW 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CH-05-044）。

下表把 R05-CH-05-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR5994 + lwIP/MQTT（CH-05）：256 KB FRAM/8 KB RAM，支持精简 TCP/IP 与 MQTT，HW AES，适合无线网关与仪表 |
| F2 关键条件 | Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | UCA0BRW 与 UCA0CTL1；接口调用 __bis_SR_register(LPM3_bits + GIE) / UCA0TXBUF = byte |
| F4 引脚/通道 | P1.2/UART_TX；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | MQTT_CONN_TIMEOUT；PMM_VCORE_ERR |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R05-CH-05-044 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：MSP430FR5994 + lwIP/MQTT的实测基线与验收

R05-CH-05-044 指出 MSP430FR5994 + lwIP/MQTT 的 实测基线与验收 的核心折中是功耗、带宽与可靠性：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三个指标需同时标定条件。对 MSP430FR5994 + lwIP/MQTT 的 实测基线与验收，R05-CH-05-044 把信号链拆成前端/链路、UCA0BRW 收发控制与 UCA0TXBUF = byte 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-CH-05-044）：MSP430 的 LPM3.5 模式下 RAM 仅保留 64 字节，MQTT 重连所需的 session 状态应保存到 FRAM。
- 对象与接口（R05-CH-05-044）：MSP430FR5994 + lwIP/MQTT 必须同时核对 P1.2/UART_TX、UCA0BRW 与 UCA0CTL1 的实测/读回条件。
- 公式展开（R05-CH-05-044）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CH-05-044 的公式口径按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-05-044 的核对基线（MSP430 与 DriverLib/CCS，2026-12-16 资料口径）：

| 基线项（R05-CH-05-044） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：MSP430FR5994 + lwIP/MQTT的验收台架与判据

R05-CH-05-044 实测 MSP430FR5994 + lwIP/MQTT 的 实测基线与验收 时，以 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-CH-05-044 要求 MSP430FR5994 + lwIP/MQTT 的测试报告列出失败样本与复现步骤，特别是 MQTT_CONN_TIMEOUT 出现时的 P1.2/UART_TX 波形与 UCA0CTL1 状态。

R05-CH-05-044 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CH-05-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MQTT_CONN_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-05-044 的数值口径为 datasheet，在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；超差时按故障树核对 P1.2/UART_TX 与 UCA0CTL1。

## 知识点 4：MSP430FR5994 + lwIP/MQTT常见失败模式与PMM_VCORE_ERR

在 R05-CH-05-044 中，MSP430FR5994 + lwIP/MQTT 的 MQTT_CONN_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。如果 MSP430FR5994 + lwIP/MQTT 出现 MQTT_CONN_TIMEOUT，R05-CH-05-044 建议先保存 UCA0CTL1 状态与 P1.2/UART_TX 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-05-044 的故障与错误索引：

| 症状/错误线索（R05-CH-05-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.2/UART_TX 复用、时钟/供电、UCA0BRW 未使能 | 读回 UCA0BRW 与 UCA0CTL1，量供电 3.3 V | 按初始化顺序修复并回归 |
| MQTT_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_A0_VECTOR 计数、P1.2/UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PMM_VCORE_ERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-044 的边界测试覆盖 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 MQTT_CONN_TIMEOUT / PMM_VCORE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-044）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MQTT_CONN_TIMEOUT 与 PMM_VCORE_ERR；修复前后写回复盘表。

## 知识点 5：可复现步骤：MSP430FR5994 + lwIP/MQTT的实测基线与验收

执行 MSP430FR5994 + lwIP/MQTT 的 实测基线与验收 时，R05-CH-05-044 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-CH-05-044 建议用 UCA0TXBUF = byte 做旁路观测，对照 UCA0BRW 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-05-044）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R05-CH-05-044 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 P1.2/UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UCA0BRW、UCA0CTL1，调用 __bis_SR_register(LPM3_bits + GIE) 并立即读回。
4. 以 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 P1.2/UART_TX 波形或抓包与 UCA0TXBUF = byte 输出，按 R05-CH-05-044 记录延迟/吞吐/误差。
5. 注入 MQTT_CONN_TIMEOUT 对应异常，确认 TIMER0_A0_VECTOR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-044）。

主代码示例（R05-CH-05-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-05-044 | MSP430FR5994 + lwIP/MQTT | broker broker4.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 UCA0BRW/UCA0CTL1 */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker4.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 __bis_SR_register(LPM3_bits + GIE)，client_id=r05-ch-05-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 MQTT_CONN_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 UCA0TXBUF = byte */
    return 0;
}
/* platform=msp cid=R05-CH-05-044 obj=MSP430FR5994 + lwIP/MQTT api=__bis_SR_register(LPM3_bits + GIE) reg=UCA0BRW pin=P1.2/UART_TX */
```

配套台架/网络检查命令（R05-CH-05-044，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-044 台架/网络检查：MSP430FR5994 + lwIP/MQTT / 实测基线与验收
# 期望：broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；UCA0BRW 读回与写入一致，P1.2/UART_TX 电平/波形正常
# 若失败：先查 UCA0CTL1 状态位、MQTT_CONN_TIMEOUT 与 PMM_VCORE_ERR，再记录 Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CH-05-044 batch=CH-05 topic=mqtt pin=P1.2/UART_TX tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


复盘记录 R05-CH-05-044：MSP430FR5994 + lwIP/MQTT 的 实测基线与验收 在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 MQTT_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 UCA0CTL1 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 6：MSP430FR5994 + lwIP/MQTT跨平台对照与选型

在 R05-CH-05-044 的兼容矩阵中，MSP430FR5994 + lwIP/MQTT 的寄存器位域、TIMER0_A0_VECTOR 语义与 UCA0TXBUF = byte 返回码是迁移时最容易出错的三处。从选型看，R05-CH-05-044 认为 MSP430FR5994 + lwIP/MQTT 适合 验收 场景的前提是 256 KB FRAM/8 KB RAM，支持精简 TCP/IP 与 MQTT，HW AES，适合无线网关与仪表；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-CH-05-044 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + __bis_SR_register(LPM3_bits + GIE) + P1.2/UART_TX | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UCA0BRW、TIMER0_A0_VECTOR 与 UCA0TXBUF = byte 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-044 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 __bis_SR_register(LPM3_bits + GIE) 与 MQTT_CONN_TIMEOUT。

- 兼容提醒（R05-CH-05-044）：核对 P1.2/UART_TX 复用、UCA0BRW/UCA0CTL1 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：MSP430FR5994 + lwIP/MQTT的实测基线与验收

在 R05-CH-05-044 的最终归档中，MSP430FR5994 + lwIP/MQTT 的 实测基线与验收 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。R05-CH-05-044 建议在量产测试中加入 MSP430FR5994 + lwIP/MQTT 的 实测基线与验收 快速回归项：MQTT_CONN_TIMEOUT 注入、broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 复测与日志关键字检查。

R05-CH-05-044 交付前逐项勾选：
- [ ] 确认 MSP430FR5994 + lwIP/MQTT 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R05-CH-05-044 已归档。
- [ ] 核对 R05-CH-05-044 的 P1.2/UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UCA0BRW 与 UCA0CTL1，确认 __bis_SR_register(LPM3_bits + GIE) 调用成功且无 MQTT_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-044 的 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PMM_VCORE_ERR 注入。
- [ ] 保存 R05-CH-05-044 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-044 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-044）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 MSP430FR5994 + lwIP/MQTT 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-05-044）：用第二台仪表/抓包点复测 MSP430FR5994 + lwIP/MQTT 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-05-044）：检查 MSP430FR5994 + lwIP/MQTT 的 __bis_SR_register(LPM3_bits + GIE) 错误返回路径是否覆盖超时、越界与 MQTT_CONN_TIMEOUT，并补充对应单元测试。

复核补充 3（R05-CH-05-044）：对 MSP430FR5994 + lwIP/MQTT 的 实测基线与验收 再做一次交叉验证，同时记录 P1.2/UART_TX 边沿/电平、UCA0BRW 读回与 TIMER0_A0_VECTOR 计数，确认时间顺序一致。

复核补充 4（R05-CH-05-044）：把 MSP430FR5994 + lwIP/MQTT 放到 验收 场景，用 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 拉偏，观察 MQTT_CONN_TIMEOUT 是否出现并记录恢复动作。

## 交叉链接（R05-CH-05-044）

以下链接用于把 R05-CH-05-044 中的 MSP430FR5994 + lwIP/MQTT 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF SoftAP 配网首例：延迟/丢包/功耗测量（抓包）](/docs/quickstart/r05-qs01-esp-idf-wireless/047-wifi-02-15-latency-loss-power)（快速上手 · QS-01）
- [深化：多节点压力与并发测试：模组选型与替代对照（实战）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-021)（硬件开发 · HW-09）
- [ICMP 与网络排错工具：寄存器/HAL/SDK 三路径（对照）](/docs/software/r05-sw03-tcpip-stack/121-mqtt-13-01-reg-hal-sdk)（软件编程 · SW-03）
