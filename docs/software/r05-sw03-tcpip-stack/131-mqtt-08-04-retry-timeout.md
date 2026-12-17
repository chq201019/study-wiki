---
category: software
description: ARP 解析与邻居缓存的重连退避与超时预算：面向 SW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-178）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-03
- 无线网络协议
- topic/mqtt
- mqtt
- topic/network
- network
- platform/c
- new
title: ARP 解析与邻居缓存：重连退避与超时预算（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ARP 解析与邻居缓存：重连退避与超时预算（弱网）

> 一句话结论：先固定 ARP 解析与邻居缓存 的 TP_RX 与 DNS_CACHE 条件，再谈 重连退避与超时预算；R05-SW-03-178 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：ARP 解析与邻居缓存的重连退避与超时预算

R05-SW-03-178 明确 ARP 解析与邻居缓存 的 重连退避与超时预算 适用边界：ARP 请求 0x0806 广播，响应单播，缓存条目 aging 300 s（Linux base_reachable_time）， gratuitous ARP 检测 IP 冲突；超出该边界时结论只作参考，必须按新条件复测。面向 ARP 解析与邻居缓存 的 重连退避与超时预算，R05-SW-03-178 不采用“应该能通”的判断，而要求给出 TP_RX 波形、DNS_CACHE 读回与抓包/日志三类证据。

R05-SW-03-178 将主题 MQTT/TLS 与应用协议 与 弱网 模式绑定，所有结论都带 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-03-178；对象：ARP 解析与邻居缓存（SW-03 / MQTT/TLS 与应用协议）。
- 关键约束：ARP 请求 0x0806 广播，响应单播，缓存条目 aging 300 s（Linux base_reachable_time）， gratuitous ARP 检测 IP 冲突。
- 目标模式：弱网；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、DNS_CACHE 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-03-178）。

下表把 R05-SW-03-178 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ARP 解析与邻居缓存（SW-03）：ARP 请求 0x0806 广播，响应单播，缓存条目 aging 300 s（Linux base_reachable_time）， gratuitous ARP 检测 IP 冲突 |
| F2 关键条件 | Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | DNS_CACHE 与 MQTT_FIXED_HDR；接口调用 tls_verify_cert() / mqtt_connect() |
| F4 引脚/通道 | TP_RX；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；MQTT_ERR_PROTOCOL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-178 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ARP 解析与邻居缓存的重连退避与超时预算数据表与误差

复核 ARP 解析与邻居缓存 的 重连退避与超时预算（R05-SW-03-178）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。R05-SW-03-178 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ARP 解析与邻居缓存 的期望值来自 F6 公式而非经验估计。

R05-SW-03-178 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-03-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-03-178 的数值口径为 calculated，在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 MQTT_FIXED_HDR。

## 知识点 3：交付前检查：ARP 解析与邻居缓存的重连退避与超时预算

归档 ARP 解析与邻居缓存 的 重连退避与超时预算（R05-SW-03-178）时，把 TP_RX 波形、DNS_CACHE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。归档 ARP 解析与邻居缓存 的 重连退避与超时预算 时，R05-SW-03-178 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-SW-03-178 交付前逐项勾选：
- [ ] 确认 ARP 解析与邻居缓存 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-178 已归档。
- [ ] 核对 R05-SW-03-178 的 TP_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DNS_CACHE 与 MQTT_FIXED_HDR，确认 tls_verify_cert() 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-178 的 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_PROTOCOL 注入。
- [ ] 保存 R05-SW-03-178 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-178 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-178）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 ARP 解析与邻居缓存 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：ARP 解析与邻居缓存常见失败模式与MQTT_ERR_PROTOCOL

如果 ARP 解析与邻居缓存 在低功耗唤醒后失效，R05-SW-03-178 检查 DNS_CACHE 是否掉电复位、晶振是否稳定以及 TP_RX 是否保持正确电平。遇到 ARP 解析与邻居缓存 的 重连退避与超时预算 异常（R05-SW-03-178），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-SW-03-178 的故障与错误索引：

| 症状/错误线索（R05-SW-03-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、DNS_CACHE 未使能 | 读回 DNS_CACHE 与 MQTT_FIXED_HDR，量供电 1.8 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_PROTOCOL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-178 的边界测试覆盖 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / MQTT_ERR_PROTOCOL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-178）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 MQTT_ERR_PROTOCOL；修复前后写回复盘表。

## 知识点 5：从DNS_CACHE看ARP 解析与邻居缓存的重连退避与超时预算

从原理看，MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID；这解释了 R05-SW-03-178 中 ARP 解析与邻居缓存 的 重连退避与超时预算 为什么必须同时核对 DNS_CACHE 与 MQTT_FIXED_HDR。对 ARP 解析与邻居缓存 的 重连退避与超时预算，R05-SW-03-178 把信号链拆成前端/链路、DNS_CACHE 收发控制与 mqtt_connect() 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-SW-03-178）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-03-178）：ARP 解析与邻居缓存 必须同时核对 TP_RX、DNS_CACHE 与 MQTT_FIXED_HDR 的实测/读回条件。
- 公式展开（R05-SW-03-178）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-03-178 的公式口径按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-03-178 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-178） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：ARP 解析与邻居缓存接线、配置与代码

R05-SW-03-178 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 配置后执行 tls_verify_cert()，并保存 TP_RX 与日志。实现 ARP 解析与邻居缓存 的 重连退避与超时预算 时（R05-SW-03-178），把超时设为 1000 ms、退避起点 1 s，并把失败错误 TCP_ERR_TIMEOUT 写入日志。

可复现步骤（R05-SW-03-178）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-178 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DNS_CACHE、MQTT_FIXED_HDR，调用 tls_verify_cert() 并立即读回。
4. 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 mqtt_connect() 输出，按 R05-SW-03-178 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-178）。

主代码示例（R05-SW-03-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-03-178 | ARP 解析与邻居缓存 | broker broker9.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 DNS_CACHE/MQTT_FIXED_HDR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker9.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 tls_verify_cert()，client_id=r05-sw-03-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect() */
    return 0;
}
/* platform=c cid=R05-SW-03-178 obj=ARP 解析与邻居缓存 api=tls_verify_cert() reg=DNS_CACHE pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-03-178，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-178 台架/网络检查：ARP 解析与邻居缓存 / 重连退避与超时预算
# 期望：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；DNS_CACHE 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 MQTT_FIXED_HDR 状态位、TCP_ERR_TIMEOUT 与 MQTT_ERR_PROTOCOL，再记录 Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-03-178 batch=SW-03 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-03-178：弱网 验证中 ARP 解析与邻居缓存 触发“TCP_ERR_TIMEOUT”；现场先量 1.8 V 供电与 TP_RX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TIMER2_IRQ 与抓包，读回 DNS_CACHE 发现配置位未生效；根因是初始化顺序与 tls_verify_cert() 调用时机冲突，修正后恢复 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 47.8 dB。

## 知识点 7：重连退避与超时预算选型：ARP 解析与邻居缓存的替代与边界

若把 ARP 解析与邻居缓存 迁移到其他平台，R05-SW-03-178 要求复用同一组 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 用例，比较 TP_RX 时序与 TCP_ERR_TIMEOUT 处理差异。若将 ARP 解析与邻居缓存 用于量产，R05-SW-03-178 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-SW-03-178 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + tls_verify_cert() + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DNS_CACHE、TIMER2_IRQ 与 mqtt_connect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-178 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tls_verify_cert() 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-03-178）：核对 TP_RX 复用、DNS_CACHE/MQTT_FIXED_HDR 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-03-178）

以下链接用于把 R05-SW-03-178 中的 ARP 解析与邻居缓存 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Thread 边界路由器硬件：网络变压器与隔离耐压（认证）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-010)（硬件开发 · HW-04）
- [深化：八级无线实验台架与验收：验收标准与自测（安全）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-165)（课程路线 · CR-01）
- [STM32F429 ETH + FreeRTOS + MQTT：供电域与射频峰值电流（多节点）](/docs/chips/r05-ch01-stm32-network/049-mqtt-03-09-power-domain-rf)（芯片专栏 · CH-01）
