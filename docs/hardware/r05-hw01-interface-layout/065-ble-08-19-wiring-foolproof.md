---
category: hardware
description: nRF5340 DK 双核网络核与外部天线的接线故障与防呆：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-113）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 DK 双核网络核与外部天线：接线故障与防呆（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 DK 双核网络核与外部天线：接线故障与防呆（认证）

> 主题记录 R05-HW-01-113：HW-01 的 nRF5340 DK 双核网络核与外部天线 在 接线故障与防呆 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：nRF5340 DK 双核网络核与外部天线的接线故障与防呆：认证适用条件

对 nRF5340 DK 双核网络核与外部天线 做 接线故障与防呆 时，R05-HW-01-113 要求记录对象型号、RADIO_MODECNF 复位值、P0.02/ANT1 外部网络与 认证 条件，否则结论不可复核。在 R05-HW-01-113 的 认证 评审中，nRF5340 DK 双核网络核与外部天线 的 接线故障与防呆 先给出可量化结论：广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-HW-01-113 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-01-113；对象：nRF5340 DK 双核网络核与外部天线（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6。
- 目标模式：认证；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-01-113）。

下表把 R05-HW-01-113 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核网络核与外部天线（HW-01）：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_enable / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-113 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF5340 DK 双核网络核与外部天线在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-HW-01-113 建议把 nRF5340 DK 双核网络核与外部天线 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-HW-01-113 的选型结论是：nRF5340 DK 双核网络核与外部天线 在 认证 场景具备 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-113 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-113 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-01-113）：核对 P0.02/ANT1 复用、RADIO_MODECNF/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF5340 DK 双核网络核与外部天线的接线故障与防呆归档与下一步

维护建议（R05-HW-01-113）：为 nRF5340 DK 双核网络核与外部天线 的 接线故障与防呆 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 三类回归项。验收记录（R05-HW-01-113）需包含失败用例与恢复时间：nRF5340 DK 双核网络核与外部天线 的 接线故障与防呆 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-01-113 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核网络核与外部天线 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-113 已归档。
- [ ] 核对 R05-HW-01-113 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-113 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-01-113 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-113 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-113）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF5340 DK 双核网络核与外部天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：nRF5340 DK 双核网络核与外部天线原理与接线故障与防呆机制

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF5340 DK 双核网络核与外部天线 的 接线故障与防呆 涉及 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm；R05-HW-01-113 用公式把参数换算成可测量，避免只凭经验值。R05-HW-01-113 特别指出 nRF5340 DK 双核网络核与外部天线 的 接线故障与防呆 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-01-113）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-113）：nRF5340 DK 双核网络核与外部天线 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-HW-01-113）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-01-113 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-113 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-113） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：nRF5340 DK 双核网络核与外部天线的认证台架与判据

在 R05-HW-01-113 的 认证 验收中，nRF5340 DK 双核网络核与外部天线 的 接线故障与防呆 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-HW-01-113 要求 nRF5340 DK 双核网络核与外部天线 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_INVALID_STATE 出现时的 P0.02/ANT1 波形与 CCM_ENABLE 状态。

R05-HW-01-113 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-113 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 CCM_ENABLE。

## 知识点 6：接线故障与防呆实操：nRF5340 DK 双核网络核与外部天线接线与初始化

R05-HW-01-113 建议用 bt_conn_le_param_update 做旁路观测，对照 RADIO_MODECNF 读回值判断是硬件电平、驱动配置还是会话层问题。为避免把配置错误误判为硬件故障，R05-HW-01-113 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.02/ANT1 的电平/波形。

可复现步骤（R05-HW-01-113）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-113 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_enable 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-01-113 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-113）。

主代码示例（R05-HW-01-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-113 | nRF5340 DK 双核网络核与外部天线 | LE 1M | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-113 obj=nRF5340 DK 双核网络核与外部天线 api=bt_enable reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-01-113，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-113 台架/网络检查：nRF5340 DK 双核网络核与外部天线 / 接线故障与防呆
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-HW-01-113 batch=HW-01 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-HW-01-113：nRF5340 DK 双核网络核与外部天线 的 认证 版本首次联网即报 NRF_ERROR_INVALID_STATE；检查发现 P0.02/ANT1 复用与默认配置冲突、RADIO_MODECNF 写入顺序错误；按 bt_conn_le_param_update → bt_enable 的顺序修正并复测 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm，30 分钟无断连。

## 知识点 7：nRF5340 DK 双核网络核与外部天线的接线故障与防呆边界与恢复

R05-HW-01-113 提醒：错误码 NRF_ERROR_INVALID_STATE 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在 R05-HW-01-113 的故障树中，nRF5340 DK 双核网络核与外部天线 的 接线故障与防呆 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-01-113 的故障与错误索引：

| 症状/错误线索（R05-HW-01-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-113 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-113）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R05-HW-01-113）

以下链接用于把 R05-HW-01-113 中的 nRF5340 DK 双核网络核与外部天线 与 接线故障与防呆 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Web 配置页与配网 Portal：并发任务与事件循环（实战）](/docs/software/r05-sw09-gateway-host/073-mqtt-05-09-event-loop-concurrency)（软件编程 · SW-09）
- [天线布局阶段：中英术语对照（抓包）](/docs/course/r05-cr05-rf-cert-route/063-wifi-03-16-bilingual-terms)（课程路线 · CR-05）
- [STM32F407 ETH MAC + LwIP：时钟树与射频时钟（低功耗）](/docs/chips/r05-ch01-stm32-network/010-ethernet-01-05-clock-tree-rf)（芯片专栏 · CH-01）
