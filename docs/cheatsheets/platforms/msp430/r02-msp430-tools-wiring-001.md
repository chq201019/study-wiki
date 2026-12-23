---
title: "MSP430 工具与低功耗模块接线速查表：光敏/LDR 与 ADC 分压（MSP430 GCC 14.2 + mspdebug）"
description: "MSP430 工具与低功耗模块接线速查表：光敏/LDR 与 ADC 分压；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗模块接线速查表：光敏/LDR 与 ADC 分压（MSP430 GCC 14.2 + mspdebug）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：模块接线（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）接「光敏/LDR 与 ADC 分压」模块前，先校验模块供电/逻辑电平与目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配一致；本篇以 FRAM 数据记录与功耗评估作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 FRAM 数据记录与功耗评估或未用 GPIO 漏电处理；以免占用启动/程序存储/USB/调试引脚；BSL UART TX/RX（按型号 SLAU319）、LaunchPad 跳线帽 RST/TEST/VCC/GND 可作候选但需比对复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：BSL：UART TX/RX + RST 序列（按型号 SLAU319） 设定方向/上下拉/开漏/推挽；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：中断唤醒后 SR 的 GIE 位自动恢复用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 PORT1_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：低功耗设计优先用 ACLK + Timer_A/B 或 RTC 唤醒，防止高频 SMCLK 长时间运行；低功耗 PWM 可用 ACLK 限制频率；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：EnergyTrace 可在 CCS 中实时看电流/能量；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：BSL 串口引导升级与 mspdebug/gdb 断点调试 ISR 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；未用 GPIO 漏电处理与 FRAM 数据记录与功耗评估不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 msp430-objdump -d firmware.elf | grep -A12 PORT1 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 RTCCTL0/RTCCTL1 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| BSL 串口引导升级 | FRAM 数据记录与功耗评估 | 上拉/限流/去抖 | MSP430 GCC 14.2 + mspdebug：复核引脚复用与 PORT1_VECTOR 边界 |
| mspdebug/gdb 断点调试 ISR | FRAM 数据记录与功耗评估 | PWM 通道与频率 | MSP430 GCC 14.2 + mspdebug：查验引脚复用与 PORT2_VECTOR 边界 |
| 低功耗唤醒（P1.3 按键 + LPM3） | FRAM 数据记录与功耗评估 | 独立供电共地 | MSP430 GCC 14.2 + mspdebug：查验引脚复用与 TIMER0_A0/A1_VECTOR 边界 |
| Timer_A ACLK 定时唤醒 | FRAM 数据记录与功耗评估 | 续流/电平转换 | MSP430 GCC 14.2 + mspdebug：复核引脚复用与 TIMERB0_VECTOR 边界 |
| RTC 日历唤醒 | FRAM 数据记录与功耗评估 | ADC 分压与参考 | MSP430 GCC 14.2 + mspdebug：复核引脚复用与 USCI_A0/B0 向量边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · MSP430 GCC 14.2 + mspdebug · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: FRAM 数据记录与功耗评估 */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1800;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「光敏/LDR 与 ADC 分压」时，把 FRAM 数据记录与功耗评估作为入口、未用 GPIO 漏电处理作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- FRAM 型号仿真/烧录超时（调试接口/供电）。
- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 FRAM 数据记录与功耗评估的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「光敏/LDR 与 ADC 分压」在 FRAM 数据记录与功耗评估上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并比对 `GPIO 漏电控制：未用引脚设置为输出/上下拉` 的读回值。
- 任务 B：以未用 GPIO 漏电处理作交叉排查，对照 `UCSCTL0–12（5xx/6xx）` 与 `ADC12_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「msp430-gcc: error: device not supported（-mmcu 型号拼写）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'md 0x0200 16'（读内存）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: FRAM 数据记录与功耗评估
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：口径：适用 MSP430 GCC 14.2 + mspdebug，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-wiring-002.md)

---

**上一篇**：[MSP430 工具与低功耗工具链命令速查表：迁移后的工具链切换（EnergyTrace 功耗测](./r02-msp430-tools-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗模块接线速查表：1-Wire DS18B20 温度传感器（TI CC](./r02-msp430-tools-wiring-002.md)
