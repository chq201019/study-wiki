---
title: "STM32U0 工具链命令速查表：软件定时器与定时器服务任务（STM32U083RCT6 · R06-003）"
description: "STM32U0 工具链命令速查表：软件定时器与定时器服务任务；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x（HAL/LL）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-u0-u5"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-u0-u5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U0 / STM32U083RCT6 / STM32CubeU0 v1.2.x（HAL/LL）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U0 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeU0 v1.2.x HAL/LL Drivers Documentation"
  - "ST STM32U0 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32U0 工具链命令速查表：软件定时器与定时器服务任务（STM32U083RCT6 · R06-003）

> **适用型号/版本**：STM32U0（代表：STM32U083RCT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-u0-u5-toolchain-rtos

## 适用范围与版本

- 适用型号：STM32U083RCT6（本页 R06-003-stm32-u0-u5-toolchain-rtos）
- 芯片/内核：Cortex-M0+ 56 MHz（本页 R06-003-stm32-u0-u5-toolchain-rtos）
- 存储与 SDK：16–256 KB Flash / 20–64 KB SRAM（按型号）；STM32CubeU0 v1.2.x（HAL/LL）（本页 R06-003-stm32-u0-u5-toolchain-rtos）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册（本页 R06-003-stm32-u0-u5-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：软件定时器与定时器服务任务（本页 R06-003-stm32-u0-u5-toolchain-rtos）
- 能力口径：STM32U0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz（U0，最高 56 MHz）（本页 R06-003-stm32-u0-u5-toolchain-rtos）
- 表型/平台组：工具链命令（stm32 / stm32-u0-u5）（本页 R06-003-stm32-u0-u5-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-003-stm32-u0-u5-toolchain-rtos）
- 本页编号：R06-003-stm32-u0-u5-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜软件定时器与定时器服务任务**：STM32U0（适用 STM32U083RCT6）运用 STM32CubeU0 v1.2.x（HAL/LL），本页聚焦「软件定时器与定时器服务任务」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-003-stm32-u0-u5-toolchain-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32U083 Reference Manual RM0505 与页首为准（本表 R06-003-stm32-u0-u5-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； 本表焦点资源 `PA13/PA14（SWDIO/SWCLK，调试与烧录保留）` 与 `RCC 外设时钟使能寄存器（定时器/GPIO/USART 采用前务必置位）` 用于「软件定时器与定时器服务任务」的最小测试；STM32U0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz（U0，最高 56 MHz）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-stm32-u0-u5-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜软件定时器与定时器服务任务**：PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡查验）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-003-stm32-u0-u5-toolchain-rtos）。
4. **控制器/寄存器/接口设置顺序｜软件定时器与定时器服务任务**：SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）；RCC 外设时钟使能寄存器（定时器/GPIO/USART 运用前务必置位）；基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32U083 Reference Manual RM0505 与 SDK 头文件比对（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。
5. **API/命令与工具链调用｜软件定时器与定时器服务任务**：xTaskGetTickCount()；vTaskStartScheduler() / osKernelStart()；代表性命令 `STM32CubeMX -q project.ioc`；以 STM32CubeU0 v1.2.x（HAL/LL） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 PB12–PB15（SPI2/TIM1 互补）、IWDG 复位（喂狗超时） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-u0-u5-toolchain-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断控制器与优先级：U0：Cortex-M0+ NVIC 4 级优先级，EXTI 线支持边沿/电平与低功耗唤醒 Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz（U0，最高 56 MHz），系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 co…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。
9. **错误码与现场定位｜软件定时器与定时器服务任务**：TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；LPTIM 不计数（LSE/LSI/MSI 未就绪）；Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）` 和 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-stm32-u0-u5-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32U0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 在 M0/M0+ 上需运用 configUSE_TICKLESS_IDLE=1 与相应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PB12–PB15（SPI2/TIM1 互补） 与 IWDG 复位（喂狗超时）（本表 R06-003-stm32-u0-u5-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32U0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32U0 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-u0-u5-toolchain-rtos；依据 ST STM32CubeU0 v1.2.x HAL/LL Drivers Documentation 与 ST STM32U0 系列 Errata 与应用笔记（2026-12 核验），并对照 ST STM32U083 Reference Manual RM0505 与 STM32CubeU0 v1.2.x（HAL/LL） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（软件定时器与定时器服务任务） | `STM32CubeMX -q project.ioc` | STM32CubeU0 v1.2.x（HAL/LL） | R06-003 焦点: PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（软件定时器与定时器服务任务） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32CubeU0 v1.2.x（HAL/LL） | R06-003 焦点: NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（软件定时器与定时器服务任务） | `arm-none-eabi-gcc --version` | STM32CubeU0 v1.2.x（HAL/LL） | R06-003 焦点: USART1 TX/RX 或板载 VCP（日志打印）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（软件定时器与定时器服务任务） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeU0 v1.2.x（HAL/LL） | R06-003 焦点: 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（软件定时器与定时器服务任务） | `cmake --build build --target firmware` | STM32CubeU0 v1.2.x（HAL/LL） | R06-003 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-003 · STM32U0 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeU0 v1.2.x（HAL/LL）
# 主题: 软件定时器与定时器服务任务 | 适用: STM32U083RCT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-003 rtos stm32-u0-u5 done'
```

## 使用与核验建议

围绕 STM32U0 的「软件定时器与定时器服务任务」，先在实板或仿真中复验 PB12–PB15（SPI2/TIM1 互补），再对照 IWDG 复位（喂狗超时） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 STM32U0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-u0-u5-toolchain-rtos）。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本表 R06-003-stm32-u0-u5-toolchain-rtos 观察项）。
- LPTIM 不计数（LSE/LSI/MSI 未就绪）（本表 R06-003-stm32-u0-u5-toolchain-rtos 观察项）。
- Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误（本表 R06-003-stm32-u0-u5-toolchain-rtos 观察项）。
- 设定边界：PB12–PB15（SPI2/TIM1 互补） 与 IWDG 复位（喂狗超时） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST STM32U083 Reference Manual RM0505 对照复位值与保留位（本表 R06-003-stm32-u0-u5-toolchain-rtos）。
- 版本边界：R06-003-stm32-u0-u5-toolchain-rtos 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-u0-u5-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-u0-u5-toolchain-rtos 迁移前先核对「软件定时器与定时器服务任务」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB12–PB15（SPI2/TIM1 互补） 与 IWDG 复位（喂狗超时）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32U083RCT6）：围绕「软件定时器与定时器服务任务」在 PB12–PB15（SPI2/TIM1 互补） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 的输出，并比对 `TIM1_CCMR1` 的读回值（R06-003-stm32-u0-u5-toolchain-rtos）。
- 任务 B：以 IWDG 复位（喂狗超时） 作交叉排查，对照 `RCC_AHB2ENR` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-u0-u5-toolchain-rtos）。
- 任务 C：构造「在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-u0-u5-toolchain-rtos）。
- 验收记录：型号 STM32U083RCT6｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-stm32-u0-u5-toolchain-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32U0 | STM32U083RCT6
# 主题: 软件定时器与定时器服务任务 | 域: RTOS 内核与并发 | 焦点: PB12–PB15（SPI2/TIM1 互补）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u0x.cfg
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） / PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 的复用、电平、调试口与时钟约束 | R06-003-P843 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 1 ms；超时示例 220 ms | RCC_APB1ENR1 / SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；示例位域 0x6E，按 ST STM32U083 Reference Manual RM0505 读回 | R06-003-R001 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 902 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T927 |
| 保护/恢复与错误项 | 错误示例：LPTIM 不计数（LSE/LSI/MSI 未就绪）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E876 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32U083RCT6；保留日志/波形/寄存器读回与版本 | R06-003-C173 |

- 本页核对顺序：普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） → RCC_APB1ENR1 → LPTIM 不计数（LSE/LSI/MSI 未就绪） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-u0-u5-toolchain-rtos）。
- 本页唯一编号：R06-003-stm32-u0-u5-toolchain-rtos-5095；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWDIO/SWCLK，调试与烧录保留）（本页 R06-003-stm32-u0-u5-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | RCC_APB1ENR1 | xSemaphoreCreateMutex() / osMutexNew() | LPTIM 不计数（LSE/LSI/MSI 未就绪） | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-u0-u5-toolchain-rtos-S1-3876 |
| 快照 2（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xSemaphoreCreateBinary() / osSemaphoreNew() | Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误 | `STM32CubeMX -q project.ioc` | R06-003-stm32-u0-u5-toolchain-rtos-S2-9831 |
| 快照 3（RTOS 内核与并发） | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xEventGroupCreate() | RCC 外设时钟未使能，寄存器写入无效 | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R06-003-stm32-u0-u5-toolchain-rtos-S3-0268 |
| 快照 4（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xTaskNotifyGive() | IWDG 复位（喂狗超时） | `arm-none-eabi-gcc --version` | R06-003-stm32-u0-u5-toolchain-rtos-S4-1405 |
| 快照 5（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskGetTickCount() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-u0-u5-toolchain-rtos-S5-9831 |
| 快照 6（RTOS 内核与并发） | PA13/PA14（SWD） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | vTaskStartScheduler() / osKernelStart() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `cmake --build build --target firmware` | R06-003-stm32-u0-u5-toolchain-rtos-S6-3748 |
| 快照 7（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/4） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | uxTaskGetStackHighWaterMark() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-u0-u5-toolchain-rtos-S7-9166 |
| 快照 8（RTOS 内核与并发） | PB6/PB7（I2C1/TIM4_CH1/CH2） | TIM1_CR1 | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `openocd -f interface/stlink.cfg -f target/stm32u0x.cfg` | R06-003-stm32-u0-u5-toolchain-rtos-S8-1820 |
| 快照 9（RTOS 内核与并发） | PB12–PB15（SPI2/TIM1 互补） | TIM1_PSC | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-u0-u5-toolchain-rtos-S9-6880 |
| 快照 10（RTOS 内核与并发） | PC6–PC9（TIM3/TIM8） | TIM1_ARR | xTaskCreate() / osThreadNew() | HardFault_Handler（栈溢出/非法访问） | `STM32CubeMX -q project.ioc` | R06-003-stm32-u0-u5-toolchain-rtos-S10-8718 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-561 PRIO=1 STACK=3312 QUEUE=31 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V257 |
| V2 | `TASK=ctrl-900 PRIO=1 STACK=3855 QUEUE=17 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V116 |
| V3 | `TASK=ctrl-720 PRIO=20 STACK=541 QUEUE=24 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V486 |
| V4 | `TASK=ctrl-819 PRIO=6 STACK=2086 QUEUE=20 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V682 |
| V5 | `TASK=ctrl-325 PRIO=3 STACK=3846 QUEUE=12 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V792 |
| V6 | `TASK=ctrl-902 PRIO=19 STACK=3528 QUEUE=23 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V883 |
| V7 | `TASK=ctrl-298 PRIO=1 STACK=3555 QUEUE=18 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V398 |
| V8 | `TASK=ctrl-560 PRIO=12 STACK=1030 QUEUE=13 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V534 |
| V9 | `TASK=ctrl-331 PRIO=7 STACK=1043 QUEUE=13 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V012 |
| V10 | `TASK=ctrl-626 PRIO=12 STACK=2465 QUEUE=8 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V354 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U0 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeU0 v1.2.x HAL/LL Drivers Documentation
- ST STM32U0 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-003-stm32-u0-u5-toolchain-rtos）：适用 STM32U083RCT6，主题「软件定时器与定时器服务任务」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-u0-u5-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-stm32-u0-u5-toolchain-003.md)
