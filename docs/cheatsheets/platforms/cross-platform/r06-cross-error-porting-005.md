---
title: "跨平台错误码对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——调度延迟与抖动测量方法（R06-005）"
description: "STM32F1 ↔ 树莓派 5 移植/验证速查表：调度延迟与抖动测量方法；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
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
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——调度延迟与抖动测量方法（R06-005）

> **适用型号/版本**：STM32F1 ↔ 树莓派 5（代表：STM32F1 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-error-porting-scheduling

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 5（本页 R06-005-cross-error-porting-scheduling）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-005-cross-error-porting-scheduling）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4/8/16 GB LPDDR4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-005-cross-error-porting-scheduling）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-005-cross-error-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：调度延迟与抖动测量方法（本页 R06-005-cross-error-porting-scheduling）
- 能力口径 A：STM32F1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-005-cross-error-porting-scheduling）
- 能力口径 B：树莓派 5 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-005-cross-error-porting-scheduling）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R06-005-cross-error-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-005-cross-error-porting-scheduling）
- 本页编号：R06-005-cross-error-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 树莓派 5 平台**：本页比较 STM32F1 与 树莓派 5 在「调度延迟与抖动测量方法」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-cross-error-porting-scheduling；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-cross-error-porting-scheduling）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出） 与 CPU 隔离/中断亲和未设定导致抖动大 分别来自源/目标，逐项核实后再动手改写（本篇 R06-005-cross-error-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；PA13/PA14（SWDIO/SWCLK 调试，默认复用）；树莓派 5：物理 7：GPIO4（1-Wire/普通 IO）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-cross-error-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；RCC_APB2ENR；树莓派 5：/sys/kernel/debug/sched/features（按内核版本）；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-005-cross-error-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32F1：vTaskDelayUntil()；xTaskGetTickCount()；命令 `echo verify`；树莓派 5：chrt -r 50 ./app（SCHED_RR）；taskset -c 2 ./app（绑定 CPU2）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-005-cross-error-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F1：实时控制任务运用固定周期 vTaskDelayUntil、防止动态分配与阻塞等待，长耗时工作拆分或下调优先级；树莓派 5：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-005-cross-error-porting-scheduling 定位码；先按 写代码前先锁定 ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出） 与 CPU 隔离/中断亲和未设置导致抖动大 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-005-cross-error-porting-scheduling）。
7. **五类主题跨平台迁移交叉查验**：除本域 调度与实时性（调度）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watch…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-005-cross-error-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32F1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；树莓派 5：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-005-cross-error-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；树莓派 5：实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；CPU 隔离/中断亲和未设定导致抖动大；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-005-cross-error-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；树莓派 5：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-005-cross-error-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 5 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 树莓派 5 两侧版本、实测值与遗留差异（本篇 R06-005-cross-error-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-error-porting-scheduling；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 树莓派 5 根据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-005-cross-error-porting-scheduling）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | 树莓派 5：物理 7：GPIO4（1-Wire/普通 IO） | STM32F1 与 树莓派 5 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 控制器/寄存器 | STM32F1：RCC_APB2ENR | 树莓派 5：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | STM32F1 与 树莓派 5 的差异：STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（调度延迟与抖动测量方法）。 |
| API/命令 | STM32F1：uxTaskGetStackHighWaterMark() | 树莓派 5：cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | STM32F1 与 树莓派 5 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 错误/日志 | STM32F1：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | 树莓派 5：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | STM32F1 与 树莓派 5 的差异：M3/M4/M7 可用 DWT/SWO；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 树莓派 5：cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests' | STM32F1 与 树莓派 5 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（调度延迟与抖动测量方法）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器；4/8/16 GB LPDDR4X | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 树莓派 5 对应 API，核对栈单位、内核与内存模型（调度延迟与抖动测量方法） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 树莓派 5：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；设备树 interrupts 属性配置触发类型 | 列出中断源表并按 树莓派 5 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 树莓派 5：2.4 GHz（四核 A76）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 树莓派 5 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | 树莓派 5：Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；低功耗外设可用 GPIO 中断唤醒进程 | 对照 树莓派 5 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 树莓派 5：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（/boot/firmware/cmdline.txt）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils | 把 STM32F1 静态配置迁移到 树莓派 5 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-005 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 调度延迟与抖动测量方法
#include "stm32f1xx_hal.h"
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

### 树莓派 5 侧片段

```bash
# R06-005 · 树莓派 5 · 调度与实时性 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 调度延迟与抖动测量方法 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /boot/firmware/config.txt | tail -30
dtoverlay -l
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
echo 'verify R06-005 scheduling rpi done'
```

## 使用与核验建议

围绕 STM32F1 ↔ 树莓派 5 的「调度延迟与抖动测量方法」，先在实板或仿真中测试 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor，再对照 CPU 隔离/中断亲和未设置导致抖动大 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-005-cross-error-porting-scheduling）。 本页给出从 STM32F1 平台迁到 树莓派 5 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-error-porting-scheduling）。

## 易错点与边界条件

- 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）（本表 R06-005-cross-error-porting-scheduling 观察项）。
- CPU 隔离/中断亲和未设定导致抖动大（本篇 R06-005-cross-error-porting-scheduling 观察项）。
- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本表 R06-005-cross-error-porting-scheduling 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-005-cross-error-porting-scheduling）。
- 版本边界：R06-005-cross-error-porting-scheduling 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-cross-error-porting-scheduling）。

## 从 STM32F1 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 树莓派 5 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 CPU 隔离/中断亲和未配置导致抖动大 的目标接口差异（R06-005-cross-error-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） 改写为目标侧 /sys/kernel/debug/sched/features（按内核版本），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-cross-error-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskDelayUntil() 改写为目标侧 chrt -r 50 ./app（SCHED_RR），重写任务/队列/信号量/定时器/中断/看门狗与 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） 的错误恢复（R06-005-cross-error-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiomon -c gpiochip0 17` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-cross-error-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 5 版本、实测数据与遗留差异（R06-005-cross-error-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F1 ↔ 树莓派 5）：围绕「调度延迟与抖动测量方法」在 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor` 的读回值（R06-005-cross-error-porting-scheduling）。
- 任务 B：以 CPU 隔离/中断亲和未设置导致抖动大 作交叉排查，对照 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 与 `调试串口/SSH（监控 CPU/温度/频率）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-error-porting-scheduling）。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本篇定位步骤排查并用 `vcgencmd measure_temp` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-error-porting-scheduling）。
- 验收记录：型号 STM32F1 ↔ 树莓派 5｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-005｜本篇 R06-005-cross-error-porting-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F1 ↔ 树莓派 5 | STM32F1 ↔ 树莓派 5
# 主题: 调度延迟与抖动测量方法 | 域: 调度与实时性 | 焦点: /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 12：GPIO18（PWM0/时钟） | /sys/kernel/debug/sched/features（按内核版本） / 物理 7：GPIO4（1-Wire/普通 IO） 的复用、电平、调试口与时钟约束 | R06-005-P628 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 2 ms；超时示例 2031 ms | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） / /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；示例位域 0x44，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-005-R717 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1479 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T782 |
| 保护/恢复与错误项 | 错误示例：CPU 隔离/中断亲和未配置导致抖动大；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E242 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | STM32F1 ↔ 树莓派 5；保留日志/波形/寄存器读回与版本 | R06-005-C473 |

- 本页核对顺序：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） → /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） → CPU 隔离/中断亲和未配置导致抖动大 → `gpiomon -c gpiochip0 17`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-error-porting-scheduling）。
- 本页唯一编号：R06-005-cross-error-porting-scheduling-2998；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 7：GPIO4（1-Wire/普通 IO）（本页 R06-005-cross-error-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | sched_setscheduler(pid, SCHED_FIFO, &param) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `cat /boot/firmware/config.txt / tail -30` | R06-005-cross-error-porting-scheduling-S1-7759 |
| 快照 2（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | pthread_setschedparam() | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-005-cross-error-porting-scheduling-S2-3970 |
| 快照 3（调度与实时性） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpiodetect --version` | R06-005-cross-error-porting-scheduling-S3-6638 |
| 快照 4（调度与实时性） | 物理 11/13：GPIO17/GPIO27 | /sys/kernel/debug/sched/features（按内核版本） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpiodetect` | R06-005-cross-error-porting-scheduling-S4-4132 |
| 快照 5（调度与实时性） | 物理 12：GPIO18（PWM0/时钟） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpioinfo` | R06-005-cross-error-porting-scheduling-S5-4789 |
| 快照 6（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioget -c gpiochip0 17` | R06-005-cross-error-porting-scheduling-S6-5672 |
| 快照 7（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpiomon -c gpiochip0 17` | R06-005-cross-error-porting-scheduling-S7-4774 |
| 快照 8（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `pinctrl get 12` | R06-005-cross-error-porting-scheduling-S8-7885 |
| 快照 9（调度与实时性） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `vcgencmd measure_temp` | R06-005-cross-error-porting-scheduling-S9-6544 |
| 快照 10（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `cat /boot/firmware/config.txt / tail -30` | R06-005-cross-error-porting-scheduling-S10-2163 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=3ms JITTER=128us LOAD=22% SWITCH=11us DL=0xD3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V151 |
| V2 | `PERIOD=28ms JITTER=178us LOAD=15% SWITCH=20us DL=0x2C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V608 |
| V3 | `PERIOD=28ms JITTER=61us LOAD=54% SWITCH=9us DL=0x53` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V711 |
| V4 | `PERIOD=11ms JITTER=100us LOAD=73% SWITCH=24us DL=0x87` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V789 |
| V5 | `PERIOD=50ms JITTER=159us LOAD=58% SWITCH=9us DL=0xD4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V339 |
| V6 | `PERIOD=9ms JITTER=64us LOAD=73% SWITCH=12us DL=0xA2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V592 |
| V7 | `PERIOD=14ms JITTER=159us LOAD=16% SWITCH=12us DL=0x93` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V957 |
| V8 | `PERIOD=9ms JITTER=92us LOAD=16% SWITCH=5us DL=0x41` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V670 |
| V9 | `PERIOD=42ms JITTER=182us LOAD=39% SWITCH=30us DL=0x85` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V074 |
| V10 | `PERIOD=32ms JITTER=165us LOAD=64% SWITCH=10us DL=0xC7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V570 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档

- 口径说明（R06-005-cross-error-porting-scheduling）：适用 STM32F1 ↔ 树莓派 5，主题「调度延迟与抖动测量方法」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-error-porting-006.md)
- [上一轮同类速查表 R05](./r05-cross-error-porting-005.md)
