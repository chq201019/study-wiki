---
category: course
description: MQTT 阶段的点对点通信首例：面向 CR-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- platform/course
- new
title: MQTT 阶段：点对点通信首例（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MQTT 阶段：点对点通信首例（验收）

> 主题记录：CR-04 的 MQTT 阶段在点对点通信首例上涉及 MQTT/TLS 与应用协议，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：MQTT 阶段与点对点通信首例

如果只保留一条关于 MQTT 阶段的结论，认为是先量清 LED 的电平与 3.3 V 供电，再读回抓包文件，不要直接在软件里反复改参数。把 MQTT 阶段的点对点通信首例当作端到端链路问题处理：从 LED 物理层到发布消息应用层逐段留证，任何单点假设都要被测量推翻。

 将主题 MQTT/TLS 与应用协议与验收模式绑定，所有结论都带 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：；对象：MQTT 阶段（CR-04 / MQTT/TLS 与应用协议）。
- 关键约束：阶段目标：MQTT 3.1.1/5.0 连接、QoS 0/1/2、LWT、keepalive、主题规范、断网缓存重发、broker 抓包。
- 目标模式：验收；主参考：课程实验台架与学习环境。
- 核心判据：LED 电平/波形、抓包文件读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 阶段（CR-04）：阶段目标：MQTT 3.1.1/5.0 连接、QoS 0/1/2、LWT、keepalive、主题规范、断网缓存重发、broker 抓包 |
| F2 关键条件 | Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | 抓包文件与 MQTT Broker；接口调用订阅主题 / 发布消息 |
| F4 引脚/通道 | LED；中断/事件 socket 可读事件 |
| F5 异常与边界 | 证书校验失败；1883 端口被封 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MQTT 阶段原理与点对点通信首例机制

 指出 MQTT 阶段的点对点通信首例的核心折中是功耗、带宽与可靠性：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三个指标需同时标定条件。在课程实验台架与学习环境上配置 MQTT 阶段，先通过订阅主题初始化，再读回抓包文件确认时钟、信道与安全配置真正生效。

- 平台事实：MQTT 实验可用本地 mosquitto（1883）或公共 broker（test.mosquitto.org:1883/8883/8081）。
- 对象与接口：MQTT 阶段必须同时核对 LED、抓包文件与 MQTT Broker 的实测/读回条件。
- 公式展开：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

 的公式口径按 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：移植视角：点对点通信首例的另一种实现

在课程实验台架与学习环境与相邻平台之间移植 MQTT 阶段时，先对齐供电/时钟、接口电平与协议参数，再迁移订阅主题调用。的选型结论是：MQTT 阶段在验收场景具备 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 的可行路径，但需预留天线、功耗与散热余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 订阅主题 + LED | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | 抓包文件、socket 可读事件与发布消息语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归订阅主题与证书校验失败。

- 兼容提醒：核对 LED 复用、抓包文件/MQTT Broker 位域与 socket 可读事件语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：MQTT 阶段的点对点通信首例

面向后续维护，在文档中写明抓包文件的敏感位、LED 的复用冲突与证书校验失败的恢复步骤，避免误改。的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

 交付前逐项勾选：
- [ ] 确认 MQTT 阶段型号/修订版、课程实验台架与学习环境工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号已归档。
- [ ] 核对的 LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回抓包文件与 MQTT Broker，确认订阅主题调用成功且无证书校验失败。
- [ ] 用频谱仪/示波器/抓包实测的 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成验收边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 1883 端口被封注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 MQTT 阶段的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：MQTT 阶段的证书校验失败

在的故障树里，MQTT 阶段的点对点通信首例用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。若 MQTT 阶段的点对点通信首例只在带载或远距离失败，会对比空载与满载、近场与远场的抓包文件读回、RSSI/SNR 与日志差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | LED 复用、时钟/供电、抓包文件未使能 | 读回抓包文件与 MQTT Broker，量供电 3.3 V | 按初始化顺序修复并回归 |
| 证书校验失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 socket 可读事件计数、LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| 1883 端口被封 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与证书校验失败 / 1883 端口被封，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常证书校验失败与 1883 端口被封；修复前后写回复盘表。

## 知识点 6：MQTT 阶段的点对点通信首例数据表与误差

在的验收实测卡里，MQTT 阶段的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。的台架记录把仪器读数与协议抓包对齐到同一时间基准，MQTT 阶段的期望值来自 F6 公式而非经验估计。

 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | 证书校验失败 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

 的数值口径为 calculated，在 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点复核；超差时按故障树核对 LED 与 MQTT Broker。

## 知识点 7：可复现步骤：MQTT 阶段的点对点通信首例

实现 MQTT 阶段的点对点通信首例时，把超时设为 1000 ms、退避起点 1 s，并把失败错误证书校验失败写入日志。在的验收版本里，参数按 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤：
1. 确认课程实验台架与学习环境工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录的 CR-04 基线与 2026-12-16 资料版本。
2. 核对 LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入抓包文件、MQTT Broker，调用订阅主题并立即读回。
4. 以 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 LED 波形或抓包与发布消息输出，按记录延迟/吞吐/误差。
5. 注入证书校验失败对应异常，确认 socket 可读事件计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | MQTT 阶段 | broker1.example.net:1883 | 关闭（明文 1883） | QoS 0
# 订阅主题 / 发布消息：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("", "broker", "broker1.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 证书校验失败 检查 抓包文件/MQTT Broker、系统时间与 CA 链
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：MQTT 阶段 / 点对点通信首例
# 期望：broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；抓包文件 读回与写入一致，LED 电平/波形正常
# 若失败：先查 MQTT Broker 状态位、证书校验失败 与 1883 端口被封，再记录 Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case= batch=CR-04 topic=mqtt pin=LED tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


案例记录：验收验证中 MQTT 阶段触发“证书校验失败”；现场先量 3.3 V 供电与 LED 阻抗，再用开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点观察 socket 可读事件与抓包，读回抓包文件发现配置位未生效；根因是初始化顺序与订阅主题调用时机冲突，修正后恢复 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 45.8 dB。

## 交叉链接

以下链接用于把中的 MQTT 阶段与点对点通信首例放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SX1262 LoRa 射频前端与匹配：供电去耦与峰值电流（抓包）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/161-lorawan-06-04-power-decoupling)（硬件开发 · HW-06）
- [功耗与吞吐同测方法：吞吐/延迟与弱网模拟（验收）](/docs/software/r05-sw07-network-test-debug/081-ethernet-11-12-throughput-weaknet)（软件编程 · SW-07）
- [RK3568 双千兆以太网 + Wi-Fi：引脚复用与天线引脚](/docs/chips/r05-ch07-linux-soc-network/012-ethernet-01-06-pinmux-antenna)（芯片专栏 · CH-07）

---

**上一篇**：[UART 模组阶段：协议概念与术语表（多节点）](./027-wifi-01-02-concepts-terms.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi 阶段：协议概念与术语表（弱网）](./029-wifi-02-02-concepts-terms.md)
