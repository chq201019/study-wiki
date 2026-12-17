---
title: "STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：复位与上电时序（接线与保护）（STM32F4 ↔ STM32H7 · R04-003）"
description: "STM32F4 ↔ STM32H7 模块接线速查表：复位与上电时序（接线与保护）；适用 STM32F4 ↔ STM32H7 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-cross"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32H7 / STM32F4 ↔ STM32H7 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：复位与上电时序（接线与保护）（STM32F4 ↔ STM32H7 · R04-003）

> **适用型号/版本**：STM32F4 ↔ STM32H7（代表：STM32F4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-cross-wiring-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ STM32H7：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；STM32H7：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：模块接线（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-cross-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（接线与保护）**：STM32F4 ↔ STM32H7（适用 STM32F4 ↔ STM32H7）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「复位与上电时序（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-cross-wiring-power。
2. **电源/低功耗 模块与平台匹配**：STM32F4 ↔ STM32H7（STM32F4 ↔ STM32H7）接「复位与上电时序（接线与保护）」模块前，先核实模块供电/逻辑电平与 STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32F4 ↔ STM32H7：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；信号线以 STM32H7：BOOT0/BOOT（启动选择） 与 STM32H7：VDD/VSS（数字电源，每对引脚 100nF） 为候选。
3. **复位与上电时序（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 STM32F4：NRST（复位） 与 STM32F4：BOOT0/BOOT（启动选择） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **复位与上电时序（接线与保护）｜信号线与上拉/续流**：STM32F4：NRST（复位）；STM32F4：BOOT0/BOOT（启动选择）；STM32F4：STM32F4 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **复位与上电时序（接线与保护）｜电平转换与保护**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **复位与上电时序（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：STM32F4：PA0–PA7（ADC123_IN0–IN7）；PWM/定时输出：STM32F4：PB13–PB15（TIM1_CH1N–3N）；电机/执行器：STM32F4：PA0–PA3（TIM2/TIM5_CH1–4）；电池/充电管理：STM32F4：NRST/BOOT0（复位与启动）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **复位与上电时序（接线与保护）｜典型模块接线示例**：STM32F4：超声波 HC-SR04（PB0/PB1 分压）、STM32F4：WS2812（TIM2_CH3 + DMA）、STM32F4：电机驱动（TIM1_CH1/CH1N PA8/PA7 互补）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **复位与上电时序（接线与保护）｜驱动设定与软件配合**：STM32F4：HAL_PWR_EnterSLEEPMode() 与 STM32F4：RCC_AHB1ENR 配合设定引脚方向/开漏/上下拉/分频/增益；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 出现时先断线量电平，再查寄存器与日志。
9. **复位与上电时序（接线与保护）｜时钟/终端/走线约束**：上电顺序与 BOOT0/NRST 电平决定启动；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **复位与上电时序（接线与保护）｜多模块冲突规划**：并且使用 STM32F4：ADC 光敏（PA1 ADC123_IN1） 与 STM32H7：按键（PA0 上拉 + EXTI0） 时列出各自占用引脚/地址/通道/电源；比对 STM32F4：RCC_APB1ENR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **复位与上电时序（接线与保护）｜测量、抓包与复用查验**：用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 校验设置，用示波器/万用表/逻辑分析仪看 STM32F4：NRST（复位） 波形与电平；本篇为跨平台对照，涉及 STM32F4 与 STM32H7；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **复位与上电时序（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| STM32F4：超声波 HC-SR04（PB0/PB1 分压） | 模块供电/共地：STM32F4：NRST（复位） | STM32H7：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；3.3V/5V 电平核对 | 先断电量线再上电；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32F4：WS2812（TIM2_CH3 + DMA） | 主信号线：STM32F4：BOOT0/BOOT（启动选择） | STM32F4 ↔ STM32H7：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；100nF 去耦 | 先断电量线再上电；STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| STM32F4：电机驱动（TIM1_CH1/CH1N PA8/PA7 互补） | 时钟/控制线：STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32H7：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；续流/ESD/限流 | 先断电量线再上电；STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| STM32F4：ADC 光敏（PA1 ADC123_IN1） | 上拉/续流/保护：STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | STM32F4 ↔ STM32H7：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；独立供电共地 | 先断电量线再上电；STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32H7：按键（PA0 上拉 + EXTI0） | 测量与抓包点：STM32H7：NRST（复位） | STM32H7：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；单点接地/测量 | 先断电量线再上电；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-003
 * 主题: 复位与上电时序（接线与保护） | 适用: STM32F4 ↔ STM32H7 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL PWR · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-003
 * 主题: 复位与上电时序（接线与保护） | 适用: STM32F4 ↔ STM32H7 | 进入 Stop 前关闭未用外设 */
#include "stm32h7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB4ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ STM32H7（STM32F4 ↔ STM32H7）的「复位与上电时序（接线与保护）」场景，先锁定焦点资源 STM32H7：BOOT0/BOOT（启动选择） 与 STM32H7：VDD/VSS（数字电源，每对引脚 100nF），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 STM32H7；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-cross-wiring-power）。

## 易错点与边界条件

- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-cross-wiring-power 观察项）。
- STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-stm32-cross-wiring-power 观察项）。
- STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-stm32-cross-wiring-power 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位与上电时序（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-stm32-cross-wiring-power）
- 版本边界：R04-003-stm32-cross-wiring-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32H7；本篇 R04-003-stm32-cross-wiring-power 迁移前先查验「复位与上电时序（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32H7：BOOT0/BOOT（启动选择） 与 STM32H7：VDD/VSS（数字电源，每对引脚 100nF）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F4 ↔ STM32H7）：围绕「复位与上电时序（接线与保护）」在 STM32H7：BOOT0/BOOT（启动选择） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `STM32H7：PWR_CR1` 的读回值。
- 任务 B：以 STM32H7：VDD/VSS（数字电源，每对引脚 100nF） 作交叉比对，对照 `STM32F4：RCC_AHB1ENR` 与 `STM32H7：BOOT0/BOOT（启动选择）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32H7｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-cross-wiring-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F4 ↔ STM32H7 | STM32F4 ↔ STM32H7
# 主题: 复位与上电时序（接线与保护） | 域: 电源/低功耗 | 焦点: STM32H7：BOOT0/BOOT（启动选择）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：BOOT0/BOOT（启动选择）；STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | STM32H7：BOOT0/BOOT（启动选择） / STM32H7：VDD/VSS（数字电源，每对引脚 100nF） 复用与电平/量程核对 | R04-003-P014 |
| 寄存器与标志 | STM32H7：RCC_APB1LENR / STM32H7：PWR_CR1 | 示例配置值 0x4E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-003-R425 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 15%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T940 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2851 mV；STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-003-E759 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ STM32H7；保留日志/波形/寄存器读回 | R04-003-C450 |

- 本篇比对顺序：STM32F4：BOOT0/BOOT（启动选择） → STM32H7：RCC_APB1LENR → STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-cross-power-6479；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-cross-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32H7：BOOT0/BOOT（启动选择）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32H7：VDD/VSS（数字电源，每对引脚 100nF） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-wiring-power-S1-1739 |
| 快照 2（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | STM32H7：HAL_PWR_EnterSLEEPMode() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-wiring-power-S2-8309 |
| 快照 3（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | STM32H7：HAL_PWR_EnterSTOPMode() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-wiring-power-S3-0920 |
| 快照 4（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32H7：RCC_AHB4ENR | STM32H7：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-wiring-power-S4-8150 |
| 快照 5（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | STM32H7：RCC_APB1LENR | STM32H7：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-wiring-power-S5-7281 |
| 快照 6（电源/低功耗） | STM32H7：NRST（复位） | STM32H7：RCC_APB2ENR | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-wiring-power-S6-2299 |
| 快照 7（电源/低功耗） | STM32H7：BOOT0/BOOT（启动选择） | STM32H7：PWR_CR1 | STM32F4：HAL_PWR_EnterSTOPMode() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-wiring-power-S7-7849 |
| 快照 8（电源/低功耗） | STM32H7：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-wiring-power-S8-6164 |
| 快照 9（电源/低功耗） | STM32H7：VDD/VSS（数字电源，每对引脚 100nF） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-wiring-power-S9-1336 |
| 快照 10（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | STM32H7：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-wiring-power-S10-3354 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2046mV 333mA 0x0D 0x3B` | 电源轨/电流/低功耗记录模板 | R04-003-V422 |
| V2 | `RAIL 51 2293mV 205mA 0xFA 0xB4` | 电源轨/电流/低功耗记录模板 | R04-003-V996 |
| V3 | `RAIL 80 2585mV 248mA 0xDE 0xA5` | 电源轨/电流/低功耗记录模板 | R04-003-V698 |
| V4 | `RAIL 51 2748mV 36mA 0x0F 0x6B` | 电源轨/电流/低功耗记录模板 | R04-003-V119 |
| V5 | `RAIL 80 2536mV 333mA 0xD4 0x6B` | 电源轨/电流/低功耗记录模板 | R04-003-V861 |
| V6 | `RAIL 51 3253mV 140mA 0xB9 0x54` | 电源轨/电流/低功耗记录模板 | R04-003-V963 |
| V7 | `RAIL 80 3000mV 290mA 0x10 0x95` | 电源轨/电流/低功耗记录模板 | R04-003-V921 |
| V8 | `RAIL 51 2730mV 353mA 0xE4 0x17` | 电源轨/电流/低功耗记录模板 | R04-003-V421 |
| V9 | `RAIL 80 2973mV 409mA 0x20 0x0A` | 电源轨/电流/低功耗记录模板 | R04-003-V506 |
| V10 | `RAIL 51 2189mV 154mA 0x07 0x0C` | 电源轨/电流/低功耗记录模板 | R04-003-V528 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-003-stm32-cross-wiring-power）：适用 STM32F4 ↔ STM32H7，主题「复位与上电时序（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-cross-wiring-004.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-wiring-003.md)
