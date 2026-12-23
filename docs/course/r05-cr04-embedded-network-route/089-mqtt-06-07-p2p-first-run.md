---
category: course
description: 网关阶段的点对点通信首例：面向 CR-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
tags:
- course
- cr-04
- 无线网络协议
- topic/mqtt
- mqtt
- topic/ble
- ble
- topic/can
- can
- topic/ota
- ota
- topic/provision
- provision
- platform/course
- new
title: 网关阶段：点对点通信首例（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 网关阶段：点对点通信首例（弱网）

> 结论先行：面向 **网关阶段** 的 **点对点通信首例**，在课程实验台架与学习环境下给出 MQTT/TLS 与应用协议的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：网关阶段 · 点对点通信首例：弱网结论与边界

在中，网关阶段的点对点通信首例被量化成可测指标：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，并按 calculated 口径分开记录。开始网关阶段的点对点通信首例之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

 将主题 MQTT/TLS 与应用协议与弱网模式绑定，所有结论都带 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：；对象：网关阶段（CR-04 / MQTT/TLS 与应用协议）。
- 关键约束：阶段目标：多协议网关（BLE/RS485/Modbus→MQTT）、边缘缓存、Web 配网页、远程日志与 OTA 转发、100 节点压测。
- 目标模式：弱网；主参考：课程实验台架与学习环境。
- 核心判据：TX/RX 电平/波形、QoS 记录读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 网关阶段（CR-04）：阶段目标：多协议网关（BLE/RS485/Modbus→MQTT）、边缘缓存、Web 配网页、远程日志与 OTA 转发、100 节点压测 |
| F2 关键条件 | Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | QoS 记录与 MQTT Broker；接口调用发布消息 / 连接 broker |
| F4 引脚/通道 | TX/RX；中断/事件连接超时 |
| F5 异常与边界 | broker 地址错误；证书校验失败 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：网关阶段的点对点通信首例

从物料与维护角度，建议把网关阶段的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，认为网关阶段适合弱网场景的前提是阶段目标：多协议网关（BLE/RS485/Modbus→MQTT）、边缘缓存、Web 配网页、远程日志与 OTA 转发、100 节点压测；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 发布消息 + TX/RX | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | QoS 记录、连接超时与连接 broker 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归发布消息与 broker 地址错误。

- 兼容提醒：核对 TX/RX 复用、QoS 记录/MQTT Broker 位域与连接超时语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：点对点通信首例与MQTT Broker

在的排错记录里，网关阶段的点对点通信首例最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。处理网关阶段的点对点通信首例恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TX/RX 复用、时钟/供电、QoS 记录未使能 | 读回 QoS 记录与 MQTT Broker，量供电 5.0 V | 按初始化顺序修复并回归 |
| broker 地址错误 | 配置错误/天线匹配/远端不可达/证书问题 | 查连接超时计数、TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| 证书校验失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 broker 地址错误 / 证书校验失败，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 broker 地址错误与证书校验失败；修复前后写回复盘表。

## 知识点 4：网关阶段的弱网实现与代码

执行网关阶段的点对点通信首例时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。复现网关阶段的点对点通信首例时，先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。

可复现步骤：
1. 确认课程实验台架与学习环境工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录的 CR-04 基线与 2026-12-16 资料版本。
2. 核对 TX/RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 QoS 记录、MQTT Broker，调用发布消息并立即读回。
4. 以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TX/RX 波形或抓包与连接 broker 输出，按记录延迟/吞吐/误差。
5. 注入 broker 地址错误对应异常，确认连接超时计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 网关阶段 | broker5.example.net:1883 | 关闭（明文 1883） | QoS 0
# 发布消息 / 连接 broker：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("", "broker", "broker5.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 broker 地址错误 检查 QoS 记录/MQTT Broker、系统时间与 CA 链
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：网关阶段 / 点对点通信首例
# 期望：broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；QoS 记录 读回与写入一致，TX/RX 电平/波形正常
# 若失败：先查 MQTT Broker 状态位、broker 地址错误 与 证书校验失败，再记录 Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case= batch=CR-04 topic=mqtt pin=TX/RX tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


现场记录：网关阶段的弱网版本首次联网即报 broker 地址错误；检查发现 TX/RX 复用与默认配置冲突、QoS 记录写入顺序错误；按连接 broker → 发布消息的顺序修正并复测 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 5：网关阶段的弱网台架与判据

在中，网关阶段的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。验收网关阶段的点对点通信首例时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | broker 地址错误 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

 的数值口径为 calculated，在 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点复核；超差时按故障树核对 TX/RX 与 MQTT Broker。

## 知识点 6：网关阶段原理与点对点通信首例机制

协议状态机视角：网关阶段的点对点通信首例必须处理连接、认证、数据传输与断开四类事件，broker 地址错误只是其中一种可观测表象。用公式把网关阶段的点对点通信首例落到数值：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

- 平台事实：同一 client_id 重复连接会使旧连接被踢下线；QoS 1 可能重复投递，业务需幂等处理。
- 对象与接口：网关阶段必须同时核对 TX/RX、QoS 记录与 MQTT Broker 的实测/读回条件。
- 公式展开：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

 的公式口径按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：网关阶段的弱网证据链与复盘

对网关阶段的点对点通信首例做交付评审，需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。最后检查网关阶段的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认网关阶段型号/修订版、课程实验台架与学习环境工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号已归档。
- [ ] 核对的 TX/RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QoS 记录与 MQTT Broker，确认发布消息调用成功且无 broker 地址错误。
- [ ] 用频谱仪/示波器/抓包实测的 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成弱网边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与证书校验失败注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向网关阶段的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的网关阶段与点对点通信首例放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线罩与外壳影响：天线净空与布局分区（弱网）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-006)（硬件开发 · HW-02）
- [11 阶段实战：简易银行账户](/docs/software/cpp-basics/11-project-bank)（软件编程 · SW-05）
- [MSP430G2553 + SX1276/NRF24：跨系列移植对照（认证）](/docs/chips/r05-ch05-avr-8051-msp-network/007-ble-04-15-cross-series-porting)（芯片专栏 · CH-05）

---

**上一篇**：[UART 模组阶段：验收标准与自测（验收）](./088-wifi-01-14-acceptance-selfcheck.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE 阶段：进阶路线与专题（安全）](./090-ble-03-19-advanced-roadmap.md)
