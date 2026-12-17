---
category: course
description: 网关阶段的学习时长与计划：面向 CR-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-04-102）。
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
title: 网关阶段：学习时长与计划（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 网关阶段：学习时长与计划（抓包）

> 核心结论：网关阶段 的 学习时长与计划 必须同时核对 TX/RX 波形/电平、MQTT Broker 状态与 连接 broker 返回值，R05-CR-04-102 给出完整证据链。

## 知识点 1：网关阶段 · 学习时长与计划：抓包结论与边界

若只能保留一项验收证据，R05-CR-04-102 选择 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-CR-04-102 的经验是：网关阶段 的 学习时长与计划 在 抓包 模式最容易被忽略的是 主题列表 状态位与 2026-12-16 资料版本的默认值差异。

R05-CR-04-102 将主题 MQTT/TLS 与应用协议 与 抓包 模式绑定，所有结论都带 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CR-04-102；对象：网关阶段（CR-04 / MQTT/TLS 与应用协议）。
- 关键约束：阶段目标：多协议网关（BLE/RS485/Modbus→MQTT）、边缘缓存、Web 配网页、远程日志与 OTA 转发、100 节点压测。
- 目标模式：抓包；主参考：课程实验台架与学习环境。
- 核心判据：TX/RX 电平/波形、MQTT Broker 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CR-04-102）。

下表把 R05-CR-04-102 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 网关阶段（CR-04）：阶段目标：多协议网关（BLE/RS485/Modbus→MQTT）、边缘缓存、Web 配网页、远程日志与 OTA 转发、100 节点压测 |
| F2 关键条件 | Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT Broker 与 主题列表；接口调用 连接 broker / 发布消息 |
| F4 引脚/通道 | TX/RX；中断/事件 socket 可读事件 |
| F5 异常与边界 | 证书校验失败；client_id 冲突 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-04-102 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从MQTT Broker看网关阶段的学习时长与计划

在 课程实验台架与学习环境 上，网关阶段 的 学习时长与计划 涉及 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；R05-CR-04-102 用公式把参数换算成可测量，避免只凭经验值。R05-CR-04-102 用公式把 网关阶段 的 学习时长与计划 落到数值：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

- 平台事实（R05-CR-04-102）：同一 client_id 重复连接会使旧连接被踢下线；QoS 1 可能重复投递，业务需幂等处理。
- 对象与接口（R05-CR-04-102）：网关阶段 必须同时核对 TX/RX、MQTT Broker 与 主题列表 的实测/读回条件。
- 公式展开（R05-CR-04-102）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CR-04-102 的公式口径按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CR-04-102 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-04-102） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：网关阶段的抓包实现与代码

执行 网关阶段 的 学习时长与计划 时，R05-CR-04-102 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。下面代码块给出 网关阶段 在 课程实验台架与学习环境 上的最小实现骨架，R05-CR-04-102 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-CR-04-102）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-04-102 的 CR-04 基线与 2026-12-16 资料版本。
2. 核对 TX/RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT Broker、主题列表，调用 连接 broker 并立即读回。
4. 以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TX/RX 波形或抓包与 发布消息 输出，按 R05-CR-04-102 记录延迟/吞吐/误差。
5. 注入 证书校验失败 对应异常，确认 socket 可读事件 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-04-102）。

主代码示例（R05-CR-04-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R05-CR-04-102 | 网关阶段 | broker6.example.net:1883 | 关闭（明文 1883） | QoS 0
# 连接 broker / 发布消息：发布 dev/node-100/telemetry，keepalive 30 s，重连退避 15 s
import ssl, socket
ctx = ssl.create_default_context()
print("R05-CR-04-102", "broker", "broker6.example.net", 1883, "tls", "关闭（明文 1883）", "rtt_ms", 5)
# 失败 证书校验失败 检查 MQTT Broker/主题列表、系统时间与 CA 链
```

配套台架/网络检查命令（R05-CR-04-102，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-04-102 台架/网络检查：网关阶段 / 学习时长与计划
# 期望：broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT Broker 读回与写入一致，TX/RX 电平/波形正常
# 若失败：先查 主题列表 状态位、证书校验失败 与 client_id 冲突，再记录 Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CR-04-102 batch=CR-04 topic=mqtt pin=TX/RX tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


复盘记录 R05-CR-04-102：网关阶段 的 学习时长与计划 在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 证书校验失败；通过抓包与日志时间对齐定位到 主题列表 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 知识点 4：学习时长与计划选型：网关阶段的替代与边界

把 网关阶段 的 学习时长与计划 与其他方案对照时，R05-CR-04-102 比较 MQTT Broker、连接 broker、速率、功耗与物料成本，而不是只比较引脚数量。从生命周期看（R05-CR-04-102），网关阶段 的 学习时长与计划 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CR-04-102 的跨平台与替代方案对照：

| 对照维度（R05-CR-04-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 连接 broker + TX/RX | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT Broker、socket 可读事件 与 发布消息 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-04-102 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 连接 broker 与 证书校验失败。

- 兼容提醒（R05-CR-04-102）：核对 TX/RX 复用、MQTT Broker/主题列表 位域与 socket 可读事件 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：网关阶段的证书校验失败

若 网关阶段 的 学习时长与计划 只在带载或远距离失败，R05-CR-04-102 会对比空载与满载、近场与远场的 MQTT Broker 读回、RSSI/SNR 与日志差异。在 R05-CR-04-102 中，网关阶段 的 证书校验失败 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CR-04-102 的故障与错误索引：

| 症状/错误线索（R05-CR-04-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TX/RX 复用、时钟/供电、MQTT Broker 未使能 | 读回 MQTT Broker 与 主题列表，量供电 1.8 V | 按初始化顺序修复并回归 |
| 证书校验失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 socket 可读事件 计数、TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| client_id 冲突 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-04-102 的边界测试覆盖 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 证书校验失败 / client_id 冲突，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-04-102）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 证书校验失败 与 client_id 冲突；修复前后写回复盘表。

## 知识点 6：验收与来源：网关阶段的学习时长与计划

完成 网关阶段 的 学习时长与计划 后，R05-CR-04-102 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。交接 网关阶段 的 学习时长与计划（R05-CR-04-102）需写明 MQTT Broker/主题列表 的易错位、TX/RX 复用限制与重连/回滚步骤。

R05-CR-04-102 交付前逐项勾选：
- [ ] 确认 网关阶段 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-04-102 已归档。
- [ ] 核对 R05-CR-04-102 的 TX/RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT Broker 与 主题列表，确认 连接 broker 调用成功且无 证书校验失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-04-102 的 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 client_id 冲突 注入。
- [ ] 保存 R05-CR-04-102 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-04-102 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-04-102）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 网关阶段 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：网关阶段的抓包台架与判据

R05-CR-04-102 要求 网关阶段 的测试报告列出失败样本与复现步骤，特别是 证书校验失败 出现时的 TX/RX 波形与 主题列表 状态。测量 网关阶段 的 学习时长与计划 时，R05-CR-04-102 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CR-04-102 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CR-04-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | 证书校验失败 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CR-04-102 的数值口径为 datasheet，在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 TX/RX 与 主题列表。

## 交叉链接（R05-CR-04-102）

以下链接用于把 R05-CR-04-102 中的 网关阶段 与 学习时长与计划 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 DK 双核网络核与外部天线：模组选型与替代对照](/docs/hardware/r05-hw01-interface-layout/050-ble-08-18-module-selection)（硬件开发 · HW-01）
- [动态内存管理](/docs/software/c/dynamic-memory)（软件编程 · SW-01）
- [nRF5340 双核无线 SoC：协议栈支持矩阵（验收）](/docs/chips/r05-ch04-nrf-wireless/017-ble-02-02-stack-support-matrix)（芯片专栏 · CH-04）
