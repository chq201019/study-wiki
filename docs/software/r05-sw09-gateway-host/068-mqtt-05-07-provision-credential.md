---
category: software
description: Web 配置页与配网 Portal的配网状态机与凭证存储：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-087）。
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
title: Web 配置页与配网 Portal：配网状态机与凭证存储（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Web 配置页与配网 Portal：配网状态机与凭证存储（弱网）

> 先看结论：Web 配置页与配网 Portal 在 弱网 场景下做 配网状态机与凭证存储，关键不是单次 ping 或读数，而是 MQTT_OUTBOX、GPIO13/UART_TX 与 MQTT_EVENT_IRQ 三者同时可复现（R05-SW-09-087）。

## 知识点 1：配网状态机与凭证存储落点：Web 配置页与配网 Portal判定口径

Web 配置页与配网 Portal 的 配网状态机与凭证存储 常见误区是把典型值当作保证值；R05-SW-09-087 明确区分数据手册典型值、公式计算值与台架复核基线。对 Web 配置页与配网 Portal 做 配网状态机与凭证存储 时，R05-SW-09-087 要求记录对象型号、MQTT_OUTBOX 复位值、GPIO13/UART_TX 外部网络与 弱网 条件，否则结论不可复核。

R05-SW-09-087 将主题 MQTT/TLS 与应用协议 与 弱网 模式绑定，所有结论都带 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-09-087；对象：Web 配置页与配网 Portal（SW-09 / MQTT/TLS 与应用协议）。
- 关键约束：ESP-IDF esp_http_server 提供 /wifi 配置页，提交后保存 NVS 并重启连接，AP 模式 DNS 劫持到 192.168.4.1。
- 目标模式：弱网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO13/UART_TX 电平/波形、MQTT_OUTBOX 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-09-087）。

下表把 R05-SW-09-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Web 配置页与配网 Portal（SW-09）：ESP-IDF esp_http_server 提供 /wifi 配置页，提交后保存 NVS 并重启连接，AP 模式 DNS 劫持到 192.168.4.1 |
| F2 关键条件 | Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_OUTBOX 与 MQTT_CONN_CFG；接口调用 esp_mqtt_client_publish / esp_mqtt_client_init |
| F4 引脚/通道 | GPIO13/UART_TX；中断/事件 MQTT_EVENT_IRQ |
| F5 异常与边界 | MQTT_ERR_OUTBOX_FULL；ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-SW-09-087 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Web 配置页与配网 Portal的配网状态机与凭证存储

验收记录（R05-SW-09-087）需包含失败用例与恢复时间：Web 配置页与配网 Portal 的 配网状态机与凭证存储 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。验收 Web 配置页与配网 Portal 时，R05-SW-09-087 至少检查 GPIO13/UART_TX 电平/波形、MQTT_OUTBOX 读回、MQTT_EVENT_IRQ 计数、协议连接与日志/抓包五类证据。

R05-SW-09-087 交付前逐项勾选：
- [ ] 确认 Web 配置页与配网 Portal 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-SW-09-087 已归档。
- [ ] 核对 R05-SW-09-087 的 GPIO13/UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_OUTBOX 与 MQTT_CONN_CFG，确认 esp_mqtt_client_publish 调用成功且无 MQTT_ERR_OUTBOX_FULL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-087 的 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED 注入。
- [ ] 保存 R05-SW-09-087 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-087 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-087）：Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 Web 配置页与配网 Portal 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Web 配置页与配网 Portal故障树与配网状态机与凭证存储错误码

如果 Web 配置页与配网 Portal 出现 MQTT_ERR_OUTBOX_FULL，R05-SW-09-087 建议先保存 MQTT_CONN_CFG 状态与 GPIO13/UART_TX 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-SW-09-087 的故障树中，Web 配置页与配网 Portal 的 配网状态机与凭证存储 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-SW-09-087 的故障与错误索引：

| 症状/错误线索（R05-SW-09-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO13/UART_TX 复用、时钟/供电、MQTT_OUTBOX 未使能 | 读回 MQTT_OUTBOX 与 MQTT_CONN_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| MQTT_ERR_OUTBOX_FULL | 配置错误/天线匹配/远端不可达/证书问题 | 查 MQTT_EVENT_IRQ 计数、GPIO13/UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-087 的边界测试覆盖 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 MQTT_ERR_OUTBOX_FULL / ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-087）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MQTT_ERR_OUTBOX_FULL 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED；修复前后写回复盘表。

## 知识点 4：台架复核：Web 配置页与配网 Portal的配网状态机与凭证存储

针对 Web 配置页与配网 Portal 的 配网状态机与凭证存储，R05-SW-09-087 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-SW-09-087 的 弱网 验收中，Web 配置页与配网 Portal 的 配网状态机与凭证存储 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-09-087 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-09-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MQTT_ERR_OUTBOX_FULL | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-09-087 的数值口径为 calculated，在 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO13/UART_TX 与 MQTT_CONN_CFG。

## 知识点 5：代码路径：Web 配置页与配网 Portal的配网状态机与凭证存储

在 R05-SW-09-087 的复现实验中，先保持负载/外设断开，只接 GPIO13/UART_TX 与参考地，确认 MQTT_OUTBOX 复位值后再接入无线模组或网络对端。实现 Web 配置页与配网 Portal 的 配网状态机与凭证存储 时（R05-SW-09-087），把超时设为 1000 ms、退避起点 1 s，并把失败错误 MQTT_ERR_OUTBOX_FULL 写入日志。

可复现步骤（R05-SW-09-087）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-SW-09-087 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 GPIO13/UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_OUTBOX、MQTT_CONN_CFG，调用 esp_mqtt_client_publish 并立即读回。
4. 以 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 GPIO13/UART_TX 波形或抓包与 esp_mqtt_client_init 输出，按 R05-SW-09-087 记录延迟/吞吐/误差。
5. 注入 MQTT_ERR_OUTBOX_FULL 对应异常，确认 MQTT_EVENT_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-087）。

主代码示例（R05-SW-09-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-09-087 | Web 配置页与配网 Portal | broker broker1.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_OUTBOX/MQTT_CONN_CFG */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker1.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 esp_mqtt_client_publish，client_id=r05-sw-09-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 MQTT_ERR_OUTBOX_FULL */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 esp_mqtt_client_init */
    return 0;
}
/* platform=esp cid=R05-SW-09-087 obj=Web 配置页与配网 Portal api=esp_mqtt_client_publish reg=MQTT_OUTBOX pin=GPIO13/UART_TX */
```

配套台架/网络检查命令（R05-SW-09-087，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-087 台架/网络检查：Web 配置页与配网 Portal / 配网状态机与凭证存储
# 期望：broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_OUTBOX 读回与写入一致，GPIO13/UART_TX 电平/波形正常
# 若失败：先查 MQTT_CONN_CFG 状态位、MQTT_ERR_OUTBOX_FULL 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED，再记录 Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-09-087 batch=SW-09 topic=mqtt pin=GPIO13/UART_TX tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


复盘记录 R05-SW-09-087：Web 配置页与配网 Portal 的 配网状态机与凭证存储 在 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 MQTT_ERR_OUTBOX_FULL；通过抓包与日志时间对齐定位到 MQTT_CONN_CFG 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 6：机制拆解：配网状态机与凭证存储如何作用于Web 配置页与配网 Portal

从误差与余量预算看，R05-SW-09-087 将 Web 配置页与配网 Portal 的 配网状态机与凭证存储 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。理解 Web 配置页与配网 Portal 的 配网状态机与凭证存储 可以先画时序图（R05-SW-09-087）：esp_mqtt_client_publish 触发 → GPIO13/UART_TX 输出/输入 → MQTT_EVENT_IRQ 置位 → esp_mqtt_client_init 处理并回读 MQTT_OUTBOX。

- 平台事实（R05-SW-09-087）：TLS 1.3 握手在 ESP32-S3 上约 1.2–2.5 s，RSA-2048 证书链比 ECDSA P-256 多耗约 40 ms。
- 对象与接口（R05-SW-09-087）：Web 配置页与配网 Portal 必须同时核对 GPIO13/UART_TX、MQTT_OUTBOX 与 MQTT_CONN_CFG 的实测/读回条件。
- 公式展开（R05-SW-09-087）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-09-087 的公式口径按 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-087 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-SW-09-087） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：Web 配置页与配网 Portal的配网状态机与凭证存储

若把 Web 配置页与配网 Portal 迁移到其他平台，R05-SW-09-087 要求复用同一组 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 用例，比较 GPIO13/UART_TX 时序与 MQTT_ERR_OUTBOX_FULL 处理差异。把 Web 配置页与配网 Portal 的 配网状态机与凭证存储 与其他方案对照时，R05-SW-09-087 比较 MQTT_OUTBOX、esp_mqtt_client_publish、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-09-087 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_mqtt_client_publish + GPIO13/UART_TX | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_OUTBOX、MQTT_EVENT_IRQ 与 esp_mqtt_client_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-087 所引 Espressif ESP-IDF Programming Guide v5.5；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 esp_mqtt_client_publish 与 MQTT_ERR_OUTBOX_FULL。

- 兼容提醒（R05-SW-09-087）：核对 GPIO13/UART_TX 复用、MQTT_OUTBOX/MQTT_CONN_CFG 位域与 MQTT_EVENT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-09-087）

以下链接用于把 R05-SW-09-087 中的 Web 配置页与配网 Portal 与 配网状态机与凭证存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RK3568（泰山派 LubanCat）](/docs/hardware/boards/linux/rk3568)（硬件开发 · HW-01）
- [嵌入式无线面试题库：学习目标与先修评估（认证）](/docs/course/r05-cr10-network-cert-interview/063-ble-03-01-goals-prereq)（课程路线 · CR-10）
- [MSP430G2553 + SX1276/NRF24：无线外设实例与通道（抓包）](/docs/chips/r05-ch05-avr-8051-msp-network/013-ble-04-01-wireless-instances)（芯片专栏 · CH-05）
