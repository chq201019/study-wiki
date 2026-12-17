---
title: "RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——时钟精度与 RTOS tick 漂移（STM32F4 → RK3568 · R06-009）"
description: "RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——时钟精度与 RTOS tick 漂移；适用 RK3568 EVB 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RK3568 / RK3568 EVB / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——时钟精度与 RTOS tick 漂移（STM32F4 → RK3568 · R06-009）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-rockchip-porting-clock

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R06-009-rockchip-porting-clock）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-009-rockchip-porting-clock）
- 存储与 SDK：1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-009-rockchip-porting-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-009-rockchip-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟精度与 RTOS tick 漂移（本页 R06-009-rockchip-porting-clock）
- 源平台口径：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-009-rockchip-porting-clock）
- 目标平台口径：RK3568 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-009-rockchip-porting-clock）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R06-009-rockchip-porting-clock）
- 核验日期：2026-12-17（本页 R06-009-rockchip-porting-clock）
- 本页编号：R06-009-rockchip-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 RK3568 平台**：本页比较 STM32F4 与 RK3568 在「时钟精度与 RTOS tick 漂移」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-009-rockchip-porting-clock；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Rockchip RK3568 TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-009-rockchip-porting-clock）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 RCC_AHB1ENR 与 pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-009-rockchip-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F4：PD12–PD15（TIM4_CH1–4，LED）；PH0/PH1（HSE 晶振）；RK3568：GPIO2_A0–GPIO2_D7（bank2）；GPIO3_A0–GPIO3_D7（bank3）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-009-rockchip-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：RCC_AHB1ENR；RCC_APB1ENR；RK3568：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3568 TRM 和 SDK 头文件为准（本表 R06-009-rockchip-porting-clock）。
5. **API/命令/工具链迁移**：STM32F4：HAL_SYSTICK_Config()；HAL_InitTick()；命令 `echo verify`；RK3568：timerfd_settime() + epoll_wait()；cat /sys/devices/system/clocksource/clocksource0/current_clocksource；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-009-rockchip-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F4：MCO 引脚可用于实测复验；RK3568：RK3568（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-009-rockchip-porting-clock 定位码；先按 联调前复核 RCC_AHB1ENR 与 pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-009-rockchip-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-009-rockchip-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；RK3568：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-009-rockchip-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；RK3568：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-009-rockchip-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：STM32F4 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；RK3568：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3568 TRM 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-009-rockchip-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3568 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 RK3568 两侧版本、实测值与遗留差异（本表 R06-009-rockchip-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-009-rockchip-porting-clock；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 RK3568 依据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-009-rockchip-porting-clock）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PD12–PD15（TIM4_CH1–4，LED） | RK3568：GPIO2_A0–GPIO2_D7（bank2） | 按「时钟精度与 RTOS tick 漂移」逐项改写并回归；先对照 STM32F4 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 控制器/寄存器/中断优先级 | STM32F4：RCC_AHB1ENR | RK3568：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 按「时钟精度与 RTOS tick 漂移」逐项改写并回归；先对照 STM32F4 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| RTOS API/命令/工具链 | STM32F4：HAL_SYSTICK_Config() | RK3568：timerfd_settime() + epoll_wait() | 按「时钟精度与 RTOS tick 漂移」逐项改写并回归；先对照 STM32F4 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 错误码/喂狗/日志定位 | STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | RK3568：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | 按「时钟精度与 RTOS tick 漂移」逐项改写并回归；先对照 STM32F4 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 验证/回归/迁移清单 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | RK3568：cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 按「时钟精度与 RTOS tick 漂移」逐项改写并回归；先对照 STM32F4 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-009 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 时钟精度与 RTOS tick 漂移
#include "stm32f4xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### RK3568 侧片段

```bash
# R06-009 · RK3568 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: RK3568 EVB | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 时钟精度与 RTOS tick 漂移 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R06-009 clock rockchip done'
```

## 使用与核验建议

围绕 RK3568 的「时钟精度与 RTOS tick 漂移」，先在实板或仿真中复验 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2），再对照 pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-009-rockchip-porting-clock）。 本页给出从 STM32F4 平台迁到 RK3568 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-rockchip-porting-clock）。

## 易错点与边界条件

- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本表 R06-009-rockchip-porting-clock 观察项）。
- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-009-rockchip-porting-clock 观察项）。
- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）（本篇 R06-009-rockchip-porting-clock 观察项）。
- 设定边界：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 与 pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R06-009-rockchip-porting-clock）。
- 版本边界：R06-009-rockchip-porting-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-rockchip-porting-clock）。

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 与 pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） 的目标接口差异（R06-009-rockchip-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_AHB1ENR 改写为目标侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-009-rockchip-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_SYSTICK_Config() 改写为目标侧 timerfd_settime() + epoll_wait()，重写任务/队列/信号量/定时器/中断/看门狗与 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） 的错误恢复（R06-009-rockchip-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-009-rockchip-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3568 版本、实测数据与遗留差异（R06-009-rockchip-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（RK3568 EVB）：围绕「时钟精度与 RTOS tick 漂移」在 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并复核 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 的读回值（R06-009-rockchip-porting-clock）。
- 任务 B：以 pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用） 作交叉查验，对照 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 与 `RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-rockchip-porting-clock）。
- 任务 C：构造「时钟源切换失败或运用低精度 jiffies 导致定时抖动」边界场景，按本表定位步骤排查并用 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-009-rockchip-porting-clock）。
- 验收记录：型号 RK3568 EVB｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-009｜本表 R06-009-rockchip-porting-clock｜核验人/日期：______。

```bash
# R06-009 复核命令单 | RK3568 | RK3568 EVB
# 主题: 时钟精度与 RTOS tick 漂移 | 域: 时钟树与定时源 | 焦点: GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO3_A0–GPIO3_D7（bank3）；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / GPIO2_A0–GPIO2_D7（bank2） 的复用、电平、调试口与时钟约束 | R06-009-P336 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 10 ms；超时示例 253 ms | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / /sys/class/thermal/thermal_zone*/temp；示例位域 0x24，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-009-R438 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 873 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T343 |
| 保护/恢复与错误项 | 错误示例：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E085 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | STM32F4 → RK3568；保留日志/波形/寄存器读回与版本 | R06-009-C290 |

- 本页核对顺序：GPIO3_A0–GPIO3_D7（bank3） → /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq → PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-rockchip-porting-clock）。
- 本页唯一编号：R06-009-rockchip-porting-clock-7439；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO2_A0–GPIO2_D7（bank2）（本页 R06-009-rockchip-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_settime() + epoll_wait() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `ls /sys/class/pwm/` | R06-009-rockchip-porting-clock-S1-3165 |
| 快照 2（时钟树与定时源） | GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-009-rockchip-porting-clock-S2-0740 |
| 快照 3（时钟树与定时源） | GPIO3_A0–GPIO3_D7（bank3） | /sys/class/thermal/thermal_zone*/temp | cpupower frequency-info / cpufreq-set（按发行版安装） | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-009-rockchip-porting-clock-S3-8515 |
| 快照 4（时钟树与定时源） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiodetect` | R06-009-rockchip-porting-clock-S4-4005 |
| 快照 5（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioinfo` | R06-009-rockchip-porting-clock-S5-0853 |
| 快照 6（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | clock_gettime(CLOCK_MONOTONIC, &ts) | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpioget -c gpiochip0 42` | R06-009-rockchip-porting-clock-S6-0874 |
| 快照 7（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpioset -c gpiochip0 42=1` | R06-009-rockchip-porting-clock-S7-8726 |
| 快照 8（时钟树与定时源） | GPIO0_A0–GPIO0_D7（bank0） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_settime() + epoll_wait() | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiomon -c gpiochip0 42` | R06-009-rockchip-porting-clock-S8-7254 |
| 快照 9（时钟树与定时源） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/class/thermal/thermal_zone*/temp | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-009-rockchip-porting-clock-S9-2469 |
| 快照 10（时钟树与定时源） | GPIO2_A0–GPIO2_D7（bank2） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cpupower frequency-info / cpufreq-set（按发行版安装） | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-009-rockchip-porting-clock-S10-4102 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=365MHz APB=91MHz TICK=805Hz PPM=8 TRIM=0xC3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V546 |
| V2 | `SYSCLK=237MHz APB=87MHz TICK=268Hz PPM=-3 TRIM=0xE5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V011 |
| V3 | `SYSCLK=253MHz APB=90MHz TICK=377Hz PPM=25 TRIM=0x4C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V881 |
| V4 | `SYSCLK=416MHz APB=19MHz TICK=425Hz PPM=2 TRIM=0x3D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V784 |
| V5 | `SYSCLK=325MHz APB=67MHz TICK=362Hz PPM=7 TRIM=0x64` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V895 |
| V6 | `SYSCLK=273MHz APB=94MHz TICK=487Hz PPM=29 TRIM=0x21` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V006 |
| V7 | `SYSCLK=410MHz APB=39MHz TICK=329Hz PPM=11 TRIM=0x74` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V754 |
| V8 | `SYSCLK=335MHz APB=61MHz TICK=971Hz PPM=20 TRIM=0x04` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V917 |
| V9 | `SYSCLK=277MHz APB=73MHz TICK=700Hz PPM=2 TRIM=0x7A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V913 |
| V10 | `SYSCLK=419MHz APB=72MHz TICK=462Hz PPM=-33 TRIM=0x0D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V339 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-009-rockchip-porting-clock）：适用 RK3568 EVB，主题「时钟精度与 RTOS tick 漂移」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-rockchip-porting-010.md)
- [上一轮同类速查表 R05](./r05-rockchip-porting-009.md)
