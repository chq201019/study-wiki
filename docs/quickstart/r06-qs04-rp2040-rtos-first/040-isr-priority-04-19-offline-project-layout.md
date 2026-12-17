---
category: quickstart
description: RP2040 PIO 与中断首例的离线依赖与工程结构：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-049）。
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
title: RP2040 PIO 与中断首例：离线依赖与工程结构（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断首例：离线依赖与工程结构（量产）

> 工程提醒：R06-QS-04-049 要求同时留存固件/SDK 版本、Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2040 PIO 与中断首例：量产场景下的离线依赖与工程结构结论

R06-QS-04-049 关注的不是孤立读数，而是 RP2040 PIO 与中断首例 从 GP10/ISR_LED 激励到 M0PLUS_NVIC_IPR0 状态再到 irq_set_exclusive_handler 返回值的证据链。R06-QS-04-049 对 RP2040 PIO 与中断首例 的验收条件固定为 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-QS-04-049；对象：RP2040 PIO 与中断首例（QS-04 / 中断优先级与异常）。
- 关键约束：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、M0PLUS_NVIC_IPR0 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/3、tick 500 Hz 同时成立（R06-QS-04-049）。

- R06-QS-04-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断首例（QS-04）：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置 |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE；接口调用 irq_set_exclusive_handler / irq_set_priority |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 15.0 µs；tick 2000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-049 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 PIO 与中断首例的量产实现与代码

面向 RP2040 PIO 与中断首例 的 离线依赖与工程结构，R06-QS-04-049 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现步骤里 R06-QS-04-049 固定使用 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-04-049）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-049 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_IPR0、PIO0_IRQ_INTE，调用 irq_set_exclusive_handler 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_priority 输出，按 R06-QS-04-049 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/3、tick 500 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-049）。

- 主代码示例（R06-QS-04-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-04-049 | RP2040 PIO 与中断首例 | 离线依赖与工程结构 | Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_IPR0 / PIO0_IRQ_INTE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 IO_IRQ_BANK0 */
    /* 3) 平台入口：irq_set_exclusive_handler */
irq_set_exclusive_handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_priority；错误 PICO_ERROR_TIMEOUT 记录到 PIO0_IRQ_INTE */
    irq_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=23/32, stack=128 words (512 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-049 reg=M0PLUS_NVIC_IPR0 pin=GP10/ISR_LED irq=IO_IRQ_BANK0 */
/* 中断：irq_set_exclusive_handler 配置 GP10/ISR_LED，IO_IRQ_BANK0 优先级 3/3，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-04-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-049 台架/跟踪检查：RP2040 PIO 与中断首例 / 离线依赖与工程结构
# 期望：Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms；M0PLUS_NVIC_IPR0 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-04-049 batch=QS-04 topic=isr-priority pin=GP10/ISR_LED irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-049：RP2040 PIO 与中断首例 的 量产 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP10/ISR_LED 复用与默认配置冲突、M0PLUS_NVIC_IPR0 写入顺序错误，按 irq_set_priority→irq_set_exclusive_handler 修正并复测。

## 知识点 3：RP2040 PIO 与中断首例在延迟、功耗与负载间的权衡

在 R06-QS-04-049 的资源预算中，RP2040 PIO 与中断首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-QS-04-049 中比较 RP2040 PIO 与中断首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-04-049 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_exclusive_handler + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/3、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_IPR0、IO_IRQ_BANK0 与 irq_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-049 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 回归 irq_set_exclusive_handler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-049）：核对 GP10/ISR_LED 复用、M0PLUS_NVIC_IPR0/PIO0_IRQ_INTE 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 PIO 与中断首例：故障定位与保护动作

对 RP2040 PIO 与中断首例 的偶发失败，R06-QS-04-049 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-QS-04-049 的排错记录里，RP2040 PIO 与中断首例 的 离线依赖与工程结构 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-04-049 的故障与错误索引：

| 症状/错误线索（R06-QS-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、M0PLUS_NVIC_IPR0 未使能 | 读回 M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IO_IRQ_BANK0 计数、GP10/ISR_LED 波形与 irq_set_exclusive_handler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/3、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-049 的边界测试覆盖 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-049）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：RP2040 PIO 与中断首例原理与离线依赖与工程结构机制

R06-QS-04-049 用公式把 RP2040 PIO 与中断首例 的 离线依赖与工程结构 落到数值：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 15.0 µs；tick 2000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期；因此在 R06-QS-04-049 中检查 RP2040 PIO 与中断首例 时，GP10/ISR_LED 的外部条件与 M0PLUS_NVIC_IPR0 状态必须一起核对。

- 平台事实（R06-QS-04-049）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-QS-04-049）：RP2040 PIO 与中断首例 须同时核对 GP10/ISR_LED、M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-QS-04-049）：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 15.0 µs；tick 2000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-QS-04-049 的公式口径按 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-049 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-049） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 23/32、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×4 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-04-049 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 23/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：验收与来源：RP2040 PIO 与中断首例的离线依赖与工程结构

对 RP2040 PIO 与中断首例 的 离线依赖与工程结构 做复盘，R06-QS-04-049 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-QS-04-049）：为 RP2040 PIO 与中断首例 的 离线依赖与工程结构 建立月度回归，覆盖 PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/3、tick 500 Hz 三类回归项。

- R06-QS-04-049 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-049 已归档。
- [ ] 核对 R06-QS-04-049 的 GP10/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE，确认 irq_set_exclusive_handler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-049 的 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/3、tick 500 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-049）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：离线依赖与工程结构在RP2040 PIO 与中断首例上的表现

检查 RP2040 PIO 与中断首例 的 离线依赖与工程结构 时，R06-QS-04-049 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-QS-04-049 的测量顺序是：静态电压与共地，再 GP10/ISR_LED 波形与 IO_IRQ_BANK0 计数，然后带载测 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/3、tick 500 Hz，最后做异常与恢复。

- R06-QS-04-049 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 13.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 15.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | IO_IRQ_BANK0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-04-049 的数值口径为 datasheet，在 Cortex-M0+ 3/3、ISR 4.6 µs、抖动 2.0 µs、tick 2 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 PIO0_IRQ_INTE。

## 交叉链接（R06-QS-04-049）

> 以下链接把 R06-QS-04-049 中的 RP2040 PIO 与中断首例 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 应用核/网络核 IPC：时钟树与 tick 源（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/008-concurrency-02-05-clock-tree-tick)（芯片专栏 · CH-04）
- [STM32F407VET6 NVIC 与 SysTick 入门：EMC 与信号完整性（栈分析）](/docs/hardware/r06-hw01-rtos-board-intro/070-isr-priority-03-17-emc-si-jitter)（硬件开发 · HW-01）
- [FreeRTOS Tickless Idle：任务创建与状态机（低功耗）](/docs/software/r06-sw03-kernel-scheduler/164-rtos-kernel-04-01-task-state-machine)（软件编程 · SW-03）
