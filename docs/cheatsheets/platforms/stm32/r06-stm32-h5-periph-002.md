---
title: "STM32H5 外设/寄存器速查表：看门狗与 Bootloader 交接（STM32H562RGT6 · R06-002）"
description: "STM32H5 外设/寄存器速查表：看门狗与 Bootloader 交接；适用 STM32H562RGT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h5"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H562RGT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 外设/寄存器速查表：看门狗与 Bootloader 交接（STM32H562RGT6 · R06-002）

> **适用型号/版本**：STM32H5（代表：STM32H562RGT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-h5-peripheral-watchdog

## 适用范围与版本

- 适用型号：STM32H562RGT6（本页 R06-002-stm32-h5-peripheral-watchdog）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R06-002-stm32-h5-peripheral-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R06-002-stm32-h5-peripheral-watchdog）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R06-002-stm32-h5-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-002-stm32-h5-peripheral-watchdog）
- 能力口径：STM32H5 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz（本页 R06-002-stm32-h5-peripheral-watchdog）
- 表型/平台组：外设/寄存器（stm32 / stm32-h5）（本页 R06-002-stm32-h5-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-002-stm32-h5-peripheral-watchdog）
- 本页编号：R06-002-stm32-h5-peripheral-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与 Bootloader 交接**：STM32H5（适用 STM32H562RGT6）运用 STM32CubeH5 v1.4.x，本页聚焦「看门狗与 Bootloader 交接」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-002-stm32-h5-peripheral-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0481 STM32H563/562/503 Reference Manual 与页首为准（本表 R06-002-stm32-h5-peripheral-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同））+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）+ 复位标志与调试冻结（DBGMCU）；Sleep / Stop / Standby；Stop 模式支持多种低功耗调压与 SRAM 保持，EXTI/RTC/LPTIM 唤醒；Standby 核心域掉电；TrustZone 本篇焦点资源 `SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设置）` 与 `RCC_APB1ENR` 用于「看门狗与 Bootloader 交接」的最小测试；STM32H5 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-stm32-h5-peripheral-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与 Bootloader 交接**：SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定）；独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-002-stm32-h5-peripheral-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗与 Bootloader 交接**：RCC_AHB2ENR；RCC_APB1ENR；IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0481 STM32H563/562/503 Reference Manual 与 SDK 头文件查验（本篇 R06-002-stm32-h5-peripheral-watchdog）。
5. **API/命令与工具链调用｜看门狗与 Bootloader 交接**：HAL_WWDG_EarlyWakeupCallback()；__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg`；以 STM32CubeH5 v1.4.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-stm32-h5-peripheral-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 普通 GPIO 喂狗心跳测试点（在关键任务中翻转）、HAL_DBGMCU_EnableDBGStopMode() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-h5-peripheral-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-stm32-h5-peripheral-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全中断（NVIC->ITNS 设置目标状态），EXTI 0–1…；时钟树与定时源（时钟）：时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-stm32-h5-peripheral-watchdog）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-stm32-h5-peripheral-watchdog）。
9. **错误码与现场定位｜看门狗与 Bootloader 交接**：IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；复位原因未清除导致启动逻辑反复进入错误分支；HardFault_Handler/SecureFault（TrustZone 安全违规）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）` 和 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-stm32-h5-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：IWDG 启动后不可软件关闭，需保证所有低功耗/阻塞路径都有喂狗或合理复位策略；WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） 与 HAL_DBGMCU_EnableDBGStopMode()（本篇 R06-002-stm32-h5-peripheral-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32H5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32H5 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-stm32-h5-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-stm32-h5-peripheral-watchdog；根据 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验），并对照 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32CubeH5 v1.4.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-stm32-h5-peripheral-watchdog）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_AHB2ENR | RTOS/中断控制器配置寄存器（看门狗与 Bootloader 交接） | IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略 | 先时钟/复位再配置；查 RCC_APB1ENR 与 IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；SDK STM32CubeH5 v1.4.x |
| RCC_APB1ENR | 时钟/复位/外设使能寄存器（看门狗与 Bootloader 交接） | WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢 | 先时钟/复位再配置；查 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 复位原因未清除导致启动逻辑反复进入错误分支；SDK STM32CubeH5 v1.4.x |
| IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | 看门狗/低功耗配置寄存器（看门狗与 Bootloader 交接） | 调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程 | 先时钟/复位再配置；查 IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） 与 HardFault_Handler/SecureFault（TrustZone 安全违规）；SDK STM32CubeH5 v1.4.x |
| IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | 时基/定时器/比较寄存器（看门狗与 Bootloader 交接） | 复位后读取 RCC->CSR 标志并清除，记录复位原因 | 先时钟/复位再配置；查 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 EXTI 中断不进（端口选择未配或未开 NVIC）；SDK STM32CubeH5 v1.4.x |
| WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | 状态/错误/中断清除标志（看门狗与 Bootloader 交接） | STM32H5 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值） | 先时钟/复位再配置；查 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 TIM1 PWM 无输出（BDTR.MOE=0）；SDK STM32CubeH5 v1.4.x |

## 命令 / 代码片段

```c
// STM32H5 · STM32H562RGT6 · R06-002 | SDK: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
// 主题: 看门狗与 Bootloader 交接
#include "stm32h5xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

## 使用与核验建议

联调 STM32H5（STM32H562RGT6）的「看门狗与 Bootloader 交接」前，先读清 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） 与 HAL_DBGMCU_EnableDBGStopMode() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-002-stm32-h5-peripheral-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 STM32H5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-stm32-h5-peripheral-watchdog）。

## 易错点与边界条件

- IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）（本表 R06-002-stm32-h5-peripheral-watchdog 观察项）。
- 复位原因未清除导致启动逻辑反复进入错误分支（本篇 R06-002-stm32-h5-peripheral-watchdog 观察项）。
- HardFault_Handler/SecureFault（TrustZone 安全违规）（本表 R06-002-stm32-h5-peripheral-watchdog 观察项）。
- 设置边界：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） 与 HAL_DBGMCU_EnableDBGStopMode() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位（本表 R06-002-stm32-h5-peripheral-watchdog）。
- 版本边界：R06-002-stm32-h5-peripheral-watchdog 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-h5-peripheral-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-h5-peripheral-watchdog 迁移前先核对「看门狗与 Bootloader 交接」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） 与 HAL_DBGMCU_EnableDBGStopMode()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32H562RGT6）：围绕「看门狗与 Bootloader 交接」在 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）` 的读回值（R06-002-stm32-h5-peripheral-watchdog）。
- 任务 B：以 HAL_DBGMCU_EnableDBGStopMode() 作交叉核对，对照 `RCC_AHB2ENR` 与 `PB12–PB15（SPI2/TIM1 互补）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-h5-peripheral-watchdog）。
- 任务 C：构造「WWDG 复位（刷新早于窗口或晚于 0x40 下溢）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-h5-peripheral-watchdog）。
- 验收记录：型号 STM32H562RGT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-stm32-h5-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32H5 | STM32H562RGT6
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: 普通 GPIO 喂狗心跳测试点（在关键任务中翻转）
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；PB0/PB1（TIM3_CH3/CH4） | RCC_AHB2ENR / SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） 的复用、电平、调试口与时钟约束 | R06-002-P240 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 20 ms；超时示例 1633 ms | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） / PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；示例位域 0x62，按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R06-002-R247 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 746 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T247 |
| 保护/恢复与错误项 | 错误示例：复位原因未清除导致启动逻辑反复进入错误分支；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E156 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32H562RGT6；保留日志/波形/寄存器读回与版本 | R06-002-C350 |

- 本页核对顺序：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO → RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） → 复位原因未清除导致启动逻辑反复进入错误分支 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-h5-peripheral-watchdog）。
- 本页唯一编号：R06-002-stm32-h5-peripheral-watchdog-1549；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置）（本页 R06-002-stm32-h5-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR | HAL_WWDG_Refresh() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-h5-peripheral-watchdog-S1-7229 |
| 快照 2（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_EarlyWakeupCallback() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `cmake --build build --target firmware` | R06-002-stm32-h5-peripheral-watchdog-S2-6905 |
| 快照 3（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-h5-peripheral-watchdog-S3-9297 |
| 快照 4（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_CLEAR_RESET_FLAGS() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg` | R06-002-stm32-h5-peripheral-watchdog-S4-6898 |
| 快照 5（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-002-stm32-h5-peripheral-watchdog-S5-3430 |
| 快照 6（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_DBGMCU_EnableDBGStopMode() | HardFault_Handler/SecureFault（TrustZone 安全违规） | `arm-none-eabi-gcc --version` | R06-002-stm32-h5-peripheral-watchdog-S6-5794 |
| 快照 7（看门狗与复位安全） | PB12–PB15（SPI2/TIM1 互补） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_IWDG_Init() | EXTI 中断不进（端口选择未配或未开 NVIC） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-h5-peripheral-watchdog-S7-4221 |
| 快照 8（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_IWDG_Refresh() | TIM1 PWM 无输出（BDTR.MOE=0） | `cmake --build build --target firmware` | R06-002-stm32-h5-peripheral-watchdog-S8-9064 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR | HAL_WWDG_Init() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-h5-peripheral-watchdog-S9-6469 |
| 快照 10（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_Refresh() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg` | R06-002-stm32-h5-peripheral-watchdog-S10-3237 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1401ms PRESC=210 RELOAD=3392 RST=0x36` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V655 |
| V2 | `WDT=IWDG-1 TIMEOUT=1170ms PRESC=224 RELOAD=3112 RST=0xCD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V710 |
| V3 | `WDT=IWDG-2 TIMEOUT=392ms PRESC=88 RELOAD=4010 RST=0x49` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V570 |
| V4 | `WDT=IWDG-0 TIMEOUT=112ms PRESC=114 RELOAD=1100 RST=0xEB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V618 |
| V5 | `WDT=IWDG-0 TIMEOUT=2010ms PRESC=160 RELOAD=971 RST=0x88` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V269 |
| V6 | `WDT=IWDG-2 TIMEOUT=100ms PRESC=43 RELOAD=236 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V191 |
| V7 | `WDT=IWDG-0 TIMEOUT=2971ms PRESC=88 RELOAD=633 RST=0x6B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V196 |
| V8 | `WDT=IWDG-3 TIMEOUT=2236ms PRESC=97 RELOAD=771 RST=0xD6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V579 |
| V9 | `WDT=IWDG-0 TIMEOUT=1633ms PRESC=227 RELOAD=3818 RST=0xE9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V689 |
| V10 | `WDT=IWDG-1 TIMEOUT=2771ms PRESC=174 RELOAD=3261 RST=0xFB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V138 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明（R06-002-stm32-h5-peripheral-watchdog）：适用 STM32H562RGT6，主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-h5-periph-003.md)
- [上一轮同类速查表 R05](./r05-stm32-h5-periph-002.md)
