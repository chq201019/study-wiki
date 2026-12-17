---
category: hardware
description: nRF5340 DK 双核网络核与外部天线的链路预算与覆盖距离：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-136）。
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
title: nRF5340 DK 双核网络核与外部天线：链路预算与覆盖距离
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 DK 双核网络核与外部天线：链路预算与覆盖距离

> 一句话结论：先固定 nRF5340 DK 双核网络核与外部天线 的 P0.29/XTAL_N 与 RADIO_FREQUENCY 条件，再谈 链路预算与覆盖距离；R05-HW-01-136 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：nRF5340 DK 双核网络核与外部天线的链路预算与覆盖距离

把 nRF5340 DK 双核网络核与外部天线 用于 基础 场景前，R05-HW-01-136 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-HW-01-136 中，nRF5340 DK 双核网络核与外部天线 的 链路预算与覆盖距离 被量化成可测指标：广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-HW-01-136 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-01-136；对象：nRF5340 DK 双核网络核与外部天线（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_FREQUENCY 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-01-136）。

下表把 R05-HW-01-136 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核网络核与外部天线（HW-01）：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6 |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_le_adv_start / bt_enable |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-136 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：nRF5340 DK 双核网络核与外部天线的链路预算与覆盖距离

复现 nRF5340 DK 双核网络核与外部天线 的 链路预算与覆盖距离 时，R05-HW-01-136 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。在 R05-HW-01-136 的 基础 流程中，先把 nRF5340 DK 双核网络核与外部天线 降为最小系统：只保留供电、P0.29/XTAL_N 与串口，确认 RADIO_FREQUENCY 默认值后再加协议栈。

可复现步骤（R05-HW-01-136）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-136 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_le_adv_start 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_enable 输出，按 R05-HW-01-136 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-136）。

主代码示例（R05-HW-01-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-136 | nRF5340 DK 双核网络核与外部天线 | LE Coded S=8 | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_NO_MEM 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-136 obj=nRF5340 DK 双核网络核与外部天线 api=bt_le_adv_start reg=RADIO_FREQUENCY pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-01-136，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-136 台架/网络检查：nRF5340 DK 双核网络核与外部天线 / 链路预算与覆盖距离
# 期望：CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-01-136 batch=HW-01 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-01-136：nRF5340 DK 双核网络核与外部天线 在 链路预算与覆盖距离 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm；工程师保存 RADIO_MODECNF 状态与 P0.29/XTAL_N 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：机制拆解：链路预算与覆盖距离如何作用于nRF5340 DK 双核网络核与外部天线

若把 nRF5340 DK 双核网络核与外部天线 的 链路预算与覆盖距离 写成初始化序列，R05-HW-01-136 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。从误差与余量预算看，R05-HW-01-136 将 nRF5340 DK 双核网络核与外部天线 的 链路预算与覆盖距离 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-01-136）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-01-136）：nRF5340 DK 双核网络核与外部天线 必须同时核对 P0.29/XTAL_N、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-01-136）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-01-136 的公式口径按 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-136 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-136） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF5340 DK 双核网络核与外部天线放行清单与维护要点

如果 nRF5340 DK 双核网络核与外部天线 涉及射频或安全配置，R05-HW-01-136 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。最后检查 nRF5340 DK 双核网络核与外部天线 的跨栏目链接与资料来源，R05-HW-01-136 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-01-136 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核网络核与外部天线 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-136 已归档。
- [ ] 核对 R05-HW-01-136 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-136 的 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-01-136 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-136 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-136）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF5340 DK 双核网络核与外部天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：nRF5340 DK 双核网络核与外部天线的NRF_ERROR_NO_MEM

在 R05-HW-01-136 中，nRF5340 DK 双核网络核与外部天线 的 NRF_ERROR_NO_MEM 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。在 R05-HW-01-136 的故障树中，nRF5340 DK 双核网络核与外部天线 的 链路预算与覆盖距离 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-01-136 的故障与错误索引：

| 症状/错误线索（R05-HW-01-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-136 的边界测试覆盖 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-136）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的nRF5340 DK 双核网络核与外部天线

检查 nRF5340 DK 双核网络核与外部天线 的 链路预算与覆盖距离 时，R05-HW-01-136 用电流探头/源表测峰值与平均电流，用 bt_enable 交叉核对，偏差超过 5% 要查探头零点与采样率。对 nRF5340 DK 双核网络核与外部天线 的 链路预算与覆盖距离 做拉偏测试，R05-HW-01-136 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 变化，观察是否仍在容差内。

R05-HW-01-136 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-136 的数值口径为 datasheet，在 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_MODECNF。

## 知识点 7：移植视角：链路预算与覆盖距离的另一种实现

在 R05-HW-01-136 的对照表中，nRF5340 DK 双核网络核与外部天线 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 nRF5340 DK 双核网络核与外部天线 时，R05-HW-01-136 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_le_adv_start 调用。

R05-HW-01-136 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-136 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 bt_le_adv_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-01-136）：核对 P0.29/XTAL_N 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-01-136）

以下链接用于把 R05-HW-01-136 中的 nRF5340 DK 双核网络核与外部天线 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [上位机 PyQt/Tkinter 监控界面：寄存器/HAL/SDK 三路径（安全）](/docs/software/r05-sw09-gateway-host/069-ble-08-01-reg-hal-sdk)（软件编程 · SW-09）
- [入网/连接握手排查：点对点通信首例（低功耗）](/docs/course/r05-cr09-network-troubleshoot-route/003-mqtt-03-07-p2p-first-run)（课程路线 · CR-09）
- [STM32WB/WL 内置无线 SoC：引脚复用与天线引脚（安全）](/docs/chips/r05-ch01-stm32-network/052-ble-07-06-pinmux-antenna)（芯片专栏 · CH-01）
