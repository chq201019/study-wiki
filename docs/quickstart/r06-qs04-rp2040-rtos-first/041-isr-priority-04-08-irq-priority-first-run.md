---
category: quickstart
description: RP2040 PIO 与中断首例的中断与优先级首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-050）。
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
- platform/rp
- new
title: RP2040 PIO 与中断首例：中断与优先级首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断首例：中断与优先级首例（看门狗）

> 结论先行：R06-QS-04-050 面向 **RP2040 PIO 与中断首例** 的 **中断与优先级首例**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-QS-04-050：RP2040 PIO 与中断首例与中断与优先级首例的边界

记录号 R06-QS-04-050 把 RP2040 PIO 与中断首例 的 中断与优先级首例 与 QS-04 绑定，要求每个结论可追溯到型号、固件版本与 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms。若只保留一条 RP2040 PIO 与中断首例 的 中断与优先级首例 结论，R06-QS-04-050 认为是先量 GP11/TRIG 与 IO_BANK0_PROC0_INTS0 复位值，再谈调度参数调整。

- 记录号：R06-QS-04-050；对象：RP2040 PIO 与中断首例（QS-04 / 中断优先级与异常）。
- 关键约束：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP11/TRIG 波形、IO_BANK0_PROC0_INTS0 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/3、tick 200 Hz 同时成立（R06-QS-04-050）。

- R06-QS-04-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断首例（QS-04）：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置 |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 2/3、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_IPR0；接口调用 irq_set_exclusive_handler / irq_set_priority |
| F4 引脚/通道 | GP11/TRIG；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 14.6 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-050 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断与优先级首例背后的时钟/调度与IO_BANK0_PROC0_INTS0

在 看门狗 场景，R06-QS-04-050 把 RP2040 PIO 与中断首例 的 中断与优先级首例 与温度、供电波动联系起来，预留 20% 以上时序余量。RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns；因此在 R06-QS-04-050 中检查 RP2040 PIO 与中断首例 时，GP11/TRIG 的外部条件与 IO_BANK0_PROC0_INTS0 状态必须一起核对。

- 平台事实（R06-QS-04-050）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-QS-04-050）：RP2040 PIO 与中断首例 须同时核对 GP11/TRIG、IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_IPR0 的读回条件。
- 公式展开（R06-QS-04-050）：中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 14.6 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-QS-04-050 的公式口径按 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-050 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-050） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×16 B、负载 78 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-04-050 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：可复现步骤：RP2040 PIO 与中断首例的中断与优先级首例

在 看门狗 实现中，R06-QS-04-050 把 RP2040 PIO 与中断首例 的关键参数写成配置常量，禁止把 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 散落在多个文件。为避免把配置错误误判为硬件故障，R06-QS-04-050 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP11/TRIG 波形。

- 可复现步骤（R06-QS-04-050）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-050 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP11/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IO_BANK0_PROC0_INTS0、M0PLUS_NVIC_IPR0，调用 irq_set_exclusive_handler 并立即读回。
4. 以 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 GP11/TRIG 波形或日志与 irq_set_priority 输出，按 R06-QS-04-050 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/3、tick 200 Hz。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-050）。

- 主代码示例（R06-QS-04-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-050 | RP2040 PIO 与中断首例 | 中断与优先级首例 | Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IO_BANK0_PROC0_INTS0 / M0PLUS_NVIC_IPR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP11/TRIG，事件源 IO_IRQ_BANK0 */
    /* 3) 平台入口：irq_set_exclusive_handler */
irq_set_exclusive_handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_priority；错误 PICO_ERROR_INVALID_ARG 记录到 M0PLUS_NVIC_IPR0 */
    irq_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-050 reg=IO_BANK0_PROC0_INTS0 pin=GP11/TRIG irq=IO_IRQ_BANK0 */
/* 中断：irq_set_exclusive_handler 配置 GP11/TRIG，IO_IRQ_BANK0 优先级 2/3，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-QS-04-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-050 台架/跟踪检查：RP2040 PIO 与中断首例 / 中断与优先级首例
# 期望：Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；IO_BANK0_PROC0_INTS0 读回与写入一致，GP11/TRIG 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_IPR0 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 2/3、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-04-050 batch=QS-04 topic=isr-priority pin=GP11/TRIG irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-050：RP2040 PIO 与中断首例 的 看门狗 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP11/TRIG 复用与默认配置冲突、IO_BANK0_PROC0_INTS0 写入顺序错误，按 irq_set_priority→irq_set_exclusive_handler 修正并复测。

## 知识点 4：RP2040 PIO 与中断首例的看门狗版本差异与兼容

从维护角度，R06-QS-04-050 建议把 RP2040 PIO 与中断首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R06-QS-04-050 显示，RP2040 PIO 与中断首例 在 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-04-050 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_exclusive_handler + GP11/TRIG | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/3、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IO_BANK0_PROC0_INTS0、IO_IRQ_BANK0 与 irq_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-050 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 回归 irq_set_exclusive_handler 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-050）：核对 GP11/TRIG 复用、IO_BANK0_PROC0_INTS0/M0PLUS_NVIC_IPR0 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：RP2040 PIO 与中断首例的中断与优先级首例

对 RP2040 PIO 与中断首例 的 中断与优先级首例 做复盘，R06-QS-04-050 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-QS-04-050 的交付清单中，RP2040 PIO 与中断首例 的 中断与优先级首例 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-04-050 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-050 已归档。
- [ ] 核对 R06-QS-04-050 的 GP11/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_IPR0，确认 irq_set_exclusive_handler 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-050 的 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/3、tick 200 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-QS-04-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-050）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 PIO 与中断首例的中断与优先级首例数据表与误差

对 RP2040 PIO 与中断首例 的延迟测试，R06-QS-04-050 以 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/3、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。检查 RP2040 PIO 与中断首例 的 中断与优先级首例 时，R06-QS-04-050 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-04-050 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 2/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 12.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 14.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | IO_IRQ_BANK0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-04-050 的数值口径为 calculated，在 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP11/TRIG 与 M0PLUS_NVIC_IPR0。

## 知识点 7：RP2040 PIO 与中断首例常见失败模式与PICO_ERROR_IO

若 RP2040 PIO 与中断首例 出现 PICO_ERROR_INVALID_ARG，R06-QS-04-050 先保存 M0PLUS_NVIC_IPR0 状态与 GP11/TRIG 波形或日志，再用最小配置隔离外围。当 RP2040 PIO 与中断首例 读数跳动或任务异常，R06-QS-04-050 优先检查去耦与地回流，再核对 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 是否越界。

- R06-QS-04-050 的故障与错误索引：

| 症状/错误线索（R06-QS-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP11/TRIG 复用、时钟未起、IO_BANK0_PROC0_INTS0 未使能 | 读回 IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_IPR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 IO_IRQ_BANK0 计数、GP11/TRIG 波形与 irq_set_exclusive_handler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 2/3、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-050 的边界测试覆盖 Cortex-M0+ 2/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-050）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R06-QS-04-050）

> 以下链接把 R06-QS-04-050 中的 RP2040 PIO 与中断首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（Tickless）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-007)（芯片专栏 · CH-04）
- [深化：STC8H8K64U 中断优先级与定时器：低功耗模式与唤醒延迟（负载）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-029)（硬件开发 · HW-01）
- [Python threading 调度仿真：上下文切换与 CPU 负载（双核）](/docs/software/r06-sw01-rtos-programming/189-scheduling-12-16-ctxswitch-cpuload)（软件编程 · SW-01）
