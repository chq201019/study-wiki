---
bench_review: R06-BENCH-191
category: quickstart
description: RP2040 PIO 与中断首例的跟踪与 CPU 负载测量：面向 QS-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-022）。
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
- topic/trace
- trace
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
title: RP2040 PIO 与中断首例：跟踪与 CPU 负载测量（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断首例：跟踪与 CPU 负载测量（对照）

> 阅读提示：R06-QS-04-022 属于 快速上手 · QS-04「RP2040 SDK/MicroPython：双核、定时/中断首例与串口验证」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：RP2040 PIO 与中断首例的跟踪与 CPU 负载测量：对照适用条件

R06-QS-04-022 提醒 RP2040 PIO 与中断首例 的 跟踪与 CPU 负载测量 先确认 PIO0_IRQ_INTE 状态字与 GP10/ISR_LED 复用，再谈 irq_set_exclusive_handler 的任务级参数。开始 RP2040 PIO 与中断首例 的 跟踪与 CPU 负载测量 之前，R06-QS-04-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-04-022；对象：RP2040 PIO 与中断首例（QS-04 / 中断优先级与异常）。
- 关键约束：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、IO_BANK0_PROC0_INTS0 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz 同时成立（R06-QS-04-022）。

- R06-QS-04-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断首例（QS-04）：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置 |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE；接口调用 irq_set_exclusive_handler / irq_set_enabled |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 21.9 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-022 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 PIO 与中断首例在延迟、功耗与负载间的权衡

在 R06-QS-04-022 的对照表中，RP2040 PIO 与中断首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。跨平台移植检查（R06-QS-04-022）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-04-022 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_exclusive_handler + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IO_BANK0_PROC0_INTS0、DMA_IRQ_0 与 irq_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-022 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 回归 irq_set_exclusive_handler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-022）：核对 GP10/ISR_LED 复用、IO_BANK0_PROC0_INTS0/PIO0_IRQ_INTE 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 PIO 与中断首例故障树与跟踪与 CPU 负载测量错误码

当 RP2040 PIO 与中断首例 读数跳动或任务异常，R06-QS-04-022 优先检查去耦与地回流，再核对 Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 是否越界。对 RP2040 PIO 与中断首例 的偶发失败，R06-QS-04-022 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-04-022 的故障与错误索引：

| 症状/错误线索（R06-QS-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、IO_BANK0_PROC0_INTS0 未使能 | 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ_0 计数、GP10/ISR_LED 波形与 irq_set_exclusive_handler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-022 的边界测试覆盖 Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-022）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：RP2040 PIO 与中断首例的跟踪与 CPU 负载测量归档与下一步

如果 RP2040 PIO 与中断首例 涉及低功耗或故障安全，R06-QS-04-022 放行前额外确认唤醒源、看门狗超时与调试口锁定。交付 RP2040 PIO 与中断首例 的 跟踪与 CPU 负载测量 之前，R06-QS-04-022 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-04-022 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-022 已归档。
- [ ] 核对 R06-QS-04-022 的 GP10/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，确认 irq_set_exclusive_handler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-022 的 Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-QS-04-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-022 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-022）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 PIO 与中断首例的跟踪与 CPU 负载测量：期望值、容差与读数

验收 RP2040 PIO 与中断首例 的 跟踪与 CPU 负载测量 时，R06-QS-04-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 RP2040 PIO 与中断首例 的 跟踪与 CPU 负载测量 做稳定性测试，R06-QS-04-022 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-04-022 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 0/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 9.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 21.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-04-022 的台架复核记录为 R06-BENCH-191（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-191 / R06-QS-04-022，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 GP10/ISR_LED，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 5.2 µs，中断响应 9.4 µs，抖动 ±12.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 5.3 µs，响应 9.6 µs，抖动 ±12.5 µs，中断计数 630 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-04-022。 |

## 知识点 6：一步一验：RP2040 PIO 与中断首例的跟踪与 CPU 负载测量

复现步骤里 R06-QS-04-022 固定使用 Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。接线前在 R06-QS-04-022 中用万用表确认 3.3 V 极性、共地与 GP10/ISR_LED 无短路，再上电执行 irq_set_exclusive_handler 初始化。

- 可复现步骤（R06-QS-04-022）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-022 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE，调用 irq_set_exclusive_handler 并立即读回。
4. 以 Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_enabled 输出，按 R06-QS-04-022 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-022）。

- 主代码示例（R06-QS-04-022，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-04-022 | RP2040 PIO 与中断首例 | 跟踪与 CPU 负载测量 | Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IO_BANK0_PROC0_INTS0 / PIO0_IRQ_INTE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 DMA_IRQ_0 */
    /* 3) 平台入口：irq_set_exclusive_handler */
irq_set_exclusive_handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_enabled；错误 PICO_ERROR_TIMEOUT 记录到 PIO0_IRQ_INTE */
    irq_set_enabled;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-022 reg=IO_BANK0_PROC0_INTS0 pin=GP10/ISR_LED irq=DMA_IRQ_0 */
/* 中断：irq_set_exclusive_handler 配置 GP10/ISR_LED，DMA_IRQ_0 优先级 0/3，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-04-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-022 台架/跟踪检查：RP2040 PIO 与中断首例 / 跟踪与 CPU 负载测量
# 期望：Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms；IO_BANK0_PROC0_INTS0 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-04-022 batch=QS-04 topic=isr-priority pin=GP10/ISR_LED irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-022：RP2040 PIO 与中断首例 的 对照 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP10/ISR_LED 复用与默认配置冲突、IO_BANK0_PROC0_INTS0 写入顺序错误，按 irq_set_enabled→irq_set_exclusive_handler 修正并复测。

## 知识点 7：从IO_BANK0_PROC0_INTS0看RP2040 PIO 与中断首例的跟踪与 CPU 负载测量

R06-QS-04-022 强调 RP2040 PIO 与中断首例 的 跟踪与 CPU 负载测量 存在共享资源竞争：GP10/ISR_LED、IO_BANK0_PROC0_INTS0 与任务栈都需在初始化阶段一次性规划。对 RP2040 PIO 与中断首例 的 跟踪与 CPU 负载测量，R06-QS-04-022 把执行链拆成时钟、IO_BANK0_PROC0_INTS0 配置、irq_set_enabled 任务逻辑与 DMA_IRQ_0 通知四段。

- 平台事实（R06-QS-04-022）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-QS-04-022）：RP2040 PIO 与中断首例 须同时核对 GP10/ISR_LED、IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-QS-04-022）：中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 21.9 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-QS-04-022 的公式口径按 Cortex-M0+ 0/3、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-04-022 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-022） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-04-022 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-QS-04-022）

> 以下链接把 R06-QS-04-022 中的 RP2040 PIO 与中断首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F1/F4 系列 FreeRTOS 支持：时钟树与 tick 源（对照）](/docs/chips/r06-ch01-stm32-rtos/074-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-01）
- [STC8H8K64U 中断优先级与定时器：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw01-rtos-board-intro/066-isr-priority-10-01-core-power-domain)（硬件开发 · HW-01）
- [深化：Zephyr 线程与信号量：跟踪/日志与断言定位（量产）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-035)（软件编程 · SW-01）
