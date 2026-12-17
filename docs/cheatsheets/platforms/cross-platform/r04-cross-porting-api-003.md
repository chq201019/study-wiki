---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：主电源输入与稳压（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-003）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：主电源输入与稳压（API 与寄存器）；适用 STM32F4 ↔ MSP430F5529 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430F5529 / STM32F4 ↔ MSP430F5529 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：主电源输入与稳压（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-003）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-porting-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F4 ↔ MSP430F5529：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；MSP430F5529：MSP430F5529 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-porting-api-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（API 与寄存器）**：STM32F4 ↔ MSP430F5529（适用 STM32F4 ↔ MSP430F5529）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「主电源输入与稳压（API 与寄存器）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-cross-porting-api-power。
2. **主电源输入与稳压（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本表聚焦「主电源输入与稳压（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **主电源输入与稳压（API 与寄存器）｜初始化与引脚设置 API**：MSP430F5529：__bis_SR_register(LPM3_bits | GIE)、MSP430F5529：__low_power_mode_off_on_exit()；配合 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **主电源输入与稳压（API 与寄存器）｜采样/输出/读写 API**：MSP430F5529：__delay_cycles()、MSP430F5529：WDTCTL = WDTPW | WDTHOLD；写代码前先锁定 STM32F4：HAL_PWR_EnterSTANDBYMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **主电源输入与稳压（API 与寄存器）｜寄存器与 API 对照**：MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）、MSP430F5529：UCSCTL0–UCSCTL12（按型号）、MSP430F5529：PMMCTL0/PMMCTL1 分别相应控制/状态/数据路径；MSP430F5529 带 USB 型号注意 VBUS 供电与 LDO 设置。
6. **主电源输入与稳压（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_PWR_EnterSLEEPMode()、STM32F4：HAL_PWR_EnterSTOPMode()；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **主电源输入与稳压（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **主电源输入与稳压（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：MSP430F5529：ADC10/ADC12/SDADC 初始化与参考选择；PWM/定时输出：MSP430F5529：CCR0 周期与 CCRx 占空比设置；电机/执行器：MSP430F5529：设置 P1SEL/P2SEL 输出；电池/充电管理：MSP430F5529：看门狗喂狗；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **主电源输入与稳压（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **主电源输入与稳压（API 与寄存器）｜调试与测试 API 用法**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **主电源输入与稳压（API 与寄存器）｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **主电源输入与稳压（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 主电源输入与稳压（API 与寄存器） 功能 1 | `MSP430F5529：__bis_SR_register(LPM3_bits / GIE)` | `MSP430F5529：UCSCTL0–UCSCTL12（按型号）`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：VCC/DVCC（1.8–3.6V，按型号） |
| 主电源输入与稳压（API 与寄存器） 功能 2 | `MSP430F5529：__low_power_mode_off_on_exit()` | `MSP430F5529：PMMCTL0/PMMCTL1`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） |
| 主电源输入与稳压（API 与寄存器） 功能 3 | `MSP430F5529：__delay_cycles()` | `MSP430F5529：WDTCTL`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） |
| 主电源输入与稳压（API 与寄存器） 功能 4 | `MSP430F5529：WDTCTL = WDTPW / WDTHOLD` | `STM32F4：RCC_AHB1ENR`（错误：MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载） |
| 主电源输入与稳压（API 与寄存器） 功能 5 | `STM32F4：HAL_PWR_EnterSLEEPMode()` | `STM32F4：RCC_APB1ENR`（错误：MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：NRST（复位） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-003
 * 主题: 主电源输入与稳压（API 与寄存器） | 适用: STM32F4 ↔ MSP430F5529 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-003
 * 主题: 主电源输入与稳压（API 与寄存器） | 适用: STM32F4 ↔ MSP430F5529 | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「主电源输入与稳压（API 与寄存器）」场景，先锁定焦点资源 STM32F4：HAL_PWR_EnterSTANDBYMode() 与 MSP430F5529：__bis_SR_register(LPM3_bits / GIE)，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-porting-api-power）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-cross-porting-api-power 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-cross-porting-api-power 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-003-cross-porting-api-power 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「主电源输入与稳压（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-cross-porting-api-power）
- 版本边界：R04-003-cross-porting-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；本表 R04-003-cross-porting-api-power 迁移前先查验「主电源输入与稳压（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_PWR_EnterSTANDBYMode() 与 MSP430F5529：__bis_SR_register(LPM3_bits | GIE)），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「主电源输入与稳压（API 与寄存器）」在 STM32F4：HAL_PWR_EnterSTANDBYMode() 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并查验 `STM32F4：PWR_CR` 的读回值。
- 任务 B：以 MSP430F5529：__bis_SR_register(LPM3_bits / GIE) 作交叉查验，对照 `MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 与 `STM32F4：BOOT0/BOOT（启动选择）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-porting-api-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 主电源输入与稳压（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F4：HAL_PWR_EnterSTANDBYMode()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：GND/DVSS（数字地/模拟地单点汇接）；MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载） | STM32F4：HAL_PWR_EnterSTANDBYMode() / MSP430F5529：__bis_SR_register(LPM3_bits / GIE) 复用与电平/量程核对 | R04-003-P701 |
| 寄存器与标志 | STM32F4：RCC_APB1ENR / STM32F4：PWR_CR | 示例配置值 0x65；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-003-R375 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 69%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T704 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2893 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-003-E366 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | STM32F4 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-003-C725 |

- 本篇比对顺序：MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） → STM32F4：RCC_APB1ENR → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-porting-power-7328；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-porting-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：HAL_PWR_EnterSTANDBYMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | MSP430F5529：UCSCTL0–UCSCTL12（按型号） | MSP430F5529：WDTCTL = WDTPW / WDTHOLD | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-porting-api-power-S1-6459 |
| 快照 2（电源/低功耗） | MSP430F5529：VCC/DVCC（1.8–3.6V，按型号） | MSP430F5529：PMMCTL0/PMMCTL1 | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-porting-api-power-S2-4657 |
| 快照 3（电源/低功耗） | MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） | MSP430F5529：WDTCTL | STM32F4：HAL_PWR_EnterSTOPMode() | MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-003-cross-porting-api-power-S3-1301 |
| 快照 4（电源/低功耗） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-003-cross-porting-api-power-S4-9732 |
| 快照 5（电源/低功耗） | MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | MSP430F5529：VCORE 电容缺失/错误导致不稳定 | R04-003-cross-porting-api-power-S5-7790 |
| 快照 6（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | MSP430F5529：__bis_SR_register(LPM3_bits / GIE) | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-porting-api-power-S6-8748 |
| 快照 7（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | MSP430F5529：__low_power_mode_off_on_exit() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-porting-api-power-S7-5223 |
| 快照 8（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430F5529：__delay_cycles() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-porting-api-power-S8-3608 |
| 快照 9（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | MSP430F5529：UCSCTL0–UCSCTL12（按型号） | MSP430F5529：WDTCTL = WDTPW / WDTHOLD | MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-003-cross-porting-api-power-S9-2456 |
| 快照 10（电源/低功耗） | MSP430F5529：VCC/DVCC（1.8–3.6V，按型号） | MSP430F5529：PMMCTL0/PMMCTL1 | STM32F4：HAL_PWR_EnterSLEEPMode() | MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-003-cross-porting-api-power-S10-2961 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3218mV 111mA 0x59 0xF5` | 电源轨/电流/低功耗记录模板 | R04-003-V564 |
| V2 | `RAIL 51 1951mV 443mA 0xBA 0x85` | 电源轨/电流/低功耗记录模板 | R04-003-V207 |
| V3 | `RAIL 80 3063mV 335mA 0x82 0xD4` | 电源轨/电流/低功耗记录模板 | R04-003-V966 |
| V4 | `RAIL 51 2775mV 436mA 0x2B 0x6D` | 电源轨/电流/低功耗记录模板 | R04-003-V728 |
| V5 | `RAIL 80 3176mV 242mA 0x2F 0x14` | 电源轨/电流/低功耗记录模板 | R04-003-V283 |
| V6 | `RAIL 51 2622mV 301mA 0x4C 0xD2` | 电源轨/电流/低功耗记录模板 | R04-003-V195 |
| V7 | `RAIL 80 2681mV 29mA 0x22 0x1E` | 电源轨/电流/低功耗记录模板 | R04-003-V082 |
| V8 | `RAIL 51 2649mV 228mA 0x5E 0xF6` | 电源轨/电流/低功耗记录模板 | R04-003-V724 |
| V9 | `RAIL 80 2188mV 86mA 0x7C 0x13` | 电源轨/电流/低功耗记录模板 | R04-003-V105 |
| V10 | `RAIL 51 3246mV 287mA 0x28 0x63` | 电源轨/电流/低功耗记录模板 | R04-003-V210 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-003-cross-porting-api-power）：适用 STM32F4 ↔ MSP430F5529，主题「主电源输入与稳压（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-porting-api-004.md)
- [上一轮同类速查表 R03](./r03-cross-porting-api-003.md)
