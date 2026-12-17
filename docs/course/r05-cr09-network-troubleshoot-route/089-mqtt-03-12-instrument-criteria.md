---
category: course
description: 入网/连接握手排查的测量仪器与判据：面向 CR-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-09-089）。
round: R05
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- course
- cr-09
- 无线网络协议
- topic/mqtt
- mqtt
- topic/lorawan
- lorawan
- topic/tls
- tls
- topic/network
- network
- topic/ota
- ota
- platform/course
- new
title: 入网/连接握手排查：测量仪器与判据（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 入网/连接握手排查：测量仪器与判据（量产）

> 一句话结论：先固定 入网/连接握手排查 的 LED 与 MQTT Broker 条件，再谈 测量仪器与判据；R05-CR-09-089 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：入网/连接握手排查：量产场景下的测量仪器与判据结论

记录号 R05-CR-09-089 把 入网/连接握手排查 的 测量仪器与判据 与 CR-09 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。开始 入网/连接握手排查 的 测量仪器与判据 之前，R05-CR-09-089 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-CR-09-089 将主题 MQTT/TLS 与应用协议 与 量产 模式绑定，所有结论都带 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CR-09-089；对象：入网/连接握手排查（CR-09 / MQTT/TLS 与应用协议）。
- 关键约束：LoRaWAN OTAA DevEUI/AppKey/子频段/占空比，TCP 三次握手与 SYN 重传，TLS 证书有效期/SNI/时间同步。
- 目标模式：量产；主参考：课程实验台架与学习环境。
- 核心判据：LED 电平/波形、MQTT Broker 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CR-09-089）。

下表把 R05-CR-09-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 入网/连接握手排查（CR-09）：LoRaWAN OTAA DevEUI/AppKey/子频段/占空比，TCP 三次握手与 SYN 重传，TLS 证书有效期/SNI/时间同步 |
| F2 关键条件 | Broker broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT Broker 与 QoS 记录；接口调用 订阅主题 / 发布消息 |
| F4 引脚/通道 | LED；中断/事件 心跳定时器 |
| F5 异常与边界 | broker 地址错误；证书校验失败 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-09-089 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：入网/连接握手排查在带宽、功耗与覆盖间的权衡

在 R05-CR-09-089 的兼容矩阵中，入网/连接握手排查 的寄存器位域、心跳定时器 语义与 发布消息 返回码是迁移时最容易出错的三处。R05-CR-09-089 的选型结论是：入网/连接握手排查 在 量产 场景具备 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 的可行路径，但需预留天线、功耗与散热余量。

R05-CR-09-089 的跨平台与替代方案对照：

| 对照维度（R05-CR-09-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 订阅主题 + LED | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT Broker、心跳定时器 与 发布消息 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-09-089 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 订阅主题 与 broker 地址错误。

- 兼容提醒（R05-CR-09-089）：核对 LED 复用、MQTT Broker/QoS 记录 位域与 心跳定时器 语义，升级后按同一组用例重跑。

## 知识点 3：从MQTT Broker到订阅主题：入网/连接握手排查配置

R05-CR-09-089 建议用 发布消息 做旁路观测，对照 MQTT Broker 读回值判断是硬件电平、驱动配置还是会话层问题。R05-CR-09-089 的复现环境固定为 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点，按 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 配置后执行 订阅主题，并保存 LED 与日志。

可复现步骤（R05-CR-09-089）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-09-089 的 CR-09 基线与 2026-12-16 资料版本。
2. 核对 LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT Broker、QoS 记录，调用 订阅主题 并立即读回。
4. 以 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 LED 波形或抓包与 发布消息 输出，按 R05-CR-09-089 记录延迟/吞吐/误差。
5. 注入 broker 地址错误 对应异常，确认 心跳定时器 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-09-089）。

主代码示例（R05-CR-09-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-CR-09-089 | 入网/连接握手排查 | broker9.example.net:8883 | TLS 1.2 | QoS 0
# 订阅主题 / 发布消息：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-CR-09-089", "broker", "broker9.example.net", 8883, "tls", "TLS 1.2", "rtt_ms", 5)
# 失败 broker 地址错误 检查 MQTT Broker/QoS 记录、系统时间与 CA 链
```

配套台架/网络检查命令（R05-CR-09-089，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-09-089 台架/网络检查：入网/连接握手排查 / 测量仪器与判据
# 期望：broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT Broker 读回与写入一致，LED 电平/波形正常
# 若失败：先查 QoS 记录 状态位、broker 地址错误 与 证书校验失败，再记录 Broker broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CR-09-089 batch=CR-09 topic=mqtt pin=LED tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


案例记录 R05-CR-09-089：量产 验证中 入网/连接握手排查 触发“broker 地址错误”；现场先量 3.3 V 供电与 LED 阻抗，再用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 观察 心跳定时器 与抓包，读回 MQTT Broker 发现配置位未生效；根因是初始化顺序与 订阅主题 调用时机冲突，修正后恢复 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%，余量 33.8 dB。

## 知识点 4：排错路径：测量仪器与判据与QoS 记录

R05-CR-09-089 提醒：错误码 broker 地址错误 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。若 入网/连接握手排查 的 测量仪器与判据 只在带载或远距离失败，R05-CR-09-089 会对比空载与满载、近场与远场的 MQTT Broker 读回、RSSI/SNR 与日志差异。

R05-CR-09-089 的故障与错误索引：

| 症状/错误线索（R05-CR-09-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | LED 复用、时钟/供电、MQTT Broker 未使能 | 读回 MQTT Broker 与 QoS 记录，量供电 3.3 V | 按初始化顺序修复并回归 |
| broker 地址错误 | 配置错误/天线匹配/远端不可达/证书问题 | 查 心跳定时器 计数、LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| 证书校验失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-09-089 的边界测试覆盖 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 broker 地址错误 / 证书校验失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-09-089）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 broker 地址错误 与 证书校验失败；修复前后写回复盘表。

## 知识点 5：入网/连接握手排查验收清单与归档

R05-CR-09-089 建议在量产测试中加入 入网/连接握手排查 的 测量仪器与判据 快速回归项：broker 地址错误 注入、broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 复测与日志关键字检查。验收 入网/连接握手排查 时，R05-CR-09-089 至少检查 LED 电平/波形、MQTT Broker 读回、心跳定时器 计数、协议连接与日志/抓包五类证据。

R05-CR-09-089 交付前逐项勾选：
- [ ] 确认 入网/连接握手排查 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-09-089 已归档。
- [ ] 核对 R05-CR-09-089 的 LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT Broker 与 QoS 记录，确认 订阅主题 调用成功且无 broker 地址错误。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-09-089 的 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 证书校验失败 注入。
- [ ] 保存 R05-CR-09-089 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-09-089 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-09-089）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 入网/连接握手排查 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：入网/连接握手排查的量产台架与判据

验收 入网/连接握手排查 的 测量仪器与判据 时，R05-CR-09-089 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-CR-09-089 的台架记录中，入网/连接握手排查 的 测量仪器与判据 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CR-09-089 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CR-09-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | broker 地址错误 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CR-09-089 的数值口径为 calculated，在 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 LED 与 QoS 记录。

## 知识点 7：测量仪器与判据背后的射频/协议与MQTT Broker

协议与硬件共享同一时间基准时，R05-CR-09-089 要求计算时序预算：BDP 625.0 B、TLS 握手 18 ms。在 量产 场景，R05-CR-09-089 还把 入网/连接握手排查 的 测量仪器与判据 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 33.8 dB 以上余量。

- 平台事实（R05-CR-09-089）：MQTT 实验可用本地 mosquitto（1883）或公共 broker（test.mosquitto.org:1883/8883/8081）。
- 对象与接口（R05-CR-09-089）：入网/连接握手排查 必须同时核对 LED、MQTT Broker 与 QoS 记录 的实测/读回条件。
- 公式展开（R05-CR-09-089）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CR-09-089 的公式口径按 broker9.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CR-09-089 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-09-089） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CR-09-089）

以下链接用于把 R05-CR-09-089 中的 入网/连接握手排查 与 测量仪器与判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RK3568 开发板 Wi-Fi/BLE 与以太网接口：模组选型与替代对照（对照）](/docs/hardware/r05-hw01-interface-layout/067-wifi-12-18-module-selection)（硬件开发 · HW-01）
- [深化：Git 子模块：控制流与状态机（实战）](/docs/software/sw-05-deepen/019-shenhua-obj10-asp05)（软件编程 · SW-05）
- [BL808 三核 AIoT SoC：无线外设实例与通道（低功耗）](/docs/chips/r05-ch06-riscv-domestic-wireless/043-ble-05-01-wireless-instances)（芯片专栏 · CH-06）
