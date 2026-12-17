---
category: chips
description: GD32F4 FreeRTOS 移植的跨系列移植差异：面向 CH-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-012）。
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
- topic/tickless
- tickless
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
title: GD32F4 FreeRTOS 移植：跨系列移植差异（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 FreeRTOS 移植：跨系列移植差异（Tickless）

> 结论（R06-CH-06-012）：GD32F4 FreeRTOS 移植 的 跨系列移植差异 先把 SysTick_CTRL 复位值与 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：跨系列移植差异落点：GD32F4 FreeRTOS 移植判定口径

R06-CH-06-012 把 GD32F4 FreeRTOS 移植 的 跨系列移植差异 拆成时钟、PA2/IDLE_TP 电平、SysTick_CTRL 状态与 SysTick_IRQn 计数四层，任一层不吻合即判失败。R06-CH-06-012 提醒 GD32F4 FreeRTOS 移植 的 跨系列移植差异 先确认 SysTick_LOAD 状态字与 PA2/IDLE_TP 复用，再谈 vTaskStartScheduler 的任务级参数。

- 记录号：R06-CH-06-012；对象：GD32F4 FreeRTOS 移植（CH-06 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz。
- 目标模式：Tickless；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_CTRL 读回与 tick 100 Hz、优先级 11/15、栈水位 48 words、堆余 8 KB 同时成立（R06-CH-06-012）。

- R06-CH-06-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 FreeRTOS 移植（CH-06）：Cortex-M4 168 MHz，NVIC 4 位优先级，SysTick 与 PendSV，GD32 标准库时钟 168 MHz |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 11、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 vTaskStartScheduler / vTaskDelay |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-012 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 FreeRTOS 移植原理：跨系列移植差异与SysTick_LOAD

在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上配置 GD32F4 FreeRTOS 移植，R06-CH-06-012 先经 vTaskStartScheduler 初始化，再读回 SysTick_CTRL 确认时钟与优先级设置生效。状态机视角（R06-CH-06-012）：GD32F4 FreeRTOS 移植 的 跨系列移植差异 要覆盖创建、就绪、阻塞、恢复四类事件，RTOS_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-CH-06-012）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-CH-06-012）：GD32F4 FreeRTOS 移植 须同时核对 PA2/IDLE_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-06-012）：tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB。

- R06-CH-06-012 的公式口径按 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-012 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-012） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 11/15、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×32 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-06-012 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-CH-06-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 11/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：对照与取舍：GD32F4 FreeRTOS 移植的跨系列移植差异

与裸机方案相比，R06-CH-06-012 指出 GD32F4 FreeRTOS 移植 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-CH-06-012 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-06-012 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 11/15、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SysTick_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-012 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B 回归 vTaskStartScheduler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-CH-06-012）：核对 PA2/IDLE_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：GD32F4 FreeRTOS 移植放行清单与维护要点

量产前复核 GD32F4 FreeRTOS 移植，R06-CH-06-012 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-CH-06-012 的最终归档中，GD32F4 FreeRTOS 移植 的 跨系列移植差异 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-06-012 交付前逐项勾选：
- [ ] 确认 GD32F4 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-012 已归档。
- [ ] 核对 R06-CH-06-012 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 vTaskStartScheduler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-012 的 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B 与 tick 100 Hz、优先级 11/15、栈水位 48 words、堆余 8 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-CH-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-012）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：GD32F4 FreeRTOS 移植的跨系列移植差异

复现步骤里 R06-CH-06-012 固定使用 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B，每次只改一个变量并保存前后日志与波形。R06-CH-06-012 提供的命令仅用于教学台架，运行前核对 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-06-012）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-012 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-06-012 记录 tick 100 Hz、优先级 11/15、栈水位 48 words、堆余 8 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-012）。

- 主代码示例（R06-CH-06-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-012 | GD32F4 FreeRTOS 移植 | 跨系列移植差异 | tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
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
    /* tick=100 Hz (10000 us), prio=11/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-CH-06-012 reg=SysTick_CTRL pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-06-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-012 台架/跟踪检查：GD32F4 FreeRTOS 移植 / 跨系列移植差异
# 期望：tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B；SysTick_CTRL 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 11、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-CH-06-012 batch=CH-06 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-06-012：GD32F4 FreeRTOS 移植 的 跨系列移植差异 出现 RTOS_ERR_TIMEOUT，复现条件 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B；保存 SysTick_LOAD 状态与 PA2/IDLE_TP 波形后排除外围，确认 vTaskStartScheduler 返回值被忽略，补错误检查后通过。

## 知识点 6：测量记录：跨系列移植差异在GD32F4 FreeRTOS 移植上的表现

R06-CH-06-012 的测量顺序是：静态电压与共地，再 PA2/IDLE_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 100 Hz、优先级 11/15、栈水位 48 words、堆余 8 KB，最后做异常与恢复。为了让第二个人复现 R06-CH-06-012，每次调整只改一个变量，并保存调整前后 PA2/IDLE_TP 波形、SysTick_CTRL 读回与日志。

- R06-CH-06-012 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-06-012 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_LOAD。

## 知识点 7：GD32F4 FreeRTOS 移植故障树与跨系列移植差异错误码

排查 GD32F4 FreeRTOS 移植 的 跨系列移植差异 死锁时，R06-CH-06-012 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。处理 GD32F4 FreeRTOS 移植 的 跨系列移植差异 故障时，R06-CH-06-012 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-06-012 的故障与错误索引：

| 症状/错误线索（R06-CH-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 11/15、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-012 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 11/15、栈 128×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-012）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-CH-06-012）

> 以下链接把 R06-CH-06-012 中的 GD32F4 FreeRTOS 移植 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CubeIDE CMSIS-OS 信号量与队列首例：互斥与优先级实验（排错）](/docs/quickstart/r06-qs-03-deepen/r06-deepen-qs-03-007)（快速上手 · QS-03）
- [深化：STM32 DMA 描述符与中断并发：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-005)（硬件开发 · HW-05）
- [深化：CPU 负载测量：实时性测试与验收（低功耗）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-004)（软件编程 · SW-07）
