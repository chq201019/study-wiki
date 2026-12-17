---
title: "全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——中断屏蔽与线程优先级屏蔽（STM32F4 → 全志 A64 · R06-007）"
description: "全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——中断屏蔽与线程优先级屏蔽；适用 Allwinner A64（Pine64/Orange Pi Win） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——中断屏蔽与线程优先级屏蔽（STM32F4 → 全志 A64 · R06-007）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-allwinner-porting-interrupt

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R06-007-allwinner-porting-interrupt）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R06-007-allwinner-porting-interrupt）
- 存储与 SDK：1–2 GB DDR3L；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R06-007-allwinner-porting-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-007-allwinner-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断屏蔽与线程优先级屏蔽（本页 R06-007-allwinner-porting-interrupt）
- 源平台口径：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-007-allwinner-porting-interrupt）
- 目标平台口径：全志 A64 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner A64 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（A64）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.15 GHz（四核 A53）（本页 R06-007-allwinner-porting-interrupt）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R06-007-allwinner-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-007-allwinner-porting-interrupt）
- 本页编号：R06-007-allwinner-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 全志 A64 平台**：本页比较 STM32F4 与 全志 A64 在「中断屏蔽与线程优先级屏蔽」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-007-allwinner-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Allwinner A64 Datasheet 与 User Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-007-allwinner-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；全志 A64：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner A64 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（A64）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 epoll_wait() 监听 GPIO event fd 分别来自源/目标，逐项查明后再动手改写（本篇 R06-007-allwinner-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；PA13/PA14（SWDIO/SWCLK）；全志 A64：调试串口/USB（保留，不与目标 GPIO 冲突）；示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 A64：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-007-allwinner-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：TIM1_PSC；TIM1_ARR；全志 A64：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Allwinner A64 Datasheet 与 User Manual 和 SDK 头文件为准（本表 R06-007-allwinner-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F4：HAL_GPIO_EXTI_Callback()；__HAL_GPIO_EXTI_CLEAR_IT()；命令 `echo verify`；全志 A64：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；epoll_wait() 监听 GPIO event fd；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-007-allwinner-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F4：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；全志 A64：实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-007-allwinner-porting-interrupt 定位码；先按 联调前复核 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 epoll_wait() 监听 GPIO event fd 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-007-allwinner-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；全志 A64 Allwinner A64（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinct…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；全志 A64 Allwinner A64（四核 Cortex-A53） 时钟：1.15 GHz（四核 A53），内核时钟源为 ARM …；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；全志 A64 Allwinner A64（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/wat…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；全志 A64 Allwinner A64（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-007-allwinner-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；全志 A64：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-007-allwinner-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F4：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；全志 A64：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）；中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-007-allwinner-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；全志 A64：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Allwinner A64 Datasheet 与 User Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-007-allwinner-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 全志 A64 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F4 与 全志 A64 两侧版本、实测值与遗留差异（本表 R06-007-allwinner-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-007-allwinner-porting-interrupt；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 全志 A64 依据 Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-007-allwinner-porting-interrupt）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 全志 A64 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | 全志 A64：调试串口/USB（保留，不与目标 GPIO 冲突） | 按「中断屏蔽与线程优先级屏蔽」逐项改写并回归；先对照 STM32F4 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 控制器/寄存器/中断优先级 | STM32F4：TIM1_PSC | 全志 A64：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | 按「中断屏蔽与线程优先级屏蔽」逐项改写并回归；先对照 STM32F4 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| RTOS API/命令/工具链 | STM32F4：HAL_GPIO_EXTI_Callback() | 全志 A64：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 按「中断屏蔽与线程优先级屏蔽」逐项改写并回归；先对照 STM32F4 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 错误码/喂狗/日志定位 | STM32F4：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | 全志 A64：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | 按「中断屏蔽与线程优先级屏蔽」逐项改写并回归；先对照 STM32F4 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 验证/回归/迁移清单 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 全志 A64：cat /proc/interrupts / head -30 | 按「中断屏蔽与线程优先级屏蔽」逐项改写并回归；先对照 STM32F4 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-007 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 中断屏蔽与线程优先级屏蔽
#include "stm32f4xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

### 全志 A64 侧片段

```bash
# R06-007 · 全志 A64 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Allwinner A64（Pine64/Orange Pi Win） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x
# 主题: 中断屏蔽与线程优先级屏蔽 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/interrupts | head -20
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R06-007 interrupt allwinner done'
```

## 使用与核验建议

围绕 全志 A64 的「中断屏蔽与线程优先级屏蔽」，先在实板或仿真中测试 调试串口/USB（保留，不与目标 GPIO 冲突），再对照 epoll_wait() 监听 GPIO event fd 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-007-allwinner-porting-interrupt）。 本页给出从 STM32F4 平台迁到 全志 A64 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-allwinner-porting-interrupt）。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本表 R06-007-allwinner-porting-interrupt 观察项）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）（本表 R06-007-allwinner-porting-interrupt 观察项）。
- 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）（本篇 R06-007-allwinner-porting-interrupt 观察项）。
- 设定边界：调试串口/USB（保留，不与目标 GPIO 冲突） 与 epoll_wait() 监听 GPIO event fd 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R06-007-allwinner-porting-interrupt）。
- 版本边界：R06-007-allwinner-porting-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-allwinner-porting-interrupt）。

## 从 STM32F4 平台迁到 全志 A64 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 A64 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 调试串口/USB（保留，不与目标 GPIO 冲突） 与 epoll_wait() 监听 GPIO event fd 的目标接口差异（R06-007-allwinner-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_PSC 改写为目标侧 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-allwinner-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list，重写任务/队列/信号量/定时器/中断/看门狗与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 的错误恢复（R06-007-allwinner-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/interrupts / head -30` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-allwinner-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 全志 A64 版本、实测数据与遗留差异（R06-007-allwinner-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「中断屏蔽与线程优先级屏蔽」在 调试串口/USB（保留，不与目标 GPIO 冲突） 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并查验 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 的读回值（R06-007-allwinner-porting-interrupt）。
- 任务 B：以 epoll_wait() 监听 GPIO event fd 作交叉查验，对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 与 `调试串口/USB（保留，不与目标 GPIO 冲突）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-allwinner-porting-interrupt）。
- 任务 C：构造「设备树中断号/触发类型写错导致 probe 失败」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-007-allwinner-porting-interrupt）。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-007｜本篇 R06-007-allwinner-porting-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 中断屏蔽与线程优先级屏蔽 | 域: 中断优先级与响应 | 焦点: 调试串口/USB（保留，不与目标 GPIO 冲突）
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板级 40-pin 排针（按板卡引脚图）；GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / 调试串口/USB（保留，不与目标 GPIO 冲突） 的复用、电平、调试口与时钟约束 | R06-007-P197 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 3 ms；超时示例 1787 ms | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；示例位域 0x51，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-007-R245 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2469 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T438 |
| 保护/恢复与错误项 | 错误示例：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E277 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | STM32F4 → 全志 A64；保留日志/波形/寄存器读回与版本 | R06-007-C444 |

- 本页核对顺序：板级 40-pin 排针（按板卡引脚图） → /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） → pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） → `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-allwinner-porting-interrupt）。
- 本页唯一编号：R06-007-allwinner-porting-interrupt-8945；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留，不与目标 GPIO 冲突）（本页 R06-007-allwinner-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `ls /sys/class/pwm/` | R06-007-allwinner-porting-interrupt-S1-6419 |
| 快照 2（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts / head -30` | R06-007-allwinner-porting-interrupt-S2-1657 |
| 快照 3（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-007-allwinner-porting-interrupt-S3-0458 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiodetect` | R06-007-allwinner-porting-interrupt-S4-1516 |
| 快照 5（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-007-allwinner-porting-interrupt-S5-6812 |
| 快照 6（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpioget -c gpiochip0 6` | R06-007-allwinner-porting-interrupt-S6-0810 |
| 快照 7（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioset -c gpiochip0 6=1` | R06-007-allwinner-porting-interrupt-S7-4815 |
| 快照 8（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiomon -c gpiochip0 6` | R06-007-allwinner-porting-interrupt-S8-6746 |
| 快照 9（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-007-allwinner-porting-interrupt-S9-4747 |
| 快照 10（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-007-allwinner-porting-interrupt-S10-6650 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=6 GROUP=NVIC_0 LAT=3us FLAGS=0xBB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V827 |
| V2 | `IRQ=EXTI9 PRIO=1 GROUP=NVIC_0 LAT=50us FLAGS=0x6E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V537 |
| V3 | `IRQ=EXTI0 PRIO=5 GROUP=NVIC_1 LAT=16us FLAGS=0xF7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V456 |
| V4 | `IRQ=EXTI0 PRIO=2 GROUP=NVIC_1 LAT=32us FLAGS=0x03` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V552 |
| V5 | `IRQ=EXTI1 PRIO=12 GROUP=NVIC_3 LAT=8us FLAGS=0x33` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V642 |
| V6 | `IRQ=EXTI5 PRIO=10 GROUP=NVIC_3 LAT=18us FLAGS=0x37` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V379 |
| V7 | `IRQ=EXTI11 PRIO=12 GROUP=NVIC_1 LAT=33us FLAGS=0x4F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V808 |
| V8 | `IRQ=EXTI3 PRIO=12 GROUP=NVIC_2 LAT=19us FLAGS=0xFA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V018 |
| V9 | `IRQ=EXTI1 PRIO=3 GROUP=NVIC_0 LAT=43us FLAGS=0x88` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V546 |
| V10 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_0 LAT=45us FLAGS=0x8A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V698 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-007-allwinner-porting-interrupt）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「中断屏蔽与线程优先级屏蔽」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-allwinner-porting-008.md)
- [上一轮同类速查表 R05](./r05-allwinner-porting-007.md)
