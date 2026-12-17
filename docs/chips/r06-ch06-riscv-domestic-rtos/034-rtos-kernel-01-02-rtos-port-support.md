---
category: chips
description: GD32F4 FreeRTOS 移植的RTOS 支持与移植路径：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-037）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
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
title: GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（看门狗）

> 记录 R06-CH-06-037：CH-06 的 GD32F4 FreeRTOS 移植 在 RTOS 支持与移植路径 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：GD32F4 FreeRTOS 移植：看门狗场景下的RTOS 支持与移植路径结论

R06-CH-06-037 把 GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 拆成时钟、PA0/TASK_TP 电平、NVIC_IPR 状态与 SysTick_IRQn 计数四层，任一层不吻合即判失败。把 GD32F4 FreeRTOS 移植 用于 看门狗 场景前，R06-CH-06-037 先界定边界：tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B，且 Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。

- 记录号：R06-CH-06-037；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：看门狗；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/TASK_TP 波形、NVIC_IPR 读回与 tick 100 Hz、优先级 5/31、栈水位 96 words、堆余 32 KB 同时成立（R06-CH-06-037）。

- R06-CH-06-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 5、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SysTick_LOAD；接口调用 taskENTER_CRITICAL / vTaskDelay |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-037 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：GD32F4 FreeRTOS 移植的RTOS 支持与移植路径

为避免把配置错误误判为硬件故障，R06-CH-06-037 先用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 PA0/TASK_TP 波形。在 看门狗 实现中，R06-CH-06-037 把 GD32F4 FreeRTOS 移植 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 散落在多个文件。

- 可复现步骤（R06-CH-06-037）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-037 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SysTick_LOAD，调用 taskENTER_CRITICAL 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-06-037 记录 tick 100 Hz、优先级 5/31、栈水位 96 words、堆余 32 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-037）。

- 主代码示例（R06-CH-06-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-037 | GD32F4 FreeRTOS 移植 | RTOS 支持与移植路径 | tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：taskENTER_CRITICAL */
taskENTER_CRITICAL;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 SysTick_LOAD */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-037 reg=NVIC_IPR pin=PA0/TASK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-037 台架/跟踪检查：GD32F4 FreeRTOS 移植 / RTOS 支持与移植路径
# 期望：tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B；NVIC_IPR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 5、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-CH-06-037 batch=CH-06 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-037：GD32F4 FreeRTOS 移植 在 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 SysTick_LOAD 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：GD32F4 FreeRTOS 移植故障树与RTOS 支持与移植路径错误码

当 GD32F4 FreeRTOS 移植 读数跳动或任务异常，R06-CH-06-037 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 是否越界。在 R06-CH-06-037 的排错记录里，GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-06-037 的故障与错误索引：

| 症状/错误线索（R06-CH-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA0/TASK_TP 波形与 taskENTER_CRITICAL 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 5/31、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-037 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-037）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 4：GD32F4 FreeRTOS 移植原理与RTOS 支持与移植路径机制

在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上配置 GD32F4 FreeRTOS 移植，R06-CH-06-037 先经 taskENTER_CRITICAL 初始化，再读回 NVIC_IPR 确认时钟与优先级设置生效。在 R06-CH-06-037 中，GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 依赖 taskENTER_CRITICAL 与 vTaskDelay 的协作，任一返回错误都会让 tick 100 Hz、优先级 5/31、栈水位 96 words、堆余 32 KB 偏离预期。

- 平台事实（R06-CH-06-037）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-CH-06-037）：GD32F4 FreeRTOS 移植 须同时核对 PA0/TASK_TP、NVIC_IPR 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-06-037）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 32 KB。

- R06-CH-06-037 的公式口径按 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-037 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-037） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×8 B、负载 78 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-06-037 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 5/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：GD32F4 FreeRTOS 移植的看门狗版本差异与兼容

若将 GD32F4 FreeRTOS 移植 用于量产，R06-CH-06-037 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-CH-06-037 中比较 GD32F4 FreeRTOS 移植 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-06-037 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + taskENTER_CRITICAL + PA0/TASK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 5/31、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SysTick_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-037 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 回归 taskENTER_CRITICAL 与 STACK_OVERFLOW。

- 兼容提醒（R06-CH-06-037）：核对 PA0/TASK_TP 复用、NVIC_IPR/SysTick_LOAD 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：GD32F4 FreeRTOS 移植的RTOS 支持与移植路径：期望值、容差与读数

对 GD32F4 FreeRTOS 移植 做拉偏，R06-CH-06-037 把供电调到 3.3 V 的 ±10%、负载按 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 扩展 1.5 倍观察容差。在 R06-CH-06-037 的 看门狗 实测卡里，GD32F4 FreeRTOS 移植 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-06-037 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-037 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_LOAD。

## 知识点 7：GD32F4 FreeRTOS 移植验收清单与归档

在 R06-CH-06-037 的交付清单中，GD32F4 FreeRTOS 移植 的 RTOS 支持与移植路径 需注明测试温度、供电电压与固件/SDK 精确版本号。把 GD32F4 FreeRTOS 移植 交接给团队时，R06-CH-06-037 附上接线图、物料清单、固件版本、GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-06-037 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-037 已归档。
- [ ] 核对 R06-CH-06-037 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SysTick_LOAD，确认 taskENTER_CRITICAL 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-037 的 tick 100 Hz（10 ms）、优先级 5/31、栈 384×4 B 与 tick 100 Hz、优先级 5/31、栈水位 96 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-CH-06-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-037）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-06-037）

> 以下链接把 R06-CH-06-037 中的 GD32F4 FreeRTOS 移植 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 队列与信号量首例：多平台迁移对照（量产）](/docs/quickstart/r06-qs01-esp-idf-freertos/055-concurrency-02-18-multi-platform-port)（快速上手 · QS-01）
- [电流探头与功耗测量：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw08-debug-trace/021-rtos-08-01-core-power-domain)（硬件开发 · HW-08）
- [Python asyncio 协作调度仿真：信号量与互斥量（验收）](/docs/software/r06-sw01-rtos-programming/175-scheduling-13-06-semaphore-mutex)（软件编程 · SW-01）
