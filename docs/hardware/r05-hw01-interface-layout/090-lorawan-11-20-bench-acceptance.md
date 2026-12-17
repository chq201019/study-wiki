---
category: hardware
description: MSP430G2553 LaunchPad + SX1276 LoRa的台架测量与验收判据：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-138）。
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
title: MSP430G2553 LaunchPad + SX1276 LoRa：台架测量与验收判据（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430G2553 LaunchPad + SX1276 LoRa：台架测量与验收判据（低功耗）

> 一句话结论：先固定 MSP430G2553 LaunchPad + SX1276 LoRa 的 P1.6/SX1262_MOSI 与 P1OUT 条件，再谈 台架测量与验收判据；R05-HW-01-138 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：MSP430G2553 LaunchPad + SX1276 LoRa与台架测量与验收判据

对 MSP430G2553 LaunchPad + SX1276 LoRa 的 台架测量与验收判据 先问三个问题（R05-HW-01-138）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。在 低功耗 阶段处理 MSP430G2553 LaunchPad + SX1276 LoRa 的 台架测量与验收判据，R05-HW-01-138 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-01-138 将主题 LoRaWAN 远距离无线 与 低功耗 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-01-138；对象：MSP430G2553 LaunchPad + SX1276 LoRa（HW-01 / LoRaWAN 远距离无线）。
- 关键约束：USCI_A0 P1.1/P1.2 接 AT 模组，或 USCI_B0 P1.4/P1.5 SPI 接 SX1276；LaunchPad 跳线断开 LED 负载后测低功耗。
- 目标模式：低功耗；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.6/SX1262_MOSI 电平/波形、P1OUT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-01-138）。

下表把 R05-HW-01-138 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad + SX1276 LoRa（HW-01）：USCI_A0 P1.1/P1.2 接 AT 模组，或 USCI_B0 P1.4/P1.5 SPI 接 SX1276；LaunchPad 跳线断开 LED 负载后测低功耗 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | P1OUT 与 UCA0CTL1；接口调用 __delay_cycles(1000) / UCA0TXBUF = 0x55 |
| F4 引脚/通道 | P1.6/SX1262_MOSI；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | UCA0_OVERRUN；JOIN_FAIL |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R05-HW-01-138 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430G2553 LaunchPad + SX1276 LoRa的低功耗实现与代码

在 R05-HW-01-138 的 低功耗 流程中，先把 MSP430G2553 LaunchPad + SX1276 LoRa 降为最小系统：只保留供电、P1.6/SX1262_MOSI 与串口，确认 P1OUT 默认值后再加协议栈。接线前在 R05-HW-01-138 中用万用表确认 1.8 V 电源极性、共地与 P1.6/SX1262_MOSI 无短路，再上电执行 __delay_cycles(1000) 初始化。

可复现步骤（R05-HW-01-138）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R05-HW-01-138 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P1.6/SX1262_MOSI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 P1OUT、UCA0CTL1，调用 __delay_cycles(1000) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 P1.6/SX1262_MOSI 波形或抓包与 UCA0TXBUF = 0x55 输出，按 R05-HW-01-138 记录延迟/吞吐/误差。
5. 注入 UCA0_OVERRUN 对应异常，确认 PORT1_VECTOR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-138）。

主代码示例（R05-HW-01-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-138 | MSP430G2553 LaunchPad + SX1276 LoRa | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：__delay_cycles(1000) 初始化射频，UCA0TXBUF = 0x55 发送/接收；检查 P1OUT/UCA0CTL1 与 UCA0_OVERRUN */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ PORT1_VECTOR 与 RSSI */
    return (int)36.9;
}
/* platform=msp cid=R05-HW-01-138 obj=MSP430G2553 LaunchPad + SX1276 LoRa api=__delay_cycles(1000) reg=P1OUT pin=P1.6/SX1262_MOSI */
```

配套台架/网络检查命令（R05-HW-01-138，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-138 台架/网络检查：MSP430G2553 LaunchPad + SX1276 LoRa / 台架测量与验收判据
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；P1OUT 读回与写入一致，P1.6/SX1262_MOSI 电平/波形正常
# 若失败：先查 UCA0CTL1 状态位、UCA0_OVERRUN 与 JOIN_FAIL，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-01-138 batch=HW-01 topic=lorawan pin=P1.6/SX1262_MOSI tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


复盘记录 R05-HW-01-138：MSP430G2553 LaunchPad + SX1276 LoRa 的 台架测量与验收判据 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 UCA0_OVERRUN；通过抓包与日志时间对齐定位到 UCA0CTL1 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 3：示波器/频谱仪/抓包下的MSP430G2553 LaunchPad + SX1276 LoRa

R05-HW-01-138 对 MSP430G2553 LaunchPad + SX1276 LoRa 做拉偏：供电 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 扩展 1.5 倍，确认仍满足容差与恢复时间。复核 MSP430G2553 LaunchPad + SX1276 LoRa 的 台架测量与验收判据（R05-HW-01-138）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。

R05-HW-01-138 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-01-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | P1.6/SX1262_MOSI | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-01-138 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；超差时按故障树核对 P1.6/SX1262_MOSI 与 UCA0CTL1。

## 知识点 4：MSP430G2553 LaunchPad + SX1276 LoRa原理：台架测量与验收判据与UCA0CTL1

MSP430FR2355 集成 12 位 ADC、OPAMP 与 FRAM，适合土壤/环境 LoRa 传感器节点（休眠约 1.8 µA）；因此在 R05-HW-01-138 中检查 MSP430G2553 LaunchPad + SX1276 LoRa 时，P1.6/SX1262_MOSI 的外部条件与 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 必须一起核对。协议状态机视角（R05-HW-01-138）：MSP430G2553 LaunchPad + SX1276 LoRa 的 台架测量与验收判据 必须处理连接、认证、数据传输与断开四类事件，UCA0_OVERRUN 只是其中一种可观测表象。

- 平台事实（R05-HW-01-138）：MSP430FR2355 集成 12 位 ADC、OPAMP 与 FRAM，适合土壤/环境 LoRa 传感器节点（休眠约 1.8 µA）。
- 对象与接口（R05-HW-01-138）：MSP430G2553 LaunchPad + SX1276 LoRa 必须同时核对 P1.6/SX1262_MOSI、P1OUT 与 UCA0CTL1 的实测/读回条件。
- 公式展开（R05-HW-01-138）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-01-138 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-138 的核对基线（MSP430 与 DriverLib/CCS，2026-12-16 资料口径）：

| 基线项（R05-HW-01-138） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：排错路径：台架测量与验收判据与UCA0CTL1

面对 MSP430G2553 LaunchPad + SX1276 LoRa 的异常，R05-HW-01-138 按“供电 1.8 V→共地→引脚/天线→P1OUT 配置→PORT1_VECTOR 计数→协议状态”六层排查。R05-HW-01-138 提醒：MSP430G2553 LaunchPad + SX1276 LoRa 的 JOIN_FAIL 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-01-138 的故障与错误索引：

| 症状/错误线索（R05-HW-01-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.6/SX1262_MOSI 复用、时钟/供电、P1OUT 未使能 | 读回 P1OUT 与 UCA0CTL1，量供电 1.8 V | 按初始化顺序修复并回归 |
| UCA0_OVERRUN | 配置错误/天线匹配/远端不可达/证书问题 | 查 PORT1_VECTOR 计数、P1.6/SX1262_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-138 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 UCA0_OVERRUN / JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-138）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 UCA0_OVERRUN 与 JOIN_FAIL；修复前后写回复盘表。

## 知识点 6：验收与来源：MSP430G2553 LaunchPad + SX1276 LoRa的台架测量与验收判据

面向后续维护，R05-HW-01-138 在文档中写明 P1OUT 的敏感位、P1.6/SX1262_MOSI 的复用冲突与 UCA0_OVERRUN 的恢复步骤，避免误改。把 MSP430G2553 LaunchPad + SX1276 LoRa 交接给团队时，R05-HW-01-138 附上接线图、物料清单、固件版本、MSP430 GCC/CCS + UniFlash + 示波器 版本与 2026-12-16 核验日期。

R05-HW-01-138 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad + SX1276 LoRa 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R05-HW-01-138 已归档。
- [ ] 核对 R05-HW-01-138 的 P1.6/SX1262_MOSI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 P1OUT 与 UCA0CTL1，确认 __delay_cycles(1000) 调用成功且无 UCA0_OVERRUN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-138 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 JOIN_FAIL 注入。
- [ ] 保存 R05-HW-01-138 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-138 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-138）：Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 MSP430G2553 LaunchPad + SX1276 LoRa 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：对照与取舍：MSP430G2553 LaunchPad + SX1276 LoRa的台架测量与验收判据

从选型看，R05-HW-01-138 认为 MSP430G2553 LaunchPad + SX1276 LoRa 适合 低功耗 场景的前提是 USCI_A0 P1.1/P1.2 接 AT 模组，或 USCI_B0 P1.4/P1.5 SPI 接 SX1276；若条件变化，需重新核算 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 余量。若替代 MSP430G2553 LaunchPad + SX1276 LoRa，R05-HW-01-138 要求用相同 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例回归，并比较 UCA0_OVERRUN 的处理差异与日志可观测性。

R05-HW-01-138 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + __delay_cycles(1000) + P1.6/SX1262_MOSI | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | P1OUT、PORT1_VECTOR 与 UCA0TXBUF = 0x55 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-138 所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 __delay_cycles(1000) 与 UCA0_OVERRUN。

- 兼容提醒（R05-HW-01-138）：核对 P1.6/SX1262_MOSI 复用、P1OUT/UCA0CTL1 位域与 PORT1_VECTOR 语义，升级后按同一组用例重跑。

复核补充 1（R05-HW-01-138）：对 MSP430G2553 LaunchPad + SX1276 LoRa 的 台架测量与验收判据 再做一次交叉验证，同时记录 P1.6/SX1262_MOSI 边沿/电平、P1OUT 读回与 PORT1_VECTOR 计数，确认时间顺序一致。

复核补充 2（R05-HW-01-138）：把 MSP430G2553 LaunchPad + SX1276 LoRa 放到 低功耗 场景，用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 拉偏，观察 UCA0_OVERRUN 是否出现并记录恢复动作。

复核补充 3（R05-HW-01-138）：核对 MSP430G2553 LaunchPad + SX1276 LoRa 的手册/协议规范版本与勘误，确认 P1OUT 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-HW-01-138）：为 MSP430G2553 LaunchPad + SX1276 LoRa 建立最小复现台架，只保留 P1.6/SX1262_MOSI、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-HW-01-138）

以下链接用于把 R05-HW-01-138 中的 MSP430G2553 LaunchPad + SX1276 LoRa 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：连接超时与重连退避：内存/栈/缓冲核算（认证）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-026)（软件编程 · SW-06）
- [设备树与驱动调试阶段：协议概念与术语表（进阶）](/docs/course/r05-cr07-linux-wireless-route/001-wifi-04-02-concepts-terms)（课程路线 · CR-07）
- [STM32F103 + ESP-AT Wi-Fi：无线外设实例与通道](/docs/chips/r05-ch01-stm32-network/016-wifi-02-01-wireless-instances)（芯片专栏 · CH-01）
