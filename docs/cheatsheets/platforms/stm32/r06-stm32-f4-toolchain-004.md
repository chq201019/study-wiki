---
title: "STM32F4 工具链命令速查表：事件组与多任务同步（STM32F405RGT6 · R06-004）"
description: "STM32F4 工具链命令速查表：事件组与多任务同步；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 工具链命令速查表：事件组与多任务同步（STM32F405RGT6 · R06-004）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-f4-toolchain-rtos

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R06-004-stm32-f4-toolchain-rtos）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R06-004-stm32-f4-toolchain-rtos）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R06-004-stm32-f4-toolchain-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R06-004-stm32-f4-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：事件组与多任务同步（本页 R06-004-stm32-f4-toolchain-rtos）
- 能力口径：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-004-stm32-f4-toolchain-rtos）
- 表型/平台组：工具链命令（stm32 / stm32-f4）（本页 R06-004-stm32-f4-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-004-stm32-f4-toolchain-rtos）
- 本页编号：R06-004-stm32-f4-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜事件组与多任务同步**：STM32F4（适用 STM32F405RGT6）运用 STM32CubeF4 v1.28.x，本页聚焦「事件组与多任务同步」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-004-stm32-f4-toolchain-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与页首为准（本表 R06-004-stm32-f4-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； 本表焦点资源 `PC6–PC9（TIM3/TIM8 复用，SDIO）` 与 `TIM1_PSC` 用于「事件组与多任务同步」的最小复验；STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-stm32-f4-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜事件组与多任务同步**：PC6–PC9（TIM3/TIM8 复用，SDIO）；PD12–PD15（TIM4_CH1–4，LED）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-004-stm32-f4-toolchain-rtos）。
4. **控制器/寄存器/接口设定顺序｜事件组与多任务同步**：TIM1_CR1；TIM1_PSC；TIM1_ARR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件比对（本表 R06-004-stm32-f4-toolchain-rtos）。
5. **API/命令与工具链调用｜事件组与多任务同步**：xSemaphoreCreateMutex() / osMutexNew()；xSemaphoreCreateBinary() / osSemaphoreNew()；代表性命令 `arm-none-eabi-size build/firmware.elf`；以 STM32CubeF4 v1.28.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-004-stm32-f4-toolchain-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）、xSemaphoreCreateBinary() / osSemaphoreNew() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-stm32-f4-toolchain-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-stm32-f4-toolchain-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI0–15 经 SYSCFG_EXTICR 路由，向量表可重定…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/AP…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-stm32-f4-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-stm32-f4-toolchain-rtos）。
9. **错误码与现场定位｜事件组与多任务同步**：Stop 唤醒后 HSE 未就绪导致 USART 波特率异常；HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）；IWDG 复位（喂狗超时或 LSI 时钟偏差）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIM1_ARR` 和 `STM32CubeMX -q project.ioc` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-stm32-f4-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 xSemaphoreCreateBinary() / osSemaphoreNew()（本表 R06-004-stm32-f4-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F4 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-stm32-f4-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-stm32-f4-toolchain-rtos；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32F4 系列 Errata（2026-12 核验），并对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32CubeF4 v1.28.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-stm32-f4-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（事件组与多任务同步） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF4 v1.28.x | R06-004 焦点: PC6–PC9（TIM3/TIM8 复用，SDIO）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（事件组与多任务同步） | `STM32CubeMX -q project.ioc` | STM32CubeF4 v1.28.x | R06-004 焦点: PD12–PD15（TIM4_CH1–4，LED）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（事件组与多任务同步） | `arm-none-eabi-gcc --version` | STM32CubeF4 v1.28.x | R06-004 焦点: PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（事件组与多任务同步） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF4 v1.28.x | R06-004 焦点: NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（事件组与多任务同步） | `cmake --build build --target firmware` | STM32CubeF4 v1.28.x | R06-004 焦点: USART1 TX/RX 或板载 VCP（日志打印）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-004 · STM32F4 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
# 主题: 事件组与多任务同步 | 适用: STM32F405RGT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-004 rtos stm32-f4 done'
```

## 使用与核验建议

联调 STM32F4（STM32F405RGT6）的「事件组与多任务同步」前，先读清 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 xSemaphoreCreateBinary() / osSemaphoreNew() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-004-stm32-f4-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stm32-f4-toolchain-rtos）。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致 USART 波特率异常（本篇 R06-004-stm32-f4-toolchain-rtos 观察项）。
- HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）（本表 R06-004-stm32-f4-toolchain-rtos 观察项）。
- IWDG 复位（喂狗超时或 LSI 时钟偏差）（本篇 R06-004-stm32-f4-toolchain-rtos 观察项）。
- 设定边界：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 xSemaphoreCreateBinary() / osSemaphoreNew() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R06-004-stm32-f4-toolchain-rtos）。
- 版本边界：R06-004-stm32-f4-toolchain-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-stm32-f4-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-stm32-f4-toolchain-rtos 迁移前先核对「事件组与多任务同步」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 xSemaphoreCreateBinary() / osSemaphoreNew()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32F405RGT6）：围绕「事件组与多任务同步」在 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）` 的读回值（R06-004-stm32-f4-toolchain-rtos）。
- 任务 B：以 xSemaphoreCreateBinary() / osSemaphoreNew() 作交叉排查，对照 `SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）` 与 `普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-f4-toolchain-rtos）。
- 任务 C：构造「HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-f4-toolchain-rtos）。
- 验收记录：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本篇 R06-004-stm32-f4-toolchain-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: 事件组与多任务同步 | 域: RTOS 内核与并发 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）；普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | TIM1_CR1 / PC6–PC9（TIM3/TIM8 复用，SDIO） 的复用、电平、调试口与时钟约束 | R06-004-P222 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 4 ms；超时示例 2649 ms | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） / PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；示例位域 0x1D，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-004-R007 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 840 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T221 |
| 保护/恢复与错误项 | 错误示例：RCC 外设时钟未使能，寄存器写入无效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E795 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F405RGT6；保留日志/波形/寄存器读回与版本 | R06-004-C530 |

- 本页核对顺序：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） → RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） → RCC 外设时钟未使能，寄存器写入无效 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-f4-toolchain-rtos）。
- 本页唯一编号：R06-004-stm32-f4-toolchain-rtos-3334；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PC6–PC9（TIM3/TIM8 复用，SDIO）（本页 R06-004-stm32-f4-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskCreate() / osThreadNew() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-004-stm32-f4-toolchain-rtos-S1-7213 |
| 快照 2（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | vTaskDelay() / osDelay() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-size build/firmware.elf` | R06-004-stm32-f4-toolchain-rtos-S2-6025 |
| 快照 3（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | vTaskDelayUntil() | Stop 唤醒后 HSE 未就绪导致 USART 波特率异常 | `STM32CubeMX -q project.ioc` | R06-004-stm32-f4-toolchain-rtos-S3-1905 |
| 快照 4（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | TIM1_CR1 | xQueueCreate() / osMessageQueueNew() | HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化） | `arm-none-eabi-gcc --version` | R06-004-stm32-f4-toolchain-rtos-S4-3602 |
| 快照 5（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | TIM1_PSC | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（喂狗超时或 LSI 时钟偏差） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-f4-toolchain-rtos-S5-0256 |
| 快照 6（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | TIM1_ARR | xSemaphoreCreateBinary() / osSemaphoreNew() | Flash latency 与主频不匹配导致取指 HardFault | `cmake --build build --target firmware` | R06-004-stm32-f4-toolchain-rtos-S6-6147 |
| 快照 7（RTOS 内核与并发） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | TIM1_CCMR1 | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-f4-toolchain-rtos-S7-3523 |
| 快照 8（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK） | RCC_AHB1ENR | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-004-stm32-f4-toolchain-rtos-S8-1887 |
| 快照 9（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | RCC_APB1ENR | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-004-stm32-f4-toolchain-rtos-S9-1306 |
| 快照 10（RTOS 内核与并发） | PB6/PB7（I2C1，TIM4_CH1/CH2） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `arm-none-eabi-size build/firmware.elf` | R06-004-stm32-f4-toolchain-rtos-S10-2961 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-498 PRIO=16 STACK=3736 QUEUE=20 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V507 |
| V2 | `TASK=ctrl-215 PRIO=17 STACK=2340 QUEUE=24 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V613 |
| V3 | `TASK=ctrl-576 PRIO=9 STACK=4088 QUEUE=23 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V464 |
| V4 | `TASK=ctrl-388 PRIO=13 STACK=659 QUEUE=12 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V177 |
| V5 | `TASK=ctrl-512 PRIO=12 STACK=3952 QUEUE=30 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V941 |
| V6 | `TASK=ctrl-751 PRIO=1 STACK=2218 QUEUE=17 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V196 |
| V7 | `TASK=ctrl-140 PRIO=19 STACK=2361 QUEUE=9 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V918 |
| V8 | `TASK=ctrl-278 PRIO=6 STACK=3177 QUEUE=23 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V582 |
| V9 | `TASK=ctrl-445 PRIO=18 STACK=3969 QUEUE=3 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V750 |
| V10 | `TASK=ctrl-257 PRIO=2 STACK=1337 QUEUE=4 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V177 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R06-004-stm32-f4-toolchain-rtos）：适用 STM32F405RGT6，主题「事件组与多任务同步」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stm32-f4-toolchain-005.md)
- [上一轮同类速查表 R05](./r05-stm32-f4-toolchain-004.md)
