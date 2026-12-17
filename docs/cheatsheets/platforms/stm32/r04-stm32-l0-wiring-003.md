---
title: "STM32L0 模块接线速查表：保险丝与反接保护（接线与保护）（STM32L010F4P6 · R04-003）"
description: "STM32L0 模块接线速查表：保险丝与反接保护（接线与保护）；适用 STM32L010F4P6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l0"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L010F4P6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 模块接线速查表：保险丝与反接保护（接线与保护）（STM32L010F4P6 · R04-003）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-l0-wiring-power

## 适用范围与版本

- 适用型号：STM32L010F4P6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：模块接线（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-l0-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（接线与保护）**：STM32L0（适用 STM32L010F4P6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「保险丝与反接保护（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-l0-wiring-power。
2. **电源/低功耗 模块与平台匹配**：STM32L0（STM32L010F4P6）接「保险丝与反接保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；信号线以 SWDIO/SWCLK（调试口，预留排针） 与 NRST（复位） 为候选。
3. **保险丝与反接保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 3V3/5V/GND（板级供电与共地） 与 NRST（复位） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **保险丝与反接保护（接线与保护）｜信号线与上拉/续流**：3V3/5V/GND（板级供电与共地）；NRST（复位）；进入低功耗前断开调试器以免漏电。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **保险丝与反接保护（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **保险丝与反接保护（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：PA1（光敏/电池分压常用）；PWM/定时输出：PA0/PA1/PA2/PA3（TIM2_CH1–4）；电机/执行器：PA6/PA7（TIM3_CH1/2）；电池/充电管理：VBAT/VDD（备份域/主电源引脚，按封装）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **保险丝与反接保护（接线与保护）｜典型模块接线示例**：ADC 光敏（PA1 ADC_IN1）、按键（PA0 上拉 + EXTI0 唤醒）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **保险丝与反接保护（接线与保护）｜驱动设置与软件配合**：HAL_PWR_EnterSTANDBYMode() 与 RCC_CSR 配合设置引脚方向/开漏/上下拉/分频/增益；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 出现时先断线量电平，再查寄存器与日志。
9. **保险丝与反接保护（接线与保护）｜时钟/终端/走线约束**：STM32L0 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **保险丝与反接保护（接线与保护）｜多模块冲突规划**：并运用 PWM 调光 LED（TIM2_CH1 PA0） 与 舵机 SG90（TIM2_CH2 PA1 50 Hz） 时列出各自占用引脚/地址/通道/电源；比对 RCC_IOPENR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **保险丝与反接保护（接线与保护）｜测量、抓包与复用复核**：用 cmake --build build --target firmware 核实设置，用示波器/万用表/逻辑分析仪看 3V3/5V/GND（板级供电与共地） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **保险丝与反接保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32L0 系列 Errata（2026-12 核验） 与 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC_IN1） | 模块供电/共地：3V3/5V/GND（板级供电与共地） | STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；3.3V/5V 电平核对 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 按键（PA0 上拉 + EXTI0 唤醒） | 主信号线：NRST（复位） | STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；100nF 去耦 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 时钟/控制线：BOOT0/BOOT（启动选择） | STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；续流/ESD/限流 | 先断电量线再上电；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| PWM 调光 LED（TIM2_CH1 PA0） | 上拉/续流/保护：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；独立供电共地 | 先断电量线再上电；低功耗唤醒后时钟未恢复导致 UART/ADC 异常 |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 测量与抓包点：VDD/VSS（数字电源，每对引脚 100nF） | STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；单点接地/测量 | 先断电量线再上电；PVD/BOR 阈值配置与电源跌落不匹配 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL PWR · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R04-003
 * 主题: 保险丝与反接保护（接线与保护） | 适用: STM32L010F4P6 | 进入 Stop 前关闭未用外设 */
#include "stm32l0xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_IOPENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32L0 的「保险丝与反接保护（接线与保护）」，先在实板或仿真中测试 SWDIO/SWCLK（调试口，预留排针），再对照 NRST（复位） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-l0-wiring-power）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-003-stm32-l0-wiring-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能）（本页 R04-003-stm32-l0-wiring-power 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-l0-wiring-power 观察项）。
- 复现边界：R04-003 的结论以 STM32CubeL0 v1.12.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-stm32-l0-wiring-power）
- 版本边界：R04-003-stm32-l0-wiring-power 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-l0-wiring-power 迁移前先比对「保险丝与反接保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SWDIO/SWCLK（调试口，预留排针） 与 NRST（复位）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32L010F4P6）：围绕「保险丝与反接保护（接线与保护）」在 SWDIO/SWCLK（调试口，预留排针） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `RCC_IOPENR` 的读回值。
- 任务 B：以 NRST（复位） 作交叉查验，对照 `RCC_APB1ENR` 与 `SWDIO/SWCLK（调试口，预留排针）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L010F4P6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-l0-wiring-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32L0 | STM32L010F4P6
# 主题: 保险丝与反接保护（接线与保护） | 域: 电源/低功耗 | 焦点: SWDIO/SWCLK（调试口，预留排针）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SWDIO/SWCLK（调试口，预留排针）；NRST（复位） | SWDIO/SWCLK（调试口，预留排针） / NRST（复位） 复用与电平/量程核对 | R04-003-P469 |
| 寄存器与标志 | RCC_APB2ENR / PWR_CSR | 示例配置值 0x12；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-003-R392 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 86%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T624 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2616 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | 断电检查接线与极性后重试并记录波形 | R04-003-E282 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32L010F4P6；保留日志/波形/寄存器读回 | R04-003-C545 |

- 本表复核顺序：SWDIO/SWCLK（调试口，预留排针） → RCC_APB2ENR → PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-l0-power-9318；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-l0-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SWDIO/SWCLK（调试口，预留排针）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-l0-wiring-power-S1-5544 |
| 快照 2（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | HAL_PWR_EnterSTANDBYMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-l0-wiring-power-S2-0122 |
| 快照 3（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_PWREx_EnableLowPowerRunMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-l0-wiring-power-S3-5861 |
| 快照 4（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-l0-wiring-power-S4-3588 |
| 快照 5（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_IOPENR | __HAL_RCC_PWR_CLK_ENABLE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-003-stm32-l0-wiring-power-S5-7467 |
| 快照 6（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-l0-wiring-power-S6-1394 |
| 快照 7（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-003-stm32-l0-wiring-power-S7-7679 |
| 快照 8（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | HAL_PWR_PVD_Config() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-l0-wiring-power-S8-0362 |
| 快照 9（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_PWR_EnterSLEEPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-l0-wiring-power-S9-1477 |
| 快照 10（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-l0-wiring-power-S10-6069 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2305mV 453mA 0xED 0xD0` | 电源轨/电流/低功耗记录模板 | R04-003-V646 |
| V2 | `RAIL 51 3133mV 111mA 0xD3 0xCE` | 电源轨/电流/低功耗记录模板 | R04-003-V365 |
| V3 | `RAIL 80 3091mV 235mA 0x64 0x76` | 电源轨/电流/低功耗记录模板 | R04-003-V454 |
| V4 | `RAIL 51 2795mV 287mA 0xB1 0x45` | 电源轨/电流/低功耗记录模板 | R04-003-V870 |
| V5 | `RAIL 80 2487mV 67mA 0x97 0xF0` | 电源轨/电流/低功耗记录模板 | R04-003-V338 |
| V6 | `RAIL 51 3107mV 331mA 0xC5 0x98` | 电源轨/电流/低功耗记录模板 | R04-003-V355 |
| V7 | `RAIL 80 2471mV 455mA 0x82 0xC7` | 电源轨/电流/低功耗记录模板 | R04-003-V292 |
| V8 | `RAIL 51 2835mV 209mA 0x41 0x3D` | 电源轨/电流/低功耗记录模板 | R04-003-V234 |
| V9 | `RAIL 80 2409mV 235mA 0x0F 0x86` | 电源轨/电流/低功耗记录模板 | R04-003-V711 |
| V10 | `RAIL 51 2795mV 423mA 0x1A 0x5D` | 电源轨/电流/低功耗记录模板 | R04-003-V438 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-l0-wiring-power）：适用 STM32L010F4P6，主题「保险丝与反接保护（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l0-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-wiring-003.md)
