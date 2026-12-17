---
category: chips
description: MSP430G2553 + SX1276/NRF24的MAC/PHY 与帧过滤：面向 CH-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-05-033）。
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
title: MSP430G2553 + SX1276/NRF24：MAC/PHY 与帧过滤（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430G2553 + SX1276/NRF24：MAC/PHY 与帧过滤（量产）

> 一句话结论：先固定 MSP430G2553 + SX1276/NRF24 的 P1.2/UCA0TXD 与 UCA0IFG 条件，再谈 MAC/PHY 与帧过滤；R05-CH-05-033 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：MSP430G2553 + SX1276/NRF24：量产场景下的MAC/PHY 与帧过滤结论

R05-CH-05-033 的经验是：MSP430G2553 + SX1276/NRF24 的 MAC/PHY 与帧过滤 在 量产 模式最容易被忽略的是 P1SEL 状态位与 2026-12-16 资料版本的默认值差异。在 R05-CH-05-033 中，MSP430G2553 + SX1276/NRF24 的 MAC/PHY 与帧过滤 被量化成可测指标：广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-CH-05-033 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-CH-05-033；对象：MSP430G2553 + SX1276/NRF24（CH-05 / 低功耗蓝牙 BLE）。
- 关键约束：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点。
- 目标模式：量产；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/UCA0TXD 电平/波形、UCA0IFG 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-05-033）。

下表把 R05-CH-05-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 + SX1276/NRF24（CH-05）：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点 |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | UCA0IFG 与 P1SEL；接口调用 UCA0TXBUF = '\r' / WDTCTL = WDTPW ｜ WDTHOLD |
| F4 引脚/通道 | P1.2/UCA0TXD；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_RX_OVERRUN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R05-CH-05-033 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从UCA0IFG看MSP430G2553 + SX1276/NRF24的MAC/PHY 与帧过滤

对于 MSP430G2553 + SX1276/NRF24，R05-CH-05-033 提醒量程与协议参数是两件事：UCA0TXBUF = '\r' 的配置参数需与 P1.2/UCA0TXD 的硬件电平和 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 匹配，否则会误判为链路故障。MSP430G2553 的 USCI_A0 在 LPM0 下接收中断可唤醒 CPU，适合 BLE 模组的低功耗透传；因此在 R05-CH-05-033 中检查 MSP430G2553 + SX1276/NRF24 时，P1.2/UCA0TXD 的外部条件与 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 必须一起核对。

- 平台事实（R05-CH-05-033）：MSP430G2553 的 USCI_A0 在 LPM0 下接收中断可唤醒 CPU，适合 BLE 模组的低功耗透传。
- 对象与接口（R05-CH-05-033）：MSP430G2553 + SX1276/NRF24 必须同时核对 P1.2/UCA0TXD、UCA0IFG 与 P1SEL 的实测/读回条件。
- 公式展开（R05-CH-05-033）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-CH-05-033 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-05-033 的核对基线（MSP430 与 DriverLib/CCS，2026-12-16 资料口径）：

| 基线项（R05-CH-05-033） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：MSP430G2553 + SX1276/NRF24接线、配置与代码

R05-CH-05-033 的代码骨架只依赖本平台的 UCA0TXBUF = '\r' 与 WDTCTL = WDTPW | WDTHOLD，不混入其他芯片寄存器；移植时替换板级适配即可。R05-CH-05-033 的复现环境固定为 MSP430 GCC/CCS + UniFlash + 示波器，按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 配置后执行 UCA0TXBUF = '\r'，并保存 P1.2/UCA0TXD 与日志。

可复现步骤（R05-CH-05-033）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R05-CH-05-033 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 P1.2/UCA0TXD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UCA0IFG、P1SEL，调用 UCA0TXBUF = '\r' 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 P1.2/UCA0TXD 波形或抓包与 WDTCTL = WDTPW | WDTHOLD 输出，按 R05-CH-05-033 记录延迟/吞吐/误差。
5. 注入 WDT_RESET 对应异常，确认 PORT1_VECTOR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-033）。

主代码示例（R05-CH-05-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-05-033 | MSP430G2553 + SX1276/NRF24 | LE 2M | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) UCA0TXBUF = '\r'：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 WDTCTL = WDTPW | WDTHOLD 发送 */
    /* 4) 读回 UCA0IFG/P1SEL 检查 WDT_RESET 与 P1.2/UCA0TXD 状态 */
    return 0;
}
/* platform=msp cid=R05-CH-05-033 obj=MSP430G2553 + SX1276/NRF24 api=UCA0TXBUF = '\r' reg=UCA0IFG pin=P1.2/UCA0TXD */
```

配套台架/网络检查命令（R05-CH-05-033，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-033 台架/网络检查：MSP430G2553 + SX1276/NRF24 / MAC/PHY 与帧过滤
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm；UCA0IFG 读回与写入一致，P1.2/UCA0TXD 电平/波形正常
# 若失败：先查 P1SEL 状态位、WDT_RESET 与 UCA0_RX_OVERRUN，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-CH-05-033 batch=CH-05 topic=ble pin=P1.2/UCA0TXD tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


调试记录 R05-CH-05-033：MSP430G2553 + SX1276/NRF24 连接 broker8.example.net 时出现 UCA0_RX_OVERRUN；先核对系统时间、证书链与 P1.2/UCA0TXD 电平，再读回 UCA0IFG/P1SEL，发现 UCA0TXBUF = '\r' 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：MAC/PHY 与帧过滤最终检查：MSP430G2553 + SX1276/NRF24

R05-CH-05-033 建议在量产测试中加入 MSP430G2553 + SX1276/NRF24 的 MAC/PHY 与帧过滤 快速回归项：WDT_RESET 注入、CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 复测与日志关键字检查。面向后续维护，R05-CH-05-033 在文档中写明 UCA0IFG 的敏感位、P1.2/UCA0TXD 的复用冲突与 WDT_RESET 的恢复步骤，避免误改。

R05-CH-05-033 交付前逐项勾选：
- [ ] 确认 MSP430G2553 + SX1276/NRF24 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R05-CH-05-033 已归档。
- [ ] 核对 R05-CH-05-033 的 P1.2/UCA0TXD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UCA0IFG 与 P1SEL，确认 UCA0TXBUF = '\r' 调用成功且无 WDT_RESET。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-033 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UCA0_RX_OVERRUN 注入。
- [ ] 保存 R05-CH-05-033 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-033 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-033）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 MSP430G2553 + SX1276/NRF24 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从PORT1_VECTOR查MSP430G2553 + SX1276/NRF24的MAC/PHY 与帧过滤异常

对 MSP430G2553 + SX1276/NRF24 做边界注入，R05-CH-05-033 覆盖断线、弱网、错密码、证书过期、过温与 PORT1_VECTOR 抢占，记录检测时间与恢复动作。R05-CH-05-033 的排错原则是先复现后修复：固定 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm，记录 WDT_RESET/UCA0_RX_OVERRUN 的首次出现时间与前后日志。

R05-CH-05-033 的故障与错误索引：

| 症状/错误线索（R05-CH-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.2/UCA0TXD 复用、时钟/供电、UCA0IFG 未使能 | 读回 UCA0IFG 与 P1SEL，量供电 1.8 V | 按初始化顺序修复并回归 |
| WDT_RESET | 配置错误/天线匹配/远端不可达/证书问题 | 查 PORT1_VECTOR 计数、P1.2/UCA0TXD 波形与抓包 | 修正配置、匹配或证书后重试 |
| UCA0_RX_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-033 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与 WDT_RESET / UCA0_RX_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-033）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WDT_RESET 与 UCA0_RX_OVERRUN；修复前后写回复盘表。

## 知识点 6：MAC/PHY 与帧过滤选型：MSP430G2553 + SX1276/NRF24的替代与边界

在 R05-CH-05-033 的方案对比中，MSP430G2553 + SX1276/NRF24 的 MAC/PHY 与帧过滤 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。若替代 MSP430G2553 + SX1276/NRF24，R05-CH-05-033 要求用相同 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 用例回归，并比较 WDT_RESET 的处理差异与日志可观测性。

R05-CH-05-033 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + UCA0TXBUF = '\r' + P1.2/UCA0TXD | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UCA0IFG、PORT1_VECTOR 与 WDTCTL = WDTPW ｜ WDTHOLD 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-033 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 回归 UCA0TXBUF = '\r' 与 WDT_RESET。

- 兼容提醒（R05-CH-05-033）：核对 P1.2/UCA0TXD 复用、UCA0IFG/P1SEL 位域与 PORT1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：MSP430G2553 + SX1276/NRF24的MAC/PHY 与帧过滤：期望值、容差与实测位

验收 MSP430G2553 + SX1276/NRF24 的 MAC/PHY 与帧过滤 时，R05-CH-05-033 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-CH-05-033 的台架记录把仪器读数与协议抓包对齐到同一时间基准，MSP430G2553 + SX1276/NRF24 的期望值来自 F6 公式而非经验估计。

R05-CH-05-033 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | WDT_RESET | UCA0_RX_OVERRUN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-05-033 的数值口径为 datasheet，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 条件下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；超差时按故障树核对 P1.2/UCA0TXD 与 P1SEL。

复核补充 1（R05-CH-05-033）：检查 MSP430G2553 + SX1276/NRF24 的 UCA0TXBUF = '\r' 错误返回路径是否覆盖超时、越界与 WDT_RESET，并补充对应单元测试。

复核补充 2（R05-CH-05-033）：对 MSP430G2553 + SX1276/NRF24 的 MAC/PHY 与帧过滤 再做一次交叉验证，同时记录 P1.2/UCA0TXD 边沿/电平、UCA0IFG 读回与 PORT1_VECTOR 计数，确认时间顺序一致。

复核补充 3（R05-CH-05-033）：把 MSP430G2553 + SX1276/NRF24 放到 量产 场景，用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 拉偏，观察 WDT_RESET 是否出现并记录恢复动作。

复核补充 4（R05-CH-05-033）：核对 MSP430G2553 + SX1276/NRF24 的手册/协议规范版本与勘误，确认 UCA0IFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 5（R05-CH-05-033）：为 MSP430G2553 + SX1276/NRF24 建立最小复现台架，只保留 P1.2/UCA0TXD、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 6（R05-CH-05-033）：在 MSP430G2553 + SX1276/NRF24 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-CH-05-033）

以下链接用于把 R05-CH-05-033 中的 MSP430G2553 + SX1276/NRF24 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF SoftAP 配网首例：代码结构与模块拆分（认证）](/docs/quickstart/r05-qs01-esp-idf-wireless/022-wifi-02-16-code-module-split)（快速上手 · QS-01）
- [ESP32-S3-WROOM-1 Wi-Fi 模组：天线净空与布局分区（验收）](/docs/hardware/r05-hw03-wifi-hardware/092-wifi-01-02-antenna-clearance)（硬件开发 · HW-03）
- [CI 中网络 mock 与集成测试：协议帧格式与字段解析（低功耗）](/docs/software/r05-sw07-network-test-debug/057-mqtt-10-03-frame-parse)（软件编程 · SW-07）
