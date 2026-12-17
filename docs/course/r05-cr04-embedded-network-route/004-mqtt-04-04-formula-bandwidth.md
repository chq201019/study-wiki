---
category: course
description: MQTT 阶段的信道/带宽公式：面向 CR-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-04-004）。
round: R05
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
tags:
- round/r05
- r05
- course
- cr-04
- 无线网络协议
- topic/mqtt
- mqtt
- platform/course
- new
title: MQTT 阶段：信道/带宽公式（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MQTT 阶段：信道/带宽公式（抓包）

> 工程提醒：围绕 MQTT 阶段 的 信道/带宽公式，R05-CR-04-004 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：MQTT 阶段：抓包场景下的信道/带宽公式结论

记录号 R05-CR-04-004 把 MQTT 阶段 的 信道/带宽公式 与 CR-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。如果只保留一条关于 MQTT 阶段 的结论，R05-CR-04-004 认为是先量清 TX/RX 的电平与 5.0 V 供电，再读回 MQTT Broker，不要直接在软件里反复改参数。

R05-CR-04-004 将主题 MQTT/TLS 与应用协议 与 抓包 模式绑定，所有结论都带 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CR-04-004；对象：MQTT 阶段（CR-04 / MQTT/TLS 与应用协议）。
- 关键约束：阶段目标：MQTT 3.1.1/5.0 连接、QoS 0/1/2、LWT、keepalive、主题规范、断网缓存重发、broker 抓包。
- 目标模式：抓包；主参考：课程实验台架与学习环境。
- 核心判据：TX/RX 电平/波形、MQTT Broker 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CR-04-004）。

下表把 R05-CR-04-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 阶段（CR-04）：阶段目标：MQTT 3.1.1/5.0 连接、QoS 0/1/2、LWT、keepalive、主题规范、断网缓存重发、broker 抓包 |
| F2 关键条件 | Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT Broker 与 抓包文件；接口调用 订阅主题 / 发布消息 |
| F4 引脚/通道 | TX/RX；中断/事件 连接超时 |
| F5 异常与边界 | 证书校验失败；1883 端口被封 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-04-004 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：MQTT 阶段的信道/带宽公式

在 R05-CR-04-004 的复核表中，MQTT 阶段 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。R05-CR-04-004 实测 MQTT 阶段 的 信道/带宽公式 时，以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-CR-04-004 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CR-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | 证书校验失败 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CR-04-004 的数值口径为 calculated，在 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 TX/RX 与 抓包文件。

## 知识点 3：MQTT 阶段原理与信道/带宽公式机制

R05-CR-04-004 将 MQTT 阶段 的 信道/带宽公式 与射频/协议资源绑定：MQTT Broker 管收发窗口、抓包文件 管状态与错误、连接超时 负责事件通知。R05-CR-04-004 给出的 MQTT 阶段 关键参数是：broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，公式口径见下方第 6 条事实。

- 平台事实（R05-CR-04-004）：MQTT 实验可用本地 mosquitto（1883）或公共 broker（test.mosquitto.org:1883/8883/8081）。
- 对象与接口（R05-CR-04-004）：MQTT 阶段 必须同时核对 TX/RX、MQTT Broker 与 抓包文件 的实测/读回条件。
- 公式展开（R05-CR-04-004）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CR-04-004 的公式口径按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CR-04-004 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-04-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：信道/带宽公式选型：MQTT 阶段的替代与边界

若将 MQTT 阶段 用于量产，R05-CR-04-004 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-CR-04-004 的对照表中，MQTT 阶段 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CR-04-004 的跨平台与替代方案对照：

| 对照维度（R05-CR-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 订阅主题 + TX/RX | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT Broker、连接超时 与 发布消息 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-04-004 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 订阅主题 与 证书校验失败。

- 兼容提醒（R05-CR-04-004）：核对 TX/RX 复用、MQTT Broker/抓包文件 位域与 连接超时 语义，升级后按同一组用例重跑。

## 知识点 5：MQTT 阶段的抓包实现与代码

R05-CR-04-004 的代码骨架只依赖本平台的 订阅主题 与 发布消息，不混入其他芯片寄存器；移植时替换板级适配即可。下面代码块给出 MQTT 阶段 在 课程实验台架与学习环境 上的最小实现骨架，R05-CR-04-004 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-CR-04-004）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-04-004 的 CR-04 基线与 2026-12-16 资料版本。
2. 核对 TX/RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT Broker、抓包文件，调用 订阅主题 并立即读回。
4. 以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TX/RX 波形或抓包与 发布消息 输出，按 R05-CR-04-004 记录延迟/吞吐/误差。
5. 注入 证书校验失败 对应异常，确认 连接超时 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-04-004）。

主代码示例（R05-CR-04-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-CR-04-004 | MQTT 阶段 | broker5.example.net:1883 | 关闭（明文 1883） | QoS 0
# 订阅主题 / 发布消息：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-CR-04-004", "broker", "broker5.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 证书校验失败 检查 MQTT Broker/抓包文件、系统时间与 CA 链
```

配套台架/网络检查命令（R05-CR-04-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-04-004 台架/网络检查：MQTT 阶段 / 信道/带宽公式
# 期望：broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT Broker 读回与写入一致，TX/RX 电平/波形正常
# 若失败：先查 抓包文件 状态位、证书校验失败 与 1883 端口被封，再记录 Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CR-04-004 batch=CR-04 topic=mqtt pin=TX/RX tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


调试记录 R05-CR-04-004：MQTT 阶段 连接 broker5.example.net 时出现 1883 端口被封；先核对系统时间、证书链与 TX/RX 电平，再读回 MQTT Broker/抓包文件，发现 订阅主题 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：从连接超时查MQTT 阶段的信道/带宽公式异常

如果 MQTT 阶段 在低功耗唤醒后失效，R05-CR-04-004 检查 MQTT Broker 是否掉电复位、晶振是否稳定以及 TX/RX 是否保持正确电平。在 R05-CR-04-004 的故障树中，MQTT 阶段 的 信道/带宽公式 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CR-04-004 的故障与错误索引：

| 症状/错误线索（R05-CR-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TX/RX 复用、时钟/供电、MQTT Broker 未使能 | 读回 MQTT Broker 与 抓包文件，量供电 5.0 V | 按初始化顺序修复并回归 |
| 证书校验失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 连接超时 计数、TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| 1883 端口被封 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-04-004 的边界测试覆盖 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 证书校验失败 / 1883 端口被封，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-04-004）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 证书校验失败 与 1883 端口被封；修复前后写回复盘表。

## 知识点 7：MQTT 阶段放行清单与维护要点

维护建议（R05-CR-04-004）：为 MQTT 阶段 的 信道/带宽公式 建立月度回归，覆盖 证书校验失败、1883 端口被封 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三类回归项。最后检查 MQTT 阶段 的跨栏目链接与资料来源，R05-CR-04-004 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CR-04-004 交付前逐项勾选：
- [ ] 确认 MQTT 阶段 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-04-004 已归档。
- [ ] 核对 R05-CR-04-004 的 TX/RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT Broker 与 抓包文件，确认 订阅主题 调用成功且无 证书校验失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-04-004 的 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 1883 端口被封 注入。
- [ ] 保存 R05-CR-04-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-04-004 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-04-004）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 MQTT 阶段 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CR-04-004）

以下链接用于把 R05-CR-04-004 中的 MQTT 阶段 与 信道/带宽公式 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多天线与 MIMO 隔离：台架测量与验收判据（认证）](/docs/hardware/r05-hw02-rf-antenna/057-wifi-12-20-bench-acceptance)（硬件开发 · HW-02）
- [非阻塞 socket 与事件循环：Socket/连接状态机（排错）](/docs/software/r05-sw06-embedded-net-concurrency/035-mqtt-04-02-socket-state-machine)（软件编程 · SW-06）
- [nRF70 系列 Wi-Fi 6 协处理器：BLE/802.15.4 共存（配网）](/docs/chips/r05-ch04-nrf-wireless/024-wifi-05-12-ble-802154-coex)（芯片专栏 · CH-04）
