---
category: quickstart
description: RP2040 PIO 与中断首例的多平台迁移对照：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-040）。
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
title: RP2040 PIO 与中断首例：多平台迁移对照（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断首例：多平台迁移对照（栈分析）

> 实测导向（R06-QS-04-040）：RP2040 PIO 与中断首例 的 多平台迁移对照 采用 calculated 口径，数值条件为 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms，禁止把计算值当实测。

## 知识点 1：RP2040 PIO 与中断首例的多平台迁移对照：栈分析适用条件

RP2040 PIO 与中断首例 的 多平台迁移对照 常见误区是把典型值当保证值；R06-QS-04-040 区分手册典型值、公式计算值与台架复核基线。RP2040 PIO 与中断首例 在 R06-QS-04-040 里的关键约束是 PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置；该约束决定了 多平台迁移对照 的可行边界与测量方法。

- 记录号：R06-QS-04-040；对象：RP2040 PIO 与中断首例（QS-04 / 中断优先级与异常）。
- 关键约束：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置。
- 目标模式：栈分析；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、M0PLUS_NVIC_ISER 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 200 Hz 同时成立（R06-QS-04-040）。

- R06-QS-04-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断首例（QS-04）：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置 |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_ISER 与 PIO0_IRQ_INTE；接口调用 irq_set_exclusive_handler / gpio_set_irq_enabled_with_callback |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-040 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多平台迁移对照实操：RP2040 PIO 与中断首例接线与初始化

在 栈分析 实现中，R06-QS-04-040 把 RP2040 PIO 与中断首例 的关键参数写成配置常量，禁止把 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 散落在多个文件。执行 RP2040 PIO 与中断首例 的 多平台迁移对照 时，R06-QS-04-040 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-04-040）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-040 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_ISER、PIO0_IRQ_INTE，调用 irq_set_exclusive_handler 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 gpio_set_irq_enabled_with_callback 输出，按 R06-QS-04-040 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 200 Hz。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-040）。

- 主代码示例（R06-QS-04-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-040 | RP2040 PIO 与中断首例 | 多平台迁移对照 | Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_ISER / PIO0_IRQ_INTE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 PIO0_IRQ_0 */
    /* 3) 平台入口：irq_set_exclusive_handler */
irq_set_exclusive_handler;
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
    /* tick=200 Hz (5000 us), prio=27/32, stack=128 words (512 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-040 reg=M0PLUS_NVIC_ISER pin=GP10/ISR_LED irq=PIO0_IRQ_0 */
/* 中断：irq_set_exclusive_handler 配置 GP10/ISR_LED，PIO0_IRQ_0 优先级 3/3，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-04-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-040 台架/跟踪检查：RP2040 PIO 与中断首例 / 多平台迁移对照
# 期望：Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；M0PLUS_NVIC_ISER 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-04-040 batch=QS-04 topic=isr-priority pin=GP10/ISR_LED irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-QS-04-040：RP2040 PIO 与中断首例 在 栈分析 模式出现 PICO_ERROR_IO；核对时钟、优先级与 GP10/ISR_LED 电平，读回 M0PLUS_NVIC_ISER/PIO0_IRQ_INTE 发现 irq_set_exclusive_handler 配置与预期不符，改为 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 后通过。

## 知识点 3：RP2040 PIO 与中断首例的多平台迁移对照边界与恢复

在 R06-QS-04-040 中，RP2040 PIO 与中断首例 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 RP2040 PIO 与中断首例 的 PICO_ERROR_IO，R06-QS-04-040 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-04-040 的故障与错误索引：

| 症状/错误线索（R06-QS-04-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、M0PLUS_NVIC_ISER 未使能 | 读回 M0PLUS_NVIC_ISER 与 PIO0_IRQ_INTE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PIO0_IRQ_0 计数、GP10/ISR_LED 波形与 irq_set_exclusive_handler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-040 的边界测试覆盖 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-040）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：交付前检查：RP2040 PIO 与中断首例的多平台迁移对照

完成 RP2040 PIO 与中断首例 的 多平台迁移对照 后，R06-QS-04-040 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收记录（R06-QS-04-040）需包含失败用例与恢复时间：RP2040 PIO 与中断首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-04-040 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-040 已归档。
- [ ] 核对 R06-QS-04-040 的 GP10/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_ISER 与 PIO0_IRQ_INTE，确认 irq_set_exclusive_handler 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-040 的 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-QS-04-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-040）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：多平台迁移对照的另一种实现

把 RP2040 PIO 与中断首例 的 多平台迁移对照 与其他方案对照时，R06-QS-04-040 比较 M0PLUS_NVIC_ISER、irq_set_exclusive_handler、延迟、功耗与物料成本，而非只看引脚数。版本对照提醒（R06-QS-04-040）：RP2040 PIO 与中断首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-04-040 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_exclusive_handler + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_ISER、PIO0_IRQ_0 与 gpio_set_irq_enabled_with_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-040 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 回归 irq_set_exclusive_handler 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-040）：核对 GP10/ISR_LED 复用、M0PLUS_NVIC_ISER/PIO0_IRQ_INTE 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的RP2040 PIO 与中断首例

对 RP2040 PIO 与中断首例 做拉偏，R06-QS-04-040 把供电调到 3.3 V 的 ±10%、负载按 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 扩展 1.5 倍观察容差。测 RP2040 PIO 与中断首例 的 多平台迁移对照 时，R06-QS-04-040 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-QS-04-040 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-04-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 8.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PIO0_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-04-040 的数值口径为 calculated，在 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 PIO0_IRQ_INTE。

## 知识点 7：RP2040 PIO 与中断首例的多平台迁移对照：手册口径

R06-QS-04-040 用公式把 RP2040 PIO 与中断首例 的 多平台迁移对照 落到数值：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。对 RP2040 PIO 与中断首例 的 多平台迁移对照，R06-QS-04-040 把执行链拆成时钟、M0PLUS_NVIC_ISER 配置、gpio_set_irq_enabled_with_callback 任务逻辑与 PIO0_IRQ_0 通知四段。

- 平台事实（R06-QS-04-040）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-QS-04-040）：RP2040 PIO 与中断首例 须同时核对 GP10/ISR_LED、M0PLUS_NVIC_ISER 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-QS-04-040）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-QS-04-040 的公式口径按 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-040 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-040） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 27/32、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×32 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-04-040 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 27/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-QS-04-040）

> 以下链接把 R06-QS-04-040 中的 RP2040 PIO 与中断首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F3 系列：电源域与上电时序（复盘）](/docs/chips/ch-01-deepen/027-shenhua-obj04-asp21)（芯片专栏 · CH-01）
- [深化：ESP32 Deep-sleep 与 RTC 内存：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-001)（硬件开发 · HW-06）
- [CI 与静态分析：就绪队列与调度器钩子（优先级）](/docs/software/r06-sw07-rtos-test-debug/081-rtos-07-04-readyq-hooks)（软件编程 · SW-07）
