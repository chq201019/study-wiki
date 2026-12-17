---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——RTOS 中断安全 API 规则（R06-009）"
description: "STM32F1 ↔ 树莓派 5 移植/验证速查表：RTOS 中断安全 API 规则；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——RTOS 中断安全 API 规则（R06-009）

> **适用型号/版本**：STM32F1 ↔ 树莓派 5（代表：STM32F1 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-peripheral-porting-rtos

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 5（本页 R06-009-cross-peripheral-porting-rtos）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-009-cross-peripheral-porting-rtos）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4/8/16 GB LPDDR4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-009-cross-peripheral-porting-rtos）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-009-cross-peripheral-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 中断安全 API 规则（本页 R06-009-cross-peripheral-porting-rtos）
- 能力口径 A：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-009-cross-peripheral-porting-rtos）
- 能力口径 B：树莓派 5 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-009-cross-peripheral-porting-rtos）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R06-009-cross-peripheral-porting-rtos）
- 核验日期：2026-12-17（本页 R06-009-cross-peripheral-porting-rtos）
- 本页编号：R06-009-cross-peripheral-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 树莓派 5 平台**：本页比较 STM32F1 与 树莓派 5 在「RTOS 中断安全 API 规则」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-009-cross-peripheral-porting-rtos；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-009-cross-peripheral-porting-rtos）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 分别来自源/目标，逐项校验后再动手改写（本表 R06-009-cross-peripheral-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；树莓派 5：RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；电源（5V/12V 按板卡，独立供电与散热）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-009-cross-peripheral-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；TIM1_CR1；树莓派 5：实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 和 SDK 头文件为准（本篇 R06-009-cross-peripheral-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F1：HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；命令 `echo verify`；树莓派 5：cat /proc/sys/kernel/sched_rt_runtime_us；pthread_create() + pthread_setschedparam()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-009-cross-peripheral-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；树莓派 5：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力复核）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-009-cross-peripheral-porting-rtos 定位码；先按 量产签核前复核 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-009-cross-peripheral-porting-rtos）。
7. **五类主题跨平台迁移交叉复核**：除本域 RTOS 内核与并发（RTOS）外，迁移还要复核 中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watch…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-009-cross-peripheral-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；树莓派 5：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-009-cross-peripheral-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F1：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；树莓派 5：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-009-cross-peripheral-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；树莓派 5：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 实时性取决于内核抢占设置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-009-cross-peripheral-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 5 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 树莓派 5 两侧版本、实测值与遗留差异（本表 R06-009-cross-peripheral-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-009-cross-peripheral-porting-rtos；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 树莓派 5 依据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-009-cross-peripheral-porting-rtos）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | 树莓派 5：RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | STM32F1 与 树莓派 5 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（RTOS 中断安全 API 规则）。 |
| 控制器/寄存器 | STM32F1：TIM1_CR1 | 树莓派 5：内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | STM32F1 与 树莓派 5 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（RTOS 中断安全 API 规则）。 |
| API/命令 | STM32F1：xTaskCreate() / osThreadNew() | 树莓派 5：sched_setscheduler() | STM32F1 与 树莓派 5 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（RTOS 中断安全 API 规则）。 |
| 错误/日志 | STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | 树莓派 5：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | STM32F1 与 树莓派 5 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（RTOS 中断安全 API 规则）。 |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 树莓派 5：gpiodetect | STM32F1 与 树莓派 5 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（RTOS 中断安全 API 规则）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器；4/8/16 GB LPDDR4X | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 树莓派 5 对应 API，核对栈单位、内核与内存模型（RTOS 中断安全 API 规则） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 树莓派 5：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；设备树 interrupts 属性配置触发类型 | 列出中断源表并按 树莓派 5 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 树莓派 5：2.4 GHz（四核 A76）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 树莓派 5 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | 树莓派 5：Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；低功耗外设可用 GPIO 中断唤醒进程 | 对照 树莓派 5 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 树莓派 5：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（/boot/firmware/cmdline.txt）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils | 把 STM32F1 静态配置迁移到 树莓派 5 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-009 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: RTOS 中断安全 API 规则
#include "stm32f1xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

### 树莓派 5 侧片段

```bash
# R06-009 · 树莓派 5 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: RTOS 中断安全 API 规则 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
echo 'verify R06-009 rtos rpi done'
```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ 树莓派 5 的「RTOS 中断安全 API 规则」查验清单复核 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-009-cross-peripheral-porting-rtos）。 本页给出从 STM32F1 平台迁到 树莓派 5 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-cross-peripheral-porting-rtos）。

## 易错点与边界条件

- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本表 R06-009-cross-peripheral-porting-rtos 观察项）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本篇 R06-009-cross-peripheral-porting-rtos 观察项）。
- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）（本表 R06-009-cross-peripheral-porting-rtos 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-009-cross-peripheral-porting-rtos）。
- 版本边界：R06-009-cross-peripheral-porting-rtos 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-cross-peripheral-porting-rtos）。

## 从 STM32F1 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 树莓派 5 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 的目标接口差异（R06-009-cross-peripheral-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） 改写为目标侧 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-009-cross-peripheral-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() 改写为目标侧 cat /proc/sys/kernel/sched_rt_runtime_us，重写任务/队列/信号量/定时器/中断/看门狗与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 的错误恢复（R06-009-cross-peripheral-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `chrt --version` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-009-cross-peripheral-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 5 版本、实测数据与遗留差异（R06-009-cross-peripheral-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（STM32F1 ↔ 树莓派 5）：围绕「RTOS 中断安全 API 规则」在 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小测试，记录 `vcgencmd measure_temp` 的输出，并比对 `内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 的读回值（R06-009-cross-peripheral-porting-rtos）。
- 任务 B：以 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 作交叉排查，对照 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 与 `物理 7：GPIO4（1-Wire/普通 IO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-peripheral-porting-rtos）。
- 任务 C：构造「isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）」边界场景，按本篇定位步骤排查并用 `dtoverlay -l` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-peripheral-porting-rtos）。
- 验收记录：型号 STM32F1 ↔ 树莓派 5｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-009｜本篇 R06-009-cross-peripheral-porting-rtos｜核验人/日期：______。

```bash
# R06-009 复核命令单 | STM32F1 ↔ 树莓派 5 | STM32F1 ↔ 树莓派 5
# 主题: RTOS 中断安全 API 规则 | 域: RTOS 内核与并发 | 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
cat /proc/cmdline
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 的复用、电平、调试口与时钟约束 | R06-009-P848 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 17 ms；超时示例 487 ms | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；示例位域 0x26，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-009-R450 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2696 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T963 |
| 保护/恢复与错误项 | 错误示例：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E843 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | STM32F1 ↔ 树莓派 5；保留日志/波形/寄存器读回与版本 | R06-009-C155 |

- 本页核对顺序：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） → 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） → gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-peripheral-porting-rtos）。
- 本页唯一编号：R06-009-cross-peripheral-porting-rtos-5517；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）（本页 R06-009-cross-peripheral-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 物理 7：GPIO4（1-Wire/普通 IO） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /sys/power/state` | R06-009-cross-peripheral-porting-rtos-S1-5511 |
| 快照 2（RTOS 内核与并发） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `chrt --version` | R06-009-cross-peripheral-porting-rtos-S2-8064 |
| 快照 3（RTOS 内核与并发） | 物理 11/13：GPIO17/GPIO27 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `taskset --version` | R06-009-cross-peripheral-porting-rtos-S3-9624 |
| 快照 4（RTOS 内核与并发） | 物理 12：GPIO18（PWM0/时钟） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `vcgencmd measure_clock arm` | R06-009-cross-peripheral-porting-rtos-S4-3225 |
| 快照 5（RTOS 内核与并发） | 物理 15：GPIO22 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect --version` | R06-009-cross-peripheral-porting-rtos-S5-7356 |
| 快照 6（RTOS 内核与并发） | 物理 16：GPIO23 | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `gpiodetect` | R06-009-cross-peripheral-porting-rtos-S6-9343 |
| 快照 7（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpioinfo` | R06-009-cross-peripheral-porting-rtos-S7-8647 |
| 快照 8（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpioget -c gpiochip0 17` | R06-009-cross-peripheral-porting-rtos-S8-6550 |
| 快照 9（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiomon -c gpiochip0 17` | R06-009-cross-peripheral-porting-rtos-S9-6722 |
| 快照 10（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `pinctrl get 12` | R06-009-cross-peripheral-porting-rtos-S10-6642 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-473 PRIO=12 STACK=3728 QUEUE=24 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V264 |
| V2 | `TASK=ctrl-551 PRIO=13 STACK=2852 QUEUE=19 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V319 |
| V3 | `TASK=ctrl-592 PRIO=13 STACK=3953 QUEUE=14 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V214 |
| V4 | `TASK=ctrl-812 PRIO=18 STACK=1172 QUEUE=24 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V701 |
| V5 | `TASK=ctrl-477 PRIO=13 STACK=4062 QUEUE=27 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V441 |
| V6 | `TASK=ctrl-232 PRIO=3 STACK=2693 QUEUE=20 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V597 |
| V7 | `TASK=ctrl-302 PRIO=6 STACK=3124 QUEUE=29 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V335 |
| V8 | `TASK=ctrl-485 PRIO=9 STACK=1135 QUEUE=23 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V113 |
| V9 | `TASK=ctrl-748 PRIO=8 STACK=2681 QUEUE=24 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V754 |
| V10 | `TASK=ctrl-727 PRIO=2 STACK=2252 QUEUE=27 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V812 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档

- 口径说明（R06-009-cross-peripheral-porting-rtos）：适用 STM32F1 ↔ 树莓派 5，主题「RTOS 中断安全 API 规则」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-peripheral-porting-001.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-porting-009.md)
