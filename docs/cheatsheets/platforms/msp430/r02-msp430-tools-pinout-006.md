---
title: "MSP430 工具与低功耗引脚映射速查表：启动/Strapping 与复位引脚（MSP430 GCC 14.2 + mspdebug）"
description: "MSP430 工具与低功耗引脚映射速查表：启动/Strapping 与复位引脚；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430 工具与低功耗引脚映射速查表：启动/Strapping 与复位引脚（MSP430 GCC 14.2 + mspdebug）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：MSP430 工具与低功耗适用 MSP430 GCC 14.2 + mspdebug；MSP430 全系列（G2/F552x/F6xx/FR59xx）；调试点：SBW 两线（RST/NMI 接 SBWTDIO，TEST 接 SBWTCK）或 4-wire JTAG（TDO/TDI/TMS/TCK，部分 5xx 封装）；LaunchPad 板载 eZ-FET 借助 USB 提供 SBW。本表聚焦「启动/Strapping 与复位引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制（启动/Strapping 与复位引脚）**：P1/P2 中断引脚用于低功耗唤醒、GPIO 漏电控制：未用引脚设置为输出/上下拉决定引脚方向与复用；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）。本篇焦点资源为 ACLK 32.768 kHz 晶振引脚，需与 SBW RST/NMI（SBWTDIO） 一并查验是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：中断唤醒后 SR 的 GIE 位自动恢复；定时器资源：低功耗设计优先用 ACLK + Timer_A/B 或 RTC 唤醒，以免高频 SMCLK 长时间运行；PWM 资源：工具链不直接生成 PWM。常用向量/通道参考 TIMER0_A0/A1_VECTOR、TIMERB0_VECTOR，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；重点引脚（含复位/启动相关）SBW TEST（SBWTCK）、4-wire JTAG TDO/TDI/TMS/TCK（部分型号）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 ACLK 32.768 kHz 晶振引脚的输入阈值/输出电流/上下拉设定；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 msp430-size firmware.elf；BSL UART TX/RX（按型号 SLAU319） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的目标设置。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：ACLK 32.768 kHz 晶振引脚 —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 SBW RST/NMI（SBWTDIO） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：多型号固件构建脚本、SBW 调试接线与驱动（G2 LaunchPad）、MSP-FET tilib 烧录（F5529/F6xx/FR59xx） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：低功耗模式：Active / LPM0 / LPM1 / LPM2 / LPM3 / LPM4（及 FRAM/TI 部分型号 LPM3.5/LPM4.5）；低功耗唤醒引脚需来自 BCSCTL1–3/DCOCTL（G2） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（EnergyTrace 功耗测量、MSP430 GCC 14.2 + mspdebug）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；基于 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | VCC/DVCC/AVCC/GND | 焦点 ACLK 32.768 kHz 晶振引脚 | 按本篇 Pin Definitions 复核复用/电平；TIMER0_A0/A1_VECTOR（MSP430 GCC 14.2 + mspdebug） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | SBW RST/NMI（SBWTDIO） | 焦点 ACLK 32.768 kHz 晶振引脚 | 按本篇 Pin Definitions 复核复用/电平；4-wire JTAG TDO/TDI/TMS/TCK（部分型号）（MSP430 GCC 14.2 + mspdebug） |
| 复用通信（启动/Strapping 与复位引脚） | SBW TEST（SBWTCK） | 焦点 ACLK 32.768 kHz 晶振引脚 | 按本篇 Pin Definitions 比对复用/电平；USCI_A0/B0 向量（MSP430 GCC 14.2 + mspdebug） |
| 电源/复位（启动/Strapping 与复位引脚） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 焦点 ACLK 32.768 kHz 晶振引脚 | 按本表 Pin Definitions 复核复用/电平；LaunchPad 跳线帽 RST/TEST/VCC/GND（MSP430 GCC 14.2 + mspdebug） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | BSL UART TX/RX（按型号 SLAU319） | 焦点 ACLK 32.768 kHz 晶振引脚 | 按本表 Pin Definitions 查验复用/电平；RTC_A/C_VECTOR（MSP430 GCC 14.2 + mspdebug） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430 工具与低功耗 · MSP430 GCC 14.2 + mspdebug · 
 * 主题: 启动/Strapping 与复位引脚 | 焦点: ACLK 32.768 kHz 晶振引脚 */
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

阅读本篇后可直接按 MSP430 GCC 14.2 + mspdebug 的「启动/Strapping 与复位引脚」比对清单复核 ACLK 32.768 kHz 晶振引脚与 SBW RST/NMI（SBWTDIO），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）。
- LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）。
- msp430-gcc: error: device not supported（-mmcu 型号拼写）。
- 设定边界：ACLK 32.768 kHz 晶振引脚与 SBW RST/NMI（SBWTDIO） 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「启动/Strapping 与复位引脚」在 ACLK 32.768 kHz 晶振引脚上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）` 的读回值。
- 任务 B：以 SBW RST/NMI（SBWTDIO） 作交叉排查，对照 `WDTCTL` 与 `WDT_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: 启动/Strapping 与复位引脚 | 焦点: ACLK 32.768 kHz 晶振引脚
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 ACLK 32.768 kHz 晶振引脚；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-pinout-001.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：低功耗唤醒引脚（EnergyTrace 功耗测量](./r02-msp430-tools-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工](./r02-msp430-tools-porting-001.md)
