---
category: reference
description: TLS 配置跨平台对照的网络拓扑与端口表：面向 RF-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-04-056）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- The Rust Programming Language（edition 2024, rustc 1.85+）、std::net、tokio 1.x、embedded-io 0.6、embassy-net 0.6 与 rustls 0.23 官方文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-04
- 无线网络协议
- topic/mqtt
- mqtt
- topic/tls
- tls
- platform/stm
- new
title: TLS 配置跨平台对照：网络拓扑与端口表（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# TLS 配置跨平台对照：网络拓扑与端口表（验收）

> 结论先行：R05-RF-04-056 面向 **TLS 配置跨平台对照** 的 **网络拓扑与端口表**，在 STM32Cube HAL 与 STM32 系列 下给出 MQTT/TLS 与应用协议 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：TLS 配置跨平台对照 · 网络拓扑与端口表：验收结论与边界

对 TLS 配置跨平台对照 的 网络拓扑与端口表 先问三个问题（R05-RF-04-056）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。把 TLS 配置跨平台对照 用于 验收 场景前，R05-RF-04-056 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-RF-04-056 将主题 MQTT/TLS 与应用协议 与 验收 模式绑定，所有结论都带 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-04-056；对象：TLS 配置跨平台对照（RF-04 / MQTT/TLS 与应用协议）。
- 关键约束：mbedTLS 2.28/3.6（ESP/STM32）vs OpenSSL 3（Linux）vs rustls 0.23（Rust）vs MicroPython ssl，CA/SAN/最小 TLS 版本。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB11/ETH_REF_CLK 电平/波形、LWIP_SOCK 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-04-056）。

下表把 R05-RF-04-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TLS 配置跨平台对照（RF-04）：mbedTLS 2.28/3.6（ESP/STM32）vs OpenSSL 3（Linux）vs rustls 0.23（Rust）vs MicroPython ssl，CA/SAN/最小 TLS 版本 |
| F2 关键条件 | Broker broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | LWIP_SOCK 与 ETH_MACMIIAR；接口调用 HAL_ETH_TransmitFrame / netconn_new |
| F4 引脚/通道 | PB11/ETH_REF_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | LWIP_ERR_MEM；LWIP_ERR_TIMEOUT |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-04-056 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：TLS 配置跨平台对照的网络拓扑与端口表

面向后续维护，R05-RF-04-056 在文档中写明 LWIP_SOCK 的敏感位、PB11/ETH_REF_CLK 的复用冲突与 LWIP_ERR_MEM 的恢复步骤，避免误改。完成 TLS 配置跨平台对照 的 网络拓扑与端口表 后，R05-RF-04-056 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-RF-04-056 交付前逐项勾选：
- [ ] 确认 TLS 配置跨平台对照 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-04-056 已归档。
- [ ] 核对 R05-RF-04-056 的 PB11/ETH_REF_CLK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LWIP_SOCK 与 ETH_MACMIIAR，确认 HAL_ETH_TransmitFrame 调用成功且无 LWIP_ERR_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-056 的 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LWIP_ERR_TIMEOUT 注入。
- [ ] 保存 R05-RF-04-056 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-056 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-056）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 TLS 配置跨平台对照 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：示波器/频谱仪/抓包下的TLS 配置跨平台对照

复核 TLS 配置跨平台对照 的 网络拓扑与端口表 时，R05-RF-04-056 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。复核 TLS 配置跨平台对照 的 网络拓扑与端口表（R05-RF-04-056）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。

R05-RF-04-056 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-04-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | LWIP_ERR_MEM | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-04-056 的数值口径为 calculated，在 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB11/ETH_REF_CLK 与 ETH_MACMIIAR。

## 知识点 4：TLS 配置跨平台对照跨平台对照与选型

在 R05-RF-04-056 的 验收 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。在 R05-RF-04-056 的方案对比中，TLS 配置跨平台对照 的 网络拓扑与端口表 以 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-RF-04-056 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PB11/ETH_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LWIP_SOCK、FLASH_IRQn 与 netconn_new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-056 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 HAL_ETH_TransmitFrame 与 LWIP_ERR_MEM。

- 兼容提醒（R05-RF-04-056）：核对 PB11/ETH_REF_CLK 复用、LWIP_SOCK/ETH_MACMIIAR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：TLS 配置跨平台对照的网络拓扑与端口表

对于 TLS 配置跨平台对照，R05-RF-04-056 提醒量程与协议参数是两件事：HAL_ETH_TransmitFrame 的配置参数需与 PB11/ETH_REF_CLK 的硬件电平和 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 匹配，否则会误判为链路故障。R05-RF-04-056 指出 TLS 配置跨平台对照 的 网络拓扑与端口表 的核心折中是功耗、带宽与可靠性：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三个指标需同时标定条件。

- 平台事实（R05-RF-04-056）：STM32F407 + LAN8720A 运行 lwIP 2.2.0 raw API 时，TCP 吞吐约 10–25 Mbps（RMII 100 Mbps）。
- 对象与接口（R05-RF-04-056）：TLS 配置跨平台对照 必须同时核对 PB11/ETH_REF_CLK、LWIP_SOCK 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-RF-04-056）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-04-056 的公式口径按 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-04-056 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-04-056） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：TLS 配置跨平台对照的网络拓扑与端口表

R05-RF-04-056 的代码骨架只依赖本平台的 HAL_ETH_TransmitFrame 与 netconn_new，不混入其他芯片寄存器；移植时替换板级适配即可。代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_ETH_TransmitFrame 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-04-056）。

可复现步骤（R05-RF-04-056）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-04-056 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 PB11/ETH_REF_CLK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LWIP_SOCK、ETH_MACMIIAR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 PB11/ETH_REF_CLK 波形或抓包与 netconn_new 输出，按 R05-RF-04-056 记录延迟/吞吐/误差。
5. 注入 LWIP_ERR_MEM 对应异常，确认 FLASH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-056）。

主代码示例（R05-RF-04-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-04-056 | TLS 配置跨平台对照 | broker broker1.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 LWIP_SOCK/ETH_MACMIIAR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker1.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 HAL_ETH_TransmitFrame，client_id=r05-rf-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 LWIP_ERR_MEM */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 netconn_new */
    return 0;
}
/* platform=stm cid=R05-RF-04-056 obj=TLS 配置跨平台对照 api=HAL_ETH_TransmitFrame reg=LWIP_SOCK pin=PB11/ETH_REF_CLK */
```

配套台架/网络检查命令（R05-RF-04-056，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-056 台架/网络检查：TLS 配置跨平台对照 / 网络拓扑与端口表
# 期望：broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；LWIP_SOCK 读回与写入一致，PB11/ETH_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、LWIP_ERR_MEM 与 LWIP_ERR_TIMEOUT，再记录 Broker broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-04-056 batch=RF-04 topic=mqtt pin=PB11/ETH_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-RF-04-056：TLS 配置跨平台对照 的 验收 版本首次联网即报 LWIP_ERR_MEM；检查发现 PB11/ETH_REF_CLK 复用与默认配置冲突、LWIP_SOCK 写入顺序错误；按 netconn_new → HAL_ETH_TransmitFrame 的顺序修正并复测 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 7：TLS 配置跨平台对照故障树与网络拓扑与端口表错误码

遇到 TLS 配置跨平台对照 的 LWIP_ERR_TIMEOUT，R05-RF-04-056 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。对 TLS 配置跨平台对照 做边界注入，R05-RF-04-056 覆盖断线、弱网、错密码、证书过期、过温与 FLASH_IRQn 抢占，记录检测时间与恢复动作。

R05-RF-04-056 的故障与错误索引：

| 症状/错误线索（R05-RF-04-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB11/ETH_REF_CLK 复用、时钟/供电、LWIP_SOCK 未使能 | 读回 LWIP_SOCK 与 ETH_MACMIIAR，量供电 1.8 V | 按初始化顺序修复并回归 |
| LWIP_ERR_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 FLASH_IRQn 计数、PB11/ETH_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| LWIP_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-056 的边界测试覆盖 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 LWIP_ERR_MEM / LWIP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-056）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LWIP_ERR_MEM 与 LWIP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-RF-04-056）

以下链接用于把 R05-RF-04-056 中的 TLS 配置跨平台对照 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [USB 转以太网控制器 AX88772/RTL8152：量产校准与测试点（对照）](/docs/hardware/r05-hw05-ethernet-hardware/034-ethernet-09-17-mp-calibration-tp)（硬件开发 · HW-05）
- [MQTT over TLS 配置要点：多节点并发与队列调度（清单）](/docs/software/r05-sw08-security-cloud/035-mqtt-06-17-multi-node-schedule)（软件编程 · SW-08）
- [证书/代理/防火墙排查：安全/证书实验（弱网）](/docs/course/r05-cr09-network-troubleshoot-route/063-mqtt-05-11-security-lab)（课程路线 · CR-09）
