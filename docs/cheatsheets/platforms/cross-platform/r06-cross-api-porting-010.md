---
title: "跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——抢占式调度与时间片（R06-010）"
description: "STM32G4 ↔ nRF52 移植/验证速查表：抢占式调度与时间片；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ nRF52 (nRF52840-DK) / R06 跨平台"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——抢占式调度与时间片（R06-010）

> **适用型号/版本**：STM32G4 ↔ nRF52（代表：STM32G4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-cross-api-porting-scheduling

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF52（本页 R06-010-cross-api-porting-scheduling）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-010-cross-api-porting-scheduling）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-010-cross-api-porting-scheduling）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-010-cross-api-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：抢占式调度与时间片（本页 R06-010-cross-api-porting-scheduling）
- 能力口径 A：STM32G4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-010-cross-api-porting-scheduling）
- 能力口径 B：nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-010-cross-api-porting-scheduling）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R06-010-cross-api-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-010-cross-api-porting-scheduling）
- 本页编号：R06-010-cross-api-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 nRF52 平台**：本页比较 STM32G4 与 nRF52 在「抢占式调度与时间片」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-010-cross-api-porting-scheduling；源 SDK/RTOS 基线 STM32CubeG4 v1.6.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 nRF52840 Product Specification v1.11；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-010-cross-api-porting-scheduling）。
2. **源/目标能力口径总览**：STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 分别来自源/目标，逐项校验后再动手改写（本表 R06-010-cross-api-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32G4：SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList）；nRF52：普通 GPIO 线程心跳/切换测试点（DK 排针）；RTT 日志（Zephyr console/RTT，thread analyzer 输出）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-010-cross-api-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32G4：ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；RCC_AHB1ENR；nRF52：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准（本篇 R06-010-cross-api-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32G4：vTaskList()；eTaskGetState()；命令 `echo verify`；nRF52：k_timer_start() / k_timer_status_sync()；k_work_submit()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-010-cross-api-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32G4：M3/M4/M7 可用 DWT/SWO；nRF52：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-010-cross-api-porting-scheduling 定位码；先按 评审与测试时重点看 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-010-cross-api-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32G4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-010-cross-api-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32G4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；nRF52：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-010-cross-api-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32G4：栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）；HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；nRF52：低功耗节拍/Tickless 设置与定时唤醒未测试导致休眠过长或过短；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-010-cross-api-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：实时控制任务使用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；nRF52：实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF52840 Product Specification v1.11 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-010-cross-api-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF52 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32G4 与 nRF52 两侧版本、实测值与遗留差异（本篇 R06-010-cross-api-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-010-cross-api-porting-scheduling；源侧 STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-010-cross-api-porting-scheduling）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | nRF52：普通 GPIO 线程心跳/切换测试点（DK 排针） | STM32G4 与 nRF52 的差异：M3/M4/M7 可用 DWT/SWO；nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（抢占式调度与时间片）。 |
| 控制器/寄存器 | STM32G4：RCC_AHB1ENR | nRF52：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | STM32G4 与 nRF52 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（抢占式调度与时间片）。 |
| API/命令 | STM32G4：vTaskPrioritySet() | nRF52：k_sched_lock() / k_sched_unlock() | STM32G4 与 nRF52 的差异：STM32G4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；单核场景重点关注高优先级线程与低功耗 idle；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（抢占式调度与时间片）。 |
| 错误/日志 | STM32G4：HardFault_Handler（FPU 上下文/非法访问/栈溢出） | nRF52：协作线程忙等阻塞所有低优先级线程 | STM32G4 与 nRF52 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（抢占式调度与时间片）。 |
| 验证/回归 | STM32G4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF52：west flash --runner nrfjprog | STM32G4 与 nRF52 的差异：M3/M4/M7 可用 DWT/SWO；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（抢占式调度与时间片）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32G4 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 STM32G4 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（抢占式调度与时间片） |
| 中断优先级 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 STM32G4 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-010 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 抢占式调度与时间片
#include "stm32g4xx_hal.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_start(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-010
// 主题: 抢占式调度与时间片
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }
}
void r06_sched_init(void) {
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}
```

## 使用与核验建议

本篇面向 STM32G4 ↔ nRF52（STM32G4 ↔ nRF52）的「抢占式调度与时间片」场景，先锁定焦点接口 P0.11（按钮/普通 IO 常用） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-010-cross-api-porting-scheduling）。 本页给出从 STM32G4 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-010-cross-api-porting-scheduling）。

## 易错点与边界条件

- 低功耗节拍/Tickless 设置与定时唤醒未复验导致休眠过长或过短（本表 R06-010-cross-api-porting-scheduling 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本篇 R06-010-cross-api-porting-scheduling 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本篇 R06-010-cross-api-porting-scheduling 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.11（按钮/普通 IO 常用） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-010-cross-api-porting-scheduling）。
- 版本边界：R06-010-cross-api-porting-scheduling 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-cross-api-porting-scheduling）。

## 从 STM32G4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 nRF52 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P0.11（按钮/普通 IO 常用） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 的目标接口差异（R06-010-cross-api-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） 改写为目标侧 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-010-cross-api-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskList() 改写为目标侧 k_timer_start() / k_timer_status_sync()，重写任务/队列/信号量/定时器/中断/看门狗与 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 的错误恢复（R06-010-cross-api-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-010-cross-api-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF52 版本、实测数据与遗留差异（R06-010-cross-api-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（STM32G4 ↔ nRF52）：围绕「抢占式调度与时间片」在 P0.11（按钮/普通 IO 常用） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并复核 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 的读回值（R06-010-cross-api-porting-scheduling）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 作交叉核对，对照 `TIMER/RTC 超时与 tick 源` 与 `P0.05–P0.08（GPIOTE/普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-cross-api-porting-scheduling）。
- 任务 C：构造「k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图（R06-010-cross-api-porting-scheduling）。
- 验收记录：型号 STM32G4 ↔ nRF52｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-010｜本表 R06-010-cross-api-porting-scheduling｜核验人/日期：______。

```bash
# R06-010 复核命令单 | STM32G4 ↔ nRF52 | STM32G4 ↔ nRF52
# 主题: 抢占式调度与时间片 | 域: 调度与实时性 | 焦点: P0.11（按钮/普通 IO 常用）
west --version
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RTT 日志（Zephyr console/RTT，thread analyzer 输出）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / 普通 GPIO 线程心跳/切换测试点（DK 排针） 的复用、电平、调试口与时钟约束 | R06-010-P485 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 2 ms；超时示例 116 ms | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / TIMER/RTC 超时与 tick 源；示例位域 0x32，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R06-010-R737 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2933 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T706 |
| 保护/恢复与错误项 | 错误示例：线程优先级设置非法触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E242 |
| 复核命令与证据 | `west build -t menuconfig` | STM32G4 ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-010-C938 |

- 本页核对顺序：RTT 日志（Zephyr console/RTT，thread analyzer 输出） → CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） → 线程优先级设置非法触发断言 → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-cross-api-porting-scheduling）。
- 本页唯一编号：R06-010-cross-api-porting-scheduling-1548；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 线程心跳/切换测试点（DK 排针）（本页 R06-010-cross-api-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P0.11（按钮/普通 IO 常用） | TIMER/RTC 超时与 tick 源 | k_thread_runtime_stats_get() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t menuconfig` | R06-010-cross-api-porting-scheduling-S1-7735 |
| 快照 2（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_timer_start() / k_timer_status_sync() | 协作线程忙等阻塞所有低优先级线程 | `west flash --runner nrfjprog` | R06-010-cross-api-porting-scheduling-S2-3562 |
| 快照 3（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_work_submit() | 线程优先级设置非法触发断言 | `nrfjprog --ids` | R06-010-cross-api-porting-scheduling-S3-7954 |
| 快照 4（调度与实时性） | SWD 调试（J-Link） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_sched_lock() / k_sched_unlock() | 抢占线程栈不足导致内核栈检查失败 | `nrfjprog --recover` | R06-010-cross-api-porting-scheduling-S4-4234 |
| 快照 5（调度与实时性） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west --version` | R06-010-cross-api-porting-scheduling-S5-4369 |
| 快照 6（调度与实时性） | P0.02（AIN0，SAADC 输入） | TIMER/RTC 超时与 tick 源 | k_sleep() / k_msleep() / k_usleep() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -b nrf52840dk/nrf52840 -p` | R06-010-cross-api-porting-scheduling-S6-0784 |
| 快照 7（调度与实时性） | P0.05–P0.08（GPIOTE/普通 IO） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_priority_set() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-010-cross-api-porting-scheduling-S7-9436 |
| 快照 8（调度与实时性） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_abort() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-010-cross-api-porting-scheduling-S8-2965 |
| 快照 9（调度与实时性） | P0.11（按钮/普通 IO 常用） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_stack_space_get() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --ids` | R06-010-cross-api-porting-scheduling-S9-6218 |
| 快照 10（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_runtime_stats_get() | 线程优先级设置非法触发断言 | `nrfjprog --recover` | R06-010-cross-api-porting-scheduling-S10-6276 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=42ms JITTER=148us LOAD=21% SWITCH=12us DL=0xFC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V626 |
| V2 | `PERIOD=48ms JITTER=67us LOAD=46% SWITCH=2us DL=0x14` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V857 |
| V3 | `PERIOD=17ms JITTER=132us LOAD=6% SWITCH=26us DL=0xDB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V590 |
| V4 | `PERIOD=32ms JITTER=72us LOAD=90% SWITCH=11us DL=0x21` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V639 |
| V5 | `PERIOD=22ms JITTER=6us LOAD=45% SWITCH=27us DL=0x4B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V665 |
| V6 | `PERIOD=6ms JITTER=111us LOAD=61% SWITCH=10us DL=0xCC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V556 |
| V7 | `PERIOD=11ms JITTER=7us LOAD=74% SWITCH=23us DL=0x5D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V164 |
| V8 | `PERIOD=7ms JITTER=20us LOAD=87% SWITCH=15us DL=0x48` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V754 |
| V9 | `PERIOD=20ms JITTER=43us LOAD=19% SWITCH=9us DL=0x12` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V380 |
| V10 | `PERIOD=43ms JITTER=35us LOAD=43% SWITCH=24us DL=0x6A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V338 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-010-cross-api-porting-scheduling）：适用 STM32G4 ↔ nRF52，主题「抢占式调度与时间片」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-cross-api-porting-011.md)
- [上一轮同类速查表 R05](./r05-cross-api-porting-010.md)
