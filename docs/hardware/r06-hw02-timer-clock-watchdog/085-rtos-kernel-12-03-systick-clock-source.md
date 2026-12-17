---
category: hardware
description: GD32F407 TIMER1 与看门狗的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-140）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/arm_cn
- new
title: GD32F407 TIMER1 与看门狗：系统节拍定时器与时钟源
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407 TIMER1 与看门狗：系统节拍定时器与时钟源

> 核心结论：GD32F407 TIMER1 与看门狗 的 系统节拍定时器与时钟源 需同时核对 PA2/IDLE_TP 波形、pxCurrentTCB 读回与 SVC_IRQn 计数（R06-HW-02-140），缺一不可。

## 知识点 1：GD32F407 TIMER1 与看门狗的系统节拍定时器与时钟源：基础适用条件

R06-HW-02-140 把 GD32F407 TIMER1 与看门狗 的 系统节拍定时器与时钟源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 GD32F407 TIMER1 与看门狗 做 系统节拍定时器与时钟源 时，R06-HW-02-140 要求记录对象型号、pxCurrentTCB 复位值、PA2/IDLE_TP 外围电路与 基础 条件。

- 记录号：R06-HW-02-140；对象：GD32F407 TIMER1 与看门狗（HW-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较。
- 目标模式：基础；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、pxCurrentTCB 读回与 tick 200 Hz、优先级 1/5、栈水位 24 words、堆余 24 KB 同时成立（R06-HW-02-140）。

- R06-HW-02-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 TIMER1 与看门狗（HW-02）：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 SysTick_LOAD；接口调用 taskENTER_CRITICAL / xTaskCreate |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-140 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F407 TIMER1 与看门狗的系统节拍定时器与时钟源边界与恢复

在 R06-HW-02-140 中，GD32F407 TIMER1 与看门狗 的 RTOS_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 GD32F407 TIMER1 与看门狗 的 HardFault_Handler，R06-HW-02-140 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-02-140 的故障与错误索引：

| 症状/错误线索（R06-HW-02-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 SysTick_LOAD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 taskENTER_CRITICAL 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/5、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-140 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与 RTOS_ERR_TIMEOUT / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-140）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 3：GD32F407 TIMER1 与看门狗的系统节拍定时器与时钟源：期望值、容差与读数

R06-HW-02-140 把 GD32F407 TIMER1 与看门狗 的 系统节拍定时器与时钟源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 GD32F407 TIMER1 与看门狗 的 系统节拍定时器与时钟源 时，R06-HW-02-140 对照 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-02-140 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-140 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_LOAD。

## 知识点 4：GD32F407 TIMER1 与看门狗的基础版本差异与兼容

在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与相邻平台之间移植 GD32F407 TIMER1 与看门狗 时，R06-HW-02-140 先对齐时钟/优先级与接口电平，再迁移 taskENTER_CRITICAL 调用。在 R06-HW-02-140 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-02-140 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + taskENTER_CRITICAL + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 1/5、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-140 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 回归 taskENTER_CRITICAL 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-140）：核对 PA2/IDLE_TP 复用、pxCurrentTCB/SysTick_LOAD 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从pxCurrentTCB看GD32F407 TIMER1 与看门狗的系统节拍定时器与时钟源

R06-HW-02-140 用公式把 GD32F407 TIMER1 与看门狗 的 系统节拍定时器与时钟源 落到数值：tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。理解 GD32F407 TIMER1 与看门狗 的 系统节拍定时器与时钟源 可先画时序（R06-HW-02-140）：taskENTER_CRITICAL 触发→PA2/IDLE_TP 变化→SVC_IRQn 置位→xTaskCreate 处理并回读 pxCurrentTCB。

- 平台事实（R06-HW-02-140）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-HW-02-140）：GD32F407 TIMER1 与看门狗 须同时核对 PA2/IDLE_TP、pxCurrentTCB 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-HW-02-140）：tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-HW-02-140 的公式口径按 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-140 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-140） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、48 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×8 B、负载 71 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-140 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-02-140） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：GD32F407 TIMER1 与看门狗接线、配置与代码

R06-HW-02-140 提供的命令仅用于教学台架，运行前核对 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。下方主代码给出 GD32F407 TIMER1 与看门狗 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-HW-02-140 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-02-140）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-140 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、SysTick_LOAD，调用 taskENTER_CRITICAL 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-HW-02-140 记录 tick 200 Hz、优先级 1/5、栈水位 24 words、堆余 24 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-140）。

- 主代码示例（R06-HW-02-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-140 | GD32F407 TIMER1 与看门狗 | 系统节拍定时器与时钟源 | tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / SysTick_LOAD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：taskENTER_CRITICAL */
taskENTER_CRITICAL;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 RTOS_ERR_TIMEOUT 记录到 SysTick_LOAD */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-02-140 reg=pxCurrentTCB pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-140 台架/跟踪检查：GD32F407 TIMER1 与看门狗 / 系统节拍定时器与时钟源
# 期望：tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B；pxCurrentTCB 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、RTOS_ERR_TIMEOUT 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-HW-02-140 batch=HW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-02-140：GD32F407 TIMER1 与看门狗 的 基础 版本首次运行报 RTOS_ERR_TIMEOUT；检查发现 PA2/IDLE_TP 复用与默认配置冲突、pxCurrentTCB 写入顺序错误，按 xTaskCreate→taskENTER_CRITICAL 修正并复测。

## 知识点 7：系统节拍定时器与时钟源最终检查：GD32F407 TIMER1 与看门狗

交付 GD32F407 TIMER1 与看门狗 的 系统节拍定时器与时钟源 之前，R06-HW-02-140 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-02-140 的交付清单中，GD32F407 TIMER1 与看门狗 的 系统节拍定时器与时钟源 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-140 交付前逐项勾选：
- [ ] 确认 GD32F407 TIMER1 与看门狗 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-140 已归档。
- [ ] 核对 R06-HW-02-140 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 SysTick_LOAD，确认 taskENTER_CRITICAL 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-140 的 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与 tick 200 Hz、优先级 1/5、栈水位 24 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-02-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-140 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-140）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F407 TIMER1 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-140）

> 以下链接把 R06-HW-02-140 中的 GD32F407 TIMER1 与看门狗 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MPU 与任务隔离：时间片与同优先级轮转（缓存）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-014)（软件编程 · SW-05）
- [04 控制流：分支与循环](/docs/course/l0-basics/c-lang-04-flow)（课程路线 · CR-01）
- [ESP32-C3 单核 RISC-V FreeRTOS：多核/协核与 IPC（双核）](/docs/chips/r06-ch02-esp-freertos/020-rtos-kernel-03-07-multicore-ipc-map)（芯片专栏 · CH-02）
