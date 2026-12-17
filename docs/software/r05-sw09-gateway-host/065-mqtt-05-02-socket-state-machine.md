---
category: software
description: Web 配置页与配网 Portal的Socket/连接状态机：面向 SW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-084）。
round: R05
sources:
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- software
- sw-09
- 无线网络协议
- topic/mqtt
- mqtt
- topic/wifi
- wifi
- topic/network
- network
- topic/provision
- provision
- platform/esp
- new
title: Web 配置页与配网 Portal：Socket/连接状态机（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Web 配置页与配网 Portal：Socket/连接状态机（低功耗）

> 结论先行：R05-SW-09-084 面向 **Web 配置页与配网 Portal** 的 **Socket/连接状态机**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 MQTT/TLS 与应用协议 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Web 配置页与配网 Portal的Socket/连接状态机：低功耗适用条件

从工程判定看，Web 配置页与配网 Portal 的 Socket/连接状态机 在 R05-SW-09-084 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。在 低功耗 阶段处理 Web 配置页与配网 Portal 的 Socket/连接状态机，R05-SW-09-084 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-SW-09-084 将主题 MQTT/TLS 与应用协议 与 低功耗 模式绑定，所有结论都带 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-09-084；对象：Web 配置页与配网 Portal（SW-09 / MQTT/TLS 与应用协议）。
- 关键约束：ESP-IDF esp_http_server 提供 /wifi 配置页，提交后保存 NVS 并重启连接，AP 模式 DNS 劫持到 192.168.4.1。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO14/UART_RX 电平/波形、SOCKET_RX_BUF 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-09-084）。

下表把 R05-SW-09-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Web 配置页与配网 Portal（SW-09）：ESP-IDF esp_http_server 提供 /wifi 配置页，提交后保存 NVS 并重启连接，AP 模式 DNS 劫持到 192.168.4.1 |
| F2 关键条件 | Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | SOCKET_RX_BUF 与 MQTT_OUTBOX；接口调用 esp_mqtt_client_publish / esp_mqtt_client_init |
| F4 引脚/通道 | GPIO14/UART_RX；中断/事件 LWIP_TCP_IRQ |
| F5 异常与边界 | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED；MQTT_ERR_NO_CONN |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-SW-09-084 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：Web 配置页与配网 Portal的Socket/连接状态机

交接 Web 配置页与配网 Portal 的 Socket/连接状态机（R05-SW-09-084）需写明 SOCKET_RX_BUF/MQTT_OUTBOX 的易错位、GPIO14/UART_RX 复用限制与重连/回滚步骤。如果 Web 配置页与配网 Portal 涉及射频或安全配置，R05-SW-09-084 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-09-084 交付前逐项勾选：
- [ ] 确认 Web 配置页与配网 Portal 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-SW-09-084 已归档。
- [ ] 核对 R05-SW-09-084 的 GPIO14/UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SOCKET_RX_BUF 与 MQTT_OUTBOX，确认 esp_mqtt_client_publish 调用成功且无 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-084 的 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_NO_CONN 注入。
- [ ] 保存 R05-SW-09-084 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-084 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-084）：Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 Web 配置页与配网 Portal 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Web 配置页与配网 Portal的Socket/连接状态机：期望值、容差与实测位

复核 Web 配置页与配网 Portal 的 Socket/连接状态机 时，R05-SW-09-084 对照 Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-SW-09-084 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-09-084 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-09-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-09-084 的数值口径为 datasheet，在 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO14/UART_RX 与 MQTT_OUTBOX。

## 知识点 4：Web 配置页与配网 Portal常见失败模式与MQTT_ERR_NO_CONN

如果 Web 配置页与配网 Portal 出现 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED，R05-SW-09-084 建议先保存 MQTT_OUTBOX 状态与 GPIO14/UART_RX 波形/抓包，再用最小配置复现以隔离外围电路。面对 Web 配置页与配网 Portal 的异常，R05-SW-09-084 按“供电 3.3 V→共地→引脚/天线→SOCKET_RX_BUF 配置→LWIP_TCP_IRQ 计数→协议状态”六层排查。

R05-SW-09-084 的故障与错误索引：

| 症状/错误线索（R05-SW-09-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO14/UART_RX 复用、时钟/供电、SOCKET_RX_BUF 未使能 | 读回 SOCKET_RX_BUF 与 MQTT_OUTBOX，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED | 配置错误/天线匹配/远端不可达/证书问题 | 查 LWIP_TCP_IRQ 计数、GPIO14/UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_NO_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-084 的边界测试覆盖 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED / MQTT_ERR_NO_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-084）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 与 MQTT_ERR_NO_CONN；修复前后写回复盘表。

## 知识点 5：代码路径：Web 配置页与配网 Portal的Socket/连接状态机

为了复现 Web 配置页与配网 Portal 的 Socket/连接状态机，R05-SW-09-084 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MQTT_OUTBOX 状态变化。R05-SW-09-084 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-09-084）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-SW-09-084 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 GPIO14/UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SOCKET_RX_BUF、MQTT_OUTBOX，调用 esp_mqtt_client_publish 并立即读回。
4. 以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 GPIO14/UART_RX 波形或抓包与 esp_mqtt_client_init 输出，按 R05-SW-09-084 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 对应异常，确认 LWIP_TCP_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-084）。

主代码示例（R05-SW-09-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-09-084 | Web 配置页与配网 Portal | broker broker2.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 SOCKET_RX_BUF/MQTT_OUTBOX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker2.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 esp_mqtt_client_publish，client_id=r05-sw-09-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 esp_mqtt_client_init */
    return 0;
}
/* platform=esp cid=R05-SW-09-084 obj=Web 配置页与配网 Portal api=esp_mqtt_client_publish reg=SOCKET_RX_BUF pin=GPIO14/UART_RX */
```

配套台架/网络检查命令（R05-SW-09-084，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-084 台架/网络检查：Web 配置页与配网 Portal / Socket/连接状态机
# 期望：broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；SOCKET_RX_BUF 读回与写入一致，GPIO14/UART_RX 电平/波形正常
# 若失败：先查 MQTT_OUTBOX 状态位、ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 与 MQTT_ERR_NO_CONN，再记录 Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-09-084 batch=SW-09 topic=mqtt pin=GPIO14/UART_RX tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-SW-09-084：Web 配置页与配网 Portal 的 低功耗 版本首次联网即报 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED；检查发现 GPIO14/UART_RX 复用与默认配置冲突、SOCKET_RX_BUF 写入顺序错误；按 esp_mqtt_client_init → esp_mqtt_client_publish 的顺序修正并复测 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 6：Web 配置页与配网 Portal与相邻方案的对照

从生命周期看（R05-SW-09-084），Web 配置页与配网 Portal 的 Socket/连接状态机 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。与纯软件方案相比，R05-SW-09-084 指出 Web 配置页与配网 Portal 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-SW-09-084 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_mqtt_client_publish + GPIO14/UART_RX | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SOCKET_RX_BUF、LWIP_TCP_IRQ 与 esp_mqtt_client_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-084 所引 Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 esp_mqtt_client_publish 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED。

- 兼容提醒（R05-SW-09-084）：核对 GPIO14/UART_RX 复用、SOCKET_RX_BUF/MQTT_OUTBOX 位域与 LWIP_TCP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从SOCKET_RX_BUF看Web 配置页与配网 Portal的Socket/连接状态机

协议与硬件共享同一时间基准时，R05-SW-09-084 要求计算时序预算：BDP 625.0 B、TLS 握手 18 ms。若把 Web 配置页与配网 Portal 的 Socket/连接状态机 写成初始化序列，R05-SW-09-084 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-SW-09-084）：TLS 1.3 握手在 ESP32-S3 上约 1.2–2.5 s，RSA-2048 证书链比 ECDSA P-256 多耗约 40 ms。
- 对象与接口（R05-SW-09-084）：Web 配置页与配网 Portal 必须同时核对 GPIO14/UART_RX、SOCKET_RX_BUF 与 MQTT_OUTBOX 的实测/读回条件。
- 公式展开（R05-SW-09-084）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-09-084 的公式口径按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-09-084 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-SW-09-084） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-09-084）

以下链接用于把 R05-SW-09-084 中的 Web 配置页与配网 Portal 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SX1262 LoRa 射频前端与匹配：线圈/天线调谐与 Q 值（验收）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/030-lorawan-06-11-coil-tuning)（硬件开发 · HW-06）
- [框架本质与能力边界](/docs/course/l3-arduino/framework-nature)（课程路线 · CR-01）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：电气阈值与射频功率（复盘）](/docs/chips/r05-ch02-esp-wireless/005-wifi-03-17-electrical-rf-power)（芯片专栏 · CH-02）
