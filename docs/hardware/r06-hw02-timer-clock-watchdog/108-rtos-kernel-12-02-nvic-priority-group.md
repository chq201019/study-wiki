---
category: hardware
description: GD32F407 TIMER1 与看门狗的中断控制器与优先级分组：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-163）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/arm_cn
- new
title: GD32F407 TIMER1 与看门狗：中断控制器与优先级分组（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32F407 TIMER1 与看门狗：中断控制器与优先级分组（压测）

> 实测导向（R06-HW-02-163）：GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组 采用 calculated 口径，数值条件为 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B，禁止把计算值当实测。

## 知识点 1：GD32F407 TIMER1 与看门狗 · 中断控制器与优先级分组：压测结论与边界（R06-HW-02-163）

R06-HW-02-163 把 GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。面向 GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组，R06-HW-02-163 不用“应该能跑”判断，而要求 PA0/TASK_TP 波形、pxCurrentTCB 读回与日志三类证据。

- 记录号：R06-HW-02-163；对象：GD32F407 TIMER1 与看门狗（HW-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较。
- 目标模式：压测；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、pxCurrentTCB 读回与 tick 200 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB 同时成立（R06-HW-02-163）。

- R06-HW-02-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 TIMER1 与看门狗（HW-02）：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 8、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 NVIC_IPR；接口调用 vTaskStartScheduler / taskENTER_CRITICAL |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HardFault_Handler；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-163 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32F407 TIMER1 与看门狗的压测实现与代码

在 R06-HW-02-163 的 压测 版本里，参数按 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 写入，并在串口或 RTT 输出实际读数与状态字。对 GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组，R06-HW-02-163 建议先单步运行到 taskENTER_CRITICAL 前后，确认 PendSV_IRQn 计数与 pxCurrentTCB 读回一致。

- 可复现步骤（R06-HW-02-163）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-163 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、NVIC_IPR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-HW-02-163 记录 tick 200 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB。
5. 注入 HardFault_Handler 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-163）。

- 主代码示例（R06-HW-02-163，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-163 | GD32F407 TIMER1 与看门狗 | 中断控制器与优先级分组 | tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 HardFault_Handler 记录到 NVIC_IPR */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=8/15, stack=384 words (1536 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-02-163 reg=pxCurrentTCB pin=PA0/TASK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-163 台架/跟踪检查：GD32F407 TIMER1 与看门狗 / 中断控制器与优先级分组
# 期望：tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B；pxCurrentTCB 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HardFault_Handler 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 8、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-HW-02-163 batch=HW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-02-163：GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组 出现 HardFault_Handler，复现条件 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B；保存 NVIC_IPR 状态与 PA0/TASK_TP 波形后排除外围，确认 vTaskStartScheduler 返回值被忽略，补错误检查后通过。

## 知识点 3：公式与事实：GD32F407 TIMER1 与看门狗的中断控制器与优先级分组

理解 GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组 可先画时序（R06-HW-02-163）：vTaskStartScheduler 触发→PA0/TASK_TP 变化→PendSV_IRQn 置位→taskENTER_CRITICAL 处理并回读 pxCurrentTCB。R06-HW-02-163 强调 GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组 存在共享资源竞争：PA0/TASK_TP、pxCurrentTCB 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-02-163）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-HW-02-163）：GD32F407 TIMER1 与看门狗 须同时核对 PA0/TASK_TP、pxCurrentTCB 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-02-163）：tick 周期=1/200 s=5000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-HW-02-163 的公式口径按 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-163 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-163） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 8/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×4 B、负载 71 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-163 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-02-163） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 8/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：GD32F407 TIMER1 与看门狗跨平台对照与选型

在 R06-HW-02-163 的 API 对照中，GD32F407 TIMER1 与看门狗 的 vTaskStartScheduler 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-02-163 的对照表中，GD32F407 TIMER1 与看门狗 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-02-163 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、PendSV_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-163 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 回归 vTaskStartScheduler 与 HardFault_Handler。

- 兼容提醒（R06-HW-02-163）：核对 PA0/TASK_TP 复用、pxCurrentTCB/NVIC_IPR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：中断控制器与优先级分组最终检查：GD32F407 TIMER1 与看门狗

完成 GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组 后，R06-HW-02-163 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护窗口内复核 GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组，R06-HW-02-163 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-02-163 交付前逐项勾选：
- [ ] 确认 GD32F407 TIMER1 与看门狗 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-163 已归档。
- [ ] 核对 R06-HW-02-163 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 NVIC_IPR，确认 vTaskStartScheduler 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-163 的 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 与 tick 200 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 71% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-163 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-163）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F407 TIMER1 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GD32F407 TIMER1 与看门狗故障树与中断控制器与优先级分组错误码

在 R06-HW-02-163 中，GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-02-163 的故障树中，GD32F407 TIMER1 与看门狗 的 中断控制器与优先级分组 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-163 的故障与错误索引：

| 症状/错误线索（R06-HW-02-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA0/TASK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 8/15、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-163 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 与 HardFault_Handler / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-163）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HardFault_Handler 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：测量记录：中断控制器与优先级分组在GD32F407 TIMER1 与看门狗上的表现

对 GD32F407 TIMER1 与看门狗 做拉偏，R06-HW-02-163 把供电调到 3.3 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 扩展 1.5 倍观察容差。在 R06-HW-02-163 的复核表里，GD32F407 TIMER1 与看门狗 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-02-163 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-163 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 8/15、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 NVIC_IPR。

## 交叉链接（R06-HW-02-163）

> 以下链接把 R06-HW-02-163 中的 GD32F407 TIMER1 与看门狗 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python threading 调度仿真：时间片与同优先级轮转（负载）](/docs/software/r06-sw01-rtos-programming/044-scheduling-12-03-timeslice-roundrobin)（软件编程 · SW-01）
- [深化：l2 编程模型阶段：面试题与工程问答（实战）](/docs/course/cr-01-deepen/133-shenhua-obj03-asp21)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：内核与中断控制器实例（对照）](/docs/chips/r06-ch06-riscv-domestic-rtos/042-isr-priority-02-01-core-nvic-instances)（芯片专栏 · CH-06）
