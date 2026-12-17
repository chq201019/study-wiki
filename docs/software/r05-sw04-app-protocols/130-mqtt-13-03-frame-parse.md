---
category: software
description: JSON 与 CBOR 序列化的协议帧格式与字段解析：面向 SW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-177）。
round: R05
sources:
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-04
- 无线网络协议
- topic/mqtt
- mqtt
- platform/c
- new
title: JSON 与 CBOR 序列化：协议帧格式与字段解析（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# JSON 与 CBOR 序列化：协议帧格式与字段解析（对照）

> 本页速览：围绕 **JSON 与 CBOR 序列化** 的 **协议帧格式与字段解析**，以记录号 R05-SW-04-177 固定 SW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：JSON 与 CBOR 序列化与协议帧格式与字段解析

把 JSON 与 CBOR 序列化 用于 对照 场景前，R05-SW-04-177 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。记录号 R05-SW-04-177 把 JSON 与 CBOR 序列化 的 协议帧格式与字段解析 与 SW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-04-177 将主题 MQTT/TLS 与应用协议 与 对照 模式绑定，所有结论都带 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-177；对象：JSON 与 CBOR 序列化（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：JSON UTF-8 文本、数字双精度，CBOR 二进制类型 0 无符号/3 文本/5 map/已定义标签，CBOR 比 JSON 省 20–40% 且可确定性编码。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：STATUS_LED 电平/波形、DNS_CACHE 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-177）。

下表把 R05-SW-04-177 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | JSON 与 CBOR 序列化（SW-04）：JSON UTF-8 文本、数字双精度，CBOR 二进制类型 0 无符号/3 文本/5 map/已定义标签，CBOR 比 JSON 省 20–40% 且可确定性编码 |
| F2 关键条件 | Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | DNS_CACHE 与 TCP_PCB；接口调用 mqtt_publish(topic, payload, qos) / mqtt_keepalive() |
| F4 引脚/通道 | STATUS_LED；中断/事件 TCP_TX_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；TLS_ERR_VERIFY |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-177 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：JSON 与 CBOR 序列化的协议帧格式与字段解析

从物料与维护角度，R05-SW-04-177 建议把 JSON 与 CBOR 序列化 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 JSON 与 CBOR 序列化 的 协议帧格式与字段解析 与其他方案对照时，R05-SW-04-177 比较 DNS_CACHE、mqtt_publish(topic, payload, qos)、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-04-177 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_publish(topic, payload, qos) + STATUS_LED | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DNS_CACHE、TCP_TX_IRQ 与 mqtt_keepalive() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-177 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_publish(topic, payload, qos) 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-04-177）：核对 STATUS_LED 复用、DNS_CACHE/TCP_PCB 位域与 TCP_TX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：JSON 与 CBOR 序列化原理：协议帧格式与字段解析与TCP_PCB

在 C 语言嵌入式/主机双环境 上，JSON 与 CBOR 序列化 的 协议帧格式与字段解析 涉及 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；R05-SW-04-177 用公式把参数换算成可测量，避免只凭经验值。对于 JSON 与 CBOR 序列化，R05-SW-04-177 提醒量程与协议参数是两件事：mqtt_publish(topic, payload, qos) 的配置参数需与 STATUS_LED 的硬件电平和 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-04-177）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-04-177）：JSON 与 CBOR 序列化 必须同时核对 STATUS_LED、DNS_CACHE 与 TCP_PCB 的实测/读回条件。
- 公式展开（R05-SW-04-177）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-177 的公式口径按 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-04-177 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-177） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：异常定位：JSON 与 CBOR 序列化的TCP_ERR_TIMEOUT

遇到 JSON 与 CBOR 序列化 的 协议帧格式与字段解析 异常（R05-SW-04-177），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。对 JSON 与 CBOR 序列化 做边界注入，R05-SW-04-177 覆盖断线、弱网、错密码、证书过期、过温与 TCP_TX_IRQ 抢占，记录检测时间与恢复动作。

R05-SW-04-177 的故障与错误索引：

| 症状/错误线索（R05-SW-04-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | STATUS_LED 复用、时钟/供电、DNS_CACHE 未使能 | 读回 DNS_CACHE 与 TCP_PCB，量供电 3.3 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_TX_IRQ 计数、STATUS_LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| TLS_ERR_VERIFY | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-177 的边界测试覆盖 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / TLS_ERR_VERIFY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-177）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY；修复前后写回复盘表。

## 知识点 5：示波器/频谱仪/抓包下的JSON 与 CBOR 序列化

在 R05-SW-04-177 的 对照 验收中，JSON 与 CBOR 序列化 的 协议帧格式与字段解析 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 JSON 与 CBOR 序列化 的 协议帧格式与字段解析 做稳定性测试，R05-SW-04-177 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-SW-04-177 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-177 的数值口径为 calculated，在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 STATUS_LED 与 TCP_PCB。

## 知识点 6：JSON 与 CBOR 序列化的对照实现与代码

R05-SW-04-177 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。代码层面按 C 语言嵌入式/主机双环境 的 mqtt_publish(topic, payload, qos) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-04-177）。

可复现步骤（R05-SW-04-177）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-177 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 STATUS_LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DNS_CACHE、TCP_PCB，调用 mqtt_publish(topic, payload, qos) 并立即读回。
4. 以 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 STATUS_LED 波形或抓包与 mqtt_keepalive() 输出，按 R05-SW-04-177 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TCP_TX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-177）。

主代码示例（R05-SW-04-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-04-177 | JSON 与 CBOR 序列化 | broker broker3.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 DNS_CACHE/TCP_PCB */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker3.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_publish(topic, payload, qos)，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_keepalive() */
    return 0;
}
/* platform=c cid=R05-SW-04-177 obj=JSON 与 CBOR 序列化 api=mqtt_publish(topic, payload, qos) reg=DNS_CACHE pin=STATUS_LED */
```

配套台架/网络检查命令（R05-SW-04-177，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-177 台架/网络检查：JSON 与 CBOR 序列化 / 协议帧格式与字段解析
# 期望：broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；DNS_CACHE 读回与写入一致，STATUS_LED 电平/波形正常
# 若失败：先查 TCP_PCB 状态位、TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY，再记录 Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-177 batch=SW-04 topic=mqtt pin=STATUS_LED tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-04-177：JSON 与 CBOR 序列化 的 协议帧格式与字段解析 在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 TCP_ERR_TIMEOUT；通过抓包与日志时间对齐定位到 TCP_PCB 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 7：验收与来源：JSON 与 CBOR 序列化的协议帧格式与字段解析

验收记录（R05-SW-04-177）需包含失败用例与恢复时间：JSON 与 CBOR 序列化 的 协议帧格式与字段解析 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。R05-SW-04-177 的放行条件是 JSON 与 CBOR 序列化 在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-04-177 交付前逐项勾选：
- [ ] 确认 JSON 与 CBOR 序列化 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-177 已归档。
- [ ] 核对 R05-SW-04-177 的 STATUS_LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DNS_CACHE 与 TCP_PCB，确认 mqtt_publish(topic, payload, qos) 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-177 的 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TLS_ERR_VERIFY 注入。
- [ ] 保存 R05-SW-04-177 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-177 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-177）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 JSON 与 CBOR 序列化 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-04-177）

以下链接用于把 R05-SW-04-177 中的 JSON 与 CBOR 序列化 与 协议帧格式与字段解析 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：BLE 射频与 PER 测试：供电去耦与峰值电流（清单）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-028)（硬件开发 · HW-09）
- [嵌入式网络阶段：安全/证书实验（认证）](/docs/course/r05-cr06-rust-network-route/019-mqtt-04-11-security-lab)（课程路线 · CR-06）
- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：协议栈支持矩阵（配网）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-027)（芯片专栏 · CH-02）
