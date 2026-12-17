---
category: course
description: 入网/连接握手排查的组网/路由实验：面向 CR-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-09-040）。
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
title: 入网/连接握手排查：组网/路由实验（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 入网/连接握手排查：组网/路由实验（清单）

> 一句话结论：先固定 入网/连接握手排查 的 LED 与 抓包文件 条件，再谈 组网/路由实验；R05-CR-09-040 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：组网/路由实验落点：入网/连接握手排查判定口径

如果只保留一条关于 入网/连接握手排查 的结论，R05-CR-09-040 认为是先量清 LED 的电平与 5.0 V 供电，再读回 抓包文件，不要直接在软件里反复改参数。对 入网/连接握手排查 的 组网/路由实验 先问三个问题（R05-CR-09-040）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CR-09-040 将主题 MQTT/TLS 与应用协议 与 清单 模式绑定，所有结论都带 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CR-09-040；对象：入网/连接握手排查（CR-09 / MQTT/TLS 与应用协议）。
- 关键约束：LoRaWAN OTAA DevEUI/AppKey/子频段/占空比，TCP 三次握手与 SYN 重传，TLS 证书有效期/SNI/时间同步。
- 目标模式：清单；主参考：课程实验台架与学习环境。
- 核心判据：LED 电平/波形、抓包文件 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CR-09-040）。

下表把 R05-CR-09-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 入网/连接握手排查（CR-09）：LoRaWAN OTAA DevEUI/AppKey/子频段/占空比，TCP 三次握手与 SYN 重传，TLS 证书有效期/SNI/时间同步 |
| F2 关键条件 | Broker broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | 抓包文件 与 MQTT Broker；接口调用 连接 broker / 断开重连 |
| F4 引脚/通道 | LED；中断/事件 socket 可读事件 |
| F5 异常与边界 | client_id 冲突；证书校验失败 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-09-040 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从抓包文件到连接 broker：入网/连接握手排查配置

代码层面按 课程实验台架与学习环境 的 连接 broker 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CR-09-040）。在 R05-CR-09-040 的 清单 版本里，参数按 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CR-09-040）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-09-040 的 CR-09 基线与 2026-12-16 资料版本。
2. 核对 LED 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 抓包文件、MQTT Broker，调用 连接 broker 并立即读回。
4. 以 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 LED 波形或抓包与 断开重连 输出，按 R05-CR-09-040 记录延迟/吞吐/误差。
5. 注入 client_id 冲突 对应异常，确认 socket 可读事件 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-09-040）。

主代码示例（R05-CR-09-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-CR-09-040 | 入网/连接握手排查 | broker6.example.net:8883 | TLS 1.2 | QoS 0
# 连接 broker / 断开重连：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-CR-09-040", "broker", "broker6.example.net", 8883, "tls", "TLS 1.2", "rtt_ms", 5)
# 失败 client_id 冲突 检查 抓包文件/MQTT Broker、系统时间与 CA 链
```

配套台架/网络检查命令（R05-CR-09-040，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-09-040 台架/网络检查：入网/连接握手排查 / 组网/路由实验
# 期望：broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；抓包文件 读回与写入一致，LED 电平/波形正常
# 若失败：先查 MQTT Broker 状态位、client_id 冲突 与 证书校验失败，再记录 Broker broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CR-09-040 batch=CR-09 topic=mqtt pin=LED tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


排障记录 R05-CR-09-040：入网/连接握手排查 在 组网/路由实验 测试里出现 client_id 冲突，复现条件为 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 MQTT Broker 状态与 LED 波形后，用最小系统排除外围，确认 连接 broker 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：组网/路由实验最终检查：入网/连接握手排查

把 入网/连接握手排查 交接给团队时，R05-CR-09-040 附上接线图、物料清单、固件版本、开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 版本与 2026-12-16 核验日期。归档 入网/连接握手排查 的 组网/路由实验（R05-CR-09-040）时，把 LED 波形、抓包文件 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CR-09-040 交付前逐项勾选：
- [ ] 确认 入网/连接握手排查 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-09-040 已归档。
- [ ] 核对 R05-CR-09-040 的 LED 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 抓包文件 与 MQTT Broker，确认 连接 broker 调用成功且无 client_id 冲突。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-09-040 的 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 证书校验失败 注入。
- [ ] 保存 R05-CR-09-040 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-09-040 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-09-040）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 入网/连接握手排查 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：组网/路由实验选型：入网/连接握手排查的替代与边界

从物料与维护角度，R05-CR-09-040 建议把 入网/连接握手排查 的关键参数集中到配置表，换料或换平台时只改板级适配层。从生命周期看（R05-CR-09-040），入网/连接握手排查 的 组网/路由实验 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CR-09-040 的跨平台与替代方案对照：

| 对照维度（R05-CR-09-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 连接 broker + LED | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | 抓包文件、socket 可读事件 与 断开重连 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-09-040 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 连接 broker 与 client_id 冲突。

- 兼容提醒（R05-CR-09-040）：核对 LED 复用、抓包文件/MQTT Broker 位域与 socket 可读事件 语义，升级后按同一组用例重跑。

## 知识点 5：入网/连接握手排查的组网/路由实验实测与复核

R05-CR-09-040 对 入网/连接握手排查 做拉偏：供电 ±10%、距离/负载按 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-CR-09-040 的 清单 实测卡里，入网/连接握手排查 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CR-09-040 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CR-09-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | client_id 冲突 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CR-09-040 的数值口径为 calculated，在 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 LED 与 MQTT Broker。

## 知识点 6：入网/连接握手排查故障树与组网/路由实验错误码

处理 入网/连接握手排查 的 组网/路由实验 故障时，R05-CR-09-040 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-CR-09-040 提醒：错误码 client_id 冲突 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CR-09-040 的故障与错误索引：

| 症状/错误线索（R05-CR-09-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | LED 复用、时钟/供电、抓包文件 未使能 | 读回 抓包文件 与 MQTT Broker，量供电 5.0 V | 按初始化顺序修复并回归 |
| client_id 冲突 | 配置错误/天线匹配/远端不可达/证书问题 | 查 socket 可读事件 计数、LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| 证书校验失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-09-040 的边界测试覆盖 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 client_id 冲突 / 证书校验失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-09-040）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 client_id 冲突 与 证书校验失败；修复前后写回复盘表。

## 知识点 7：公式与事实：入网/连接握手排查的组网/路由实验

若把 入网/连接握手排查 的 组网/路由实验 写成初始化序列，R05-CR-09-040 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-CR-09-040 用公式把 入网/连接握手排查 的 组网/路由实验 落到数值：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

- 平台事实（R05-CR-09-040）：MQTT 实验可用本地 mosquitto（1883）或公共 broker（test.mosquitto.org:1883/8883/8081）。
- 对象与接口（R05-CR-09-040）：入网/连接握手排查 必须同时核对 LED、抓包文件 与 MQTT Broker 的实测/读回条件。
- 公式展开（R05-CR-09-040）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CR-09-040 的公式口径按 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CR-09-040 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-09-040） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CR-09-040）

以下链接用于把 R05-CR-09-040 中的 入网/连接握手排查 与 组网/路由实验 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS/LoRa/NFC 共址干扰：信道规划与干扰避让（安全）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/070-lorawan-13-13-channel-plan)（硬件开发 · HW-06）
- [HTTP/1.1 请求响应与状态码：鉴权/ACL 与访问控制（抓包）](/docs/software/r05-sw04-app-protocols/071-mqtt-01-14-auth-acl)（软件编程 · SW-04）
- [深化：ESP32-P4：外设资源与通道分配（进阶）](/docs/chips/ch-02-deepen/023-shenhua-obj10-asp07)（芯片专栏 · CH-02）
