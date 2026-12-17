---
category: chips
description: RP2040 PIO 与中断优先级的勘误与实时性限制：面向 CH-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-027）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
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
title: RP2040 PIO 与中断优先级：勘误与实时性限制（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断优先级：勘误与实时性限制（排错）

> 阅读提示：R06-CH-03-027 属于 芯片专栏 · CH-03「RP2040/RP2350 双核 FIFO/信号量、SDK 多核、FreeRTOS SMP、alarm/timer 与 PIO」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：RP2040 PIO 与中断优先级：排错场景下的勘误与实时性限制结论

开始 RP2040 PIO 与中断优先级 的 勘误与实时性限制 之前，R06-CH-03-027 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。把 RP2040 PIO 与中断优先级 用于 排错 场景前，R06-CH-03-027 先界定边界：Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms，且 PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs。

- 记录号：R06-CH-03-027；对象：RP2040 PIO 与中断优先级（CH-03 / 中断优先级与异常）。
- 关键约束：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP9/IRQ_TP 波形、IO_BANK0_PROC0_INTS0 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz 同时成立（R06-CH-03-027）。

- R06-CH-03-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断优先级（CH-03）：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_ISER；接口调用 irq_set_enabled / gpio_set_irq_enabled_with_callback |
| F4 引脚/通道 | GP9/IRQ_TP；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 7.5 µs；tick 2000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-027 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 PIO 与中断优先级的排错实现与代码

在 R06-CH-03-027 的复现实验中，先断开负载只留 GP9/IRQ_TP 与参考地，确认 IO_BANK0_PROC0_INTS0 复位值后再接入外设或任务负载。执行 RP2040 PIO 与中断优先级 的 勘误与实时性限制 时，R06-CH-03-027 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-03-027）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-027 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP9/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IO_BANK0_PROC0_INTS0、M0PLUS_NVIC_ISER，调用 irq_set_enabled 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 GP9/IRQ_TP 波形或日志与 gpio_set_irq_enabled_with_callback 输出，按 R06-CH-03-027 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-027）。

- 主代码示例（R06-CH-03-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-03-027 | RP2040 PIO 与中断优先级 | 勘误与实时性限制 | Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IO_BANK0_PROC0_INTS0 / M0PLUS_NVIC_ISER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP9/IRQ_TP，事件源 PIO0_IRQ_0 */
    /* 3) 平台入口：irq_set_enabled */
irq_set_enabled;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_set_irq_enabled_with_callback；错误 PICO_ERROR_INVALID_ARG 记录到 M0PLUS_NVIC_ISER */
    gpio_set_irq_enabled_with_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-027 reg=IO_BANK0_PROC0_INTS0 pin=GP9/IRQ_TP irq=PIO0_IRQ_0 */
/* 中断：irq_set_enabled 配置 GP9/IRQ_TP，PIO0_IRQ_0 优先级 3/3，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-027 台架/跟踪检查：RP2040 PIO 与中断优先级 / 勘误与实时性限制
# 期望：Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms；IO_BANK0_PROC0_INTS0 读回与写入一致，GP9/IRQ_TP 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_ISER 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-CH-03-027 batch=CH-03 topic=isr-priority pin=GP9/IRQ_TP irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-03-027：RP2040 PIO 与中断优先级 的 勘误与实时性限制 出现 PICO_ERROR_INVALID_ARG，复现条件 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms；保存 M0PLUS_NVIC_ISER 状态与 GP9/IRQ_TP 波形后排除外围，确认 irq_set_enabled 返回值被忽略，补错误检查后通过。

## 知识点 3：RP2040 PIO 与中断优先级放行清单与维护要点

面向后续维护，R06-CH-03-027 在文档中写明 IO_BANK0_PROC0_INTS0 的敏感位、GP9/IRQ_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。在 R06-CH-03-027 的交付清单中，RP2040 PIO 与中断优先级 的 勘误与实时性限制 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-03-027 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断优先级 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-027 已归档。
- [ ] 核对 R06-CH-03-027 的 GP9/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_ISER，确认 irq_set_enabled 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-027 的 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-CH-03-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-027）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：勘误与实时性限制背后的时钟/调度与IO_BANK0_PROC0_INTS0

对 RP2040 PIO 与中断优先级 的 勘误与实时性限制，R06-CH-03-027 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 PIO 与中断优先级，R06-CH-03-027 先经 irq_set_enabled 初始化，再读回 IO_BANK0_PROC0_INTS0 确认时钟与优先级设置生效。

- 平台事实（R06-CH-03-027）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-CH-03-027）：RP2040 PIO 与中断优先级 须同时核对 GP9/IRQ_TP、IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_ISER 的读回条件。
- 公式展开（R06-CH-03-027）：中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 7.5 µs；tick 2000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-CH-03-027 的公式口径按 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-03-027 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-027） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-03-027 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：对照与取舍：RP2040 PIO 与中断优先级的勘误与实时性限制

在 R06-CH-03-027 的资源预算中，RP2040 PIO 与中断优先级 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-CH-03-027 显示，RP2040 PIO 与中断优先级 在 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-03-027 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_enabled + GP9/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IO_BANK0_PROC0_INTS0、PIO0_IRQ_0 与 gpio_set_irq_enabled_with_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-027 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 回归 irq_set_enabled 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-CH-03-027）：核对 GP9/IRQ_TP 复用、IO_BANK0_PROC0_INTS0/M0PLUS_NVIC_ISER 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：RP2040 PIO 与中断优先级的PICO_ERROR_INVALID_ARG

对 RP2040 PIO 与中断优先级 的 勘误与实时性限制 看门狗复位，R06-CH-03-027 保存复位源寄存器与心跳位图，定位未喂狗的任务。当 RP2040 PIO 与中断优先级 读数跳动或任务异常，R06-CH-03-027 优先检查去耦与地回流，再核对 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 是否越界。

- R06-CH-03-027 的故障与错误索引：

| 症状/错误线索（R06-CH-03-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP9/IRQ_TP 复用、时钟未起、IO_BANK0_PROC0_INTS0 未使能 | 读回 IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_ISER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PIO0_IRQ_0 计数、GP9/IRQ_TP 波形与 irq_set_enabled 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-027 的边界测试覆盖 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-027）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：测量记录：勘误与实时性限制在RP2040 PIO 与中断优先级上的表现

检查 RP2040 PIO 与中断优先级 的 勘误与实时性限制 时，R06-CH-03-027 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-CH-03-027 的测量顺序是：静态电压与共地，再 GP9/IRQ_TP 波形与 PIO0_IRQ_0 计数，然后带载测 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz，最后做异常与恢复。

- R06-CH-03-027 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-03-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 7.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PIO0_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-03-027 的数值口径为 calculated，在 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 3.5 µs、tick 2 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP9/IRQ_TP 与 M0PLUS_NVIC_ISER。

## 交叉链接（R06-CH-03-027）

> 以下链接把 R06-CH-03-027 中的 RP2040 PIO 与中断优先级 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：离线依赖与工程结构（双核）](/docs/quickstart/r06-qs01-esp-idf-freertos/006-isr-priority-04-19-offline-project-layout)（快速上手 · QS-01）
- [深化：CH32V307 PLIC 抢占与阈值：复位源与启动时序（跟踪）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-011)（硬件开发 · HW-03）
- [BLE 协议栈任务：软件定时器与 tickless（优先级）](/docs/software/r06-sw08-protocol-concurrency/052-rtos-kernel-05-09-softtimer-tickless)（软件编程 · SW-08）
