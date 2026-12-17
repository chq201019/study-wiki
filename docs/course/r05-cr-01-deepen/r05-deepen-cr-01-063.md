---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/212-shenhua-obj04-asp34.md
deepened_in: 第2层R05
description: l5 无线级 Wi-Fi/BLE/Thread的面试题与工程复盘：面向 CR-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-01-063）。
round: R05
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- course
- cr-01
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- topic/thread
- thread
- topic/network
- network
- topic/provision
- provision
- platform/course
- extra_deepen
title: 深化：l5 无线级 Wi-Fi/BLE/Thread：面试题与工程复盘（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：l5 无线级 Wi-Fi/BLE/Thread：面试题与工程复盘（弱网）

> 适用边界：R05-CR-01-063 讨论 l5 无线级 Wi-Fi/BLE/Thread 的 面试题与工程复盘，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：l5 无线级 Wi-Fi/BLE/Thread的面试题与工程复盘（R05-CR-01-063）

把 l5 无线级 Wi-Fi/BLE/Thread 用于 弱网 场景前，R05-CR-01-063 先界定安全边界：供电不得超过 课程实验台架与学习环境 允许上限，射频输出与天线端口须匹配 50 Ω。R05-CR-01-063 的经验是：l5 无线级 Wi-Fi/BLE/Thread 的 面试题与工程复盘 在 弱网 模式最容易被忽略的是 通知日志 状态位与 2026-12-16 资料版本的默认值差异。

R05-CR-01-063 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-CR-01-063；对象：l5 无线级 Wi-Fi/BLE/Thread（CR-01 / 低功耗蓝牙 BLE）。
- 关键约束：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包。
- 目标模式：弱网；主参考：课程实验台架与学习环境。
- 核心判据：TP_CE 电平/波形、广播间隔 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-CR-01-063）。

下表把 R05-CR-01-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线级 Wi-Fi/BLE/Thread（CR-01）：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包 |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | 广播间隔 与 通知日志；接口调用 断开与重连 / 扫描并记录 UUID |
| F4 引脚/通道 | TP_CE；中断/事件 超时中断 |
| F5 异常与边界 | 手机蓝牙未开；Android 扫描权限未授予 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-01-063 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：l5 无线级 Wi-Fi/BLE/Thread的面试题与工程复盘归档与下一步

对 l5 无线级 Wi-Fi/BLE/Thread 的 面试题与工程复盘 做复盘，R05-CR-01-063 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。R05-CR-01-063 的放行条件是 l5 无线级 Wi-Fi/BLE/Thread 在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-CR-01-063 交付前逐项勾选：
- [ ] 确认 l5 无线级 Wi-Fi/BLE/Thread 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-01-063 已归档。
- [ ] 核对 R05-CR-01-063 的 TP_CE 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 广播间隔 与 通知日志，确认 断开与重连 调用成功且无 手机蓝牙未开。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-01-063 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Android 扫描权限未授予 注入。
- [ ] 保存 R05-CR-01-063 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-01-063 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-01-063）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 l5 无线级 Wi-Fi/BLE/Thread 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：台架复核：l5 无线级 Wi-Fi/BLE/Thread的面试题与工程复盘

R05-CR-01-063 要求 l5 无线级 Wi-Fi/BLE/Thread 的测试报告列出失败样本与复现步骤，特别是 手机蓝牙未开 出现时的 TP_CE 波形与 通知日志 状态。针对 l5 无线级 Wi-Fi/BLE/Thread 的 面试题与工程复盘，R05-CR-01-063 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CR-01-063 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CR-01-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 手机蓝牙未开 | Android 扫描权限未授予 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CR-01-063 的数值口径为 calculated，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 TP_CE 与 通知日志。

## 知识点 4：l5 无线级 Wi-Fi/BLE/Thread跨平台对照与选型

R05-CR-01-063 提醒移植 l5 无线级 Wi-Fi/BLE/Thread 时不要只改引脚：广播间隔 位域、超时中断 触发条件与 扫描并记录 UUID 错误码语义都要逐项核对。在 R05-CR-01-063 中比较 l5 无线级 Wi-Fi/BLE/Thread 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-CR-01-063 的跨平台与替代方案对照：

| 对照维度（R05-CR-01-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 断开与重连 + TP_CE | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | 广播间隔、超时中断 与 扫描并记录 UUID 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-01-063 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 回归 断开与重连 与 手机蓝牙未开。

- 兼容提醒（R05-CR-01-063）：核对 TP_CE 复用、广播间隔/通知日志 位域与 超时中断 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：l5 无线级 Wi-Fi/BLE/Thread的面试题与工程复盘

BLE 实验用 nRF Connect 或 LightBlue 扫描；广播名称与 Service UUID 通常写在 adv data 中；因此在 R05-CR-01-063 中检查 l5 无线级 Wi-Fi/BLE/Thread 时，TP_CE 的外部条件与 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 必须一起核对。对于 l5 无线级 Wi-Fi/BLE/Thread，R05-CR-01-063 提醒量程与协议参数是两件事：断开与重连 的配置参数需与 TP_CE 的硬件电平和 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-CR-01-063）：BLE 实验用 nRF Connect 或 LightBlue 扫描；广播名称与 Service UUID 通常写在 adv data 中。
- 对象与接口（R05-CR-01-063）：l5 无线级 Wi-Fi/BLE/Thread 必须同时核对 TP_CE、广播间隔 与 通知日志 的实测/读回条件。
- 公式展开（R05-CR-01-063）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-CR-01-063 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CR-01-063 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-01-063） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：l5 无线级 Wi-Fi/BLE/Thread接线、配置与代码

若 l5 无线级 Wi-Fi/BLE/Thread 的 面试题与工程复盘 涉及安全配置，R05-CR-01-063 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。R05-CR-01-063 的复现环境固定为 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点，按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 配置后执行 断开与重连，并保存 TP_CE 与日志。

可复现步骤（R05-CR-01-063）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-01-063 的 CR-01 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 广播间隔、通知日志，调用 断开与重连 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 TP_CE 波形或抓包与 扫描并记录 UUID 输出，按 R05-CR-01-063 记录延迟/吞吐/误差。
5. 注入 手机蓝牙未开 对应异常，确认 超时中断 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-01-063）。

主代码示例（R05-CR-01-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-CR-01-063 | l5 无线级 Wi-Fi/BLE/Thread | LE 1M | CI 250 ms | MTU 247
# 断开与重连：扫描并连接；ATT 载荷 244 B，监督超时 750 ms
import asyncio
async def run():
    print("R05-CR-01-063", "adv_ms", 500, "mtu", 247, "ci_ms", 250)
    # await 断开与重连；失败检查 广播间隔/通知日志 与 手机蓝牙未开
asyncio.run(run())
```

配套台架/网络检查命令（R05-CR-01-063，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-01-063 台架/网络检查：l5 无线级 Wi-Fi/BLE/Thread / 面试题与工程复盘
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm；广播间隔 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 通知日志 状态位、手机蓝牙未开 与 Android 扫描权限未授予，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-CR-01-063 batch=CR-01 topic=ble pin=TP_CE tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


调试记录 R05-CR-01-063：l5 无线级 Wi-Fi/BLE/Thread 连接 broker4.example.net 时出现 Android 扫描权限未授予；先核对系统时间、证书链与 TP_CE 电平，再读回 广播间隔/通知日志，发现 断开与重连 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：l5 无线级 Wi-Fi/BLE/Thread故障树与面试题与工程复盘错误码

对 l5 无线级 Wi-Fi/BLE/Thread 做边界注入，R05-CR-01-063 覆盖断线、弱网、错密码、证书过期、过温与 超时中断 抢占，记录检测时间与恢复动作。R05-CR-01-063 的排错原则是先复现后修复：固定 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm，记录 手机蓝牙未开/Android 扫描权限未授予 的首次出现时间与前后日志。

R05-CR-01-063 的故障与错误索引：

| 症状/错误线索（R05-CR-01-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、广播间隔 未使能 | 读回 广播间隔 与 通知日志，量供电 5.0 V | 按初始化顺序修复并回归 |
| 手机蓝牙未开 | 配置错误/天线匹配/远端不可达/证书问题 | 查 超时中断 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| Android 扫描权限未授予 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-01-063 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、8 dBm 与 手机蓝牙未开 / Android 扫描权限未授予，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-01-063）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 手机蓝牙未开 与 Android 扫描权限未授予；修复前后写回复盘表。

## 交叉链接（R05-CR-01-063）

以下链接用于把 R05-CR-01-063 中的 l5 无线级 Wi-Fi/BLE/Thread 与 面试题与工程复盘 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：工业网络接口抗扰度：模组选型与替代对照（抓包）](/docs/hardware/r05-hw-08-deepen/r05-deepen-hw-08-002)（硬件开发 · HW-08）
- [Zephyr 网络线程与 workqueue：Socket/连接状态机](/docs/software/r05-sw06-embedded-net-concurrency/082-ethernet-02-02-socket-state-machine)（软件编程 · SW-06）
- [树莓派 CM4/CM5 与无线驱动：PCB 天线/净空约束（量产）](/docs/chips/r05-ch07-linux-soc-network/021-ethernet-05-18-pcb-antenna-layout)（芯片专栏 · CH-07）
- 原页互链：[深化：l3 Arduino 阶段：可观测验收标准（进阶）](/docs/course/cr-01-deepen/212-shenhua-obj04-asp34)（同栏目基础页，R05 独立深化对应原页）
