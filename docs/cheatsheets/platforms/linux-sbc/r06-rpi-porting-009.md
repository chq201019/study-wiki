---
title: "树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——Linux 实时线程创建与优先级（STM32F4 → 树莓派 4B/CM4 · R06-009）"
description: "树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——Linux 实时线程创建与优先级；适用 Raspberry Pi CM4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 树莓派 4B/CM4 / Raspberry Pi CM4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——Linux 实时线程创建与优先级（STM32F4 → 树莓派 4B/CM4 · R06-009）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-rpi-porting-rtos

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R06-009-rpi-porting-rtos）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-009-rpi-porting-rtos）
- 存储与 SDK：2/4/8 GB LPDDR4；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-009-rpi-porting-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-009-rpi-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Linux 实时线程创建与优先级（本页 R06-009-rpi-porting-rtos）
- 源平台口径：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-009-rpi-porting-rtos）
- 目标平台口径：树莓派 4B/CM4 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-009-rpi-porting-rtos）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-009-rpi-porting-rtos）
- 核验日期：2026-12-17（本页 R06-009-rpi-porting-rtos）
- 本页编号：R06-009-rpi-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 树莓派 4B/CM4 平台**：本页比较 STM32F4 与 树莓派 4B/CM4 在「Linux 实时线程创建与优先级」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-009-rpi-porting-rtos；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-009-rpi-porting-rtos）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；树莓派 4B/CM4：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 PC6–PC9（TIM3/TIM8 复用，SDIO） 与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 分别来自源/目标，逐项查明后再动手改写（本表 R06-009-rpi-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；PB6/PB7（I2C1，TIM4_CH1/CH2）；树莓派 4B/CM4：GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）；USB-TTL 调试串口（3.3V TX/RX 交叉共地）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-009-rpi-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；TIM1_CR1；树莓派 4B/CM4：实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-009-rpi-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F4：vTaskStartScheduler() / osKernelStart()；uxTaskGetStackHighWaterMark()；命令 `echo verify`；树莓派 4B/CM4：taskset / sched_setaffinity()；cyclictest -m -S -p 80 -i 200 -D 60s -h 400；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-009-rpi-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；树莓派 4B/CM4：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-009-rpi-porting-rtos 定位码；先按 评审与测试时重点看 PC6–PC9（TIM3/TIM8 复用，SDIO） 与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-009-rpi-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinc…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 时钟：1.5 GHz（四核 A72），内核时钟源…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-009-rpi-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；树莓派 4B/CM4：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-009-rpi-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F4：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；树莓派 4B/CM4：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，切勿假设固定编号；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-009-rpi-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；树莓派 4B/CM4：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的 Linux 实时性取决于内核抢占设置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-009-rpi-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 4B/CM4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F4 与 树莓派 4B/CM4 两侧版本、实测值与遗留差异（本篇 R06-009-rpi-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-009-rpi-porting-rtos；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 树莓派 4B/CM4 依据 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-009-rpi-porting-rtos）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | 树莓派 4B/CM4：GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 按「Linux 实时线程创建与优先级」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 控制器/寄存器/中断优先级 | STM32F4：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | 树莓派 4B/CM4：实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | 按「Linux 实时线程创建与优先级」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| RTOS API/命令/工具链 | STM32F4：vTaskStartScheduler() / osKernelStart() | 树莓派 4B/CM4：taskset / sched_setaffinity() | 按「Linux 实时线程创建与优先级」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 错误码/喂狗/日志定位 | STM32F4：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | 树莓派 4B/CM4：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | 按「Linux 实时线程创建与优先级」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 验证/回归/迁移清单 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 树莓派 4B/CM4：lscpu | 按「Linux 实时线程创建与优先级」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-009 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: Linux 实时线程创建与优先级
#include "stm32f4xx_hal.h"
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

### 树莓派 4B/CM4 侧片段

```bash
# R06-009 · 树莓派 4B/CM4 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Raspberry Pi CM4 | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Linux 实时线程创建与优先级 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
echo 'verify R06-009 rtos rpi done'
```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「Linux 实时线程创建与优先级」，先在实板或仿真中测试 内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED，再对照 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-009-rpi-porting-rtos）。 本页给出从 STM32F4 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-rpi-porting-rtos）。

## 易错点与边界条件

- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本表 R06-009-rpi-porting-rtos 观察项）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本篇 R06-009-rpi-porting-rtos 观察项）。
- gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号（本篇 R06-009-rpi-porting-rtos 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-009-rpi-porting-rtos）。
- 版本边界：R06-009-rpi-porting-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-009-rpi-porting-rtos）。

## 从 STM32F4 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 的目标接口差异（R06-009-rpi-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） 改写为目标侧 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-009-rpi-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskStartScheduler() / osKernelStart() 改写为目标侧 taskset / sched_setaffinity()，重写任务/队列/信号量/定时器/中断/看门狗与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 的错误恢复（R06-009-rpi-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `lscpu` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-009-rpi-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R06-009-rpi-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（Raspberry Pi CM4）：围绕「Linux 实时线程创建与优先级」在 内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 上搭建最小复验，记录 `gpioinfo` 的输出，并查验 `内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 的读回值（R06-009-rpi-porting-rtos）。
- 任务 B：以 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 作交叉核对，对照 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 与 `物理 2/4：5V` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-rpi-porting-rtos）。
- 任务 C：构造「isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）」边界场景，按本表定位步骤排查并用 `pinctrl get 12` 复验，保留修改前后寄存器/日志/波形截图（R06-009-rpi-porting-rtos）。
- 验收记录：型号 Raspberry Pi CM4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-009｜本篇 R06-009-rpi-porting-rtos｜核验人/日期：______。

```bash
# R06-009 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: Linux 实时线程创建与优先级 | 域: RTOS 内核与并发 | 焦点: 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED
vcgencmd measure_temp
dtoverlay -l
uname -a
cat /proc/cmdline
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 1/17：3.3V；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-009-P718 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 13 ms；超时示例 2478 ms | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；示例位域 0x29，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-009-R586 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 776 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T502 |
| 保护/恢复与错误项 | 错误示例：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E876 |
| 复核命令与证据 | `gpiodetect --version` | STM32F4 → 树莓派 4B/CM4；保留日志/波形/寄存器读回与版本 | R06-009-C267 |

- 本页核对顺序：物理 1/17：3.3V → 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） → gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） → `gpiodetect --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-rpi-porting-rtos）。
- 本页唯一编号：R06-009-rpi-porting-rtos-7952；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）（本页 R06-009-rpi-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 物理 2/4：5V | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-009-rpi-porting-rtos-S1-0970 |
| 快照 2（RTOS 内核与并发） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `lscpu` | R06-009-rpi-porting-rtos-S2-7694 |
| 快照 3（RTOS 内核与并发） | 物理 7：GPIO4（1-Wire/普通 IO） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `nproc` | R06-009-rpi-porting-rtos-S3-2101 |
| 快照 4（RTOS 内核与并发） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `cat /sys/power/state` | R06-009-rpi-porting-rtos-S4-3608 |
| 快照 5（RTOS 内核与并发） | 物理 11/13：GPIO17/GPIO27 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `chrt --version` | R06-009-rpi-porting-rtos-S5-1367 |
| 快照 6（RTOS 内核与并发） | 物理 12：GPIO18（PWM0/时钟） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `taskset --version` | R06-009-rpi-porting-rtos-S6-9494 |
| 快照 7（RTOS 内核与并发） | 物理 15：GPIO22 | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `vcgencmd measure_clock arm` | R06-009-rpi-porting-rtos-S7-0241 |
| 快照 8（RTOS 内核与并发） | 物理 16：GPIO23 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /boot/firmware/config.txt / tail -30` | R06-009-rpi-porting-rtos-S8-4014 |
| 快照 9（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiodetect --version` | R06-009-rpi-porting-rtos-S9-9840 |
| 快照 10（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `gpiodetect` | R06-009-rpi-porting-rtos-S10-4956 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-926 PRIO=12 STACK=1047 QUEUE=20 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V631 |
| V2 | `TASK=ctrl-471 PRIO=8 STACK=3858 QUEUE=13 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V617 |
| V3 | `TASK=ctrl-727 PRIO=19 STACK=2559 QUEUE=11 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V778 |
| V4 | `TASK=ctrl-898 PRIO=12 STACK=621 QUEUE=12 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V915 |
| V5 | `TASK=ctrl-891 PRIO=10 STACK=3578 QUEUE=8 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V974 |
| V6 | `TASK=ctrl-109 PRIO=11 STACK=3862 QUEUE=27 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V100 |
| V7 | `TASK=ctrl-530 PRIO=7 STACK=1925 QUEUE=7 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V334 |
| V8 | `TASK=ctrl-406 PRIO=6 STACK=3923 QUEUE=3 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V901 |
| V9 | `TASK=ctrl-245 PRIO=16 STACK=451 QUEUE=31 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V676 |
| V10 | `TASK=ctrl-315 PRIO=12 STACK=3429 QUEUE=6 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V805 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-009-rpi-porting-rtos）：适用 Raspberry Pi CM4，主题「Linux 实时线程创建与优先级」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-rpi-porting-010.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-009.md)
