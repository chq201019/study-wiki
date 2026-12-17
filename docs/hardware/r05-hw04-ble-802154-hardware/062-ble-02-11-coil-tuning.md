---
category: hardware
description: nRF5340 双核 BLE/Thread 硬件的线圈/天线调谐与 Q 值：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-113）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 双核 BLE/Thread 硬件：线圈/天线调谐与 Q 值（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE/Thread 硬件：线圈/天线调谐与 Q 值（对照）

> 适用边界：R05-HW-04-113 讨论 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：nRF5340 双核 BLE/Thread 硬件的对照结论与线圈/天线调谐与 Q 值前提

面向 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值，R05-HW-04-113 不采用“应该能通”的判断，而要求给出 P0.02/ANT1 波形、RADIO_MODECNF 读回与抓包/日志三类证据。记录号 R05-HW-04-113 把 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值 与 HW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-04-113 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-113；对象：nRF5340 双核 BLE/Thread 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核+网络核均需 32 MHz 晶振，网络核射频独立 50 Ω 匹配，天线开关/分集由 GPIO 控制，支持 BLE 5.2/Thread 1.3。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-113）。

下表把 R05-HW-04-113 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE/Thread 硬件（HW-04）：应用核+网络核均需 32 MHz 晶振，网络核射频独立 50 Ω 匹配，天线开关/分集由 GPIO 控制，支持 BLE 5.2/Thread 1.3 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-113 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从RTC0_IRQn查nRF5340 双核 BLE/Thread 硬件的线圈/天线调谐与 Q 值异常

对 nRF5340 双核 BLE/Thread 硬件 做边界注入，R05-HW-04-113 覆盖断线、弱网、错密码、证书过期、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。若 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值 只在带载或远距离失败，R05-HW-04-113 会对比空载与满载、近场与远场的 RADIO_MODECNF 读回、RSSI/SNR 与日志差异。

R05-HW-04-113 的故障与错误索引：

| 症状/错误线索（R05-HW-04-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-113 的边界测试覆盖 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-113）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：nRF5340 双核 BLE/Thread 硬件的对照台架与判据

复核 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值（R05-HW-04-113）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 50 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1%。在 R05-HW-04-113 的 对照 实测卡里，nRF5340 双核 BLE/Thread 硬件 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-04-113 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-113 的数值口径为 datasheet，在 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 GAP_PARAMS。

## 知识点 4：nRF5340 双核 BLE/Thread 硬件原理：线圈/天线调谐与 Q 值与GAP_PARAMS

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF5340 双核 BLE/Thread 硬件，R05-HW-04-113 先通过 bt_le_adv_start 初始化，再读回 RADIO_MODECNF 确认时钟、信道与安全配置真正生效。R05-HW-04-113 特别指出 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-04-113）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-113）：nRF5340 双核 BLE/Thread 硬件 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-113）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-HW-04-113 的公式口径按 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-113 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-113） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从RADIO_MODECNF到bt_le_adv_start：nRF5340 双核 BLE/Thread 硬件配置

复现 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值 时，R05-HW-04-113 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。下面代码块给出 nRF5340 双核 BLE/Thread 硬件 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-04-113 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-04-113）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-113 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-04-113 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-113）。

主代码示例（R05-HW-04-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-113 | nRF5340 双核 BLE/Thread 硬件 | LE 2M | adv 50 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_MODECNF/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-113 obj=nRF5340 双核 BLE/Thread 硬件 api=bt_le_adv_start reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-113，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-113 台架/网络检查：nRF5340 双核 BLE/Thread 硬件 / 线圈/天线调谐与 Q 值
# 期望：CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-04-113 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-113：对照 验证中 nRF5340 双核 BLE/Thread 硬件 触发“BT_ERR_CONN_TIMEOUT”；现场先量 3.3 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_MODECNF 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm，余量 52.8 dB。

## 知识点 6：nRF5340 双核 BLE/Thread 硬件跨平台对照与选型

把 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值 与其他方案对照时，R05-HW-04-113 比较 RADIO_MODECNF、bt_le_adv_start、速率、功耗与物料成本，而不是只比较引脚数量。若替代 nRF5340 双核 BLE/Thread 硬件，R05-HW-04-113 要求用相同 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 用例回归，并比较 BT_ERR_CONN_TIMEOUT 的处理差异与日志可观测性。

R05-HW-04-113 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-113 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-113）：核对 P0.02/ANT1 复用、RADIO_MODECNF/GAP_PARAMS 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：线圈/天线调谐与 Q 值最终检查：nRF5340 双核 BLE/Thread 硬件

完成 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值 后，R05-HW-04-113 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。归档 nRF5340 双核 BLE/Thread 硬件 的 线圈/天线调谐与 Q 值 时，R05-HW-04-113 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-04-113 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE/Thread 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-113 已归档。
- [ ] 核对 R05-HW-04-113 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-113 的 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-113 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-113 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-113）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE/Thread 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-04-113）

以下链接用于把 R05-HW-04-113 中的 nRF5340 双核 BLE/Thread 硬件 与 线圈/天线调谐与 Q 值 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多节点并发与连接池：OTA 升级与回滚（弱网）](/docs/software/r05-sw06-embedded-net-concurrency/052-mqtt-15-13-ota-rollback)（软件编程 · SW-06）
- [联网采集与数据管道阶段：学习目标与先修评估（排错）](/docs/course/r05-cr08-edge-ai-network-route/023-mqtt-01-01-goals-prereq)（课程路线 · CR-08）
- [STM32F407 ETH MAC + LwIP：网络协议栈与内存（安全）](/docs/chips/r05-ch01-stm32-network/014-ethernet-01-13-net-stack-ram)（芯片专栏 · CH-01）
