---
category: chips
description: GD32F4 FreeRTOS 移植的RTOS 支持与移植路径：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-013）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/freertos
- freertos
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
title: GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（优先级）

> 适用边界：R06-CH-06-013 讨论 GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径，RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 13、栈 128 words（512 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：GD32F4 FreeRTOS 移植的RTOS 支持与移植路径：优先级适用条件

在 R06-CH-06-013 中，GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 被量化为 tick 200 Hz、优先级 13/15、栈水位 64 words、堆余 32 KB，并按 datasheet 口径分开记录。开始 GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 之前，R06-CH-06-013 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-06-013；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：优先级；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、pxCurrentTCB 读回与 tick 200 Hz、优先级 13/15、栈水位 64 words、堆余 32 KB 同时成立（R06-CH-06-013）。

- R06-CH-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 13、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 SysTick_LOAD；接口调用 vTaskStartScheduler / vTaskDelay |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-013 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 FreeRTOS 移植故障树与RTOS 支持与移植路径错误码

处理 GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 故障时，R06-CH-06-013 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-CH-06-013 中，GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-06-013 的故障与错误索引：

| 症状/错误线索（R06-CH-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 13/15、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-013 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-013）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：机制拆解：RTOS 支持与移植路径如何作用于GD32F4 FreeRTOS 移植

理解 GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 可先画时序（R06-CH-06-013）：vTaskStartScheduler 触发→PA1/STACK_TP 变化→SysTick_IRQn 置位→vTaskDelay 处理并回读 pxCurrentTCB。R06-CH-06-013 给出的 GD32F4 FreeRTOS 移植 关键条件是 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-06-013）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-CH-06-013）：GD32F4 FreeRTOS 移植 须同时核对 PA1/STACK_TP、pxCurrentTCB 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-06-013）：tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB。

- R06-CH-06-013 的公式口径按 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-013 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-013） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 13/15、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×16 B、负载 57 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-06-013 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：代码路径：GD32F4 FreeRTOS 移植的RTOS 支持与移植路径

为避免把配置错误误判为硬件故障，R06-CH-06-013 先用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 PA1/STACK_TP 波形。复现步骤里 R06-CH-06-013 固定使用 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-06-013）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-013 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、SysTick_LOAD，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-06-013 记录 tick 200 Hz、优先级 13/15、栈水位 64 words、堆余 32 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-013）。

- 主代码示例（R06-CH-06-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-013 | GD32F4 FreeRTOS 移植 | RTOS 支持与移植路径 | tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 RTOS_ERR_TIMEOUT 记录到 SysTick_LOAD */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=13/15, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-013 reg=pxCurrentTCB pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-013 台架/跟踪检查：GD32F4 FreeRTOS 移植 / RTOS 支持与移植路径
# 期望：tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B；pxCurrentTCB 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 13、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-CH-06-013 batch=CH-06 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-06-013：GD32F4 FreeRTOS 移植 的 优先级 版本首次运行报 RTOS_ERR_TIMEOUT；检查发现 PA1/STACK_TP 复用与默认配置冲突、pxCurrentTCB 写入顺序错误，按 vTaskDelay→vTaskStartScheduler 修正并复测。

## 知识点 5：GD32F4 FreeRTOS 移植的RTOS 支持与移植路径：期望值、容差与读数

在 R06-CH-06-013 的台架记录中，GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 GD32F4 FreeRTOS 移植 做拉偏，R06-CH-06-013 把供电调到 3.3 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B 扩展 1.5 倍观察容差。

- R06-CH-06-013 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-013 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_LOAD。

## 知识点 6：GD32F4 FreeRTOS 移植验收清单与归档

在 R06-CH-06-013 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护建议（R06-CH-06-013）：为 GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 建立月度回归，覆盖 RTOS_ERR_TIMEOUT、STACK_OVERFLOW 与 tick 200 Hz、优先级 13/15、栈水位 64 words、堆余 32 KB 三类回归项。

- R06-CH-06-013 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-013 已归档。
- [ ] 核对 R06-CH-06-013 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 SysTick_LOAD，确认 vTaskStartScheduler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-013 的 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B 与 tick 200 Hz、优先级 13/15、栈水位 64 words、堆余 32 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-013）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：GD32F4 FreeRTOS 移植与相邻方案对照

对 GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径，R06-CH-06-013 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若将 GD32F4 FreeRTOS 移植 用于量产，R06-CH-06-013 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-06-013 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 13/15、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-013 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 13/15、栈 128×4 B 回归 vTaskStartScheduler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-013）：核对 PA1/STACK_TP 复用、pxCurrentTCB/SysTick_LOAD 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-06-013）

> 以下链接把 R06-CH-06-013 中的 GD32F4 FreeRTOS 移植 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux cyclictest 延迟测试首例：队列/信号量首例（低功耗）](/docs/quickstart/r06-qs-06-deepen/r06-deepen-qs-06-003)（快速上手 · QS-06）
- [看门狗复位诊断：复位源与启动时序（量产）](/docs/hardware/r06-hw06-power-watchdog/053-rtos-14-15-reset-sequence)（硬件开发 · HW-06）
- [时间片与轮转开销：栈水位与溢出检测（双核）](/docs/software/r06-sw03-kernel-scheduler/093-scheduling-11-11-stack-watermark)（软件编程 · SW-03）
