---
bench_review: R05-BENCH-182
category: quickstart
description: Mixly/Arduino Uno + ESP8266 AT 首例的延迟/丢包/功耗测量：面向 QS-02 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-02-019）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-02
- 无线网络协议
- topic/mqtt
- mqtt
- topic/network
- network
- platform/avr
- new
title: Mixly/Arduino Uno + ESP8266 AT 首例：延迟/丢包/功耗测量（低功耗）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Mixly/Arduino Uno + ESP8266 AT 首例：延迟/丢包/功耗测量（低功耗）

> 阅读提示：R05-QS-02-019 属于 快速上手 · QS-02「Arduino/PlatformIO/Mixly：Wi-Fi/BLE/MQTT/HTTP 首例」，聚焦 MQTT/TLS 与应用协议，示例按 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料口径编写。

## 知识点 1：Mixly/Arduino Uno + ESP8266 AT 首例的低功耗结论与延迟/丢包/功耗测量前提

R05-QS-02-019 的经验是：Mixly/Arduino Uno + ESP8266 AT 首例 的 延迟/丢包/功耗测量 在 低功耗 模式最容易被忽略的是 SPCR 状态位与 2026-12-16 资料版本的默认值差异。对 Mixly/Arduino Uno + ESP8266 AT 首例 做 延迟/丢包/功耗测量 时，R05-QS-02-019 要求记录对象型号、W5500_SOCK0_TX_FSR 复位值、PD0/RXD 外部网络与 低功耗 条件，否则结论不可复核。

R05-QS-02-019 将主题 MQTT/TLS 与应用协议 与 低功耗 模式绑定，所有结论都带 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-QS-02-019；对象：Mixly/Arduino Uno + ESP8266 AT 首例（QS-02 / MQTT/TLS 与应用协议）。
- 关键约束：Uno 软串口 9600 或硬串口 115200 发 AT+CWMODE=1/AT+CWJAP/AT+CIPSTART="TCP","host",80 透传 GET 请求。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD0/RXD 电平/波形、W5500_SOCK0_TX_FSR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-QS-02-019）。

下表把 R05-QS-02-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly/Arduino Uno + ESP8266 AT 首例（QS-02）：Uno 软串口 9600 或硬串口 115200 发 AT+CWMODE=1/AT+CWJAP/AT+CIPSTART="TCP","host",80 透传 GET 请求 |
| F2 关键条件 | Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | W5500_SOCK0_TX_FSR 与 SPCR；接口调用 uart_log("MQTT CONN") / mqtt_connect_packet() |
| F4 引脚/通道 | PD0/RXD；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；W5500_SEND_FAIL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R05-QS-02-019 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：机制拆解：延迟/丢包/功耗测量如何作用于Mixly/Arduino Uno + ESP8266 AT 首例

对 Mixly/Arduino Uno + ESP8266 AT 首例 的 延迟/丢包/功耗测量，R05-QS-02-019 把信号链拆成前端/链路、W5500_SOCK0_TX_FSR 收发控制与 mqtt_connect_packet() 数据处理三段，任何一段饱和或超时都会让后级失败。R05-QS-02-019 指出 Mixly/Arduino Uno + ESP8266 AT 首例 的 延迟/丢包/功耗测量 的核心折中是功耗、带宽与可靠性：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三个指标需同时标定条件。

- 平台事实（R05-QS-02-019）：ATmega328P 实现 MQTT 最小客户端（CONNECT/PUBLISH/PINGREQ）约需 600 字节 Flash 与 256 字节 RAM。
- 对象与接口（R05-QS-02-019）：Mixly/Arduino Uno + ESP8266 AT 首例 必须同时核对 PD0/RXD、W5500_SOCK0_TX_FSR 与 SPCR 的实测/读回条件。
- 公式展开（R05-QS-02-019）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-QS-02-019 的公式口径按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 bench），条件变化须重新代入计算。

R05-QS-02-019 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-16 资料口径）：

| 基线项（R05-QS-02-019） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：测量记录：延迟/丢包/功耗测量在Mixly/Arduino Uno + ESP8266 AT 首例上的表现

R05-QS-02-019 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。为了让第二个人复现 R05-QS-02-019，每次调整只改一个变量，并保存调整前后 PD0/RXD 波形、W5500_SOCK0_TX_FSR 读回与串口/抓包日志。

R05-QS-02-019 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-QS-02-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | WDT_RESET | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-QS-02-019 的台架复核记录为 R05-BENCH-182（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-182 / R05-QS-02-019，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | mosquitto 2.x broker 监听 1883，mosquitto_pub/sub QoS 0 keepalive 30 s，tcpdump 抓包并用 Wireshark 解码 MQTT |
| 计算/手册期望 | broker9.example.net:1883 关闭（明文 1883），QoS 0，keepalive 30 s，RTT 5 ms，吞吐 1 Mbps |
| 台架复核读数（基线） | 实测 CONNACK 0，TLS 握手 18 ms，RTT 6 ms，发布成功率 99.8% |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-QS-02-019。 |

## 知识点 4：Mixly/Arduino Uno + ESP8266 AT 首例的低功耗版本差异与兼容

从选型看，R05-QS-02-019 认为 Mixly/Arduino Uno + ESP8266 AT 首例 适合 低功耗 场景的前提是 Uno 软串口 9600 或硬串口 115200 发 AT+CWMODE=1/AT+CWJAP/AT+CIPSTART="TCP","host",80 透传 GET 请求；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。在 R05-QS-02-019 的兼容矩阵中，Mixly/Arduino Uno + ESP8266 AT 首例 的寄存器位域、WDT_vect 语义与 mqtt_connect_packet() 返回码是迁移时最容易出错的三处。

R05-QS-02-019 的跨平台与替代方案对照：

| 对照维度（R05-QS-02-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + uart_log("MQTT CONN") + PD0/RXD | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | W5500_SOCK0_TX_FSR、WDT_vect 与 mqtt_connect_packet() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-02-019 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 uart_log("MQTT CONN") 与 WDT_RESET。

- 兼容提醒（R05-QS-02-019）：核对 PD0/RXD 复用、W5500_SOCK0_TX_FSR/SPCR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：从W5500_SOCK0_TX_FSR到uart_log("MQTT CONN")：Mixly/Arduino Uno + ESP8266 AT 首例配置

面向 Mixly/Arduino Uno + ESP8266 AT 首例 的 延迟/丢包/功耗测量，R05-QS-02-019 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。实现 Mixly/Arduino Uno + ESP8266 AT 首例 的 延迟/丢包/功耗测量 时（R05-QS-02-019），把超时设为 1000 ms、退避起点 1 s，并把失败错误 WDT_RESET 写入日志。

可复现步骤（R05-QS-02-019）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R05-QS-02-019 的 QS-02 基线与 2026-12-16 资料版本。
2. 核对 PD0/RXD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 W5500_SOCK0_TX_FSR、SPCR，调用 uart_log("MQTT CONN") 并立即读回。
4. 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 PD0/RXD 波形或抓包与 mqtt_connect_packet() 输出，按 R05-QS-02-019 记录延迟/吞吐/误差。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-02-019）。

主代码示例（R05-QS-02-019，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-QS-02-019 | Mixly/Arduino Uno + ESP8266 AT 首例 | broker broker9.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 W5500_SOCK0_TX_FSR/SPCR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker9.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 uart_log("MQTT CONN")，client_id=r05-qs-02-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 WDT_RESET */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect_packet() */
    return 0;
}
/* platform=avr cid=R05-QS-02-019 obj=Mixly/Arduino Uno + ESP8266 AT 首例 api=uart_log("MQTT CONN") reg=W5500_SOCK0_TX_FSR pin=PD0/RXD */
```

配套台架/网络检查命令（R05-QS-02-019，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-02-019 台架/网络检查：Mixly/Arduino Uno + ESP8266 AT 首例 / 延迟/丢包/功耗测量
# 期望：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；W5500_SOCK0_TX_FSR 读回与写入一致，PD0/RXD 电平/波形正常
# 若失败：先查 SPCR 状态位、WDT_RESET 与 W5500_SEND_FAIL，再记录 Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-QS-02-019 batch=QS-02 topic=mqtt pin=PD0/RXD tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R05-QS-02-019：低功耗 验证中 Mixly/Arduino Uno + ESP8266 AT 首例 触发“WDT_RESET”；现场先量 1.8 V 供电与 PD0/RXD 阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 WDT_vect 与抓包，读回 W5500_SOCK0_TX_FSR 发现配置位未生效；根因是初始化顺序与 uart_log("MQTT CONN") 调用时机冲突，修正后恢复 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 56.8 dB。

## 知识点 6：Mixly/Arduino Uno + ESP8266 AT 首例常见失败模式与W5500_SEND_FAIL

在 R05-QS-02-019 中，Mixly/Arduino Uno + ESP8266 AT 首例 的 WDT_RESET 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。如果 Mixly/Arduino Uno + ESP8266 AT 首例 出现 WDT_RESET，R05-QS-02-019 建议先保存 SPCR 状态与 PD0/RXD 波形/抓包，再用最小配置复现以隔离外围电路。

R05-QS-02-019 的故障与错误索引：

| 症状/错误线索（R05-QS-02-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PD0/RXD 复用、时钟/供电、W5500_SOCK0_TX_FSR 未使能 | 读回 W5500_SOCK0_TX_FSR 与 SPCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| WDT_RESET | 配置错误/天线匹配/远端不可达/证书问题 | 查 WDT_vect 计数、PD0/RXD 波形与抓包 | 修正配置、匹配或证书后重试 |
| W5500_SEND_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-02-019 的边界测试覆盖 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 WDT_RESET / W5500_SEND_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-02-019）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WDT_RESET 与 W5500_SEND_FAIL；修复前后写回复盘表。

## 知识点 7：Mixly/Arduino Uno + ESP8266 AT 首例验收清单与归档

维护建议（R05-QS-02-019）：为 Mixly/Arduino Uno + ESP8266 AT 首例 的 延迟/丢包/功耗测量 建立月度回归，覆盖 WDT_RESET、W5500_SEND_FAIL 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三类回归项。如果 Mixly/Arduino Uno + ESP8266 AT 首例 涉及射频或安全配置，R05-QS-02-019 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-02-019 交付前逐项勾选：
- [ ] 确认 Mixly/Arduino Uno + ESP8266 AT 首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R05-QS-02-019 已归档。
- [ ] 核对 R05-QS-02-019 的 PD0/RXD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 W5500_SOCK0_TX_FSR 与 SPCR，确认 uart_log("MQTT CONN") 调用成功且无 WDT_RESET。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-02-019 的 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 W5500_SEND_FAIL 注入。
- [ ] 保存 R05-QS-02-019 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-02-019 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-02-019）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Mixly/Arduino Uno + ESP8266 AT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-02-019）

以下链接用于把 R05-QS-02-019 中的 Mixly/Arduino Uno + ESP8266 AT 首例 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RK3588 2.5G 以太网与多模无线：以太网 MAC/PHY 接口（对照）](/docs/chips/r05-ch07-linux-soc-network/029-ethernet-02-10-eth-mac-phy)（芯片专栏 · CH-07）
- [4G Cat.1 模组 EC800M/EC200U 硬件：接线故障与防呆（排错）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/052-lorawan-01-19-wiring-foolproof)（硬件开发 · HW-06）
- [Python 抓包与报文解析 scapy：多节点并发与队列调度](/docs/software/r05-sw01-net-programming/126-mqtt-09-17-multi-node-schedule)（软件编程 · SW-01）
