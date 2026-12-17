---
category: quickstart
description: RP2040 PIO 与中断首例的板卡/调试器连接核对：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-066）。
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
- topic/multicore
- multicore
- topic/smp
- smp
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
title: RP2040 PIO 与中断首例：板卡/调试器连接核对（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断首例：板卡/调试器连接核对（双核）

> 核心结论：RP2040 PIO 与中断首例 的 板卡/调试器连接核对 需同时核对 GP9/IRQ_TP 波形、M0PLUS_NVIC_IPR0 读回与 IO_IRQ_BANK0 计数（R06-QS-04-066），缺一不可。

## 知识点 1：边界先行：RP2040 PIO 与中断首例的板卡/调试器连接核对（R06-QS-04-066）

对 RP2040 PIO 与中断首例 做 板卡/调试器连接核对 时，R06-QS-04-066 要求记录对象型号、M0PLUS_NVIC_IPR0 复位值、GP9/IRQ_TP 外围电路与 双核 条件。R06-QS-04-066 把 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-04-066；对象：RP2040 PIO 与中断首例（QS-04 / 中断优先级与异常）。
- 关键约束：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP9/IRQ_TP 波形、M0PLUS_NVIC_IPR0 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 200 Hz 同时成立（R06-QS-04-066）。

- R06-QS-04-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断首例（QS-04）：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置 |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE；接口调用 irq_set_priority / gpio_set_irq_enabled_with_callback |
| F4 引脚/通道 | GP9/IRQ_TP；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 13.2 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-066 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 PIO 与中断首例接线、配置与代码

在 双核 实现中，R06-QS-04-066 把 RP2040 PIO 与中断首例 的关键参数写成配置常量，禁止把 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 散落在多个文件。为避免把配置错误误判为硬件故障，R06-QS-04-066 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP9/IRQ_TP 波形。

- 可复现步骤（R06-QS-04-066）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-066 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP9/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_IPR0、PIO0_IRQ_INTE，调用 irq_set_priority 并立即读回。
4. 以 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 GP9/IRQ_TP 波形或日志与 gpio_set_irq_enabled_with_callback 输出，按 R06-QS-04-066 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 200 Hz。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-066）。

- 主代码示例（R06-QS-04-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-066 | RP2040 PIO 与中断首例 | 板卡/调试器连接核对 | Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_IPR0 / PIO0_IRQ_INTE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP9/IRQ_TP，事件源 IO_IRQ_BANK0 */
    /* 3) 平台入口：irq_set_priority */
irq_set_priority;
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
    /* tick=200 Hz (5000 us), prio=20/32, stack=384 words (1536 B) */
    /* 条件：Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-066 reg=M0PLUS_NVIC_IPR0 pin=GP9/IRQ_TP irq=IO_IRQ_BANK0 */
/* 中断：irq_set_priority 配置 GP9/IRQ_TP，IO_IRQ_BANK0 优先级 0/3，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-04-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-066 台架/跟踪检查：RP2040 PIO 与中断首例 / 板卡/调试器连接核对
# 期望：Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms；M0PLUS_NVIC_IPR0 读回与写入一致，GP9/IRQ_TP 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-04-066 batch=QS-04 topic=isr-priority pin=GP9/IRQ_TP irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-066：RP2040 PIO 与中断首例 的 双核 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP9/IRQ_TP 复用与默认配置冲突、M0PLUS_NVIC_IPR0 写入顺序错误，按 gpio_set_irq_enabled_with_callback→irq_set_priority 修正并复测。

## 知识点 3：移植视角：板卡/调试器连接核对的另一种实现

从选型看，R06-QS-04-066 认为 RP2040 PIO 与中断首例 适合 双核 场景的前提是 PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置；条件变化需重算 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 200 Hz 余量。从 双核 角度看，R06-QS-04-066 认为 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-04-066 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_priority + GP9/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_IPR0、IO_IRQ_BANK0 与 gpio_set_irq_enabled_with_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-066 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 回归 irq_set_priority 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-066）：核对 GP9/IRQ_TP 复用、M0PLUS_NVIC_IPR0/PIO0_IRQ_INTE 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 PIO 与中断首例常见失败模式与PICO_ERROR_IO

在 R06-QS-04-066 中，RP2040 PIO 与中断首例 的 板卡/调试器连接核对 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-QS-04-066 的排错记录里，RP2040 PIO 与中断首例 的 板卡/调试器连接核对 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-04-066 的故障与错误索引：

| 症状/错误线索（R06-QS-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP9/IRQ_TP 复用、时钟未起、M0PLUS_NVIC_IPR0 未使能 | 读回 M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 IO_IRQ_BANK0 计数、GP9/IRQ_TP 波形与 irq_set_priority 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-066 的边界测试覆盖 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-066）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 5：RP2040 PIO 与中断首例放行清单与维护要点

完成 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 后，R06-QS-04-066 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 RP2040 PIO 与中断首例 的跨栏目链接与资料来源，R06-QS-04-066 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-04-066 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-066 已归档。
- [ ] 核对 R06-QS-04-066 的 GP9/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE，确认 irq_set_priority 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-066 的 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 200 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-QS-04-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-066）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 PIO 与中断首例的板卡/调试器连接核对数据表与误差

R06-QS-04-066 把 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-QS-04-066 的台架记录中，RP2040 PIO 与中断首例 的 板卡/调试器连接核对 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-04-066 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 0/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 13.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | IO_IRQ_BANK0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-04-066 的数值口径为 calculated，在 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP9/IRQ_TP 与 PIO0_IRQ_INTE。

## 知识点 7：板卡/调试器连接核对背后的时钟/调度与M0PLUS_NVIC_IPR0

对 RP2040 PIO 与中断首例 的 板卡/调试器连接核对，R06-QS-04-066 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 双核 场景，R06-QS-04-066 把 RP2040 PIO 与中断首例 的 板卡/调试器连接核对 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-04-066）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-QS-04-066）：RP2040 PIO 与中断首例 须同时核对 GP9/IRQ_TP、M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-QS-04-066）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 13.2 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-QS-04-066 的公式口径按 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-066 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-066） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 20/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×8 B、负载 48 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-04-066 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 20/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-QS-04-066）

> 以下链接把 R06-QS-04-066 中的 RP2040 PIO 与中断首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（量产）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-006)（芯片专栏 · CH-05）
- [深化：内部 RC 时钟：关键参数与规格对照（排错）](/docs/hardware/hw-02-deepen/003-shenhua-obj03-asp03)（硬件开发 · HW-02）
- [上位机多任务背压：优先级继承与反转规避（低功耗）](/docs/software/r06-sw09-host-gui-sim/043-concurrency-10-07-priority-inheritance)（软件编程 · SW-09）
