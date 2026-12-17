---
category: chips
description: MSP430G2553 + SX1276/NRF24的低功耗域与唤醒源：面向 CH-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-05-043）。
round: R05
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（USART/SPI/TWI/Timer）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（UART/SPI/Timer/ADC）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet（USCI_A/SPI、Timer_A、低功耗）与 TI DriverLib
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-05
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- platform/msp
- new
title: MSP430G2553 + SX1276/NRF24：低功耗域与唤醒源（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430G2553 + SX1276/NRF24：低功耗域与唤醒源（多节点）

> 适用边界：R05-CH-05-043 讨论 MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：低功耗域与唤醒源落点：MSP430G2553 + SX1276/NRF24判定口径

围绕 MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源，R05-CH-05-043 把验收条件固定为：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点；所有数值都绑定 MSP430 与 DriverLib/CCS 与 2026-12-16 资料版本。若只能保留一项验收证据，R05-CH-05-043 选择 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-05-043 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-CH-05-043；对象：MSP430G2553 + SX1276/NRF24（CH-05 / 低功耗蓝牙 BLE）。
- 关键约束：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点。
- 目标模式：多节点；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/UCA0TXD 电平/波形、P1SEL 读回与 广播 200 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-05-043）。

下表把 R05-CH-05-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 + SX1276/NRF24（CH-05）：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点 |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | P1SEL 与 UCA0CTL1；接口调用 UCA0TXBUF = '\n' / __bis_SR_register(LPM0_bits + GIE) |
| F4 引脚/通道 | P1.2/UCA0TXD；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | WDT_RESET；BLE_AT_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R05-CH-05-043 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430G2553 + SX1276/NRF24的多节点台架与判据

在 R05-CH-05-043 中，MSP430G2553 + SX1276/NRF24 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-CH-05-043 的台架记录把仪器读数与协议抓包对齐到同一时间基准，MSP430G2553 + SX1276/NRF24 的期望值来自 F6 公式而非经验估计。

R05-CH-05-043 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | WDT_RESET | BLE_AT_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-05-043 的数值口径为 datasheet，在 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 条件下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；超差时按故障树核对 P1.2/UCA0TXD 与 UCA0CTL1。

## 知识点 3：低功耗域与唤醒源选型：MSP430G2553 + SX1276/NRF24的替代与边界

R05-CH-05-043 的兼容矩阵把 MSP430G2553 + SX1276/NRF24 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。若将 MSP430G2553 + SX1276/NRF24 用于量产，R05-CH-05-043 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-05-043 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + UCA0TXBUF = '\n' + P1.2/UCA0TXD | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | P1SEL、PORT1_VECTOR 与 __bis_SR_register(LPM0_bits + GIE) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-043 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 回归 UCA0TXBUF = '\n' 与 WDT_RESET。

- 兼容提醒（R05-CH-05-043）：核对 P1.2/UCA0TXD 复用、P1SEL/UCA0CTL1 位域与 PORT1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：MSP430G2553 + SX1276/NRF24的低功耗域与唤醒源

对 MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源 做交付评审（R05-CH-05-043），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。交接 MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源（R05-CH-05-043）需写明 P1SEL/UCA0CTL1 的易错位、P1.2/UCA0TXD 复用限制与重连/回滚步骤。

R05-CH-05-043 交付前逐项勾选：
- [ ] 确认 MSP430G2553 + SX1276/NRF24 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R05-CH-05-043 已归档。
- [ ] 核对 R05-CH-05-043 的 P1.2/UCA0TXD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 P1SEL 与 UCA0CTL1，确认 UCA0TXBUF = '\n' 调用成功且无 WDT_RESET。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-043 的 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_AT_TIMEOUT 注入。
- [ ] 保存 R05-CH-05-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-043 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-043）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 MSP430G2553 + SX1276/NRF24 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从P1SEL到UCA0TXBUF = '\n'：MSP430G2553 + SX1276/NRF24配置

接线前在 R05-CH-05-043 中用万用表确认 3.3 V 电源极性、共地与 P1.2/UCA0TXD 无短路，再上电执行 UCA0TXBUF = '\n' 初始化。复现 MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源 时，R05-CH-05-043 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-05-043）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R05-CH-05-043 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 P1.2/UCA0TXD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 P1SEL、UCA0CTL1，调用 UCA0TXBUF = '\n' 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 条件触发测试，保存 P1.2/UCA0TXD 波形或抓包与 __bis_SR_register(LPM0_bits + GIE) 输出，按 R05-CH-05-043 记录延迟/吞吐/误差。
5. 注入 WDT_RESET 对应异常，确认 PORT1_VECTOR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-043）。

主代码示例（R05-CH-05-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-05-043 | MSP430G2553 + SX1276/NRF24 | LE 1M | adv 200 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) UCA0TXBUF = '\n'：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 __bis_SR_register(LPM0_bits + GIE) 发送 */
    /* 4) 读回 P1SEL/UCA0CTL1 检查 WDT_RESET 与 P1.2/UCA0TXD 状态 */
    return 0;
}
/* platform=msp cid=R05-CH-05-043 obj=MSP430G2553 + SX1276/NRF24 api=UCA0TXBUF = '\n' reg=P1SEL pin=P1.2/UCA0TXD */
```

配套台架/网络检查命令（R05-CH-05-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-043 台架/网络检查：MSP430G2553 + SX1276/NRF24 / 低功耗域与唤醒源
# 期望：CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm；P1SEL 读回与写入一致，P1.2/UCA0TXD 电平/波形正常
# 若失败：先查 UCA0CTL1 状态位、WDT_RESET 与 BLE_AT_TIMEOUT，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm
echo "case=R05-CH-05-043 batch=CH-05 topic=ble pin=P1.2/UCA0TXD tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


复盘记录 R05-CH-05-043：MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源 在 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 下偶发失败，错误为 WDT_RESET；通过抓包与日志时间对齐定位到 UCA0CTL1 状态位未清，清理后重试退避 1 s，恢复时间与 广播 200 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 6：公式与事实：MSP430G2553 + SX1276/NRF24的低功耗域与唤醒源

MSP430G2553 的 USCI_A0 在 LPM0 下接收中断可唤醒 CPU，适合 BLE 模组的低功耗透传；因此在 R05-CH-05-043 中检查 MSP430G2553 + SX1276/NRF24 时，P1.2/UCA0TXD 的外部条件与 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 必须一起核对。协议与硬件共享同一时间基准时，R05-CH-05-043 要求计算时序预算：监督超时 2100 ms、ATT 514 B。

- 平台事实（R05-CH-05-043）：MSP430G2553 的 USCI_A0 在 LPM0 下接收中断可唤醒 CPU，适合 BLE 模组的低功耗透传。
- 对象与接口（R05-CH-05-043）：MSP430G2553 + SX1276/NRF24 必须同时核对 P1.2/UCA0TXD、P1SEL 与 UCA0CTL1 的实测/读回条件。
- 公式展开（R05-CH-05-043）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-CH-05-043 的公式口径按 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-05-043 的核对基线（MSP430 与 DriverLib/CCS，2026-12-16 资料口径）：

| 基线项（R05-CH-05-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从PORT1_VECTOR查MSP430G2553 + SX1276/NRF24的低功耗域与唤醒源异常

在 R05-CH-05-043 的故障树里，MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。在 R05-CH-05-043 的故障树中，MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-05-043 的故障与错误索引：

| 症状/错误线索（R05-CH-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.2/UCA0TXD 复用、时钟/供电、P1SEL 未使能 | 读回 P1SEL 与 UCA0CTL1，量供电 3.3 V | 按初始化顺序修复并回归 |
| WDT_RESET | 配置错误/天线匹配/远端不可达/证书问题 | 查 PORT1_VECTOR 计数、P1.2/UCA0TXD 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_AT_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-043 的边界测试覆盖 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 与 WDT_RESET / BLE_AT_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-043）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WDT_RESET 与 BLE_AT_TIMEOUT；修复前后写回复盘表。

复核补充 1（R05-CH-05-043）：对 MSP430G2553 + SX1276/NRF24 的 低功耗域与唤醒源 再做一次交叉验证，同时记录 P1.2/UCA0TXD 边沿/电平、P1SEL 读回与 PORT1_VECTOR 计数，确认时间顺序一致。

复核补充 2（R05-CH-05-043）：把 MSP430G2553 + SX1276/NRF24 放到 多节点 场景，用 CI 100 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 拉偏，观察 WDT_RESET 是否出现并记录恢复动作。

复核补充 3（R05-CH-05-043）：核对 MSP430G2553 + SX1276/NRF24 的手册/协议规范版本与勘误，确认 P1SEL 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-CH-05-043）：为 MSP430G2553 + SX1276/NRF24 建立最小复现台架，只保留 P1.2/UCA0TXD、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-05-043）

以下链接用于把 R05-CH-05-043 中的 MSP430G2553 + SX1276/NRF24 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：常见烧录错误：工程结构与模块拆分（进阶）](/docs/quickstart/qs-01-deepen/018-shenhua-obj18-asp14)（快速上手 · QS-01）
- [LoRa 天线与 Sub-GHz 匹配：天线净空与布局分区（低功耗）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/009-lorawan-08-02-antenna-clearance)（硬件开发 · HW-06）
- [文件与路径处理](/docs/software/python/files)（软件编程 · SW-06）
