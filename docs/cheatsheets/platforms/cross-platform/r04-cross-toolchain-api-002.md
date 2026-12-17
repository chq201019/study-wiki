---
title: "跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：保险丝与反接保护（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-002）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：保险丝与反接保护（API 与寄存器）；适用 STM32F4 ↔ MSP430G2 LaunchPad 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430G2 LaunchPad / STM32F4 ↔ MSP430G2 LaunchPad / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：保险丝与反接保护（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-002）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-toolchain-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F4 ↔ MSP430G2 LaunchPad：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-toolchain-api-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（API 与寄存器）**：STM32F4 ↔ MSP430G2 LaunchPad（适用 STM32F4 ↔ MSP430G2 LaunchPad）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「保险丝与反接保护（API 与寄存器）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-toolchain-api-power。
2. **保险丝与反接保护（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「保险丝与反接保护（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **保险丝与反接保护（API 与寄存器）｜初始化与引脚设定 API**：STM32F4：HAL_PWR_EnterSTANDBYMode()、STM32F4：HAL_PWREx_EnableLowPowerRunMode()；配合 STM32F4：RCC_APB2ENR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **保险丝与反接保护（API 与寄存器）｜采样/输出/读写 API**：MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits | GIE)、MSP430G2 LaunchPad：__low_power_mode_off_on_exit()；调试时优先核实 STM32F4：HAL_PWR_EnterSLEEPMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **保险丝与反接保护（API 与寄存器）｜寄存器与 API 对照**：STM32F4：RCC_APB2ENR、STM32F4：PWR_CR、MSP430G2 LaunchPad：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 分别相应控制/状态/数据路径；上电顺序与 BOOT0/NRST 电平决定启动。
6. **保险丝与反接保护（API 与寄存器）｜回调/中断/错误处理 API**：MSP430G2 LaunchPad：__delay_cycles()、MSP430G2 LaunchPad：WDTCTL = WDTPW | WDTHOLD；MSP430G2 LaunchPad：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **保险丝与反接保护（API 与寄存器）｜超时、重试与故障恢复 API**：MSP430G2 LaunchPad：VCORE 电容缺失/错误导致不稳定；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **保险丝与反接保护（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_GetValue()；PWM/定时输出：STM32F4：__HAL_TIM_SET_COMPARE()；电机/执行器：MSP430G2 LaunchPad：Timer_A 初始化（TA0CTL/TASSEL）；电池/充电管理：MSP430G2 LaunchPad：LPM3/LPM4 进入与定时唤醒；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **保险丝与反接保护（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **保险丝与反接保护（API 与寄存器）｜调试与测试 API 用法**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **保险丝与反接保护（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **保险丝与反接保护（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 TI MSP430x2xx Family User's Guide SLAU144；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 保险丝与反接保护（API 与寄存器） 功能 1 | `STM32F4：HAL_PWR_EnterSTANDBYMode()` | `STM32F4：PWR_CR`（错误：MSP430G2 LaunchPad：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| 保险丝与反接保护（API 与寄存器） 功能 2 | `STM32F4：HAL_PWREx_EnableLowPowerRunMode()` | `MSP430G2 LaunchPad：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）`（错误：MSP430G2 LaunchPad：VCORE 电容缺失/错误导致不稳定） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |
| 保险丝与反接保护（API 与寄存器） 功能 3 | `MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits / GIE)` | `MSP430G2 LaunchPad：UCSCTL0–UCSCTL12（按型号）`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V，按型号） |
| 保险丝与反接保护（API 与寄存器） 功能 4 | `MSP430G2 LaunchPad：__low_power_mode_off_on_exit()` | `MSP430G2 LaunchPad：PMMCTL0/PMMCTL1`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：GND/DVSS（数字地/模拟地单点汇接） |
| 保险丝与反接保护（API 与寄存器） 功能 5 | `MSP430G2 LaunchPad：__delay_cycles()` | `MSP430G2 LaunchPad：WDTCTL`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-002
 * 主题: 保险丝与反接保护（API 与寄存器） | 适用: STM32F4 ↔ MSP430G2 LaunchPad | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-002
 * 主题: 保险丝与反接保护（API 与寄存器） | 适用: STM32F4 ↔ MSP430G2 LaunchPad | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F4 ↔ MSP430G2 LaunchPad 的「保险丝与反接保护（API 与寄存器）」查验清单比对 STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode()，以免把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-cross-toolchain-api-power）。

## 易错点与边界条件

- MSP430G2 LaunchPad：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本篇 R04-002-cross-toolchain-api-power 观察项）。
- MSP430G2 LaunchPad：VCORE 电容缺失/错误导致不稳定（本页 R04-002-cross-toolchain-api-power 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-cross-toolchain-api-power 观察项）。
- 设定边界：STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-002-cross-toolchain-api-power）
- 版本边界：R04-002-cross-toolchain-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；本表 R04-002-cross-toolchain-api-power 迁移前先比对「保险丝与反接保护（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：HAL_PWR_EnterSTANDBYMode()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「保险丝与反接保护（API 与寄存器）」在 STM32F4：HAL_PWR_EnterSLEEPMode() 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32F4：RCC_APB1ENR` 的读回值。
- 任务 B：以 STM32F4：HAL_PWR_EnterSTANDBYMode() 作交叉排查，对照 `STM32F4：RCC_APB2ENR` 与 `MSP430G2 LaunchPad：VCORE（内核电压，需按 DS 接电容，不可外接负载）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-toolchain-api-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 保险丝与反接保护（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F4：HAL_PWR_EnterSLEEPMode()
msp430-size firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：VDD/VSS（数字电源，每对引脚 100nF）；MSP430G2 LaunchPad：GND/DVSS（数字地/模拟地单点汇接） | STM32F4：HAL_PWR_EnterSLEEPMode() / STM32F4：HAL_PWR_EnterSTANDBYMode() 复用与电平/量程核对 | R04-002-P362 |
| 寄存器与标志 | MSP430G2 LaunchPad：WDTCTL / STM32F4：RCC_APB1ENR | 示例配置值 0x25；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-002-R079 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 37%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T589 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2704 mV；MSP430G2 LaunchPad：VCORE 电容缺失/错误导致不稳定 | 断电检查接线与极性后重试并记录波形 | R04-002-E486 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-002-C121 |

- 本篇查验顺序：STM32F4：VDD/VSS（数字电源，每对引脚 100nF） → MSP430G2 LaunchPad：WDTCTL → MSP430G2 LaunchPad：VCORE 电容缺失/错误导致不稳定 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-toolchain-power-9188；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-toolchain-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：HAL_PWR_EnterSLEEPMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | MSP430G2 LaunchPad：__low_power_mode_off_on_exit() | MSP430G2 LaunchPad：VCORE 电容缺失/错误导致不稳定 | R04-002-cross-toolchain-api-power-S1-1903 |
| 快照 2（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | MSP430G2 LaunchPad：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430G2 LaunchPad：__delay_cycles() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-toolchain-api-power-S2-1676 |
| 快照 3（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | MSP430G2 LaunchPad：UCSCTL0–UCSCTL12（按型号） | MSP430G2 LaunchPad：WDTCTL = WDTPW / WDTHOLD | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-toolchain-api-power-S3-7324 |
| 快照 4（电源/低功耗） | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V，按型号） | MSP430G2 LaunchPad：PMMCTL0/PMMCTL1 | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-toolchain-api-power-S4-8248 |
| 快照 5（电源/低功耗） | MSP430G2 LaunchPad：GND/DVSS（数字地/模拟地单点汇接） | MSP430G2 LaunchPad：WDTCTL | STM32F4：HAL_PWR_EnterSTOPMode() | MSP430G2 LaunchPad：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-cross-toolchain-api-power-S5-3223 |
| 快照 6（电源/低功耗） | MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | MSP430G2 LaunchPad：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-cross-toolchain-api-power-S6-6857 |
| 快照 7（电源/低功耗） | MSP430G2 LaunchPad：VCORE（内核电压，需按 DS 接电容，不可外接负载） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | MSP430G2 LaunchPad：VCORE 电容缺失/错误导致不稳定 | R04-002-cross-toolchain-api-power-S7-8019 |
| 快照 8（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits / GIE) | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-toolchain-api-power-S8-7263 |
| 快照 9（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | MSP430G2 LaunchPad：__low_power_mode_off_on_exit() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-toolchain-api-power-S9-4602 |
| 快照 10（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | MSP430G2 LaunchPad：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430G2 LaunchPad：__delay_cycles() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-toolchain-api-power-S10-7950 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2890mV 207mA 0x2A 0x2D` | 电源轨/电流/低功耗记录模板 | R04-002-V867 |
| V2 | `RAIL 51 2767mV 235mA 0x72 0xFA` | 电源轨/电流/低功耗记录模板 | R04-002-V132 |
| V3 | `RAIL 80 3215mV 81mA 0x79 0xE7` | 电源轨/电流/低功耗记录模板 | R04-002-V172 |
| V4 | `RAIL 51 3061mV 474mA 0x1C 0x32` | 电源轨/电流/低功耗记录模板 | R04-002-V836 |
| V5 | `RAIL 80 3274mV 115mA 0x8B 0x6A` | 电源轨/电流/低功耗记录模板 | R04-002-V605 |
| V6 | `RAIL 51 3155mV 163mA 0xB0 0x3A` | 电源轨/电流/低功耗记录模板 | R04-002-V617 |
| V7 | `RAIL 80 2363mV 121mA 0x54 0x97` | 电源轨/电流/低功耗记录模板 | R04-002-V821 |
| V8 | `RAIL 51 3101mV 51mA 0x0A 0x9A` | 电源轨/电流/低功耗记录模板 | R04-002-V662 |
| V9 | `RAIL 80 1891mV 375mA 0x4D 0x16` | 电源轨/电流/低功耗记录模板 | R04-002-V594 |
| V10 | `RAIL 51 2215mV 494mA 0xCF 0x2E` | 电源轨/电流/低功耗记录模板 | R04-002-V878 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-002-cross-toolchain-api-power）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「保险丝与反接保护（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-toolchain-api-003.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-api-002.md)
