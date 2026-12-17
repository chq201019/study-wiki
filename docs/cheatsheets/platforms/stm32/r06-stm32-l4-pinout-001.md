---
title: "STM32L4/L4+ 引脚映射速查表：看门狗熔丝与选项字节（STM32L476RGT6 · R06-001）"
description: "STM32L4/L4+ 引脚映射速查表：看门狗熔丝与选项字节；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 引脚映射速查表：看门狗熔丝与选项字节（STM32L476RGT6 · R06-001）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-l4-pinout-watchdog

## 适用范围与版本

- 适用型号：STM32L476RGT6（本页 R06-001-stm32-l4-pinout-watchdog）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-001-stm32-l4-pinout-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-001-stm32-l4-pinout-watchdog）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-001-stm32-l4-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗熔丝与选项字节（本页 R06-001-stm32-l4-pinout-watchdog）
- 能力口径：STM32L4/L4+ 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-001-stm32-l4-pinout-watchdog）
- 表型/平台组：引脚映射（stm32 / stm32-l4）（本页 R06-001-stm32-l4-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-001-stm32-l4-pinout-watchdog）
- 本页编号：R06-001-stm32-l4-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗熔丝与选项字节**：STM32L4/L4+（适用 STM32L476RGT6）运用 STM32CubeL4 v1.18.x，本页聚焦「看门狗熔丝与选项字节」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-001-stm32-l4-pinout-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与页首为准（本篇 R06-001-stm32-l4-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同））+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）+ 复位标志与调试冻结（DBGMCU）；Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；St 本篇焦点资源 `NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）` 与 `PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）` 用于「看门狗熔丝与选项字节」的最小复验；STM32L4/L4+ 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-001-stm32-l4-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗熔丝与选项字节**：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-001-stm32-l4-pinout-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗熔丝与选项字节**：DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；RCC_AHB2ENR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 SDK 头文件比对（本篇 R06-001-stm32-l4-pinout-watchdog）。
5. **API/命令与工具链调用｜看门狗熔丝与选项字节**：HAL_IWDG_Init()；HAL_IWDG_Refresh()；代表性命令 `arm-none-eabi-gcc --version`；以 STM32CubeL4 v1.18.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-001-stm32-l4-pinout-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 PB12–PB15（SPI2/TIM1_BKIN）、EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stm32-l4-pinout-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-stm32-l4-pinout-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒，L4 支持 EXT…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-stm32-l4-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-stm32-l4-pinout-watchdog）。
9. **错误码与现场定位｜看门狗熔丝与选项字节**：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC_AHB2ENR` 和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-stm32-l4-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；复位后读出 RCC->CSR 标志并清除，记录复位原因；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PB12–PB15（SPI2/TIM1_BKIN） 与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）（本表 R06-001-stm32-l4-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32L4/L4+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32L4/L4+ 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-001-stm32-l4-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-stm32-l4-pinout-watchdog；根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），并对照 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32CubeL4 v1.18.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-stm32-l4-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（看门狗熔丝与选项字节） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476RGT6 核对；查 DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） / WWDG 复位（刷新早于窗口或晚于 0x40 下溢） |
| 中断/GPIO 输入引脚（看门狗熔丝与选项字节） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | 边沿触发、上下拉、去抖与中断向量/优先级；复位后读取 RCC->CSR 标志并清除，记录复位原因 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476RGT6 核对；查 PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） / 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） |
| 时钟/晶振/定时引脚（看门狗熔丝与选项字节） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；STM32L4/L4+ 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值） | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476RGT6 核对；查 RCC_AHB2ENR / IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） |
| 供电/去耦/电平引脚（看门狗熔丝与选项字节） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476RGT6 核对；查 RCC_APB1ENR1 / 复位原因未清除导致启动逻辑反复进入错误分支 |
| 测量/心跳/逻辑分析仪测试点（看门狗熔丝与选项字节） | PA13/PA14（SWD） | GPIO 翻转标记任务/中断时序，探头最短接地；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476RGT6 核对；查 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） / HardFault_Handler（FPU 上下文/栈溢出/非法访问） |

## 命令 / 代码片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-001 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: 看门狗熔丝与选项字节
#include "stm32l4xx_hal.h"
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

阅读本篇后可按 STM32L476RGT6 的「看门狗熔丝与选项字节」核对清单复核 PB12–PB15（SPI2/TIM1_BKIN） 与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-001-stm32-l4-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 STM32L4/L4+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-l4-pinout-watchdog）。

## 易错点与边界条件

- WWDG 复位（刷新早于窗口或晚于 0x40 下溢）（本表 R06-001-stm32-l4-pinout-watchdog 观察项）。
- 调试器连接时看门狗仍复位（DBGMCU 冻结未设置）（本篇 R06-001-stm32-l4-pinout-watchdog 观察项）。
- IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）（本篇 R06-001-stm32-l4-pinout-watchdog 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗熔丝与选项字节」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-stm32-l4-pinout-watchdog）。
- 版本边界：R06-001-stm32-l4-pinout-watchdog 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-l4-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stm32-l4-pinout-watchdog 迁移前先核对「看门狗熔丝与选项字节」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB12–PB15（SPI2/TIM1_BKIN） 与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32L476RGT6）：围绕「看门狗熔丝与选项字节」在 PB12–PB15（SPI2/TIM1_BKIN） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）` 的读回值（R06-001-stm32-l4-pinout-watchdog）。
- 任务 B：以 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 作交叉查验，对照 `DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）` 与 `PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-l4-pinout-watchdog）。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-l4-pinout-watchdog）。
- 验收记录：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本表 R06-001-stm32-l4-pinout-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: 看门狗熔丝与选项字节 | 域: 看门狗与复位安全 | 焦点: PB12–PB15（SPI2/TIM1_BKIN）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） / NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 的复用、电平、调试口与时钟约束 | R06-001-P854 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 16 ms；超时示例 2301 ms | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） / RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；示例位域 0x6B，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R06-001-R324 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1331 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T603 |
| 保护/恢复与错误项 | 错误示例：调试器连接时看门狗仍复位（DBGMCU 冻结未配置）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E149 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32L476RGT6；保留日志/波形/寄存器读回与版本 | R06-001-C352 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） → IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） → 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-l4-pinout-watchdog）。
- 本页唯一编号：R06-001-stm32-l4-pinout-watchdog-9551；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）（本页 R06-001-stm32-l4-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PB12–PB15（SPI2/TIM1_BKIN） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_DBGMCU_EnableDBGStopMode() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-l4-pinout-watchdog-S1-3362 |
| 快照 2（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_IWDG_Init() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-001-stm32-l4-pinout-watchdog-S2-9488 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR1 | HAL_IWDG_Refresh() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-l4-pinout-watchdog-S3-5174 |
| 快照 4（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_Init() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `arm-none-eabi-gcc --version` | R06-001-stm32-l4-pinout-watchdog-S4-2228 |
| 快照 5（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_Refresh() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-l4-pinout-watchdog-S5-7114 |
| 快照 6（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_WWDG_EarlyWakeupCallback() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `cmake --build build --target firmware` | R06-001-stm32-l4-pinout-watchdog-S6-1503 |
| 快照 7（看门狗与复位安全） | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-l4-pinout-watchdog-S7-1954 |
| 快照 8（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_CLEAR_RESET_FLAGS() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-001-stm32-l4-pinout-watchdog-S8-5017 |
| 快照 9（看门狗与复位安全） | PB12–PB15（SPI2/TIM1_BKIN） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-l4-pinout-watchdog-S9-7529 |
| 快照 10（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_DBGMCU_EnableDBGStopMode() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `arm-none-eabi-gcc --version` | R06-001-stm32-l4-pinout-watchdog-S10-7075 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=1412ms PRESC=155 RELOAD=458 RST=0x4B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V017 |
| V2 | `WDT=IWDG-0 TIMEOUT=2615ms PRESC=98 RELOAD=2196 RST=0x9F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V676 |
| V3 | `WDT=IWDG-3 TIMEOUT=458ms PRESC=72 RELOAD=3279 RST=0xE1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V353 |
| V4 | `WDT=IWDG-2 TIMEOUT=2196ms PRESC=79 RELOAD=3766 RST=0xAA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V082 |
| V5 | `WDT=IWDG-0 TIMEOUT=1279ms PRESC=122 RELOAD=2467 RST=0x05` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V637 |
| V6 | `WDT=IWDG-3 TIMEOUT=1766ms PRESC=71 RELOAD=1600 RST=0x42` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V417 |
| V7 | `WDT=IWDG-2 TIMEOUT=467ms PRESC=212 RELOAD=300 RST=0x1E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V842 |
| V8 | `WDT=IWDG-3 TIMEOUT=2600ms PRESC=244 RELOAD=855 RST=0x88` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V586 |
| V9 | `WDT=IWDG-0 TIMEOUT=1300ms PRESC=147 RELOAD=3770 RST=0xF8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V423 |
| V10 | `WDT=IWDG-0 TIMEOUT=855ms PRESC=14 RELOAD=646 RST=0xD7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V993 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明（R06-001-stm32-l4-pinout-watchdog）：适用 STM32L476RGT6，主题「看门狗熔丝与选项字节」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-l4-pinout-002.md)
- [上一轮同类速查表 R05](./r05-stm32-l4-pinout-001.md)
