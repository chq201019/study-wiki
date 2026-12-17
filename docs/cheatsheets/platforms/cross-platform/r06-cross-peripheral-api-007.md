---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ RK3568 API 对照速查表：协同式调度与状态机（STM32F4 ↔ RK3568 · R06-007）"
description: "STM32F4 ↔ RK3568 API 对照速查表：协同式调度与状态机；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568 API 对照速查表：协同式调度与状态机（STM32F4 ↔ RK3568 · R06-007）

> **适用型号/版本**：STM32F4 ↔ RK3568（代表：STM32F4 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-peripheral-api-scheduling

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568（本页 R06-007-cross-peripheral-api-scheduling）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-007-cross-peripheral-api-scheduling）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-007-cross-peripheral-api-scheduling）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-007-cross-peripheral-api-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：协同式调度与状态机（本页 R06-007-cross-peripheral-api-scheduling）
- 能力口径 A：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-007-cross-peripheral-api-scheduling）
- 能力口径 B：RK3568 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-007-cross-peripheral-api-scheduling）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R06-007-cross-peripheral-api-scheduling）
- 核验日期：2026-12-17（本页 R06-007-cross-peripheral-api-scheduling）
- 本页编号：R06-007-cross-peripheral-api-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ RK3568**：本页比较 STM32F4 与 RK3568 在「协同式调度与状态机」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-007-cross-peripheral-api-scheduling；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-007-cross-peripheral-api-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 PA13/PA14（SWDIO/SWCLK） 与 CPU 隔离/中断亲和未设定导致抖动大 分别来自两侧，不能混用外设实例名（本表 R06-007-cross-peripheral-api-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；PA13/PA14（SWDIO/SWCLK）；RK3568：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；GPIO2_A0–GPIO2_D7（bank2）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-007-cross-peripheral-api-scheduling）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC_AHB1ENR；RCC_APB1ENR；RK3568：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Rockchip RK3568 TRM 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-007-cross-peripheral-api-scheduling）。
5. **API/命令与工具链对照**：STM32F4：HAL_GPIO_WritePin()（任务心跳引脚）；DWT->CYCCNT（周期计数，按内核支持）；命令 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；RK3568：chrt -r 50 ./app（SCHED_RR）；taskset -c 2 ./app（绑定 CPU2）；命令 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-007-cross-peripheral-api-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「协同式调度与状态机」维度并列出 STM32F4 与 RK3568 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 RK3568 侧两份最小示例，复核卡/快照/示例向量均带 R06-007-cross-peripheral-api-scheduling 定位码；记录与复现时保留 PA13/PA14（SWDIO/SWCLK） 与 CPU 隔离/中断亲和未设置导致抖动大 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-007-cross-peripheral-api-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RK3568 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-007-cross-peripheral-api-scheduling）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；RK3568：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-007-cross-peripheral-api-scheduling）。
9. **错误码/现象与定位方法对照**：STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；RK3568：实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；CPU 隔离/中断亲和未设置导致抖动大；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` 与 RK3568 的 `ls /sys/class/pwm/` 留证（本篇 R06-007-cross-peripheral-api-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M3/M4/M7 可用 DWT/SWO；RK3568：RK3568（四核 Cortex-A55） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-peripheral-api-scheduling）。
11. **从 STM32F4 迁到 RK3568 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RK3568 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-007-cross-peripheral-api-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-cross-peripheral-api-scheduling；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RK3568 根据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-007-cross-peripheral-api-scheduling）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：HAL_GPIO_WritePin()（任务心跳引脚） | RK3568：chrt -r 50 ./app（SCHED_RR） | STM32F4 与 RK3568 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；RK3568（四核 Cortex-A55） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（协同式调度与状态机）。 |
| 同步/队列 API | STM32F4：DWT->CYCCNT（周期计数，按内核支持） | RK3568：taskset -c 2 ./app（绑定 CPU2） | STM32F4 与 RK3568 的差异：M3/M4/M7 可用 DWT/SWO；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（协同式调度与状态机）。 |
| 定时/时钟 API | STM32F4：HAL_SuspendTick() / HAL_ResumeTick() | RK3568：cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | STM32F4 与 RK3568 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（协同式调度与状态机）。 |
| 中断/看门狗 API | STM32F4：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | RK3568：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | STM32F4 与 RK3568 的差异：STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；RK3568（四核 Cortex-A55） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（协同式调度与状态机）。 |
| 错误处理/验证 | STM32F4：cmake --build build --target firmware | RK3568：gpioinfo | STM32F4 与 RK3568 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（协同式调度与状态机）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 RK3568 四核 Cortex-A55 2.0 GHz；1–8 GB LPDDR4/4X | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 RK3568 对应 API，核对栈单位、内核与内存模型（协同式调度与状态机） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | RK3568：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；GIC 接收 GPIO 控制器汇聚中断 | 列出中断源表并按 RK3568 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RK3568：2.0 GHz（四核 A55）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 RK3568 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒 | RK3568：Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；PMIC（RK806/RK809）管理休眠与 RTC 唤醒 | 对照 RK3568 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | RK3568：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（extlinux/extlinux.conf 或 boot.scr）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 把 STM32F4 静态配置迁移到 RK3568 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-007 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 协同式调度与状态机
#include "stm32f4xx_hal.h"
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

### RK3568 侧片段

```bash
# R06-007 · RK3568 · 调度与实时性 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 协同式调度与状态机 | 命令/接口名按实机替换，先读 --help/manual
set -u
dmesg | grep -i pinctrl
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R06-007 scheduling rockchip done'
```

## 使用与核验建议

围绕 STM32F4 ↔ RK3568 的「协同式调度与状态机」，先在实板或仿真中复验 GPIO4_A0–GPIO4_D7（bank4，按封装可用），再对照 CPU 隔离/中断亲和未设定导致抖动大 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-007-cross-peripheral-api-scheduling）。 本页为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-cross-peripheral-api-scheduling）。

## 易错点与边界条件

- 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）（本篇 R06-007-cross-peripheral-api-scheduling 观察项）。
- CPU 隔离/中断亲和未设置导致抖动大（本表 R06-007-cross-peripheral-api-scheduling 观察项）。
- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-007-cross-peripheral-api-scheduling 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO4_A0–GPIO4_D7（bank4，按封装可用） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-007-cross-peripheral-api-scheduling）。
- 版本边界：R06-007-cross-peripheral-api-scheduling 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-007-cross-peripheral-api-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-peripheral-api-scheduling 迁移前先核对「协同式调度与状态机」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO4_A0–GPIO4_D7（bank4，按封装可用） 与 CPU 隔离/中断亲和未配置导致抖动大），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 RK3568 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 RK3568 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO4_A0–GPIO4_D7（bank4，按封装可用） 与 CPU 隔离/中断亲和未配置导致抖动大 的差异（R06-007-cross-peripheral-api-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 RK3568 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-peripheral-api-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_GPIO_WritePin()（任务心跳引脚） 改写为 RK3568 的 chrt -r 50 ./app（SCHED_RR），迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-peripheral-api-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） 与 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发），用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 与 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 留证并定位（R06-007-cross-peripheral-api-scheduling）。
- 步骤 5（验证/回归）：在 RK3568 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-peripheral-api-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32F4 ↔ RK3568）：围绕「协同式调度与状态机」在 GPIO4_A0–GPIO4_D7（bank4，按封装可用） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并比对 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 的读回值（R06-007-cross-peripheral-api-scheduling）。
- 任务 B：以 CPU 隔离/中断亲和未设定导致抖动大 作交叉核对，对照 `/sys/kernel/tracing/（ftrace 事件开关，按内核设定）` 与 `调试串口/SSH（监控 CPU/温度/频率）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-peripheral-api-scheduling）。
- 任务 C：构造「pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本篇定位步骤排查并用 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-peripheral-api-scheduling）。
- 验收记录：型号 STM32F4 ↔ RK3568｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-007｜本表 R06-007-cross-peripheral-api-scheduling｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32F4 ↔ RK3568 | STM32F4 ↔ RK3568
# 主题: 协同式调度与状态机 | 域: 调度与实时性 | 焦点: GPIO4_A0–GPIO4_D7（bank4，按封装可用）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO2_A0–GPIO2_D7（bank2）；GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） / GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 的复用、电平、调试口与时钟约束 | R06-007-P751 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 13 ms；超时示例 831 ms | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；示例位域 0x53，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-007-R655 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2121 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T010 |
| 保护/恢复与错误项 | 错误示例：CPU 隔离/中断亲和未配置导致抖动大；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E181 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | STM32F4 ↔ RK3568；保留日志/波形/寄存器读回与版本 | R06-007-C210 |

- 本页核对顺序：GPIO2_A0–GPIO2_D7（bank2） → /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat → CPU 隔离/中断亲和未配置导致抖动大 → `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-peripheral-api-scheduling）。
- 本页唯一编号：R06-007-cross-peripheral-api-scheduling-1153；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）（本页 R06-007-cross-peripheral-api-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO0_A0–GPIO0_D7（bank0） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiodetect` | R06-007-cross-peripheral-api-scheduling-S1-5032 |
| 快照 2（调度与实时性） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioinfo` | R06-007-cross-peripheral-api-scheduling-S2-8640 |
| 快照 3（调度与实时性） | GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpioget -c gpiochip0 42` | R06-007-cross-peripheral-api-scheduling-S3-9066 |
| 快照 4（调度与实时性） | GPIO3_A0–GPIO3_D7（bank3） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpioset -c gpiochip0 42=1` | R06-007-cross-peripheral-api-scheduling-S4-8291 |
| 快照 5（调度与实时性） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpiomon -c gpiochip0 42` | R06-007-cross-peripheral-api-scheduling-S5-6188 |
| 快照 6（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-007-cross-peripheral-api-scheduling-S6-2929 |
| 快照 7（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-007-cross-peripheral-api-scheduling-S7-1673 |
| 快照 8（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `ls /sys/class/pwm/` | R06-007-cross-peripheral-api-scheduling-S8-7212 |
| 快照 9（调度与实时性） | GPIO0_A0–GPIO0_D7（bank0） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-007-cross-peripheral-api-scheduling-S9-9116 |
| 快照 10（调度与实时性） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpiodetect` | R06-007-cross-peripheral-api-scheduling-S10-8165 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=40ms JITTER=156us LOAD=24% SWITCH=4us DL=0xC2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V937 |
| V2 | `PERIOD=6ms JITTER=60us LOAD=38% SWITCH=1us DL=0xCC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V563 |
| V3 | `PERIOD=10ms JITTER=24us LOAD=65% SWITCH=3us DL=0xA0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V441 |
| V4 | `PERIOD=24ms JITTER=121us LOAD=67% SWITCH=26us DL=0xA3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V531 |
| V5 | `PERIOD=21ms JITTER=93us LOAD=60% SWITCH=6us DL=0x32` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V314 |
| V6 | `PERIOD=43ms JITTER=86us LOAD=70% SWITCH=25us DL=0xDF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V632 |
| V7 | `PERIOD=36ms JITTER=146us LOAD=59% SWITCH=10us DL=0xED` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V048 |
| V8 | `PERIOD=46ms JITTER=125us LOAD=74% SWITCH=14us DL=0x4B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V068 |
| V9 | `PERIOD=25ms JITTER=120us LOAD=78% SWITCH=24us DL=0x93` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V830 |
| V10 | `PERIOD=20ms JITTER=184us LOAD=28% SWITCH=19us DL=0xB2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V952 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-007-cross-peripheral-api-scheduling）：适用 STM32F4 ↔ RK3568，主题「协同式调度与状态机」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-peripheral-api-008.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-api-007.md)
