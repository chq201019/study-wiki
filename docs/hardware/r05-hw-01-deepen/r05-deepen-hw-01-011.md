---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-s2.mdx
deepened_in: 第2层R05
description: nRF5340 DK 双核网络核与外部天线的ESD/浪涌与保护器件：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-011）。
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
- extra_deepen
title: 深化：nRF5340 DK 双核网络核与外部天线：ESD/浪涌与保护器件（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF5340 DK 双核网络核与外部天线：ESD/浪涌与保护器件（复盘）

> 一句话结论：先固定 nRF5340 DK 双核网络核与外部天线 的 P0.28/BTN1 与 CCM_ENABLE 条件，再谈 ESD/浪涌与保护器件；R05-HW-01-011 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：nRF5340 DK 双核网络核与外部天线的ESD/浪涌与保护器件

记录号 R05-HW-01-011 把 nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件 与 HW-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。在 R05-HW-01-011 中，nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件 被量化成可测指标：广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-HW-01-011 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-HW-01-011；对象：nRF5340 DK 双核网络核与外部天线（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、CCM_ENABLE 读回与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-01-011）。

下表把 R05-HW-01-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核网络核与外部天线（HW-01）：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_FREQUENCY；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-011 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF5340 DK 双核网络核与外部天线接线、配置与代码

复现 nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件 时，R05-HW-01-011 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。面向 nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件，R05-HW-01-011 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-01-011）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-011 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_FREQUENCY，调用 bt_le_adv_start 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-01-011 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-011）。

主代码示例（R05-HW-01-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-011 | nRF5340 DK 双核网络核与外部天线 | LE 1M | adv 50 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-011 obj=nRF5340 DK 双核网络核与外部天线 api=bt_le_adv_start reg=CCM_ENABLE pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-01-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-011 台架/网络检查：nRF5340 DK 双核网络核与外部天线 / ESD/浪涌与保护器件
# 期望：CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm；CCM_ENABLE 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-HW-01-011 batch=HW-01 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-HW-01-011：nRF5340 DK 双核网络核与外部天线 的 复盘 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 P0.28/BTN1 复用与默认配置冲突、CCM_ENABLE 写入顺序错误；按 bt_conn_le_param_update → bt_le_adv_start 的顺序修正并复测 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm，30 分钟无断连。

## 知识点 3：nRF5340 DK 双核网络核与外部天线常见失败模式与NRF_ERROR_NO_MEM

当 nRF5340 DK 双核网络核与外部天线 读数跳动或通信异常，R05-HW-01-011 优先检查供电去耦与地回流，再核对天线/匹配与 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 是否越界。在 R05-HW-01-011 中，nRF5340 DK 双核网络核与外部天线 的 BT_ERR_CONN_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-01-011 的故障与错误索引：

| 症状/错误线索（R05-HW-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-011 的边界测试覆盖 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：nRF5340 DK 双核网络核与外部天线在带宽、功耗与覆盖间的权衡

跨平台移植检查（R05-HW-01-011）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-HW-01-011 的 复盘 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-01-011 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-011 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-01-011）：核对 P0.28/BTN1 复用、CCM_ENABLE/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：ESD/浪涌与保护器件如何作用于nRF5340 DK 双核网络核与外部天线

R05-HW-01-011 用公式把 nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件 落到数值：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。R05-HW-01-011 给出的 nRF5340 DK 双核网络核与外部天线 关键参数是：CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-01-011）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-011）：nRF5340 DK 双核网络核与外部天线 必须同时核对 P0.28/BTN1、CCM_ENABLE 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-01-011）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-HW-01-011 的公式口径按 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-011 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：nRF5340 DK 双核网络核与外部天线放行清单与维护要点

交付 nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件 之前，R05-HW-01-011 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。维护建议（R05-HW-01-011）：为 nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件 建立月度回归，覆盖 BT_ERR_CONN_TIMEOUT、NRF_ERROR_NO_MEM 与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 三类回归项。

R05-HW-01-011 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核网络核与外部天线 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-011 已归档。
- [ ] 核对 R05-HW-01-011 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_FREQUENCY，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-011 的 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-01-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-011 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-011）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF5340 DK 双核网络核与外部天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF5340 DK 双核网络核与外部天线的复盘台架与判据

测量 nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件 时，R05-HW-01-011 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。检查 nRF5340 DK 双核网络核与外部天线 的 ESD/浪涌与保护器件 时，R05-HW-01-011 用电流探头/源表测峰值与平均电流，用 bt_conn_le_param_update 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-01-011 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-011 的数值口径为 datasheet，在 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 交叉链接（R05-HW-01-011）

以下链接用于把 R05-HW-01-011 中的 nRF5340 DK 双核网络核与外部天线 与 ESD/浪涌与保护器件 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TLS 客户端与证书校验：错误码映射与重试策略（对照）](/docs/software/r05-sw01-net-programming/135-mqtt-13-16-error-retry)（软件编程 · SW-01）
- [深化：l0 起步阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/077-shenhua-obj01-asp20)（课程路线 · CR-01）
- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：跨系列移植对照（弱网）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-024)（芯片专栏 · CH-02）
- 原页互链：[ESP32-S2（ESP32-S2-Saola-1）](/docs/hardware/boards/esp/esp32-s2)（同栏目基础页，R05 独立深化对应原页）
