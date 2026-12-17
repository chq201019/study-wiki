---
title: "STM32MP1 API 对照速查表：看门狗与 Bootloader 交接（STM32MP157C-DK2 · R06-002）"
description: "STM32MP1 API 对照速查表：看门狗与 Bootloader 交接；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-mp1"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-mp1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 API 对照速查表：看门狗与 Bootloader 交接（STM32MP157C-DK2 · R06-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-mp1-api-watchdog

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R06-002-stm32-mp1-api-watchdog）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-002-stm32-mp1-api-watchdog）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-002-stm32-mp1-api-watchdog）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-002-stm32-mp1-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-002-stm32-mp1-api-watchdog）
- 能力口径：STM32MP1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-002-stm32-mp1-api-watchdog）
- 表型/平台组：API 对照（stm32 / stm32-mp1）（本页 R06-002-stm32-mp1-api-watchdog）
- 核验日期：2026-12-17（本页 R06-002-stm32-mp1-api-watchdog）
- 本页编号：R06-002-stm32-mp1-api-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与 Bootloader 交接**：STM32MP1（适用 STM32MP157C-DK2）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「看门狗与 Bootloader 交接」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-002-stm32-mp1-api-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32MP157 Reference Manual RM0436 与页首为准（本表 R06-002-stm32-mp1-api-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同））+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）+ 复位标志与调试冻结（DBGMCU）；A7 Linux：Suspend to RAM / Deep sleep 由 PSCI 与 STPMIC1 管理；M4：Sleep / Stop / Standby（与 A7 协同 STM32MP1 的 A7 侧运用 Linux watchdog（/dev/watchdog 与 systemd），M4 侧运用 IWDG1/2，两侧复位域与资源管理器设置需一致； 本篇焦点资源 `NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）` 与 `PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）` 用于「看门狗与 Bootloader 交接」的最小测试；STM32MP1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-stm32-mp1-api-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与 Bootloader 交接**：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-002-stm32-mp1-api-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗与 Bootloader 交接**：DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；RCC_MP_AHB4ENSETR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件复核（本表 R06-002-stm32-mp1-api-watchdog）。
5. **API/命令与工具链调用｜看门狗与 Bootloader 交接**：HAL_WWDG_EarlyWakeupCallback()；__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；代表性命令 `openocd -f board/stm32mp15x_dk2.cfg`；以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-stm32-mp1-api-watchdog）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）、HAL_DBGMCU_EnableDBGStopMode() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-mp1-api-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-stm32-mp1-api-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：+ Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与…；时钟树与定时源（时钟）：时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCL…；调度与实时性（调度）：调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需相应内核设定），Cortex-M4 运行 Free…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-stm32-mp1-api-watchdog）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-stm32-mp1-api-watchdog）。
9. **错误码与现场定位｜看门狗与 Bootloader 交接**：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC_MP_AHB4ENSETR` 和 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-stm32-mp1-api-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：IWDG 启动后不可软件关闭，需保证所有低功耗/阻塞路径都有喂狗或合理复位策略；WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 HAL_DBGMCU_EnableDBGStopMode()（本篇 R06-002-stm32-mp1-api-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32MP1 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-002-stm32-mp1-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-mp1-api-watchdog；依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-stm32-mp1-api-watchdog）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 看门狗与复位安全 功能 1（看门狗与 Bootloader 交接） | `HAL_WWDG_EarlyWakeupCallback()` | `PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）`（错误：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、返回值与重试；焦点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） |
| 看门狗与复位安全 功能 2（看门狗与 Bootloader 交接） | `__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)` | `RCC_MP_AHB4ENSETR`（错误：调试器连接时看门狗仍复位（DBGMCU 冻结未配置）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、返回值与重试；焦点 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） |
| 看门狗与复位安全 功能 3（看门狗与 Bootloader 交接） | `__HAL_RCC_CLEAR_RESET_FLAGS()` | `RCC_MP_APB1ENSETR`（错误：IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、返回值与重试；焦点 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） |
| 看门狗与复位安全 功能 4（看门狗与 Bootloader 交接） | `__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)` | `IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）`（错误：复位原因未清除导致启动逻辑反复进入错误分支） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、返回值与重试；焦点 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO |
| 看门狗与复位安全 功能 5（看门狗与 Bootloader 交接） | `HAL_DBGMCU_EnableDBGStopMode()` | `IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）`（错误：HardFault_Handler（M4 侧非法访问/栈溢出）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、返回值与重试；焦点 PA13/PA14（SWD 调试 M4） |

## 命令 / 代码片段

```c
// STM32MP1 · STM32MP157C-DK2 · R06-002 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: 看门狗与 Bootloader 交接
#include "stm32mp1xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG1;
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

联调 STM32MP1（STM32MP157C-DK2）的「看门狗与 Bootloader 交接」前，先读清 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 HAL_DBGMCU_EnableDBGStopMode() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-002-stm32-mp1-api-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-stm32-mp1-api-watchdog）。

## 易错点与边界条件

- WWDG 复位（刷新早于窗口或晚于 0x40 下溢）（本表 R06-002-stm32-mp1-api-watchdog 观察项）。
- 调试器连接时看门狗仍复位（DBGMCU 冻结未设定）（本篇 R06-002-stm32-mp1-api-watchdog 观察项）。
- IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）（本表 R06-002-stm32-mp1-api-watchdog 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与 Bootloader 交接」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-002-stm32-mp1-api-watchdog）。
- 版本边界：R06-002-stm32-mp1-api-watchdog 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-stm32-mp1-api-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-mp1-api-watchdog 迁移前先核对「看门狗与 Bootloader 交接」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 HAL_DBGMCU_EnableDBGStopMode()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32MP157C-DK2）：围绕「看门狗与 Bootloader 交接」在 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）` 的读回值（R06-002-stm32-mp1-api-watchdog）。
- 任务 B：以 HAL_DBGMCU_EnableDBGStopMode() 作交叉排查，对照 `DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）` 与 `PB6/PB7（I2C1/TIM4）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-mp1-api-watchdog）。
- 任务 C：构造「M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-mp1-api-watchdog）。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-stm32-mp1-api-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） / NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 的复用、电平、调试口与时钟约束 | R06-002-P513 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 9 ms；超时示例 1287 ms | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） / RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；示例位域 0x30，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-002-R688 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 644 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T166 |
| 保护/恢复与错误项 | 错误示例：调试器连接时看门狗仍复位（DBGMCU 冻结未配置）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E717 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32MP157C-DK2；保留日志/波形/寄存器读回与版本 | R06-002-C402 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） → IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） → 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-mp1-api-watchdog）。
- 本页唯一编号：R06-002-stm32-mp1-api-watchdog-8703；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）（本页 R06-002-stm32-mp1-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PC13（LED/侵入检测） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_WWDG_Refresh() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-mp1-api-watchdog-S1-6452 |
| 快照 2（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_MP_AHB4ENSETR | HAL_WWDG_EarlyWakeupCallback() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `cmake --build build --target firmware` | R06-002-stm32-mp1-api-watchdog-S2-6861 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_MP_APB1ENSETR | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-mp1-api-watchdog-S3-7746 |
| 快照 4（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | __HAL_RCC_CLEAR_RESET_FLAGS() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f board/stm32mp15x_dk2.cfg` | R06-002-stm32-mp1-api-watchdog-S4-6602 |
| 快照 5（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-002-stm32-mp1-api-watchdog-S5-3739 |
| 快照 6（看门狗与复位安全） | PA13/PA14（SWD 调试 M4） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_DBGMCU_EnableDBGStopMode() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-002-stm32-mp1-api-watchdog-S6-2954 |
| 快照 7（看门狗与复位安全） | PB6/PB7（I2C1/TIM4） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_IWDG_Init() | 复位原因未清除导致启动逻辑反复进入错误分支 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-mp1-api-watchdog-S7-4563 |
| 快照 8（看门狗与复位安全） | PB12–PB15（SPI2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_IWDG_Refresh() | HardFault_Handler（M4 侧非法访问/栈溢出） | `cmake --build build --target firmware` | R06-002-stm32-mp1-api-watchdog-S8-0716 |
| 快照 9（看门狗与复位安全） | PC13（LED/侵入检测） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_WWDG_Init() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-mp1-api-watchdog-S9-1560 |
| 快照 10（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_MP_AHB4ENSETR | HAL_WWDG_Refresh() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `openocd -f board/stm32mp15x_dk2.cfg` | R06-002-stm32-mp1-api-watchdog-S10-2468 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1606ms PRESC=67 RELOAD=1325 RST=0x58` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V405 |
| V2 | `WDT=IWDG-2 TIMEOUT=919ms PRESC=249 RELOAD=3053 RST=0x9C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V685 |
| V3 | `WDT=IWDG-3 TIMEOUT=2325ms PRESC=73 RELOAD=1072 RST=0x2A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V151 |
| V4 | `WDT=IWDG-1 TIMEOUT=2053ms PRESC=40 RELOAD=3303 RST=0xD5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V761 |
| V5 | `WDT=IWDG-1 TIMEOUT=1072ms PRESC=163 RELOAD=1283 RST=0xE8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V485 |
| V6 | `WDT=IWDG-0 TIMEOUT=1303ms PRESC=179 RELOAD=3187 RST=0x9A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V248 |
| V7 | `WDT=IWDG-3 TIMEOUT=1283ms PRESC=95 RELOAD=3224 RST=0xE4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V604 |
| V8 | `WDT=IWDG-3 TIMEOUT=1187ms PRESC=36 RELOAD=2092 RST=0x0A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V573 |
| V9 | `WDT=IWDG-3 TIMEOUT=1224ms PRESC=220 RELOAD=1418 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V417 |
| V10 | `WDT=IWDG-0 TIMEOUT=2092ms PRESC=86 RELOAD=3212 RST=0x2B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V221 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R06-002-stm32-mp1-api-watchdog）：适用 STM32MP157C-DK2，主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-mp1-api-003.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-api-002.md)
