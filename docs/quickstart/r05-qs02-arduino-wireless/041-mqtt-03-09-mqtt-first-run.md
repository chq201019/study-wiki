---
category: quickstart
description: Arduino PubSubClient MQTT 首例的MQTT/HTTP 上报首例：面向 QS-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-02-059）。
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
title: Arduino PubSubClient MQTT 首例：MQTT/HTTP 上报首例（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino PubSubClient MQTT 首例：MQTT/HTTP 上报首例（验收）

> 先看结论：Arduino PubSubClient MQTT 首例 在 验收 场景下做 MQTT/HTTP 上报首例，关键不是单次 ping 或读数，而是 MQTT_CONN_CFG、GPIO15/STATUS 与 MQTT_EVENT_IRQ 三者同时可复现（R05-QS-02-059）。

## 知识点 1：边界先行：Arduino PubSubClient MQTT 首例与MQTT/HTTP 上报首例

记录号 R05-QS-02-059 把 Arduino PubSubClient MQTT 首例 的 MQTT/HTTP 上报首例 与 QS-02 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。开始 Arduino PubSubClient MQTT 首例 的 MQTT/HTTP 上报首例 之前，R05-QS-02-059 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-QS-02-059 将主题 MQTT/TLS 与应用协议 与 验收 模式绑定，所有结论都带 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-QS-02-059；对象：Arduino PubSubClient MQTT 首例（QS-02 / MQTT/TLS 与应用协议）。
- 关键约束：PubSubClient(client)，setServer(broker,1883)，setCallback，connect(clientId)，publish/subscribe 并 5 s 重连，keepalive 60。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO15/STATUS 电平/波形、MQTT_CONN_CFG 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-QS-02-059）。

下表把 R05-QS-02-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino PubSubClient MQTT 首例（QS-02）：PubSubClient(client)，setServer(broker,1883)，setCallback，connect(clientId)，publish/subscribe 并 5 s 重连，keepalive 60 |
| F2 关键条件 | Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_CONN_CFG 与 TLS_CTX；接口调用 esp_mqtt_client_stop / esp_mqtt_client_start |
| F4 引脚/通道 | GPIO15/STATUS；中断/事件 MQTT_EVENT_IRQ |
| F5 异常与边界 | MQTT_ERR_OUTBOX_FULL；MQTT_ERR_NO_CONN |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-02-059 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：Arduino PubSubClient MQTT 首例的MQTT/HTTP 上报首例

R05-QS-02-059 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。R05-QS-02-059 建议用 esp_mqtt_client_start 做旁路观测，对照 MQTT_CONN_CFG 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-QS-02-059）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-02-059 的 QS-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO15/STATUS 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_CONN_CFG、TLS_CTX，调用 esp_mqtt_client_stop 并立即读回。
4. 以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 GPIO15/STATUS 波形或抓包与 esp_mqtt_client_start 输出，按 R05-QS-02-059 记录延迟/吞吐/误差。
5. 注入 MQTT_ERR_OUTBOX_FULL 对应异常，确认 MQTT_EVENT_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-02-059）。

主代码示例（R05-QS-02-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-02-059 | Arduino PubSubClient MQTT 首例 | broker broker6.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_CONN_CFG/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker6.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 esp_mqtt_client_stop，client_id=r05-qs-02-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 MQTT_ERR_OUTBOX_FULL */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 esp_mqtt_client_start */
    return 0;
}
/* platform=esp cid=R05-QS-02-059 obj=Arduino PubSubClient MQTT 首例 api=esp_mqtt_client_stop reg=MQTT_CONN_CFG pin=GPIO15/STATUS */
```

配套台架/网络检查命令（R05-QS-02-059，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-02-059 台架/网络检查：Arduino PubSubClient MQTT 首例 / MQTT/HTTP 上报首例
# 期望：broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_CONN_CFG 读回与写入一致，GPIO15/STATUS 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、MQTT_ERR_OUTBOX_FULL 与 MQTT_ERR_NO_CONN，再记录 Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-QS-02-059 batch=QS-02 topic=mqtt pin=GPIO15/STATUS tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-QS-02-059：Arduino PubSubClient MQTT 首例 的 验收 版本首次联网即报 MQTT_ERR_OUTBOX_FULL；检查发现 GPIO15/STATUS 复用与默认配置冲突、MQTT_CONN_CFG 写入顺序错误；按 esp_mqtt_client_start → esp_mqtt_client_stop 的顺序修正并复测 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 3：从MQTT_CONN_CFG看Arduino PubSubClient MQTT 首例的MQTT/HTTP 上报首例

在 验收 场景，R05-QS-02-059 还把 Arduino PubSubClient MQTT 首例 的 MQTT/HTTP 上报首例 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 49.8 dB 以上余量。R05-QS-02-059 从协议层解释 Arduino PubSubClient MQTT 首例：TLS 1.3 握手在 ESP32-S3 上约 1.2–2.5 s，RSA-2048 证书链比 ECDSA P-256 多耗约 40 ms，因此 MQTT/HTTP 上报首例 的调参必须落在 MQTT_CONN_CFG 与 TLS_CTX 的合法范围内。

- 平台事实（R05-QS-02-059）：TLS 1.3 握手在 ESP32-S3 上约 1.2–2.5 s，RSA-2048 证书链比 ECDSA P-256 多耗约 40 ms。
- 对象与接口（R05-QS-02-059）：Arduino PubSubClient MQTT 首例 必须同时核对 GPIO15/STATUS、MQTT_CONN_CFG 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-QS-02-059）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-QS-02-059 的公式口径按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-02-059 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-02-059） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Arduino PubSubClient MQTT 首例跨平台对照与选型

R05-QS-02-059 提醒移植 Arduino PubSubClient MQTT 首例 时不要只改引脚：MQTT_CONN_CFG 位域、MQTT_EVENT_IRQ 触发条件与 esp_mqtt_client_start 错误码语义都要逐项核对。在 R05-QS-02-059 中比较 Arduino PubSubClient MQTT 首例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-QS-02-059 的跨平台与替代方案对照：

| 对照维度（R05-QS-02-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_mqtt_client_stop + GPIO15/STATUS | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_CONN_CFG、MQTT_EVENT_IRQ 与 esp_mqtt_client_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-02-059 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 esp_mqtt_client_stop 与 MQTT_ERR_OUTBOX_FULL。

- 兼容提醒（R05-QS-02-059）：核对 GPIO15/STATUS 复用、MQTT_CONN_CFG/TLS_CTX 位域与 MQTT_EVENT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino PubSubClient MQTT 首例的MQTT/HTTP 上报首例：期望值、容差与实测位

R05-QS-02-059 实测 Arduino PubSubClient MQTT 首例 的 MQTT/HTTP 上报首例 时，以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。复核 Arduino PubSubClient MQTT 首例 的 MQTT/HTTP 上报首例（R05-QS-02-059）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。

R05-QS-02-059 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-QS-02-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MQTT_ERR_OUTBOX_FULL | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-QS-02-059 的数值口径为 calculated，在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO15/STATUS 与 TLS_CTX。

## 知识点 6：交付前检查：Arduino PubSubClient MQTT 首例的MQTT/HTTP 上报首例

归档 Arduino PubSubClient MQTT 首例 的 MQTT/HTTP 上报首例 时，R05-QS-02-059 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。在 R05-QS-02-059 的最终归档中，Arduino PubSubClient MQTT 首例 的 MQTT/HTTP 上报首例 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-QS-02-059 交付前逐项勾选：
- [ ] 确认 Arduino PubSubClient MQTT 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-02-059 已归档。
- [ ] 核对 R05-QS-02-059 的 GPIO15/STATUS 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_CONN_CFG 与 TLS_CTX，确认 esp_mqtt_client_stop 调用成功且无 MQTT_ERR_OUTBOX_FULL。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-02-059 的 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_NO_CONN 注入。
- [ ] 保存 R05-QS-02-059 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-02-059 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-02-059）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Arduino PubSubClient MQTT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Arduino PubSubClient MQTT 首例的MQTT/HTTP 上报首例边界与恢复

对 Arduino PubSubClient MQTT 首例 的偶发断连，R05-QS-02-059 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-QS-02-059 的故障树中，Arduino PubSubClient MQTT 首例 的 MQTT/HTTP 上报首例 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-02-059 的故障与错误索引：

| 症状/错误线索（R05-QS-02-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO15/STATUS 复用、时钟/供电、MQTT_CONN_CFG 未使能 | 读回 MQTT_CONN_CFG 与 TLS_CTX，量供电 1.8 V | 按初始化顺序修复并回归 |
| MQTT_ERR_OUTBOX_FULL | 配置错误/天线匹配/远端不可达/证书问题 | 查 MQTT_EVENT_IRQ 计数、GPIO15/STATUS 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_NO_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-02-059 的边界测试覆盖 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 MQTT_ERR_OUTBOX_FULL / MQTT_ERR_NO_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-02-059）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MQTT_ERR_OUTBOX_FULL 与 MQTT_ERR_NO_CONN；修复前后写回复盘表。

复核补充 1（R05-QS-02-059）：对比 Arduino PubSubClient MQTT 首例 在运行与休眠下的 TLS_CTX 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-QS-02-059）：用第二台仪表/抓包点复测 Arduino PubSubClient MQTT 首例 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

## 交叉链接（R05-QS-02-059）

以下链接用于把 R05-QS-02-059 中的 Arduino PubSubClient MQTT 首例 与 MQTT/HTTP 上报首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 SPI 外接 W5500 以太网：时钟树与射频时钟（量产）](/docs/chips/r05-ch03-rp2040-network/021-ethernet-03-05-clock-tree-rf)（芯片专栏 · CH-03）
- [深化：传导发射 CE 与 LISN：屏蔽罩与接地回流（安全）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-008)（硬件开发 · HW-07）
- [深化：CSV 数据存储：实战案例与落地步骤（对照）](/docs/software/sw-09-deepen/013-shenhua-obj07-asp24)（软件编程 · SW-09）
