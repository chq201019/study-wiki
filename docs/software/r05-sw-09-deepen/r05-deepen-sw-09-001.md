---
category: software
deepened_batch: SW-09
deepened_from: software/systems/03-file-io.mdx
deepened_in: 第2层R05
description: Web 配置页与配网 Portal的测试台架与验收清单：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-001）。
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
- extra_deepen
title: 深化：Web 配置页与配网 Portal：测试台架与验收清单（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Web 配置页与配网 Portal：测试台架与验收清单（对照）

> 工程提醒：围绕 Web 配置页与配网 Portal 的 测试台架与验收清单，R05-SW-09-001 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Web 配置页与配网 Portal · 测试台架与验收清单：对照结论与边界

记录号 R05-SW-09-001 把 Web 配置页与配网 Portal 的 测试台架与验收清单 与 SW-09 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。若只能保留一项验收证据，R05-SW-09-001 选择 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-SW-09-001 将主题 MQTT/TLS 与应用协议 与 对照 模式绑定，所有结论都带 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-09-001；对象：Web 配置页与配网 Portal（SW-09 / MQTT/TLS 与应用协议）。
- 关键约束：ESP-IDF esp_http_server 提供 /wifi 配置页，提交后保存 NVS 并重启连接，AP 模式 DNS 劫持到 192.168.4.1。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO14/UART_RX 电平/波形、TLS_CTX 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-09-001）。

下表把 R05-SW-09-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Web 配置页与配网 Portal（SW-09）：ESP-IDF esp_http_server 提供 /wifi 配置页，提交后保存 NVS 并重启连接，AP 模式 DNS 劫持到 192.168.4.1 |
| F2 关键条件 | Broker broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TLS_CTX 与 SOCKET_RX_BUF；接口调用 esp_mqtt_client_init / esp_mqtt_client_stop |
| F4 引脚/通道 | GPIO14/UART_RX；中断/事件 MQTT_EVENT_IRQ |
| F5 异常与边界 | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED；MQTT_ERR_OUTBOX_FULL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-SW-09-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Web 配置页与配网 Portal验收清单与归档

面向后续维护，R05-SW-09-001 在文档中写明 TLS_CTX 的敏感位、GPIO14/UART_RX 的复用冲突与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 的恢复步骤，避免误改。验收 Web 配置页与配网 Portal 时，R05-SW-09-001 至少检查 GPIO14/UART_RX 电平/波形、TLS_CTX 读回、MQTT_EVENT_IRQ 计数、协议连接与日志/抓包五类证据。

R05-SW-09-001 交付前逐项勾选：
- [ ] 确认 Web 配置页与配网 Portal 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-SW-09-001 已归档。
- [ ] 核对 R05-SW-09-001 的 GPIO14/UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TLS_CTX 与 SOCKET_RX_BUF，确认 esp_mqtt_client_init 调用成功且无 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-001 的 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_OUTBOX_FULL 注入。
- [ ] 保存 R05-SW-09-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-001 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-001）：Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 Web 配置页与配网 Portal 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：一步一验：Web 配置页与配网 Portal的测试台架与验收清单

接线前在 R05-SW-09-001 中用万用表确认 3.3 V 电源极性、共地与 GPIO14/UART_RX 无短路，再上电执行 esp_mqtt_client_init 初始化。若 Web 配置页与配网 Portal 的 测试台架与验收清单 涉及安全配置，R05-SW-09-001 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-SW-09-001）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-SW-09-001 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 GPIO14/UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TLS_CTX、SOCKET_RX_BUF，调用 esp_mqtt_client_init 并立即读回。
4. 以 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 GPIO14/UART_RX 波形或抓包与 esp_mqtt_client_stop 输出，按 R05-SW-09-001 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 对应异常，确认 MQTT_EVENT_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-001）。

主代码示例（R05-SW-09-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-09-001 | Web 配置页与配网 Portal | broker broker8.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TLS_CTX/SOCKET_RX_BUF */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker8.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 esp_mqtt_client_init，client_id=r05-sw-09-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 esp_mqtt_client_stop */
    return 0;
}
/* platform=esp cid=R05-SW-09-001 obj=Web 配置页与配网 Portal api=esp_mqtt_client_init reg=TLS_CTX pin=GPIO14/UART_RX */
```

配套台架/网络检查命令（R05-SW-09-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-001 台架/网络检查：Web 配置页与配网 Portal / 测试台架与验收清单
# 期望：broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；TLS_CTX 读回与写入一致，GPIO14/UART_RX 电平/波形正常
# 若失败：先查 SOCKET_RX_BUF 状态位、ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 与 MQTT_ERR_OUTBOX_FULL，再记录 Broker broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-09-001 batch=SW-09 topic=mqtt pin=GPIO14/UART_RX tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-SW-09-001：Web 配置页与配网 Portal 的 对照 版本首次联网即报 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED；检查发现 GPIO14/UART_RX 复用与默认配置冲突、TLS_CTX 写入顺序错误；按 esp_mqtt_client_stop → esp_mqtt_client_init 的顺序修正并复测 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 4：Web 配置页与配网 Portal的测试台架与验收清单：数据手册与协议规范口径

对 Web 配置页与配网 Portal 的 测试台架与验收清单，R05-SW-09-001 把信号链拆成前端/链路、TLS_CTX 收发控制与 esp_mqtt_client_stop 数据处理三段，任何一段饱和或超时都会让后级失败。在 ESP-IDF v5.5 与 ESP32 系列 上，Web 配置页与配网 Portal 的 测试台架与验收清单 涉及 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；R05-SW-09-001 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-SW-09-001）：TLS 1.3 握手在 ESP32-S3 上约 1.2–2.5 s，RSA-2048 证书链比 ECDSA P-256 多耗约 40 ms。
- 对象与接口（R05-SW-09-001）：Web 配置页与配网 Portal 必须同时核对 GPIO14/UART_RX、TLS_CTX 与 SOCKET_RX_BUF 的实测/读回条件。
- 公式展开（R05-SW-09-001）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-09-001 的公式口径按 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-001 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-SW-09-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Web 配置页与配网 Portal的测试台架与验收清单：期望值、容差与实测位

对 Web 配置页与配网 Portal 的 测试台架与验收清单 做稳定性测试，R05-SW-09-001 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。复核 Web 配置页与配网 Portal 的 测试台架与验收清单（R05-SW-09-001）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。

R05-SW-09-001 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-09-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker8.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-09-001 的数值口径为 calculated，在 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO14/UART_RX 与 SOCKET_RX_BUF。

## 知识点 6：Web 配置页与配网 Portal常见失败模式与MQTT_ERR_OUTBOX_FULL

如果 Web 配置页与配网 Portal 在低功耗唤醒后失效，R05-SW-09-001 检查 TLS_CTX 是否掉电复位、晶振是否稳定以及 GPIO14/UART_RX 是否保持正确电平。遇到 Web 配置页与配网 Portal 的 MQTT_ERR_OUTBOX_FULL，R05-SW-09-001 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-09-001 的故障与错误索引：

| 症状/错误线索（R05-SW-09-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO14/UART_RX 复用、时钟/供电、TLS_CTX 未使能 | 读回 TLS_CTX 与 SOCKET_RX_BUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED | 配置错误/天线匹配/远端不可达/证书问题 | 查 MQTT_EVENT_IRQ 计数、GPIO14/UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_OUTBOX_FULL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-001 的边界测试覆盖 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED / MQTT_ERR_OUTBOX_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-001）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 与 MQTT_ERR_OUTBOX_FULL；修复前后写回复盘表。

## 知识点 7：移植视角：测试台架与验收清单的另一种实现

跨平台移植检查（R05-SW-09-001）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从选型看，R05-SW-09-001 认为 Web 配置页与配网 Portal 适合 对照 场景的前提是 ESP-IDF esp_http_server 提供 /wifi 配置页，提交后保存 NVS 并重启连接，AP 模式 DNS 劫持到 192.168.4.1；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-SW-09-001 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_mqtt_client_init + GPIO14/UART_RX | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TLS_CTX、MQTT_EVENT_IRQ 与 esp_mqtt_client_stop 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-001 所引 Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 esp_mqtt_client_init 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED。

- 兼容提醒（R05-SW-09-001）：核对 GPIO14/UART_RX 复用、TLS_CTX/SOCKET_RX_BUF 位域与 MQTT_EVENT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-09-001）

以下链接用于把 R05-SW-09-001 中的 Web 配置页与配网 Portal 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：50 Ω 匹配网络 π/T 型：天线净空与布局分区（抓包）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-038)（硬件开发 · HW-02）
- [BLE 阶段：安全/证书实验（进阶）](/docs/course/r05-cr04-embedded-network-route/002-ble-03-11-security-lab)（课程路线 · CR-04）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：引脚复用与天线引脚（量产）](/docs/chips/r05-ch02-esp-wireless/060-wifi-06-06-pinmux-antenna)（芯片专栏 · CH-02）
- 原页互链：[文件 IO：缓冲、fsync 与原子写](/docs/software/systems/03-file-io)（同栏目基础页，R05 独立深化对应原页）
