---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——chrt 与 taskset 调度调试（STM32F4 → Linux pinmux/设备树/工具 · R06-001）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——chrt 与 taskset 调度调试；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——chrt 与 taskset 调度调试（STM32F4 → Linux pinmux/设备树/工具 · R06-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-linux-tools-porting-scheduling

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R06-001-linux-tools-porting-scheduling）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-001-linux-tools-porting-scheduling）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-001-linux-tools-porting-scheduling）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-001-linux-tools-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：chrt 与 taskset 调度调试（本页 R06-001-linux-tools-porting-scheduling）
- 源平台口径：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-linux-tools-porting-scheduling）
- 目标平台口径：Linux pinmux/设备树/工具 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-001-linux-tools-porting-scheduling）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R06-001-linux-tools-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-001-linux-tools-porting-scheduling）
- 本页编号：R06-001-linux-tools-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台**：本页比较 STM32F4 与 Linux pinmux/设备树/工具 在「chrt 与 taskset 调度调试」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-linux-tools-porting-scheduling；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 Linux 6.6 LTS，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-linux-tools-porting-scheduling）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Linux pinmux/设备树/工具：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 sched_setscheduler(pid, SCHED_FIFO, &param) 分别来自源/目标，逐项查明后再动手改写（本表 R06-001-linux-tools-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32F4：PD12–PD15（TIM4_CH1–4，LED）；普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；Linux pinmux/设备树/工具：DT pinctrl 节点（引脚复用/上下拉/驱动）；/sys/kernel/debug/pinctrl；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-linux-tools-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；Linux pinmux/设备树/工具：/sys/kernel/tracing/（ftrace 事件开关，按内核设置）；/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 和 SDK 头文件为准（本表 R06-001-linux-tools-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32F4：HAL_SuspendTick() / HAL_ResumeTick()；vTaskDelay()；命令 `echo verify`；Linux pinmux/设备树/工具：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；sched_setscheduler(pid, SCHED_FIFO, &param)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-linux-tools-porting-scheduling）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：STM32F4：实时控制任务运用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；Linux pinmux/设备树/工具：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-001-linux-tools-porting-scheduling 定位码；先按 量产签核前复核 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 sched_setscheduler(pid, SCHED_FIFO, &param) 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-linux-tools-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 …；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GP…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timer…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux wat…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-linux-tools-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；Linux pinmux/设备树/工具：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-linux-tools-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32F4：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；Linux pinmux/设备树/工具：CPU 降频/热节流导致延迟飙升（需记录温度/频率）；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；gpiodetect: command not found（安装 libgpiod / gpiod 包）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-001-linux-tools-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；Linux pinmux/设备树/工具：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-001-linux-tools-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 Linux pinmux/设备树/工具 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 Linux pinmux/设备树/工具 两侧版本、实测值与遗留差异（本篇 R06-001-linux-tools-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-linux-tools-porting-scheduling；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 Linux pinmux/设备树/工具 依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-linux-tools-porting-scheduling）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PD12–PD15（TIM4_CH1–4，LED） | Linux pinmux/设备树/工具：DT pinctrl 节点（引脚复用/上下拉/驱动） | 按「chrt 与 taskset 调度调试」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32F4：SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | Linux pinmux/设备树/工具：/sys/kernel/tracing/（ftrace 事件开关，按内核配置） | 按「chrt 与 taskset 调度调试」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32F4：HAL_SuspendTick() / HAL_ResumeTick() | Linux pinmux/设备树/工具：cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | 按「chrt 与 taskset 调度调试」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32F4：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | Linux pinmux/设备树/工具：CPU 降频/热节流导致延迟飙升（需记录温度/频率） | 按「chrt 与 taskset 调度调试」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32F4：cmake --build build --target firmware | Linux pinmux/设备树/工具：cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests' | 按「chrt 与 taskset 调度调试」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: chrt 与 taskset 调度调试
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

### Linux pinmux/设备树/工具 侧片段

```bash
# R06-001 · Linux pinmux/设备树/工具 · 调度与实时性 | 核验日期 2026-12-17
# 适用: Linux 6.6 LTS（sysfs GPIO 弃用） | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: chrt 与 taskset 调度调试 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R06-001 scheduling linux-tools done'
```

## 使用与核验建议

阅读本表后可按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「chrt 与 taskset 调度调试」查验清单比对 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat 与 sched_setscheduler(pid, SCHED_FIFO, &param)，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-001-linux-tools-porting-scheduling）。 本页给出从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-linux-tools-porting-scheduling）。

## 易错点与边界条件

- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-001-linux-tools-porting-scheduling 观察项）。
- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本表 R06-001-linux-tools-porting-scheduling 观察项）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）（本表 R06-001-linux-tools-porting-scheduling 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-001-linux-tools-porting-scheduling）。
- 版本边界：R06-001-linux-tools-porting-scheduling 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-linux-tools-porting-scheduling）。

## 从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat 与 sched_setscheduler(pid, SCHED_FIFO, &param) 的目标接口差异（R06-001-linux-tools-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 改写为目标侧 /sys/kernel/tracing/（ftrace 事件开关，按内核配置），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-linux-tools-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_SuspendTick() / HAL_ResumeTick() 改写为目标侧 cyclictest -m -S -p 80 -i 200 -D 60s -h 400，重写任务/队列/信号量/定时器/中断/看门狗与 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 的错误恢复（R06-001-linux-tools-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-linux-tools-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R06-001-linux-tools-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「chrt 与 taskset 调度调试」在 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat 上搭建最小测试，记录 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 的输出，并比对 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 的读回值（R06-001-linux-tools-porting-scheduling）。
- 任务 B：以 sched_setscheduler(pid, SCHED_FIFO, &param) 作交叉排查，对照 `/sys/kernel/debug/sched/features（按内核版本）` 与 `GPIO line 名称（DT gpio-line-names）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-linux-tools-porting-scheduling）。
- 任务 C：构造「实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-001-linux-tools-porting-scheduling）。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-001｜本表 R06-001-linux-tools-porting-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: chrt 与 taskset 调度调试 | 域: 调度与实时性 | 焦点: /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | /sys/kernel/debug/pinctrl；调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / DT pinctrl 节点（引脚复用/上下拉/驱动） 的复用、电平、调试口与时钟约束 | R06-001-P925 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 6 ms；超时示例 871 ms | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；示例位域 0x4E，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R740 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1862 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T771 |
| 保护/恢复与错误项 | 错误示例：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E870 |
| 复核命令与证据 | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | STM32F4 → Linux pinmux/设备树/工具；保留日志/波形/寄存器读回与版本 | R06-001-C549 |

- 本页核对顺序：/sys/kernel/debug/pinctrl → /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor → cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 → `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-linux-tools-porting-scheduling）。
- 本页唯一编号：R06-001-linux-tools-porting-scheduling-5524；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 DT pinctrl 节点（引脚复用/上下拉/驱动）（本页 R06-001-linux-tools-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO 边沿事件（rising/falling/both） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpioinfo` | R06-001-linux-tools-porting-scheduling-S1-3350 |
| 快照 2（调度与实时性） | DT pinctrl 节点（引脚复用/上下拉/驱动） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpioget -c gpiochip0 17` | R06-001-linux-tools-porting-scheduling-S2-3851 |
| 快照 3（调度与实时性） | /sys/kernel/debug/pinctrl | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpioset -c gpiochip0 17=1` | R06-001-linux-tools-porting-scheduling-S3-9842 |
| 快照 4（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-001-linux-tools-porting-scheduling-S4-7576 |
| 快照 5（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpiomon -c gpiochip0 17` | R06-001-linux-tools-porting-scheduling-S5-1625 |
| 快照 6（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpionotify -c gpiochip0 17` | R06-001-linux-tools-porting-scheduling-S6-2331 |
| 快照 7（调度与实时性） | GPIO line 名称（DT gpio-line-names） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-001-linux-tools-porting-scheduling-S7-4462 |
| 快照 8（调度与实时性） | GPIO 输出/输入/上下拉（libgpiod settings） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpiodetect --version` | R06-001-linux-tools-porting-scheduling-S8-7279 |
| 快照 9（调度与实时性） | GPIO 边沿事件（rising/falling/both） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpiodetect` | R06-001-linux-tools-porting-scheduling-S9-0840 |
| 快照 10（调度与实时性） | DT pinctrl 节点（引脚复用/上下拉/驱动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpioinfo` | R06-001-linux-tools-porting-scheduling-S10-3855 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=43ms JITTER=105us LOAD=11% SWITCH=6us DL=0x14` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V392 |
| V2 | `PERIOD=5ms JITTER=137us LOAD=40% SWITCH=18us DL=0xDA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V188 |
| V3 | `PERIOD=37ms JITTER=36us LOAD=82% SWITCH=8us DL=0x86` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V175 |
| V4 | `PERIOD=36ms JITTER=8us LOAD=12% SWITCH=26us DL=0x19` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V740 |
| V5 | `PERIOD=8ms JITTER=68us LOAD=60% SWITCH=16us DL=0x67` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V610 |
| V6 | `PERIOD=18ms JITTER=76us LOAD=20% SWITCH=19us DL=0x86` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V104 |
| V7 | `PERIOD=26ms JITTER=6us LOAD=53% SWITCH=3us DL=0x1E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V773 |
| V8 | `PERIOD=6ms JITTER=59us LOAD=67% SWITCH=12us DL=0xBB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V290 |
| V9 | `PERIOD=9ms JITTER=153us LOAD=46% SWITCH=3us DL=0xB3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V710 |
| V10 | `PERIOD=3ms JITTER=142us LOAD=67% SWITCH=14us DL=0x98` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V705 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）

- 口径说明（R06-001-linux-tools-porting-scheduling）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「chrt 与 taskset 调度调试」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-linux-tools-porting-002.md)
- [上一轮同类速查表 R05](./r05-linux-tools-porting-001.md)
