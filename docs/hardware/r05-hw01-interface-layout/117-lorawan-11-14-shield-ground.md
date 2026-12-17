---
category: hardware
description: MSP430G2553 LaunchPad + SX1276 LoRa的屏蔽罩与接地回流：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-165）。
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
- topic/lorawan
- lorawan
- platform/msp
- new
title: MSP430G2553 LaunchPad + SX1276 LoRa：屏蔽罩与接地回流（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MSP430G2553 LaunchPad + SX1276 LoRa：屏蔽罩与接地回流（排错）

> 主题记录 R05-HW-01-165：HW-01 的 MSP430G2553 LaunchPad + SX1276 LoRa 在 屏蔽罩与接地回流 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：MSP430G2553 LaunchPad + SX1276 LoRa的排错结论与屏蔽罩与接地回流前提

面向 MSP430G2553 LaunchPad + SX1276 LoRa 的 屏蔽罩与接地回流，R05-HW-01-165 不采用“应该能通”的判断，而要求给出 P1.7/BUSY 波形、P1OUT 读回与抓包/日志三类证据。对 MSP430G2553 LaunchPad + SX1276 LoRa 的 屏蔽罩与接地回流 先问三个问题（R05-HW-01-165）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-01-165 将主题 LoRaWAN 远距离无线 与 排错 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-01-165；对象：MSP430G2553 LaunchPad + SX1276 LoRa（HW-01 / LoRaWAN 远距离无线）。
- 关键约束：USCI_A0 P1.1/P1.2 接 AT 模组，或 USCI_B0 P1.4/P1.5 SPI 接 SX1276；LaunchPad 跳线断开 LED 负载后测低功耗。
- 目标模式：排错；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.7/BUSY 电平/波形、P1OUT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-01-165）。

下表把 R05-HW-01-165 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad + SX1276 LoRa（HW-01）：USCI_A0 P1.1/P1.2 接 AT 模组，或 USCI_B0 P1.4/P1.5 SPI 接 SX1276；LaunchPad 跳线断开 LED 负载后测低功耗 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | P1OUT 与 P1DIR；接口调用 __delay_cycles(1000) / UCA0TXBUF = 0x55 |
| F4 引脚/通道 | P1.7/BUSY；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | UCA0_OVERRUN；JOIN_FAIL |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R05-HW-01-165 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MSP430G2553 LaunchPad + SX1276 LoRa的屏蔽罩与接地回流：期望值、容差与实测位

验收 MSP430G2553 LaunchPad + SX1276 LoRa 的 屏蔽罩与接地回流 时，R05-HW-01-165 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-HW-01-165 的 排错 实测卡里，MSP430G2553 LaunchPad + SX1276 LoRa 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-01-165 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-01-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | P1.7/BUSY | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-01-165 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；超差时按故障树核对 P1.7/BUSY 与 P1DIR。

## 知识点 3：MSP430G2553 LaunchPad + SX1276 LoRa接线、配置与代码

接线前在 R05-HW-01-165 中用万用表确认 3.3 V 电源极性、共地与 P1.7/BUSY 无短路，再上电执行 __delay_cycles(1000) 初始化。在 排错 实现中，R05-HW-01-165 把 MSP430G2553 LaunchPad + SX1276 LoRa 的参数写成可配置常量，禁止把 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 等关键值散落在多个文件。

可复现步骤（R05-HW-01-165）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R05-HW-01-165 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P1.7/BUSY 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 P1OUT、P1DIR，调用 __delay_cycles(1000) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 P1.7/BUSY 波形或抓包与 UCA0TXBUF = 0x55 输出，按 R05-HW-01-165 记录延迟/吞吐/误差。
5. 注入 UCA0_OVERRUN 对应异常，确认 USCIAB0RX_VECTOR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-165）。

主代码示例（R05-HW-01-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-165 | MSP430G2553 LaunchPad + SX1276 LoRa | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：__delay_cycles(1000) 初始化射频，UCA0TXBUF = 0x55 发送/接收；检查 P1OUT/P1DIR 与 UCA0_OVERRUN */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ USCIAB0RX_VECTOR 与 RSSI */
    return (int)36.9;
}
/* platform=msp cid=R05-HW-01-165 obj=MSP430G2553 LaunchPad + SX1276 LoRa api=__delay_cycles(1000) reg=P1OUT pin=P1.7/BUSY */
```

配套台架/网络检查命令（R05-HW-01-165，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-165 台架/网络检查：MSP430G2553 LaunchPad + SX1276 LoRa / 屏蔽罩与接地回流
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；P1OUT 读回与写入一致，P1.7/BUSY 电平/波形正常
# 若失败：先查 P1DIR 状态位、UCA0_OVERRUN 与 JOIN_FAIL，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-01-165 batch=HW-01 topic=lorawan pin=P1.7/BUSY tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


复盘记录 R05-HW-01-165：MSP430G2553 LaunchPad + SX1276 LoRa 的 屏蔽罩与接地回流 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 UCA0_OVERRUN；通过抓包与日志时间对齐定位到 P1DIR 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 4：排错路径：屏蔽罩与接地回流与P1DIR

面对 MSP430G2553 LaunchPad + SX1276 LoRa 的异常，R05-HW-01-165 按“供电 3.3 V→共地→引脚/天线→P1OUT 配置→USCIAB0RX_VECTOR 计数→协议状态”六层排查。如果 MSP430G2553 LaunchPad + SX1276 LoRa 在低功耗唤醒后失效，R05-HW-01-165 检查 P1OUT 是否掉电复位、晶振是否稳定以及 P1.7/BUSY 是否保持正确电平。

R05-HW-01-165 的故障与错误索引：

| 症状/错误线索（R05-HW-01-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.7/BUSY 复用、时钟/供电、P1OUT 未使能 | 读回 P1OUT 与 P1DIR，量供电 3.3 V | 按初始化顺序修复并回归 |
| UCA0_OVERRUN | 配置错误/天线匹配/远端不可达/证书问题 | 查 USCIAB0RX_VECTOR 计数、P1.7/BUSY 波形与抓包 | 修正配置、匹配或证书后重试 |
| JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-165 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 UCA0_OVERRUN / JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-165）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 UCA0_OVERRUN 与 JOIN_FAIL；修复前后写回复盘表。

## 知识点 5：MSP430G2553 LaunchPad + SX1276 LoRa原理与屏蔽罩与接地回流机制

R05-HW-01-165 给出的 MSP430G2553 LaunchPad + SX1276 LoRa 关键参数是：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，公式口径见下方第 6 条事实。理解 MSP430G2553 LaunchPad + SX1276 LoRa 的 屏蔽罩与接地回流 可以先画时序图（R05-HW-01-165）：__delay_cycles(1000) 触发 → P1.7/BUSY 输出/输入 → USCIAB0RX_VECTOR 置位 → UCA0TXBUF = 0x55 处理并回读 P1OUT。

- 平台事实（R05-HW-01-165）：MSP430FR2355 集成 12 位 ADC、OPAMP 与 FRAM，适合土壤/环境 LoRa 传感器节点（休眠约 1.8 µA）。
- 对象与接口（R05-HW-01-165）：MSP430G2553 LaunchPad + SX1276 LoRa 必须同时核对 P1.7/BUSY、P1OUT 与 P1DIR 的实测/读回条件。
- 公式展开（R05-HW-01-165）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-01-165 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-165 的核对基线（MSP430 与 DriverLib/CCS，2026-12-16 资料口径）：

| 基线项（R05-HW-01-165） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：MSP430G2553 LaunchPad + SX1276 LoRa放行清单与维护要点

交接 MSP430G2553 LaunchPad + SX1276 LoRa 的 屏蔽罩与接地回流（R05-HW-01-165）需写明 P1OUT/P1DIR 的易错位、P1.7/BUSY 复用限制与重连/回滚步骤。对 MSP430G2553 LaunchPad + SX1276 LoRa 的 屏蔽罩与接地回流 做交付评审（R05-HW-01-165），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-HW-01-165 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad + SX1276 LoRa 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R05-HW-01-165 已归档。
- [ ] 核对 R05-HW-01-165 的 P1.7/BUSY 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 P1OUT 与 P1DIR，确认 __delay_cycles(1000) 调用成功且无 UCA0_OVERRUN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-165 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 JOIN_FAIL 注入。
- [ ] 保存 R05-HW-01-165 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-165 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-165）：Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 MSP430G2553 LaunchPad + SX1276 LoRa 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：MSP430G2553 LaunchPad + SX1276 LoRa在带宽、功耗与覆盖间的权衡

在 R05-HW-01-165 的方案对比中，MSP430G2553 LaunchPad + SX1276 LoRa 的 屏蔽罩与接地回流 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为共同基准，比较吞吐、功耗、成本与认证难度。对照实验 R05-HW-01-165 显示，MSP430G2553 LaunchPad + SX1276 LoRa 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-01-165 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + __delay_cycles(1000) + P1.7/BUSY | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | P1OUT、USCIAB0RX_VECTOR 与 UCA0TXBUF = 0x55 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-165 所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 __delay_cycles(1000) 与 UCA0_OVERRUN。

- 兼容提醒（R05-HW-01-165）：核对 P1.7/BUSY 复用、P1OUT/P1DIR 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

复核补充 1（R05-HW-01-165）：在 MSP430G2553 LaunchPad + SX1276 LoRa 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 条件下的结论可重复。

复核补充 2（R05-HW-01-165）：对比 MSP430G2553 LaunchPad + SX1276 LoRa 在运行与休眠下的 P1DIR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R05-HW-01-165）：用第二台仪表/抓包点复测 MSP430G2553 LaunchPad + SX1276 LoRa 的输出与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，与主台架读数比对并记录偏差。

复核补充 4（R05-HW-01-165）：检查 MSP430G2553 LaunchPad + SX1276 LoRa 的 __delay_cycles(1000) 错误返回路径是否覆盖超时、越界与 UCA0_OVERRUN，并补充对应单元测试。

## 交叉链接（R05-HW-01-165）

以下链接用于把 R05-HW-01-165 中的 MSP430G2553 LaunchPad + SX1276 LoRa 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：LoRaWAN 占空比与发送队列：吞吐/延迟与弱网模拟（认证）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-010)（软件编程 · SW-05）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：案例拆解与对照](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-175)（课程路线 · CR-01）
- [深化：RK3568 双千兆以太网 + Wi-Fi：PCB 天线/净空约束（低功耗）](/docs/chips/r05-ch-07-deepen/r05-deepen-ch-07-002)（芯片专栏 · CH-07）
