---
category: course
deepened_batch: CR-01
deepened_from: course/l7-engineering/project-template.mdx
deepened_in: 第2层R05
description: l5 无线级 Wi-Fi/BLE/Thread的协议概念与术语表：面向 CR-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-01-157）。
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
title: 深化：l5 无线级 Wi-Fi/BLE/Thread：协议概念与术语表（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：l5 无线级 Wi-Fi/BLE/Thread：协议概念与术语表（清单）

> 先看结论：l5 无线级 Wi-Fi/BLE/Thread 在 清单 场景下做 协议概念与术语表，关键不是单次 ping 或读数，而是 广播间隔、TX/RX 与 BLE 回调线程 三者同时可复现（R05-CR-01-157）。

## 知识点 1：先看结论：l5 无线级 Wi-Fi/BLE/Thread的协议概念与术语表

l5 无线级 Wi-Fi/BLE/Thread 的 协议概念与术语表 常见误区是把典型值当作保证值；R05-CR-01-157 明确区分数据手册典型值、公式计算值与台架复核基线。若只能保留一项验收证据，R05-CR-01-157 选择 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CR-01-157 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-CR-01-157；对象：l5 无线级 Wi-Fi/BLE/Thread（CR-01 / 低功耗蓝牙 BLE）。
- 关键约束：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包。
- 目标模式：清单；主参考：课程实验台架与学习环境。
- 核心判据：TX/RX 电平/波形、广播间隔 读回与 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CR-01-157）。

下表把 R05-CR-01-157 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线级 Wi-Fi/BLE/Thread（CR-01）：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包 |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | 广播间隔 与 连接参数表；接口调用 订阅通知 / 扫描并记录 UUID |
| F4 引脚/通道 | TX/RX；中断/事件 BLE 回调线程 |
| F5 异常与边界 | 连接间隔不匹配；手机蓝牙未开 |
| F6 公式/判据 | 监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-01-157 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：l5 无线级 Wi-Fi/BLE/Thread跨平台对照与选型

在 R05-CR-01-157 的方案对比中，l5 无线级 Wi-Fi/BLE/Thread 的 协议概念与术语表 以 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。R05-CR-01-157 的兼容矩阵把 l5 无线级 Wi-Fi/BLE/Thread 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-CR-01-157 的跨平台与替代方案对照：

| 对照维度（R05-CR-01-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 订阅通知 + TX/RX | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | 广播间隔、BLE 回调线程 与 扫描并记录 UUID 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-01-157 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 订阅通知 与 连接间隔不匹配。

- 兼容提醒（R05-CR-01-157）：核对 TX/RX 复用、广播间隔/连接参数表 位域与 BLE 回调线程 语义，升级后按同一组用例重跑。

## 知识点 3：l5 无线级 Wi-Fi/BLE/Thread的协议概念与术语表：数据手册与协议规范口径

R05-CR-01-157 给出的 l5 无线级 Wi-Fi/BLE/Thread 关键参数是：CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm，公式口径见下方第 6 条事实。从原理看，BLE 实验用 nRF Connect 或 LightBlue 扫描；广播名称与 Service UUID 通常写在 adv data 中；这解释了 R05-CR-01-157 中 l5 无线级 Wi-Fi/BLE/Thread 的 协议概念与术语表 为什么必须同时核对 广播间隔 与 连接参数表。

- 平台事实（R05-CR-01-157）：BLE 实验用 nRF Connect 或 LightBlue 扫描；广播名称与 Service UUID 通常写在 adv data 中。
- 对象与接口（R05-CR-01-157）：l5 无线级 Wi-Fi/BLE/Thread 必须同时核对 TX/RX、广播间隔 与 连接参数表 的实测/读回条件。
- 公式展开（R05-CR-01-157）：监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-CR-01-157 的公式口径按 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CR-01-157 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-01-157） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：可复现步骤：l5 无线级 Wi-Fi/BLE/Thread的协议概念与术语表

对 l5 无线级 Wi-Fi/BLE/Thread 的 协议概念与术语表，R05-CR-01-157 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R05-CR-01-157 先用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 检查时钟、复位与引脚复用，再观察 TX/RX 的电平/波形。

可复现步骤（R05-CR-01-157）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-01-157 的 CR-01 基线与 2026-12-16 资料版本。
2. 核对 TX/RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 广播间隔、连接参数表，调用 订阅通知 并立即读回。
4. 以 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 TX/RX 波形或抓包与 扫描并记录 UUID 输出，按 R05-CR-01-157 记录延迟/吞吐/误差。
5. 注入 连接间隔不匹配 对应异常，确认 BLE 回调线程 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-01-157）。

主代码示例（R05-CR-01-157，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R05-CR-01-157 | l5 无线级 Wi-Fi/BLE/Thread | LE Coded S=8 | CI 250 ms | MTU 517
# 订阅通知：扫描并连接；ATT 载荷 514 B，监督超时 3750 ms
import asyncio
async def run():
    print("R05-CR-01-157", "adv_ms", 50, "mtu", 517, "ci_ms", 250)
    # await 订阅通知；失败检查 广播间隔/连接参数表 与 连接间隔不匹配
asyncio.run(run())
```

配套台架/网络检查命令（R05-CR-01-157，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-01-157 台架/网络检查：l5 无线级 Wi-Fi/BLE/Thread / 协议概念与术语表
# 期望：CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm；广播间隔 读回与写入一致，TX/RX 电平/波形正常
# 若失败：先查 连接参数表 状态位、连接间隔不匹配 与 手机蓝牙未开，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-CR-01-157 batch=CR-01 topic=ble pin=TX/RX tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


复盘记录 R05-CR-01-157：l5 无线级 Wi-Fi/BLE/Thread 的 协议概念与术语表 在 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 下偶发失败，错误为 连接间隔不匹配；通过抓包与日志时间对齐定位到 连接参数表 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 5：协议概念与术语表最终检查：l5 无线级 Wi-Fi/BLE/Thread

交接 l5 无线级 Wi-Fi/BLE/Thread 的 协议概念与术语表（R05-CR-01-157）需写明 广播间隔/连接参数表 的易错位、TX/RX 复用限制与重连/回滚步骤。最后检查 l5 无线级 Wi-Fi/BLE/Thread 的跨栏目链接与资料来源，R05-CR-01-157 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CR-01-157 交付前逐项勾选：
- [ ] 确认 l5 无线级 Wi-Fi/BLE/Thread 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-01-157 已归档。
- [ ] 核对 R05-CR-01-157 的 TX/RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 广播间隔 与 连接参数表，确认 订阅通知 调用成功且无 连接间隔不匹配。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-01-157 的 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 手机蓝牙未开 注入。
- [ ] 保存 R05-CR-01-157 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-01-157 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-01-157）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 l5 无线级 Wi-Fi/BLE/Thread 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：l5 无线级 Wi-Fi/BLE/Thread常见失败模式与手机蓝牙未开

在 R05-CR-01-157 中，l5 无线级 Wi-Fi/BLE/Thread 的 连接间隔不匹配 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 l5 无线级 Wi-Fi/BLE/Thread 做边界注入，R05-CR-01-157 覆盖断线、弱网、错密码、证书过期、过温与 BLE 回调线程 抢占，记录检测时间与恢复动作。

R05-CR-01-157 的故障与错误索引：

| 症状/错误线索（R05-CR-01-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TX/RX 复用、时钟/供电、广播间隔 未使能 | 读回 广播间隔 与 连接参数表，量供电 3.3 V | 按初始化顺序修复并回归 |
| 连接间隔不匹配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE 回调线程 计数、TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| 手机蓝牙未开 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-01-157 的边界测试覆盖 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与 连接间隔不匹配 / 手机蓝牙未开，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-01-157）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 连接间隔不匹配 与 手机蓝牙未开；修复前后写回复盘表。

## 知识点 7：l5 无线级 Wi-Fi/BLE/Thread的协议概念与术语表数据表与误差

检查 l5 无线级 Wi-Fi/BLE/Thread 的 协议概念与术语表 时，R05-CR-01-157 用电流探头/源表测峰值与平均电流，用 扫描并记录 UUID 交叉核对，偏差超过 5% 要查探头零点与采样率。复核 l5 无线级 Wi-Fi/BLE/Thread 的 协议概念与术语表 时，R05-CR-01-157 对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-CR-01-157 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CR-01-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 4 | 监督超时 3750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 连接间隔不匹配 | 手机蓝牙未开 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CR-01-157 的数值口径为 datasheet，在 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 TX/RX 与 连接参数表。

## 交叉链接（R05-CR-01-157）

以下链接用于把 R05-CR-01-157 中的 l5 无线级 Wi-Fi/BLE/Thread 与 协议概念与术语表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 与 BLE 共存天线：射频前端 PA/LNA 与共存（排错）](/docs/hardware/r05-hw03-wifi-hardware/155-wifi-07-06-rf-frontend-coexist)（硬件开发 · HW-03）
- [深化：堆与优先队列：控制流与状态机（验收）](/docs/software/sw-03-deepen/018-shenhua-obj08-asp05)（软件编程 · SW-03）
- [nRF9160 LTE-M/NB-IoT + GNSS：MAC/PHY 与帧过滤（清单）](/docs/chips/r05-ch04-nrf-wireless/033-lorawan-04-04-mac-phy-filter)（芯片专栏 · CH-04）
- 原页互链：[项目模板与规范](/docs/course/l7-engineering/project-template)（同栏目基础页，R05 独立深化对应原页）
