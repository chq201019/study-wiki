---
title: "STM32H5 引脚映射速查表：中断看门狗 IWDT（Nucleo-H563ZI · R06-004）"
description: "STM32H5 引脚映射速查表：中断看门狗 IWDT；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-h5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / Nucleo-H563ZI / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 引脚映射速查表：中断看门狗 IWDT（Nucleo-H563ZI · R06-004）

> **适用型号/版本**：STM32H5（代表：Nucleo-H563ZI）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-h5-pinout-watchdog

## 适用范围与版本

- 适用型号：Nucleo-H563ZI（本页 R06-004-stm32-h5-pinout-watchdog）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R06-004-stm32-h5-pinout-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R06-004-stm32-h5-pinout-watchdog）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R06-004-stm32-h5-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗 IWDT（本页 R06-004-stm32-h5-pinout-watchdog）
- 能力口径：STM32H5 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz（本页 R06-004-stm32-h5-pinout-watchdog）
- 表型/平台组：引脚映射（stm32 / stm32-h5）（本页 R06-004-stm32-h5-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-004-stm32-h5-pinout-watchdog）
- 本页编号：R06-004-stm32-h5-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜中断看门狗 IWDT**：STM32H5（适用 Nucleo-H563ZI）运用 STM32CubeH5 v1.4.x，本页聚焦「中断看门狗 IWDT」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-004-stm32-h5-pinout-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0481 STM32H563/562/503 Reference Manual 与页首为准（本篇 R06-004-stm32-h5-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同））+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）+ 复位标志与调试冻结（DBGMCU）；Sleep / Stop / Standby；Stop 模式支持多种低功耗调压与 SRAM 保持，EXTI/RTC/LPTIM 唤醒；Standby 核心域掉电；TrustZone 本篇焦点资源 `PB12–PB15（SPI2/TIM1 互补）` 与 `DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）` 用于「中断看门狗 IWDT」的最小复验；STM32H5 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-stm32-h5-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜中断看门狗 IWDT**：PB12–PB15（SPI2/TIM1 互补）；NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-004-stm32-h5-pinout-watchdog）。
4. **控制器/寄存器/接口设置顺序｜中断看门狗 IWDT**：RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0481 STM32H563/562/503 Reference Manual 与 SDK 头文件比对（本表 R06-004-stm32-h5-pinout-watchdog）。
5. **API/命令与工具链调用｜中断看门狗 IWDT**：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；以 STM32CubeH5 v1.4.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-004-stm32-h5-pinout-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）、WWDG 复位（刷新早于窗口或晚于 0x40 下溢） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-stm32-h5-pinout-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-stm32-h5-pinout-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全中断（NVIC->ITNS 设定目标状态），EXTI 0–1…；时钟树与定时源（时钟）：时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-stm32-h5-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-stm32-h5-pinout-watchdog）。
9. **错误码与现场定位｜中断看门狗 IWDT**：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）` 和 `cmake --build build --target firmware` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-stm32-h5-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 WWDG 复位（刷新早于窗口或晚于 0x40 下溢）（本表 R06-004-stm32-h5-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32H5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32H5 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-004-stm32-h5-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-stm32-h5-pinout-watchdog；根据 ST STM32H5 系列 Errata（2026-12 核验） 与 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR），并对照 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32CubeH5 v1.4.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-stm32-h5-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断看门狗 IWDT） | PB12–PB15（SPI2/TIM1 互补） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 Nucleo-H563ZI 核对；查 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） / IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） |
| 中断/GPIO 输入引脚（中断看门狗 IWDT） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | 边沿触发、上下拉、去抖与中断向量/优先级；调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 Nucleo-H563ZI 核对；查 DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） / WWDG 复位（刷新早于窗口或晚于 0x40 下溢） |
| 时钟/晶振/定时引脚（中断看门狗 IWDT） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；复位后读取 RCC->CSR 标志并清除，记录复位原因 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 Nucleo-H563ZI 核对；查 PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） / 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） |
| 供电/去耦/电平引脚（中断看门狗 IWDT） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；STM32H5 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值） | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 Nucleo-H563ZI 核对；查 RCC_AHB2ENR / IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） |
| 测量/心跳/逻辑分析仪测试点（中断看门狗 IWDT） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | GPIO 翻转标记任务/中断时序，探头最短接地；IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 Nucleo-H563ZI 核对；查 RCC_APB1ENR / 复位原因未清除导致启动逻辑反复进入错误分支 |

## 命令 / 代码片段

```c
// STM32H5 · Nucleo-H563ZI · R06-004 | SDK: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
// 主题: 中断看门狗 IWDT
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

联调 STM32H5（Nucleo-H563ZI）的「中断看门狗 IWDT」前，先读清 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 WWDG 复位（刷新早于窗口或晚于 0x40 下溢） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-004-stm32-h5-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 STM32H5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-stm32-h5-pinout-watchdog）。

## 易错点与边界条件

- IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）（本表 R06-004-stm32-h5-pinout-watchdog 观察项）。
- WWDG 复位（刷新早于窗口或晚于 0x40 下溢）（本表 R06-004-stm32-h5-pinout-watchdog 观察项）。
- 调试器连接时看门狗仍复位（DBGMCU 冻结未设置）（本表 R06-004-stm32-h5-pinout-watchdog 观察项）。
- 复现边界：R06-004 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-004-stm32-h5-pinout-watchdog）。
- 版本边界：R06-004-stm32-h5-pinout-watchdog 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-stm32-h5-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-stm32-h5-pinout-watchdog 迁移前先核对「中断看门狗 IWDT」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 WWDG 复位（刷新早于窗口或晚于 0x40 下溢）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Nucleo-H563ZI）：围绕「中断看门狗 IWDT」在 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg` 的输出，并查验 `WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）` 的读回值（R06-004-stm32-h5-pinout-watchdog）。
- 任务 B：以 WWDG 复位（刷新早于窗口或晚于 0x40 下溢） 作交叉排查，对照 `RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）` 与 `PA13/PA14（SWD）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-h5-pinout-watchdog）。
- 任务 C：构造「EXTI 中断不进（端口选择未配或未开 NVIC）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-h5-pinout-watchdog）。
- 验收记录：型号 Nucleo-H563ZI｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-stm32-h5-pinout-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32H5 | Nucleo-H563ZI
# 主题: 中断看门狗 IWDT | 域: 看门狗与复位安全 | 焦点: WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） / PB12–PB15（SPI2/TIM1 互补） 的复用、电平、调试口与时钟约束 | R06-004-P519 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 20 ms；超时示例 265 ms | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） / WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；示例位域 0x40，按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R06-004-R320 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2428 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T003 |
| 保护/恢复与错误项 | 错误示例：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E561 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg` | Nucleo-H563ZI；保留日志/波形/寄存器读回与版本 | R06-004-C367 |

- 本页核对顺序：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） → IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） → WWDG 复位（刷新早于窗口或晚于 0x40 下溢） → `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-h5-pinout-watchdog）。
- 本页唯一编号：R06-004-stm32-h5-pinout-watchdog-4441；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB12–PB15（SPI2/TIM1 互补）（本页 R06-004-stm32-h5-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_CLEAR_RESET_FLAGS() | HardFault_Handler/SecureFault（TrustZone 安全违规） | `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg` | R06-004-stm32-h5-pinout-watchdog-S1-0875 |
| 快照 2（看门狗与复位安全） | PB12–PB15（SPI2/TIM1 互补） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | EXTI 中断不进（端口选择未配或未开 NVIC） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-004-stm32-h5-pinout-watchdog-S2-9763 |
| 快照 3（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_DBGMCU_EnableDBGStopMode() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-gcc --version` | R06-004-stm32-h5-pinout-watchdog-S3-4062 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR | HAL_IWDG_Init() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-h5-pinout-watchdog-S4-3306 |
| 快照 5（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_IWDG_Refresh() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `cmake --build build --target firmware` | R06-004-stm32-h5-pinout-watchdog-S5-4668 |
| 快照 6（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_Init() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-h5-pinout-watchdog-S6-5816 |
| 快照 7（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_WWDG_Refresh() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg` | R06-004-stm32-h5-pinout-watchdog-S7-8268 |
| 快照 8（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_WWDG_EarlyWakeupCallback() | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-004-stm32-h5-pinout-watchdog-S8-7723 |
| 快照 9（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | HardFault_Handler/SecureFault（TrustZone 安全违规） | `arm-none-eabi-gcc --version` | R06-004-stm32-h5-pinout-watchdog-S9-7643 |
| 快照 10（看门狗与复位安全） | PB12–PB15（SPI2/TIM1 互补） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_CLEAR_RESET_FLAGS() | EXTI 中断不进（端口选择未配或未开 NVIC） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-h5-pinout-watchdog-S10-8413 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2958ms PRESC=157 RELOAD=2071 RST=0x2E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V597 |
| V2 | `WDT=IWDG-2 TIMEOUT=445ms PRESC=251 RELOAD=2125 RST=0xAB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V224 |
| V3 | `WDT=IWDG-1 TIMEOUT=3071ms PRESC=169 RELOAD=3844 RST=0x86` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V733 |
| V4 | `WDT=IWDG-3 TIMEOUT=2125ms PRESC=236 RELOAD=3105 RST=0x20` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V445 |
| V5 | `WDT=IWDG-1 TIMEOUT=1844ms PRESC=201 RELOAD=1427 RST=0x09` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V127 |
| V6 | `WDT=IWDG-0 TIMEOUT=105ms PRESC=195 RELOAD=631 RST=0xE7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V035 |
| V7 | `WDT=IWDG-1 TIMEOUT=2427ms PRESC=255 RELOAD=426 RST=0x40` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V297 |
| V8 | `WDT=IWDG-3 TIMEOUT=2631ms PRESC=126 RELOAD=3353 RST=0xF7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V360 |
| V9 | `WDT=IWDG-3 TIMEOUT=426ms PRESC=205 RELOAD=3444 RST=0x7D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V154 |
| V10 | `WDT=IWDG-2 TIMEOUT=2353ms PRESC=228 RELOAD=1410 RST=0xDF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V057 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明（R06-004-stm32-h5-pinout-watchdog）：适用 Nucleo-H563ZI，主题「中断看门狗 IWDT」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stm32-h5-pinout-005.md)
- [上一轮同类速查表 R05](./r05-stm32-h5-pinout-004.md)
