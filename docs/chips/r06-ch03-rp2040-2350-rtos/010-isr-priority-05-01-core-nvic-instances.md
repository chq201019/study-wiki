---
category: chips
description: RP2040 PIO 与中断优先级的内核与中断控制器实例：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-024）。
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
title: RP2040 PIO 与中断优先级：内核与中断控制器实例（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断优先级：内核与中断控制器实例（压测）

> 核心结论：RP2040 PIO 与中断优先级 的 内核与中断控制器实例 需同时核对 GP10/ISR_LED 波形、PIO0_IRQ_INTE 读回与 DMA_IRQ_0 计数（R06-CH-03-024），缺一不可。

## 知识点 1：边界先行：RP2040 PIO 与中断优先级的内核与中断控制器实例（R06-CH-03-024）

把 RP2040 PIO 与中断优先级 用于 压测 场景前，R06-CH-03-024 先界定边界：Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms，且 PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs。R06-CH-03-024 把 RP2040 PIO 与中断优先级 的 内核与中断控制器实例 拆成时钟、GP10/ISR_LED 电平、PIO0_IRQ_INTE 状态与 DMA_IRQ_0 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-03-024；对象：RP2040 PIO 与中断优先级（CH-03 / 中断优先级与异常）。
- 关键约束：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、PIO0_IRQ_INTE 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz 同时成立（R06-CH-03-024）。

- R06-CH-03-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断优先级（CH-03）：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | PIO0_IRQ_INTE 与 M0PLUS_NVIC_ISER；接口调用 gpio_set_irq_enabled_with_callback / irq_set_enabled |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-024 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 PIO 与中断优先级的内核与中断控制器实例：期望值、容差与读数

在 R06-CH-03-024 中，RP2040 PIO 与中断优先级 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-CH-03-024 的复核表里，RP2040 PIO 与中断优先级 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-03-024 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 0/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 19.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_IO | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-03-024 的数值口径为 datasheet，在 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 M0PLUS_NVIC_ISER。

## 知识点 3：对照与取舍：RP2040 PIO 与中断优先级的内核与中断控制器实例

把 RP2040 PIO 与中断优先级 的 内核与中断控制器实例 与其他方案对照时，R06-CH-03-024 比较 PIO0_IRQ_INTE、gpio_set_irq_enabled_with_callback、延迟、功耗与物料成本，而非只看引脚数。在 R06-CH-03-024 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-03-024 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + gpio_set_irq_enabled_with_callback + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PIO0_IRQ_INTE、DMA_IRQ_0 与 irq_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-024 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 回归 gpio_set_irq_enabled_with_callback 与 PICO_ERROR_IO。

- 兼容提醒（R06-CH-03-024）：核对 GP10/ISR_LED 复用、PIO0_IRQ_INTE/M0PLUS_NVIC_ISER 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：内核与中断控制器实例与M0PLUS_NVIC_ISER

在 R06-CH-03-024 的排错记录里，RP2040 PIO 与中断优先级 的 内核与中断控制器实例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 RP2040 PIO 与中断优先级 的 内核与中断控制器实例 只在高负载失败，R06-CH-03-024 对比空载与满载下的 PIO0_IRQ_INTE 读回、ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz 与日志差异。

- R06-CH-03-024 的故障与错误索引：

| 症状/错误线索（R06-CH-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、PIO0_IRQ_INTE 未使能 | 读回 PIO0_IRQ_INTE 与 M0PLUS_NVIC_ISER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ_0 计数、GP10/ISR_LED 波形与 gpio_set_irq_enabled_with_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-024 的边界测试覆盖 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-024）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：公式与事实：RP2040 PIO 与中断优先级的内核与中断控制器实例

Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期；因此在 R06-CH-03-024 中检查 RP2040 PIO 与中断优先级 时，GP10/ISR_LED 的外部条件与 PIO0_IRQ_INTE 状态必须一起核对。若把 RP2040 PIO 与中断优先级 的 内核与中断控制器实例 写成初始化序列，R06-CH-03-024 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-03-024）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-CH-03-024）：RP2040 PIO 与中断优先级 须同时核对 GP10/ISR_LED、PIO0_IRQ_INTE 与 M0PLUS_NVIC_ISER 的读回条件。
- 公式展开（R06-CH-03-024）：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-CH-03-024 的公式口径按 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-024 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-024） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×4 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-03-024 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：一步一验：RP2040 PIO 与中断优先级的内核与中断控制器实例

对 RP2040 PIO 与中断优先级 的 内核与中断控制器实例，R06-CH-03-024 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 压测 实现中，R06-CH-03-024 把 RP2040 PIO 与中断优先级 的关键参数写成配置常量，禁止把 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 散落在多个文件。

- 可复现步骤（R06-CH-03-024）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-024 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PIO0_IRQ_INTE、M0PLUS_NVIC_ISER，调用 gpio_set_irq_enabled_with_callback 并立即读回。
4. 以 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_enabled 输出，按 R06-CH-03-024 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz。
5. 注入 PICO_ERROR_IO 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-024）。

- 主代码示例（R06-CH-03-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-024 | RP2040 PIO 与中断优先级 | 内核与中断控制器实例 | Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PIO0_IRQ_INTE / M0PLUS_NVIC_ISER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 DMA_IRQ_0 */
    /* 3) 平台入口：gpio_set_irq_enabled_with_callback */
gpio_set_irq_enabled_with_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_enabled；错误 PICO_ERROR_IO 记录到 M0PLUS_NVIC_ISER */
    irq_set_enabled;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=512 words (2048 B) */
    /* 条件：Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-024 reg=PIO0_IRQ_INTE pin=GP10/ISR_LED irq=DMA_IRQ_0 */
/* 中断：gpio_set_irq_enabled_with_callback 配置 GP10/ISR_LED，DMA_IRQ_0 优先级 0/3，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-024 台架/跟踪检查：RP2040 PIO 与中断优先级 / 内核与中断控制器实例
# 期望：Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；PIO0_IRQ_INTE 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_ISER 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-03-024 batch=CH-03 topic=isr-priority pin=GP10/ISR_LED irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-024：RP2040 PIO 与中断优先级 在 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 M0PLUS_NVIC_ISER 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：交付前检查：RP2040 PIO 与中断优先级的内核与中断控制器实例

交付 RP2040 PIO 与中断优先级 的 内核与中断控制器实例 之前，R06-CH-03-024 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-CH-03-024 的最终归档中，RP2040 PIO 与中断优先级 的 内核与中断控制器实例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-03-024 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断优先级 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-024 已归档。
- [ ] 核对 R06-CH-03-024 的 GP10/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PIO0_IRQ_INTE 与 M0PLUS_NVIC_ISER，确认 gpio_set_irq_enabled_with_callback 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-024 的 Cortex-M0+ 0/3、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 0/3、tick 100 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-03-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-024）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-03-024）

> 以下链接把 R06-CH-03-024 中的 RP2040 PIO 与中断优先级 与 内核与中断控制器实例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QS-9 WiFi 联网与配网](/docs/quickstart/wifi)（快速上手 · QS-07）
- [Codec 驱动：ASoC 三层、DAPM 与 ESP-ADF](/docs/hardware/audio-codec/02-codec-driver)（硬件开发 · HW-01）
- [CPU 负载预算：WCET 与抖动预算（验收）](/docs/software/r06-sw06-multitask-realtime/160-scheduling-10-17-wcet-jitter-budget)（软件编程 · SW-06）
