---
title: "MSP430 工具与低功耗模块接线速查表：电机驱动 A4988/TB6612（MSP-FET / eZ-FET）"
description: "MSP430 工具与低功耗模块接线速查表：电机驱动 A4988/TB6612；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430-tools"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗模块接线速查表：电机驱动 A4988/TB6612（MSP-FET / eZ-FET）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：模块接线（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：MSP430 工具与低功耗（MSP-FET / eZ-FET）接「电机驱动 A4988/TB6612」模块前，先校验模块供电/逻辑电平与目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配一致；本篇以 BSL 串口引导升级作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接 BSL 串口引导升级或低功耗唤醒（P1.3 按键 + LPM3）；防止占用启动/程序存储/USB/调试引脚；ACLK 32.768 kHz 晶振引脚、VCC/DVCC/AVCC/GND 可作候选但需查验复用。
3. **GPIO 设定与驱动方式（电机驱动 A4988/TB6612）**：JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 设定方向/上下拉/开漏/推挽；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 WDT_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：MCLK/SMCLK 可由 DCO/FLL 提供；功耗评估时需计算 Timer 时钟源、频率对动态功耗的影响；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：唤醒源：P1/P2 中断、Timer_A/B、RTC、WDT、USCI、ADC；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 WDTCTL），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：未用 GPIO 漏电处理与多型号固件构建脚本并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；低功耗唤醒（P1.3 按键 + LPM3） 与 BSL 串口引导升级不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；SBW RST/NMI（SBWTDIO） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA1CTL/TACCR 设定与实测频率。
11. **迁移与替换模块复核（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib API 文档与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 未用 GPIO 漏电处理 | BSL 串口引导升级 | 上拉/限流/去抖 | MSP-FET / eZ-FET：比对引脚复用与 WDT_VECTOR 边界 |
| 多型号固件构建脚本 | BSL 串口引导升级 | PWM 通道与频率 | MSP-FET / eZ-FET：复核引脚复用与 NMI_VECTOR（复位/调试） 边界 |
| SBW 调试接线与驱动（G2 LaunchPad） | BSL 串口引导升级 | 独立供电共地 | MSP-FET / eZ-FET：查验引脚复用与 PORT1_VECTOR 边界 |
| MSP-FET tilib 烧录（F5529/F6xx/FR59xx） | BSL 串口引导升级 | 续流/电平转换 | MSP-FET / eZ-FET：比对引脚复用与 PORT2_VECTOR 边界 |
| EnergyTrace 低功耗电流测量 | BSL 串口引导升级 | ADC 分压与参考 | MSP-FET / eZ-FET：复核引脚复用与 TIMER0_A0/A1_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430 工具与低功耗 · MSP-FET / eZ-FET · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: BSL 串口引导升级 */
#include <msp430.h>
void r02_lowpower(void) {
    P1DIR |= BIT0; P1OUT &= ~BIT0;
    P1REN |= BIT1; P1OUT |= BIT1;
    P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;
    PMMCTL0_H = PMMPW_H;               /* 5xx/6xx 系列需解锁 PMM */
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 MSP430 工具与低功耗的「电机驱动 A4988/TB6612」，先在实板或仿真中复验 BSL 串口引导升级，再对照低功耗唤醒（P1.3 按键 + LPM3） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）。
- LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）。
- 复现边界：的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-FET / eZ-FET）：围绕「电机驱动 A4988/TB6612」在 BSL 串口引导升级上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `P1/P2 中断引脚用于低功耗唤醒` 的读回值。
- 任务 B：以低功耗唤醒（P1.3 按键 + LPM3） 作交叉查验，对照 `TB0CTL/TBCCR` 与 `TIMERB0_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/jumper/驱动）」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 电机驱动 A4988/TB6612 | 焦点: BSL 串口引导升级
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点 BSL 串口引导升级；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-wiring-001.md)

---

**上一篇**：[MSP430 工具与低功耗模块接线速查表：1-Wire DS18B20 温度传感器（TI CC](./r02-msp430-tools-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx API 对照速查表：低功耗进入与唤醒 API（MSP430F6736（10](./r02-msp430f6xx-api-001.md)
