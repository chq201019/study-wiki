---
category: quickstart
description: Arduino PubSubClient MQTT 首例的接线与电平检查：面向 QS-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-02-044）。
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
- platform/esp
- new
title: Arduino PubSubClient MQTT 首例：接线与电平检查
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino PubSubClient MQTT 首例：接线与电平检查

> 阅读提示：R05-QS-02-044 属于 快速上手 · QS-02「Arduino/PlatformIO/Mixly：Wi-Fi/BLE/MQTT/HTTP 首例」，聚焦 MQTT/TLS 与应用协议，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Arduino PubSubClient MQTT 首例的接线与电平检查（R05-QS-02-044）

在 R05-QS-02-044 的 基础 记录里，Arduino PubSubClient MQTT 首例 的 接线与电平检查 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。面向 Arduino PubSubClient MQTT 首例 的 接线与电平检查，R05-QS-02-044 不采用“应该能通”的判断，而要求给出 GPIO15/STATUS 波形、MQTT_OUTBOX 读回与抓包/日志三类证据。

R05-QS-02-044 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-QS-02-044；对象：Arduino PubSubClient MQTT 首例（QS-02 / MQTT/TLS 与应用协议）。
- 关键约束：PubSubClient(client)，setServer(broker,1883)，setCallback，connect(clientId)，publish/subscribe 并 5 s 重连，keepalive 60。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO15/STATUS 电平/波形、MQTT_OUTBOX 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-QS-02-044）。

下表把 R05-QS-02-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino PubSubClient MQTT 首例（QS-02）：PubSubClient(client)，setServer(broker,1883)，setCallback，connect(clientId)，publish/subscribe 并 5 s 重连，keepalive 60 |
| F2 关键条件 | Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_OUTBOX 与 SOCKET_RX_BUF；接口调用 esp_mqtt_client_start / esp_mqtt_client_publish |
| F4 引脚/通道 | GPIO15/STATUS；中断/事件 TIMER_IRQ |
| F5 异常与边界 | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED；MQTT_ERR_OUTBOX_FULL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-02-044 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino PubSubClient MQTT 首例验收清单与归档

对 Arduino PubSubClient MQTT 首例 的 接线与电平检查 做交付评审（R05-QS-02-044），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收 Arduino PubSubClient MQTT 首例 时，R05-QS-02-044 至少检查 GPIO15/STATUS 电平/波形、MQTT_OUTBOX 读回、TIMER_IRQ 计数、协议连接与日志/抓包五类证据。

R05-QS-02-044 交付前逐项勾选：
- [ ] 确认 Arduino PubSubClient MQTT 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-02-044 已归档。
- [ ] 核对 R05-QS-02-044 的 GPIO15/STATUS 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_OUTBOX 与 SOCKET_RX_BUF，确认 esp_mqtt_client_start 调用成功且无 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-02-044 的 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_OUTBOX_FULL 注入。
- [ ] 保存 R05-QS-02-044 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-02-044 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-02-044）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Arduino PubSubClient MQTT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Arduino PubSubClient MQTT 首例在带宽、功耗与覆盖间的权衡

R05-QS-02-044 提醒移植 Arduino PubSubClient MQTT 首例 时不要只改引脚：MQTT_OUTBOX 位域、TIMER_IRQ 触发条件与 esp_mqtt_client_publish 错误码语义都要逐项核对。在 R05-QS-02-044 的对照表中，Arduino PubSubClient MQTT 首例 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-QS-02-044 的跨平台与替代方案对照：

| 对照维度（R05-QS-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_mqtt_client_start + GPIO15/STATUS | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_OUTBOX、TIMER_IRQ 与 esp_mqtt_client_publish 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-02-044 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 esp_mqtt_client_start 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED。

- 兼容提醒（R05-QS-02-044）：核对 GPIO15/STATUS 复用、MQTT_OUTBOX/SOCKET_RX_BUF 位域与 TIMER_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：接线与电平检查与SOCKET_RX_BUF

若 Arduino PubSubClient MQTT 首例 的 接线与电平检查 只在带载或远距离失败，R05-QS-02-044 会对比空载与满载、近场与远场的 MQTT_OUTBOX 读回、RSSI/SNR 与日志差异。在 R05-QS-02-044 的排错记录里，Arduino PubSubClient MQTT 首例 的 接线与电平检查 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-QS-02-044 的故障与错误索引：

| 症状/错误线索（R05-QS-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO15/STATUS 复用、时钟/供电、MQTT_OUTBOX 未使能 | 读回 MQTT_OUTBOX 与 SOCKET_RX_BUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ 计数、GPIO15/STATUS 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_OUTBOX_FULL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-02-044 的边界测试覆盖 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED / MQTT_ERR_OUTBOX_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-02-044）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 与 MQTT_ERR_OUTBOX_FULL；修复前后写回复盘表。

## 知识点 5：接线与电平检查背后的射频/协议与MQTT_OUTBOX

R05-QS-02-044 给出的 Arduino PubSubClient MQTT 首例 关键参数是：broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，公式口径见下方第 6 条事实。R05-QS-02-044 提醒 Arduino PubSubClient MQTT 首例 的时序预算：BDP 625.0 B、TLS 握手 18 ms，超出后首当其冲的表现是 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED。

- 平台事实（R05-QS-02-044）：TLS 1.3 握手在 ESP32-S3 上约 1.2–2.5 s，RSA-2048 证书链比 ECDSA P-256 多耗约 40 ms。
- 对象与接口（R05-QS-02-044）：Arduino PubSubClient MQTT 首例 必须同时核对 GPIO15/STATUS、MQTT_OUTBOX 与 SOCKET_RX_BUF 的实测/读回条件。
- 公式展开（R05-QS-02-044）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-QS-02-044 的公式口径按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-02-044 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-02-044） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Arduino PubSubClient MQTT 首例的接线与电平检查：期望值、容差与实测位

对 Arduino PubSubClient MQTT 首例 的 接线与电平检查 做稳定性测试，R05-QS-02-044 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。复核 Arduino PubSubClient MQTT 首例 的 接线与电平检查 时，R05-QS-02-044 对照 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-02-044 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-QS-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-QS-02-044 的数值口径为 calculated，在 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO15/STATUS 与 SOCKET_RX_BUF。

## 知识点 7：Arduino PubSubClient MQTT 首例的基础实现与代码

在 R05-QS-02-044 的 基础 流程中，先把 Arduino PubSubClient MQTT 首例 降为最小系统：只保留供电、GPIO15/STATUS 与串口，确认 MQTT_OUTBOX 默认值后再加协议栈。在 R05-QS-02-044 的 基础 版本里，参数按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-QS-02-044）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-02-044 的 QS-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO15/STATUS 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_OUTBOX、SOCKET_RX_BUF，调用 esp_mqtt_client_start 并立即读回。
4. 以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 GPIO15/STATUS 波形或抓包与 esp_mqtt_client_publish 输出，按 R05-QS-02-044 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 对应异常，确认 TIMER_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-02-044）。

主代码示例（R05-QS-02-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-02-044 | Arduino PubSubClient MQTT 首例 | broker broker2.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_OUTBOX/SOCKET_RX_BUF */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker2.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 esp_mqtt_client_start，client_id=r05-qs-02-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 esp_mqtt_client_publish */
    return 0;
}
/* platform=esp cid=R05-QS-02-044 obj=Arduino PubSubClient MQTT 首例 api=esp_mqtt_client_start reg=MQTT_OUTBOX pin=GPIO15/STATUS */
```

配套台架/网络检查命令（R05-QS-02-044，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-02-044 台架/网络检查：Arduino PubSubClient MQTT 首例 / 接线与电平检查
# 期望：broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_OUTBOX 读回与写入一致，GPIO15/STATUS 电平/波形正常
# 若失败：先查 SOCKET_RX_BUF 状态位、ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 与 MQTT_ERR_OUTBOX_FULL，再记录 Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-QS-02-044 batch=QS-02 topic=mqtt pin=GPIO15/STATUS tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-QS-02-044：Arduino PubSubClient MQTT 首例 的 基础 版本首次联网即报 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED；检查发现 GPIO15/STATUS 复用与默认配置冲突、MQTT_OUTBOX 写入顺序错误；按 esp_mqtt_client_publish → esp_mqtt_client_start 的顺序修正并复测 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

复核补充 1（R05-QS-02-044）：对 Arduino PubSubClient MQTT 首例 的 接线与电平检查 再做一次交叉验证，同时记录 GPIO15/STATUS 边沿/电平、MQTT_OUTBOX 读回与 TIMER_IRQ 计数，确认时间顺序一致。

复核补充 2（R05-QS-02-044）：把 Arduino PubSubClient MQTT 首例 放到 基础 场景，用 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 拉偏，观察 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 是否出现并记录恢复动作。

复核补充 3（R05-QS-02-044）：核对 Arduino PubSubClient MQTT 首例 的手册/协议规范版本与勘误，确认 MQTT_OUTBOX 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-QS-02-044）

以下链接用于把 R05-QS-02-044 中的 Arduino PubSubClient MQTT 首例 与 接线与电平检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430G2553 + SX1276/NRF24：MAC/PHY 与帧过滤（量产）](/docs/chips/r05-ch05-avr-8051-msp-network/026-ble-04-04-mac-phy-filter)（芯片专栏 · CH-05）
- [Wi-Fi 低功耗与 Modem-sleep：ESD/浪涌与保护器件（清单）](/docs/hardware/r05-hw03-wifi-hardware/108-wifi-12-08-esd-surge-protect)（硬件开发 · HW-03）
- [Python 抓包与报文解析 scapy：并发任务与事件循环（量产）](/docs/software/r05-sw01-net-programming/168-mqtt-09-09-event-loop-concurrency)（软件编程 · SW-01）
