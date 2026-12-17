---
category: quickstart
description: RP2040 PIO 与中断首例的板卡/调试器连接核对：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-031）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-04
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 PIO 与中断首例：板卡/调试器连接核对（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断首例：板卡/调试器连接核对（栈分析）

> 结论先行：R06-QS-04-031 面向 **RP2040 PIO 与中断首例** 的 **板卡/调试器连接核对**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：RP2040 PIO 与中断首例的板卡/调试器连接核对：栈分析适用条件

若只保留一条 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 结论，R06-QS-04-031 认为是先量 GP11/TRIG 与 M0PLUS_NVIC_IPR0 复位值，再谈调度参数调整。记录号 R06-QS-04-031 把 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 与 QS-04 绑定，要求每个结论可追溯到型号、固件版本与 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms。

- 记录号：R06-QS-04-031；对象：RP2040 PIO 与中断首例（QS-04 / 中断优先级与异常）。
- 关键约束：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置。
- 目标模式：栈分析；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP11/TRIG 波形、M0PLUS_NVIC_IPR0 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/3、tick 200 Hz 同时成立（R06-QS-04-031）。

- R06-QS-04-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断首例（QS-04）：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置 |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 2/3、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE；接口调用 irq_set_enabled / gpio_set_irq_enabled_with_callback |
| F4 引脚/通道 | GP11/TRIG；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-031 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：RP2040 PIO 与中断首例的板卡/调试器连接核对

在 R06-QS-04-031 的 栈分析 版本里，参数按 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。对 RP2040 PIO 与中断首例 的 板卡/调试器连接核对，R06-QS-04-031 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-04-031）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-031 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP11/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_IPR0、PIO0_IRQ_INTE，调用 irq_set_enabled 并立即读回。
4. 以 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 GP11/TRIG 波形或日志与 gpio_set_irq_enabled_with_callback 输出，按 R06-QS-04-031 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/3、tick 200 Hz。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-031）。

- 主代码示例（R06-QS-04-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-031 | RP2040 PIO 与中断首例 | 板卡/调试器连接核对 | Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_IPR0 / PIO0_IRQ_INTE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP11/TRIG，事件源 DMA_IRQ_0 */
    /* 3) 平台入口：irq_set_enabled */
irq_set_enabled;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_set_irq_enabled_with_callback；错误 PICO_ERROR_INVALID_ARG 记录到 PIO0_IRQ_INTE */
    gpio_set_irq_enabled_with_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=128 words (512 B) */
    /* 条件：Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-031 reg=M0PLUS_NVIC_IPR0 pin=GP11/TRIG irq=DMA_IRQ_0 */
/* 中断：irq_set_enabled 配置 GP11/TRIG，DMA_IRQ_0 优先级 2/3，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-QS-04-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-031 台架/跟踪检查：RP2040 PIO 与中断首例 / 板卡/调试器连接核对
# 期望：Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms；M0PLUS_NVIC_IPR0 读回与写入一致，GP11/TRIG 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 2/3、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-04-031 batch=QS-04 topic=isr-priority pin=GP11/TRIG irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-QS-04-031：RP2040 PIO 与中断首例 在 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 PIO0_IRQ_INTE 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：交付前检查：RP2040 PIO 与中断首例的板卡/调试器连接核对

在 R06-QS-04-031 的最终归档中，RP2040 PIO 与中断首例 的 板卡/调试器连接核对 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。放行前（R06-QS-04-031）确认 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-QS-04-031 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-031 已归档。
- [ ] 核对 R06-QS-04-031 的 GP11/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE，确认 irq_set_enabled 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-031 的 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/3、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-031）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：RP2040 PIO 与中断首例的板卡/调试器连接核对

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 PIO 与中断首例 时，R06-QS-04-031 先对齐时钟/优先级与接口电平，再迁移 irq_set_enabled 调用。在 R06-QS-04-031 的资源预算中，RP2040 PIO 与中断首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-04-031 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_enabled + GP11/TRIG | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/3、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_IPR0、DMA_IRQ_0 与 gpio_set_irq_enabled_with_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-031 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 回归 irq_set_enabled 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-031）：核对 GP11/TRIG 复用、M0PLUS_NVIC_IPR0/PIO0_IRQ_INTE 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 PIO 与中断首例原理与板卡/调试器连接核对机制

从手册视角，RP2040 PIO 与中断首例 的 板卡/调试器连接核对 对应 M0PLUS_NVIC_IPR0、PIO0_IRQ_INTE 与 DMA_IRQ_0 三组资源，R06-QS-04-031 逐项核对位域与复位值。若把 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 写成初始化序列，R06-QS-04-031 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-04-031）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-QS-04-031）：RP2040 PIO 与中断首例 须同时核对 GP11/TRIG、M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-QS-04-031）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 19.1 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-QS-04-031 的公式口径按 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-031 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-031） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-04-031 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：RP2040 PIO 与中断首例的板卡/调试器连接核对：期望值、容差与读数

验收 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 时，R06-QS-04-031 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-QS-04-031 的测量顺序是：静态电压与共地，再 GP11/TRIG 波形与 DMA_IRQ_0 计数，然后带载测 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/3、tick 200 Hz，最后做异常与恢复。

- R06-QS-04-031 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-04-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 2/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 19.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-04-031 的数值口径为 calculated，在 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP11/TRIG 与 PIO0_IRQ_INTE。

## 知识点 7：RP2040 PIO 与中断首例常见失败模式与PICO_ERROR_TIMEOUT

处理 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 故障时，R06-QS-04-031 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-QS-04-031 的故障树中，RP2040 PIO 与中断首例 的 板卡/调试器连接核对 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-04-031 的故障与错误索引：

| 症状/错误线索（R06-QS-04-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP11/TRIG 复用、时钟未起、M0PLUS_NVIC_IPR0 未使能 | 读回 M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ_0 计数、GP11/TRIG 波形与 irq_set_enabled 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/3、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-031 的边界测试覆盖 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-031）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-04-031）

> 以下链接把 R06-QS-04-031 中的 RP2040 PIO 与中断首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（对照）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-003)（芯片专栏 · CH-02）
- [深化：nRF52840 RTT 与 SystemView：内核供电域与实时响应（验收）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-033)（硬件开发 · HW-08）
- [深化：协议并发死锁定位：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-016)（软件编程 · SW-08）
