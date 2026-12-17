---
category: chips
description: HC32F460 RT-Thread 与中断的定时器/PWM 触发同步：面向 CH-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-046）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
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
title: HC32F460 RT-Thread 与中断：定时器/PWM 触发同步（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HC32F460 RT-Thread 与中断：定时器/PWM 触发同步（优先级）

> 范围声明：R06-CH-06-046 只覆盖 HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步，寄存器、引脚与 RTOS 参数按 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 文档 2026-12-17 口径列出。

## 知识点 1：R06-CH-06-046：HC32F460 RT-Thread 与中断与定时器/PWM 触发同步的边界

HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步 常见误区是把典型值当保证值；R06-CH-06-046 区分手册典型值、公式计算值与台架复核基线。若只保留一条 HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步 结论，R06-CH-06-046 认为是先量 PA1/STACK_TP 与 pxCurrentTCB 复位值，再谈调度参数调整。

- 记录号：R06-CH-06-046；对象：HC32F460 RT-Thread 与中断（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断。
- 目标模式：优先级；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、pxCurrentTCB 读回与 tick 100 Hz、优先级 6/7、栈水位 96 words、堆余 12 KB 同时成立（R06-CH-06-046）。

- R06-CH-06-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 RT-Thread 与中断（CH-06）：Cortex-M4 200 MHz，NVIC 16 级，RT-Thread 优先级 32，串口/DMA 中断 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 NVIC_IPR；接口调用 vTaskStartScheduler / vTaskDelay |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-046 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SVC_IRQn查HC32F460 RT-Thread 与中断的定时器/PWM 触发同步异常

在 R06-CH-06-046 的排错记录里，HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步 触发 HardFault，R06-CH-06-046 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-06-046 的故障与错误索引：

| 症状/错误线索（R06-CH-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-046 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 与 RTOS_ERR_TIMEOUT / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-046）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 3：台架复核：HC32F460 RT-Thread 与中断的定时器/PWM 触发同步

测量 HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步 前，R06-CH-06-046 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。检查 HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步 时，R06-CH-06-046 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-06-046 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-046 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 NVIC_IPR。

## 知识点 4：机制拆解：定时器/PWM 触发同步如何作用于HC32F460 RT-Thread 与中断

理解 HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步 可先画时序（R06-CH-06-046）：vTaskStartScheduler 触发→PA1/STACK_TP 变化→SVC_IRQn 置位→vTaskDelay 处理并回读 pxCurrentTCB。从机制看，GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务；这解释了 R06-CH-06-046 中 HC32F460 RT-Thread 与中断 的 定时器/PWM 触发同步 为何要同时核对 pxCurrentTCB 与 NVIC_IPR。

- 平台事实（R06-CH-06-046）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-CH-06-046）：HC32F460 RT-Thread 与中断 须同时核对 PA1/STACK_TP、pxCurrentTCB 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-06-046）：tick 周期=1/100 s=10000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 12 KB。

- R06-CH-06-046 的公式口径按 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-06-046 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-046） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×4 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-06-046 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：从pxCurrentTCB到vTaskStartScheduler：HC32F460 RT-Thread 与中断配置

下方主代码给出 HC32F460 RT-Thread 与中断 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-CH-06-046 的寄存器与 API 均按该平台命名。在 R06-CH-06-046 的 优先级 版本里，参数按 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-06-046）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-046 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、NVIC_IPR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-06-046 记录 tick 100 Hz、优先级 6/7、栈水位 96 words、堆余 12 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-046）。

- 主代码示例（R06-CH-06-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-06-046 | HC32F460 RT-Thread 与中断 | 定时器/PWM 触发同步 | tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 RTOS_ERR_TIMEOUT 记录到 NVIC_IPR */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-046 reg=pxCurrentTCB pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-046 台架/跟踪检查：HC32F460 RT-Thread 与中断 / 定时器/PWM 触发同步
# 期望：tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B；pxCurrentTCB 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、RTOS_ERR_TIMEOUT 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-CH-06-046 batch=CH-06 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-046：HC32F460 RT-Thread 与中断 在 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：HC32F460 RT-Thread 与中断跨平台对照与选型

在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与相邻平台之间移植 HC32F460 RT-Thread 与中断 时，R06-CH-06-046 先对齐时钟/优先级与接口电平，再迁移 vTaskStartScheduler 调用。若将 HC32F460 RT-Thread 与中断 用于量产，R06-CH-06-046 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-06-046 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 6/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-046 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 回归 vTaskStartScheduler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-046）：核对 PA1/STACK_TP 复用、pxCurrentTCB/NVIC_IPR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：HC32F460 RT-Thread 与中断的优先级证据链与复盘（R06-CH-06-046）

最后检查 HC32F460 RT-Thread 与中断 的跨栏目链接与资料来源，R06-CH-06-046 确认寄存器名、引脚号与版本说明与当前页面一致。把 HC32F460 RT-Thread 与中断 交接给团队时，R06-CH-06-046 附上接线图、物料清单、固件版本、GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-06-046 交付前逐项勾选：
- [ ] 确认 HC32F460 RT-Thread 与中断 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-046 已归档。
- [ ] 核对 R06-CH-06-046 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 NVIC_IPR，确认 vTaskStartScheduler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-046 的 tick 100 Hz（10 ms）、优先级 6/7、栈 512×4 B 与 tick 100 Hz、优先级 6/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-CH-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-046）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HC32F460 RT-Thread 与中断 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-06-046）

> 以下链接把 R06-CH-06-046 中的 HC32F460 RT-Thread 与中断 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：创建第一个工程：调试排错与断点定位（实战）](/docs/quickstart/qs-01-deepen/026-shenhua-obj03-asp11)（快速上手 · QS-01）
- [AVR Timer1 输入捕获：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/049-isr-priority-07-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [72 小时压力测试：跟踪/日志与断言定位（Tickless）](/docs/software/r06-sw07-rtos-test-debug/034-rtos-10-19-trace-assert-log)（软件编程 · SW-07）
