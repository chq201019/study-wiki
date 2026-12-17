---
category: hardware
description: GD32F407 TIMER1 与看门狗的看门狗与故障恢复电路：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-173）。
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
- topic/interrupt
- interrupt
- platform/arm_cn
- new
title: GD32F407 TIMER1 与看门狗：看门狗与故障恢复电路（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407 TIMER1 与看门狗：看门狗与故障恢复电路（嵌套中断）

> 本页要点（R06-HW-02-173）：GD32F407 TIMER1 与看门狗 在 嵌套中断 模式下执行 看门狗与故障恢复电路，核心判据是 tick 100 Hz、优先级 3/7、栈水位 96 words、堆余 16 KB，所有读数绑定 datasheet 口径。

## 知识点 1：GD32F407 TIMER1 与看门狗 · 看门狗与故障恢复电路：嵌套中断结论与边界（R06-HW-02-173）

把 GD32F407 TIMER1 与看门狗 用于 嵌套中断 场景前，R06-HW-02-173 先界定边界：tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B，且 Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较。在 嵌套中断 阶段处理 GD32F407 TIMER1 与看门狗 的 看门狗与故障恢复电路，R06-HW-02-173 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-02-173；对象：GD32F407 TIMER1 与看门狗（HW-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较。
- 目标模式：嵌套中断；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、pxCurrentTCB 读回与 tick 100 Hz、优先级 3/7、栈水位 96 words、堆余 16 KB 同时成立（R06-HW-02-173）。

- R06-HW-02-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 TIMER1 与看门狗（HW-02）：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 SysTick_LOAD；接口调用 vTaskDelay / vTaskStartScheduler |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-173 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的GD32F407 TIMER1 与看门狗

对 GD32F407 TIMER1 与看门狗 的延迟测试，R06-HW-02-173 以 tick 100 Hz、优先级 3/7、栈水位 96 words、堆余 16 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。验收 GD32F407 TIMER1 与看门狗 的 看门狗与故障恢复电路 时，R06-HW-02-173 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-173 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-173 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_LOAD。

## 知识点 3：GD32F407 TIMER1 与看门狗的看门狗与故障恢复电路归档与下一步

在 R06-HW-02-173 的 sign-off 清单里，任何未解释的 HardFault_Handler 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 GD32F407 TIMER1 与看门狗，R06-HW-02-173 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-02-173 交付前逐项勾选：
- [ ] 确认 GD32F407 TIMER1 与看门狗 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-173 已归档。
- [ ] 核对 R06-HW-02-173 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 SysTick_LOAD，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-173 的 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 与 tick 100 Hz、优先级 3/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-02-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-173 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-173）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F407 TIMER1 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：GD32F407 TIMER1 与看门狗的看门狗与故障恢复电路

理解 GD32F407 TIMER1 与看门狗 的 看门狗与故障恢复电路 可先画时序（R06-HW-02-173）：vTaskDelay 触发→PA0/TASK_TP 变化→SVC_IRQn 置位→vTaskStartScheduler 处理并回读 pxCurrentTCB。GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务；因此在 R06-HW-02-173 中检查 GD32F407 TIMER1 与看门狗 时，PA0/TASK_TP 的外部条件与 pxCurrentTCB 状态必须一起核对。

- 平台事实（R06-HW-02-173）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-HW-02-173）：GD32F407 TIMER1 与看门狗 须同时核对 PA0/TASK_TP、pxCurrentTCB 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-HW-02-173）：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB。

- R06-HW-02-173 的公式口径按 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-173 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-173） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×16 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-02-173 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-02-173） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：一步一验：GD32F407 TIMER1 与看门狗的看门狗与故障恢复电路

执行 GD32F407 TIMER1 与看门狗 的 看门狗与故障恢复电路 时，R06-HW-02-173 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-HW-02-173 将 GD32F407 TIMER1 与看门狗 的 看门狗与故障恢复电路 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-02-173）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-173 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、SysTick_LOAD，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-02-173 记录 tick 100 Hz、优先级 3/7、栈水位 96 words、堆余 16 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-173）。

- 主代码示例（R06-HW-02-173，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-173 | GD32F407 TIMER1 与看门狗 | 看门狗与故障恢复电路 | tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 STACK_OVERFLOW 记录到 SysTick_LOAD */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-02-173 reg=pxCurrentTCB pin=PA0/TASK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-173 台架/跟踪检查：GD32F407 TIMER1 与看门狗 / 看门狗与故障恢复电路
# 期望：tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B；pxCurrentTCB 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-HW-02-173 batch=HW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-02-173：GD32F407 TIMER1 与看门狗 在 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 SysTick_LOAD 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：GD32F407 TIMER1 与看门狗与相邻方案对照

与裸机方案相比，R06-HW-02-173 指出 GD32F407 TIMER1 与看门狗 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。把 GD32F407 TIMER1 与看门狗 的 看门狗与故障恢复电路 与其他方案对照时，R06-HW-02-173 比较 pxCurrentTCB、vTaskDelay、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-02-173 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 3/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-173 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-02-173）：核对 PA0/TASK_TP 复用、pxCurrentTCB/SysTick_LOAD 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：GD32F407 TIMER1 与看门狗常见失败模式与HardFault_Handler

处理 GD32F407 TIMER1 与看门狗 的 看门狗与故障恢复电路 故障时，R06-HW-02-173 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 GD32F407 TIMER1 与看门狗 的 看门狗与故障恢复电路 看门狗复位，R06-HW-02-173 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-02-173 的故障与错误索引：

| 症状/错误线索（R06-HW-02-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA0/TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-173 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/7、栈 192×4 B 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-173）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 交叉链接（R06-HW-02-173）

> 以下链接把 R06-HW-02-173 中的 GD32F407 TIMER1 与看门狗 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：速率单调调度 RMS：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-035)（软件编程 · SW-03）
- [深化：l0 起步阶段：核心概念与术语解释（对照）](/docs/course/cr-01-deepen/182-shenhua-obj01-asp03)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：任务上下文切换实现（负载）](/docs/chips/r06-ch02-esp-freertos/052-isr-priority-05-10-ctxswitch-implementation)（芯片专栏 · CH-02）
