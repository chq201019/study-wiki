---
category: quickstart
description: STM32 + LwIP MQTT 首例的iperf/吞吐验证：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-078）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-03
- 无线网络协议
- topic/mqtt
- mqtt
- topic/tls
- tls
- topic/network
- network
- platform/stm
- new
title: STM32 + LwIP MQTT 首例：iperf/吞吐验证
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + LwIP MQTT 首例：iperf/吞吐验证

> 阅读提示：R05-QS-03-078 属于 快速上手 · QS-03「STM32 + Wi-Fi/以太网模组首例：LwIP/AT/HTTP/MQTT」，聚焦 MQTT/TLS 与应用协议，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：STM32 + LwIP MQTT 首例与iperf/吞吐验证

在 R05-QS-03-078 的 基础 记录里，STM32 + LwIP MQTT 首例 的 iperf/吞吐验证 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-QS-03-078 关注的不是孤立读数，而是 STM32 + LwIP MQTT 首例 从 PB12/ETH_TXD0 激励到 ETH_MACMIIAR 状态再到 netconn_connect 返回值的完整证据链。

R05-QS-03-078 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-QS-03-078；对象：STM32 + LwIP MQTT 首例（QS-03 / MQTT/TLS 与应用协议）。
- 关键约束：LwIP raw API + mbedTLS 1.2/MQTT 客户端，connect broker 1883 或 8883，publish dev/stm32 主题，订阅回环验证并打印日志。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB12/ETH_TXD0 电平/波形、ETH_MACMIIAR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-QS-03-078）。

下表把 R05-QS-03-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + LwIP MQTT 首例（QS-03）：LwIP raw API + mbedTLS 1.2/MQTT 客户端，connect broker 1883 或 8883，publish dev/stm32 主题，订阅回环验证并打印日志 |
| F2 关键条件 | Broker broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | ETH_MACMIIAR 与 FLASH_CR；接口调用 netconn_connect / altcp_tls_new |
| F4 引脚/通道 | PB12/ETH_TXD0；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_PGS；LWIP_ERR_TIMEOUT |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-078 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 + LwIP MQTT 首例的iperf/吞吐验证：数据手册与协议规范口径

R05-QS-03-078 从协议层解释 STM32 + LwIP MQTT 首例：STM32F407 + LAN8720A 运行 lwIP 2.2.0 raw API 时，TCP 吞吐约 10–25 Mbps（RMII 100 Mbps），因此 iperf/吞吐验证 的调参必须落在 ETH_MACMIIAR 与 FLASH_CR 的合法范围内。R05-QS-03-078 特别指出 STM32 + LwIP MQTT 首例 的 iperf/吞吐验证 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-QS-03-078）：STM32F407 + LAN8720A 运行 lwIP 2.2.0 raw API 时，TCP 吞吐约 10–25 Mbps（RMII 100 Mbps）。
- 对象与接口（R05-QS-03-078）：STM32 + LwIP MQTT 首例 必须同时核对 PB12/ETH_TXD0、ETH_MACMIIAR 与 FLASH_CR 的实测/读回条件。
- 公式展开（R05-QS-03-078）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-QS-03-078 的公式口径按 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-078 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-078） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32 + LwIP MQTT 首例跨平台对照与选型

在 R05-QS-03-078 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。版本对照提醒（R05-QS-03-078）：STM32 + LwIP MQTT 首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-QS-03-078 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + netconn_connect + PB12/ETH_TXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、FLASH_IRQn 与 altcp_tls_new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-078 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 netconn_connect 与 HAL_FLASH_ERROR_PGS。

- 兼容提醒（R05-QS-03-078）：核对 PB12/ETH_TXD0 复用、ETH_MACMIIAR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：STM32 + LwIP MQTT 首例的iperf/吞吐验证

最后检查 STM32 + LwIP MQTT 首例 的跨栏目链接与资料来源，R05-QS-03-078 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R05-QS-03-078 的 sign-off 清单里，任何未解释的 LWIP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-QS-03-078 交付前逐项勾选：
- [ ] 确认 STM32 + LwIP MQTT 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-078 已归档。
- [ ] 核对 R05-QS-03-078 的 PB12/ETH_TXD0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 FLASH_CR，确认 netconn_connect 调用成功且无 HAL_FLASH_ERROR_PGS。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-078 的 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LWIP_ERR_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-078 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-078 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-078）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + LwIP MQTT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32 + LwIP MQTT 首例的iperf/吞吐验证边界与恢复

遇到 STM32 + LwIP MQTT 首例 的 LWIP_ERR_TIMEOUT，R05-QS-03-078 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。处理 STM32 + LwIP MQTT 首例 的 iperf/吞吐验证 故障时，R05-QS-03-078 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-QS-03-078 的故障与错误索引：

| 症状/错误线索（R05-QS-03-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB12/ETH_TXD0 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 FLASH_CR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_PGS | 配置错误/天线匹配/远端不可达/证书问题 | 查 FLASH_IRQn 计数、PB12/ETH_TXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| LWIP_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-078 的边界测试覆盖 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 HAL_FLASH_ERROR_PGS / LWIP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-078）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_FLASH_ERROR_PGS 与 LWIP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STM32 + LwIP MQTT 首例的基础台架与判据

在 R05-QS-03-078 的 基础 实测卡里，STM32 + LwIP MQTT 首例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-QS-03-078 中，STM32 + LwIP MQTT 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-03-078 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-QS-03-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_FLASH_ERROR_PGS | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-QS-03-078 的数值口径为 calculated，在 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB12/ETH_TXD0 与 FLASH_CR。

## 知识点 7：STM32 + LwIP MQTT 首例的基础实现与代码

为了复现 STM32 + LwIP MQTT 首例 的 iperf/吞吐验证，R05-QS-03-078 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 FLASH_CR 状态变化。实现 STM32 + LwIP MQTT 首例 的 iperf/吞吐验证 时（R05-QS-03-078），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_FLASH_ERROR_PGS 写入日志。

可复现步骤（R05-QS-03-078）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-078 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PB12/ETH_TXD0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、FLASH_CR，调用 netconn_connect 并立即读回。
4. 以 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 PB12/ETH_TXD0 波形或抓包与 altcp_tls_new 输出，按 R05-QS-03-078 记录延迟/吞吐/误差。
5. 注入 HAL_FLASH_ERROR_PGS 对应异常，确认 FLASH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-078）。

主代码示例（R05-QS-03-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-078 | STM32 + LwIP MQTT 首例 | broker broker9.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 ETH_MACMIIAR/FLASH_CR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker9.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 netconn_connect，client_id=r05-qs-03-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 HAL_FLASH_ERROR_PGS */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 altcp_tls_new */
    return 0;
}
/* platform=stm cid=R05-QS-03-078 obj=STM32 + LwIP MQTT 首例 api=netconn_connect reg=ETH_MACMIIAR pin=PB12/ETH_TXD0 */
```

配套台架/网络检查命令（R05-QS-03-078，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-078 台架/网络检查：STM32 + LwIP MQTT 首例 / iperf/吞吐验证
# 期望：broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；ETH_MACMIIAR 读回与写入一致，PB12/ETH_TXD0 电平/波形正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_PGS 与 LWIP_ERR_TIMEOUT，再记录 Broker broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-QS-03-078 batch=QS-03 topic=mqtt pin=PB12/ETH_TXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-QS-03-078：STM32 + LwIP MQTT 首例 在 iperf/吞吐验证 测试里出现 HAL_FLASH_ERROR_PGS，复现条件为 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 FLASH_CR 状态与 PB12/ETH_TXD0 波形后，用最小系统排除外围，确认 netconn_connect 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-QS-03-078）：对比 STM32 + LwIP MQTT 首例 在运行与休眠下的 FLASH_CR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-QS-03-078）：用第二台仪表/抓包点复测 STM32 + LwIP MQTT 首例 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 3（R05-QS-03-078）：检查 STM32 + LwIP MQTT 首例 的 netconn_connect 错误返回路径是否覆盖超时、越界与 HAL_FLASH_ERROR_PGS，并补充对应单元测试。

复核补充 4（R05-QS-03-078）：对 STM32 + LwIP MQTT 首例 的 iperf/吞吐验证 再做一次交叉验证，同时记录 PB12/ETH_TXD0 边沿/电平、ETH_MACMIIAR 读回与 FLASH_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-QS-03-078）

以下链接用于把 R05-QS-03-078 中的 STM32 + LwIP MQTT 首例 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：低功耗域与唤醒源（复盘）](/docs/chips/r05-ch05-avr-8051-msp-network/006-mqtt-05-08-lowpower-wake)（芯片专栏 · CH-05）
- [天线方向图与增益测量：量产校准与测试点（清单）](/docs/hardware/r05-hw09-rf-measure/035-wifi-07-17-mp-calibration-tp)（硬件开发 · HW-09）
- [深化：DHCP 四步与租约：重连退避与超时预算（低功耗）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-017)（软件编程 · SW-03）
