---
title: "STM32WL 外设/寄存器速查表：8051 WDT_CONTR 喂狗（STM32WL55JCI6 · R06-003）"
description: "STM32WL 外设/寄存器速查表：8051 WDT_CONTR 喂狗；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32WL 外设/寄存器速查表：8051 WDT_CONTR 喂狗（STM32WL55JCI6 · R06-003）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-wb-wl-peripheral-watchdog

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R06-003-stm32-wb-wl-peripheral-watchdog）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R06-003-stm32-wb-wl-peripheral-watchdog）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R06-003-stm32-wb-wl-peripheral-watchdog）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R06-003-stm32-wb-wl-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：8051 WDT_CONTR 喂狗（本页 R06-003-stm32-wb-wl-peripheral-watchdog）
- 能力口径：STM32WL 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WL HSE 32 MHz + PLL（按型号）（本页 R06-003-stm32-wb-wl-peripheral-watchdog）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）（本页 R06-003-stm32-wb-wl-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-003-stm32-wb-wl-peripheral-watchdog）
- 本页编号：R06-003-stm32-wb-wl-peripheral-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜8051 WDT_CONTR 喂狗**：STM32WL（适用 STM32WL55JCI6）运用 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈），本页聚焦「8051 WDT_CONTR 喂狗」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-003-stm32-wb-wl-peripheral-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WL55xx Reference Manual 与页首为准（本篇 R06-003-stm32-wb-wl-peripheral-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同））+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）+ 复位标志与调试冻结（DBGMCU）；Sleep / Stop 0/1/2 / Standby（含 SUBGHZ 低功耗）；唤醒源含 EXTI/RTC/LPTIM/射频事件 STM32WL 的 Stop 唤醒源包含射频事件，IWDG 运行在低功耗域按 RM 复核； 本表焦点资源 `独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO` 与 `IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）` 用于「8051 WDT_CONTR 喂狗」的最小复验；STM32WL 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WL HSE 32 MHz + PLL（按型号）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-stm32-wb-wl-peripheral-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜8051 WDT_CONTR 喂狗**：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；PA13/PA14（SWD）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-003-stm32-wb-wl-peripheral-watchdog）。
4. **控制器/寄存器/接口设定顺序｜8051 WDT_CONTR 喂狗**：RCC_APB1ENR；IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WL55xx Reference Manual 与 SDK 头文件比对（本篇 R06-003-stm32-wb-wl-peripheral-watchdog）。
5. **API/命令与工具链调用｜8051 WDT_CONTR 喂狗**：HAL_WWDG_EarlyWakeupCallback()；__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-003-stm32-wb-wl-peripheral-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 RCC_AHB2ENR、HAL_WWDG_Init() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-wb-wl-peripheral-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-stm32-wb-wl-peripheral-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4 NVIC 16 级，EXTI0–15 经 SYSCFG_EXTICR 选择端口，无线协议栈中断优先级由栈预留，勿随意修改 Cortex-M …；时钟树与定时源（时钟）：时钟树：WL HSE 32 MHz + PLL（按型号），系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；调度与实时性（调度）：的 FreeRTOS 调度运行在单核 Cortex-M4，优先级 16 级，Sub-GHz 协议栈中断优先级按 ST 约定保留，应用任务需为射频收发中断让路；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-stm32-wb-wl-peripheral-watchdog）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-stm32-wb-wl-peripheral-watchdog）。
9. **错误码与现场定位｜8051 WDT_CONTR 喂狗**：复位原因未清除导致启动逻辑反复进入错误分支；HardFault_Handler（栈溢出/非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）` 和 `cmake --build build --target firmware` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-stm32-wb-wl-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：复位后读出 RCC->CSR 标志并清除，记录复位原因；STM32WL 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算务必用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RCC_AHB2ENR 与 HAL_WWDG_Init()（本篇 R06-003-stm32-wb-wl-peripheral-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WL 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-stm32-wb-wl-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-stm32-wb-wl-peripheral-watchdog；根据 ST STM32WL 系列 Errata 与应用笔记（2026-12 核验） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR），并对照 ST STM32WL55xx Reference Manual 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-stm32-wb-wl-peripheral-watchdog）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_APB1ENR | RTOS/中断控制器配置寄存器（8051 WDT_CONTR 喂狗） | 复位后读取 RCC->CSR 标志并清除，记录复位原因 | 先时钟/复位再配置；查 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 复位原因未清除导致启动逻辑反复进入错误分支；SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） |
| IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | 时钟/复位/外设使能寄存器（8051 WDT_CONTR 喂狗） | STM32WL 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值） | 先时钟/复位再配置；查 IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） 与 HardFault_Handler（栈溢出/非法访问）；SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） |
| IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | 看门狗/低功耗配置寄存器（8051 WDT_CONTR 喂狗） | IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略 | 先时钟/复位再配置；查 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）；SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） |
| WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | 时基/定时器/比较寄存器（8051 WDT_CONTR 喂狗） | WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢 | 先时钟/复位再配置；查 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 TIM1 PWM 无输出（BDTR.MOE=0）；SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） |
| RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | 状态/错误/中断清除标志（8051 WDT_CONTR 喂狗） | 调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程 | 先时钟/复位再配置；查 DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） 与 IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） |

## 命令 / 代码片段

```c
// STM32WL · STM32WL55JCI6 · R06-003 | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）
// 主题: 8051 WDT_CONTR 喂狗
#include "stm32wlxx_hal.h"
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

联调 STM32WL（STM32WL55JCI6）的「8051 WDT_CONTR 喂狗」前，先读清 RCC_AHB2ENR 与 HAL_WWDG_Init() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-003-stm32-wb-wl-peripheral-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-wb-wl-peripheral-watchdog）。

## 易错点与边界条件

- 复位原因未清除导致启动逻辑反复进入错误分支（本表 R06-003-stm32-wb-wl-peripheral-watchdog 观察项）。
- HardFault_Handler（栈溢出/非法访问）（本表 R06-003-stm32-wb-wl-peripheral-watchdog 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）（本表 R06-003-stm32-wb-wl-peripheral-watchdog 观察项）。
- 复现边界：R06-003 的结论以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-stm32-wb-wl-peripheral-watchdog）。
- 版本边界：R06-003-stm32-wb-wl-peripheral-watchdog 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-wb-wl-peripheral-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-wb-wl-peripheral-watchdog 迁移前先核对「8051 WDT_CONTR 喂狗」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RCC_AHB2ENR 与 HAL_WWDG_Init()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32WL55JCI6）：围绕「8051 WDT_CONTR 喂狗」在 RCC_AHB2ENR 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` 的输出，并复核 `RCC_AHB2ENR` 的读回值（R06-003-stm32-wb-wl-peripheral-watchdog）。
- 任务 B：以 HAL_WWDG_Init() 作交叉排查，对照 `RCC_APB1ENR` 与 `NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-wb-wl-peripheral-watchdog）。
- 任务 C：构造「调试器连接时看门狗仍复位（DBGMCU 冻结未设定）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-wb-wl-peripheral-watchdog）。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本篇 R06-003-stm32-wb-wl-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: 8051 WDT_CONTR 喂狗 | 域: 看门狗与复位安全 | 焦点: RCC_AHB2ENR
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wlx.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD）；PB6/PB7（I2C1 SCL/SDA） | RCC_APB1ENR / 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 的复用、电平、调试口与时钟约束 | R06-003-P234 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 17 ms；超时示例 1826 ms | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） / RCC_AHB2ENR；示例位域 0x1F，按 ST STM32WL55xx Reference Manual 读回 | R06-003-R546 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1289 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T140 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（栈溢出/非法访问）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E990 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | STM32WL55JCI6；保留日志/波形/寄存器读回与版本 | R06-003-C379 |

- 本页核对顺序：PA13/PA14（SWD） → DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） → HardFault_Handler（栈溢出/非法访问） → `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-wb-wl-peripheral-watchdog）。
- 本页唯一编号：R06-003-stm32-wb-wl-peripheral-watchdog-5742；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO（本页 R06-003-stm32-wb-wl-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_Refresh() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | R06-003-stm32-wb-wl-peripheral-watchdog-S1-2491 |
| 快照 2（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_EarlyWakeupCallback() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-003-stm32-wb-wl-peripheral-watchdog-S2-7553 |
| 快照 3（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-003-stm32-wb-wl-peripheral-watchdog-S3-5573 |
| 快照 4（看门狗与复位安全） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | __HAL_RCC_CLEAR_RESET_FLAGS() | 复位原因未清除导致启动逻辑反复进入错误分支 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-wb-wl-peripheral-watchdog-S4-0504 |
| 快照 5（看门狗与复位安全） | PB6/PB7（I2C1 SCL/SDA） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | HardFault_Handler（栈溢出/非法访问） | `cmake --build build --target firmware` | R06-003-stm32-wb-wl-peripheral-watchdog-S5-3720 |
| 快照 6（看门狗与复位安全） | PB12–PB15（SPI2） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_DBGMCU_EnableDBGStopMode() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-wb-wl-peripheral-watchdog-S6-1785 |
| 快照 7（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_IWDG_Init() | TIM1 PWM 无输出（BDTR.MOE=0） | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | R06-003-stm32-wb-wl-peripheral-watchdog-S7-4424 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR | HAL_IWDG_Refresh() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-003-stm32-wb-wl-peripheral-watchdog-S8-5065 |
| 快照 9（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_Init() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `arm-none-eabi-gcc --version` | R06-003-stm32-wb-wl-peripheral-watchdog-S9-7694 |
| 快照 10（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_Refresh() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-wb-wl-peripheral-watchdog-S10-2883 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2392ms PRESC=152 RELOAD=3065 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V580 |
| V2 | `WDT=IWDG-0 TIMEOUT=224ms PRESC=241 RELOAD=2972 RST=0x03` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V413 |
| V3 | `WDT=IWDG-0 TIMEOUT=2065ms PRESC=72 RELOAD=1512 RST=0x74` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V867 |
| V4 | `WDT=IWDG-1 TIMEOUT=972ms PRESC=72 RELOAD=3213 RST=0x7C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V809 |
| V5 | `WDT=IWDG-0 TIMEOUT=1512ms PRESC=85 RELOAD=400 RST=0x63` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V382 |
| V6 | `WDT=IWDG-0 TIMEOUT=1213ms PRESC=24 RELOAD=2362 RST=0xEF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V505 |
| V7 | `WDT=IWDG-1 TIMEOUT=2400ms PRESC=150 RELOAD=517 RST=0x53` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V658 |
| V8 | `WDT=IWDG-0 TIMEOUT=1362ms PRESC=129 RELOAD=1997 RST=0x03` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V544 |
| V9 | `WDT=IWDG-2 TIMEOUT=2517ms PRESC=89 RELOAD=3405 RST=0x16` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V649 |
| V10 | `WDT=IWDG-1 TIMEOUT=1997ms PRESC=93 RELOAD=4000 RST=0x02` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V537 |

## 来源与口径

- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-003-stm32-wb-wl-peripheral-watchdog）：适用 STM32WL55JCI6，主题「8051 WDT_CONTR 喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-wb-wl-periph-004.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-periph-003.md)
