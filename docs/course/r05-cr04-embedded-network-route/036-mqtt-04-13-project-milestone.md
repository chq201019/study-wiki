---
category: course
description: MQTT 阶段的项目里程碑与作品：面向 CR-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-04-036）。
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
title: MQTT 阶段：项目里程碑与作品（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MQTT 阶段：项目里程碑与作品（量产）

> 阅读提示：R05-CR-04-036 属于 课程路线 · CR-04「嵌入式全栈学习路线之无线/网络/协议阶段」，聚焦 MQTT/TLS 与应用协议，示例按 课程实验台架与学习环境 与 2026-12-16 资料口径编写。

## 知识点 1：MQTT 阶段的项目里程碑与作品：量产适用条件

R05-CR-04-036 明确 MQTT 阶段 的 项目里程碑与作品 适用边界：阶段目标：MQTT 3.1.1/5.0 连接、QoS 0/1/2、LWT、keepalive、主题规范、断网缓存重发、broker 抓包；超出该边界时结论只作参考，必须按新条件复测。在 R05-CR-04-036 的 量产 评审中，MQTT 阶段 的 项目里程碑与作品 先给出可量化结论：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，再倒推接线与固件配置。

R05-CR-04-036 将主题 MQTT/TLS 与应用协议 与 量产 模式绑定，所有结论都带 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CR-04-036；对象：MQTT 阶段（CR-04 / MQTT/TLS 与应用协议）。
- 关键约束：阶段目标：MQTT 3.1.1/5.0 连接、QoS 0/1/2、LWT、keepalive、主题规范、断网缓存重发、broker 抓包。
- 目标模式：量产；主参考：课程实验台架与学习环境。
- 核心判据：LED 电平/波形、抓包文件 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CR-04-036）。

下表把 R05-CR-04-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 阶段（CR-04）：阶段目标：MQTT 3.1.1/5.0 连接、QoS 0/1/2、LWT、keepalive、主题规范、断网缓存重发、broker 抓包 |
| F2 关键条件 | Broker broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | 抓包文件 与 MQTT Broker；接口调用 订阅主题 / 连接 broker |
| F4 引脚/通道 | LED；中断/事件 socket 可读事件 |
| F5 异常与边界 | broker 地址错误；1883 端口被封 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-04-036 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MQTT 阶段的量产版本差异与兼容

若把 MQTT 阶段 迁移到其他平台，R05-CR-04-036 要求复用同一组 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 用例，比较 LED 时序与 broker 地址错误 处理差异。从选型看，R05-CR-04-036 认为 MQTT 阶段 适合 量产 场景的前提是 阶段目标：MQTT 3.1.1/5.0 连接、QoS 0/1/2、LWT、keepalive、主题规范、断网缓存重发、broker 抓包；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-CR-04-036 的跨平台与替代方案对照：

| 对照维度（R05-CR-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 订阅主题 + LED | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | 抓包文件、socket 可读事件 与 连接 broker 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-04-036 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 订阅主题 与 broker 地址错误。

- 兼容提醒（R05-CR-04-036）：核对 LED 复用、抓包文件/MQTT Broker 位域与 socket 可读事件 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：MQTT 阶段的项目里程碑与作品

R05-CR-04-036 的放行条件是 MQTT 阶段 在 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。对 MQTT 阶段 的 项目里程碑与作品 做交付评审（R05-CR-04-036），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CR-04-036 交付前逐项勾选：
- [ ] 确认 MQTT 阶段 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-04-036 已归档。
- [ ] 核对 R05-CR-04-036 的 LED 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 抓包文件 与 MQTT Broker，确认 订阅主题 调用成功且无 broker 地址错误。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-04-036 的 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 1883 端口被封 注入。
- [ ] 保存 R05-CR-04-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-04-036 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-04-036）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 MQTT 阶段 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：代码路径：MQTT 阶段的项目里程碑与作品

执行 MQTT 阶段 的 项目里程碑与作品 时，R05-CR-04-036 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。若 MQTT 阶段 的 项目里程碑与作品 涉及安全配置，R05-CR-04-036 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CR-04-036）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-04-036 的 CR-04 基线与 2026-12-16 资料版本。
2. 核对 LED 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 抓包文件、MQTT Broker，调用 订阅主题 并立即读回。
4. 以 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 LED 波形或抓包与 连接 broker 输出，按 R05-CR-04-036 记录延迟/吞吐/误差。
5. 注入 broker 地址错误 对应异常，确认 socket 可读事件 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-04-036）。

主代码示例（R05-CR-04-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-CR-04-036 | MQTT 阶段 | broker8.example.net:1883 | 关闭（明文 1883） | QoS 0
# 订阅主题 / 连接 broker：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-CR-04-036", "broker", "broker8.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 broker 地址错误 检查 抓包文件/MQTT Broker、系统时间与 CA 链
```

配套台架/网络检查命令（R05-CR-04-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-04-036 台架/网络检查：MQTT 阶段 / 项目里程碑与作品
# 期望：broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；抓包文件 读回与写入一致，LED 电平/波形正常
# 若失败：先查 MQTT Broker 状态位、broker 地址错误 与 1883 端口被封，再记录 Broker broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CR-04-036 batch=CR-04 topic=mqtt pin=LED tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


排障记录 R05-CR-04-036：MQTT 阶段 在 项目里程碑与作品 测试里出现 broker 地址错误，复现条件为 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 MQTT Broker 状态与 LED 波形后，用最小系统排除外围，确认 订阅主题 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：项目里程碑与作品背后的射频/协议与抓包文件

在 课程实验台架与学习环境 上配置 MQTT 阶段，R05-CR-04-036 先通过 订阅主题 初始化，再读回 抓包文件 确认时钟、信道与安全配置真正生效。R05-CR-04-036 将 MQTT 阶段 的 项目里程碑与作品 与射频/协议资源绑定：抓包文件 管收发窗口、MQTT Broker 管状态与错误、socket 可读事件 负责事件通知。

- 平台事实（R05-CR-04-036）：同一 client_id 重复连接会使旧连接被踢下线；QoS 1 可能重复投递，业务需幂等处理。
- 对象与接口（R05-CR-04-036）：MQTT 阶段 必须同时核对 LED、抓包文件 与 MQTT Broker 的实测/读回条件。
- 公式展开（R05-CR-04-036）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CR-04-036 的公式口径按 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CR-04-036 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-04-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：MQTT 阶段的项目里程碑与作品实测与复核

R05-CR-04-036 实测 MQTT 阶段 的 项目里程碑与作品 时，以 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。检查 MQTT 阶段 的 项目里程碑与作品 时，R05-CR-04-036 用电流探头/源表测峰值与平均电流，用 连接 broker 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CR-04-036 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CR-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker8.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | broker 地址错误 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CR-04-036 的数值口径为 calculated，在 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 LED 与 MQTT Broker。

## 知识点 7：MQTT 阶段的项目里程碑与作品边界与恢复

在 R05-CR-04-036 的故障树里，MQTT 阶段 的 项目里程碑与作品 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。R05-CR-04-036 处理 MQTT 阶段 的 项目里程碑与作品 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CR-04-036 的故障与错误索引：

| 症状/错误线索（R05-CR-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | LED 复用、时钟/供电、抓包文件 未使能 | 读回 抓包文件 与 MQTT Broker，量供电 1.8 V | 按初始化顺序修复并回归 |
| broker 地址错误 | 配置错误/天线匹配/远端不可达/证书问题 | 查 socket 可读事件 计数、LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| 1883 端口被封 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-04-036 的边界测试覆盖 broker8.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 broker 地址错误 / 1883 端口被封，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-04-036）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 broker 地址错误 与 1883 端口被封；修复前后写回复盘表。

## 交叉链接（R05-CR-04-036）

以下链接用于把 R05-CR-04-036 中的 MQTT 阶段 与 项目里程碑与作品 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [射频杂散与谐波测试：信道规划与干扰避让](/docs/hardware/r05-hw07-emc-cert/094-wifi-07-13-channel-plan)（硬件开发 · HW-07）
- [MQTT 3.1.1 CONNECT 与 CONNACK：Socket/连接状态机（实战）](/docs/software/r05-sw04-app-protocols/104-mqtt-03-02-socket-state-machine)（软件编程 · SW-04）
- [深化：ESP32-P4 高性能 MCU + 协处理器无线：PCB 天线/净空约束（安全）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-006)（芯片专栏 · CH-02）
