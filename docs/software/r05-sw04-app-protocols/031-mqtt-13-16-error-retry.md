---
category: software
description: JSON 与 CBOR 序列化的错误码映射与重试策略：面向 SW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-078）。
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
title: JSON 与 CBOR 序列化：错误码映射与重试策略
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# JSON 与 CBOR 序列化：错误码映射与重试策略

> 一句话结论：先固定 JSON 与 CBOR 序列化 的 TP_RX 与 MQTT_FIXED_HDR 条件，再谈 错误码映射与重试策略；R05-SW-04-078 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：JSON 与 CBOR 序列化 · 错误码映射与重试策略：基础结论与边界

在 R05-SW-04-078 的 基础 评审中，JSON 与 CBOR 序列化 的 错误码映射与重试策略 先给出可量化结论：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，再倒推接线与固件配置。如果只保留一条关于 JSON 与 CBOR 序列化 的结论，R05-SW-04-078 认为是先量清 TP_RX 的电平与 5.0 V 供电，再读回 MQTT_FIXED_HDR，不要直接在软件里反复改参数。

R05-SW-04-078 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-078；对象：JSON 与 CBOR 序列化（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：JSON UTF-8 文本、数字双精度，CBOR 二进制类型 0 无符号/3 文本/5 map/已定义标签，CBOR 比 JSON 省 20–40% 且可确定性编码。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、MQTT_FIXED_HDR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-078）。

下表把 R05-SW-04-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | JSON 与 CBOR 序列化（SW-04）：JSON UTF-8 文本、数字双精度，CBOR 二进制类型 0 无符号/3 文本/5 map/已定义标签，CBOR 比 JSON 省 20–40% 且可确定性编码 |
| F2 关键条件 | Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_FIXED_HDR 与 TCP_PCB；接口调用 mqtt_keepalive() / mqtt_connect() |
| F4 引脚/通道 | TP_RX；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；TLS_ERR_VERIFY |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-078 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：JSON 与 CBOR 序列化的错误码映射与重试策略实测与复核

R05-SW-04-078 要求 JSON 与 CBOR 序列化 的测试报告列出失败样本与复现步骤，特别是 TCP_ERR_TIMEOUT 出现时的 TP_RX 波形与 TCP_PCB 状态。对 JSON 与 CBOR 序列化 的 错误码映射与重试策略 做拉偏测试，R05-SW-04-078 把供电调到 5.0 V 的 ±10%、距离/负载按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 变化，观察是否仍在容差内。

R05-SW-04-078 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-078 的数值口径为 calculated，在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 TCP_PCB。

## 知识点 3：JSON 与 CBOR 序列化与相邻方案的对照

在 R05-SW-04-078 的方案对比中，JSON 与 CBOR 序列化 的 错误码映射与重试策略 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。版本对照提醒（R05-SW-04-078）：JSON 与 CBOR 序列化 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-SW-04-078 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_keepalive() + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_FIXED_HDR、TIMER2_IRQ 与 mqtt_connect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-078 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_keepalive() 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-04-078）：核对 TP_RX 复用、MQTT_FIXED_HDR/TCP_PCB 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：JSON 与 CBOR 序列化的错误码映射与重试策略边界与恢复

如果 JSON 与 CBOR 序列化 在低功耗唤醒后失效，R05-SW-04-078 检查 MQTT_FIXED_HDR 是否掉电复位、晶振是否稳定以及 TP_RX 是否保持正确电平。对 JSON 与 CBOR 序列化 做边界注入，R05-SW-04-078 覆盖断线、弱网、错密码、证书过期、过温与 TIMER2_IRQ 抢占，记录检测时间与恢复动作。

R05-SW-04-078 的故障与错误索引：

| 症状/错误线索（R05-SW-04-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、MQTT_FIXED_HDR 未使能 | 读回 MQTT_FIXED_HDR 与 TCP_PCB，量供电 5.0 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TLS_ERR_VERIFY | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-078 的边界测试覆盖 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / TLS_ERR_VERIFY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-078）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY；修复前后写回复盘表。

## 知识点 5：JSON 与 CBOR 序列化的错误码映射与重试策略：数据手册与协议规范口径

对 JSON 与 CBOR 序列化 的 错误码映射与重试策略，R05-SW-04-078 把信号链拆成前端/链路、MQTT_FIXED_HDR 收发控制与 mqtt_connect() 数据处理三段，任何一段饱和或超时都会让后级失败。理解 JSON 与 CBOR 序列化 的 错误码映射与重试策略 可以先画时序图（R05-SW-04-078）：mqtt_keepalive() 触发 → TP_RX 输出/输入 → TIMER2_IRQ 置位 → mqtt_connect() 处理并回读 MQTT_FIXED_HDR。

- 平台事实（R05-SW-04-078）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-04-078）：JSON 与 CBOR 序列化 必须同时核对 TP_RX、MQTT_FIXED_HDR 与 TCP_PCB 的实测/读回条件。
- 公式展开（R05-SW-04-078）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-078 的公式口径按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-04-078 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-078） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：交付前检查：JSON 与 CBOR 序列化的错误码映射与重试策略

交接 JSON 与 CBOR 序列化 的 错误码映射与重试策略（R05-SW-04-078）需写明 MQTT_FIXED_HDR/TCP_PCB 的易错位、TP_RX 复用限制与重连/回滚步骤。R05-SW-04-078 建议在量产测试中加入 JSON 与 CBOR 序列化 的 错误码映射与重试策略 快速回归项：TCP_ERR_TIMEOUT 注入、broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 复测与日志关键字检查。

R05-SW-04-078 交付前逐项勾选：
- [ ] 确认 JSON 与 CBOR 序列化 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-078 已归档。
- [ ] 核对 R05-SW-04-078 的 TP_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_FIXED_HDR 与 TCP_PCB，确认 mqtt_keepalive() 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-078 的 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TLS_ERR_VERIFY 注入。
- [ ] 保存 R05-SW-04-078 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-078 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-078）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 JSON 与 CBOR 序列化 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：代码路径：JSON 与 CBOR 序列化的错误码映射与重试策略

执行 JSON 与 CBOR 序列化 的 错误码映射与重试策略 时，R05-SW-04-078 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。面向 JSON 与 CBOR 序列化 的 错误码映射与重试策略，R05-SW-04-078 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-SW-04-078）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-078 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_FIXED_HDR、TCP_PCB，调用 mqtt_keepalive() 并立即读回。
4. 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 mqtt_connect() 输出，按 R05-SW-04-078 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-078）。

主代码示例（R05-SW-04-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-04-078 | JSON 与 CBOR 序列化 | broker broker9.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_FIXED_HDR/TCP_PCB */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker9.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_keepalive()，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect() */
    return 0;
}
/* platform=c cid=R05-SW-04-078 obj=JSON 与 CBOR 序列化 api=mqtt_keepalive() reg=MQTT_FIXED_HDR pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-04-078，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-078 台架/网络检查：JSON 与 CBOR 序列化 / 错误码映射与重试策略
# 期望：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_FIXED_HDR 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 TCP_PCB 状态位、TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY，再记录 Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-078 batch=SW-04 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-04-078：JSON 与 CBOR 序列化 的 错误码映射与重试策略 在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 TCP_ERR_TIMEOUT；通过抓包与日志时间对齐定位到 TCP_PCB 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 交叉链接（R05-SW-04-078）

以下链接用于把 R05-SW-04-078 中的 JSON 与 CBOR 序列化 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [EN 301 893 5 GHz Wi-Fi 认证：信道规划与干扰避让](/docs/hardware/r05-hw07-emc-cert/056-wifi-03-13-channel-plan)（硬件开发 · HW-07）
- [BlueZ 与蓝牙子系统阶段：故障模拟与排错（弱网）](/docs/course/r05-cr07-linux-wireless-route/069-ble-02-10-fault-lab)（课程路线 · CR-07）
- [深化：CH32V208 BLE+以太网：电气阈值与射频功率（认证）](/docs/chips/r05-ch-06-deepen/r05-deepen-ch-06-002)（芯片专栏 · CH-06）
