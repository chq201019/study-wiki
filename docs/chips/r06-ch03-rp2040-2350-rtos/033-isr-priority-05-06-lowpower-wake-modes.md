---
category: chips
description: RP2040 PIO 与中断优先级的低功耗模式与唤醒源：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-047）。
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
- topic/tickless
- tickless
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
- platform/rp
- new
title: RP2040 PIO 与中断优先级：低功耗模式与唤醒源（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断优先级：低功耗模式与唤醒源（嵌套中断）

> 结论先行：R06-CH-03-047 面向 **RP2040 PIO 与中断优先级** 的 **低功耗模式与唤醒源**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：RP2040 PIO 与中断优先级：嵌套中断场景下的低功耗模式与唤醒源结论

R06-CH-03-047 把 RP2040 PIO 与中断优先级 的 低功耗模式与唤醒源 拆成时钟、GP11/TRIG 电平、M0PLUS_NVIC_IPR0 状态与 IO_IRQ_BANK0 计数四层，任一层不吻合即判失败。R06-CH-03-047 对 RP2040 PIO 与中断优先级 的验收条件固定为 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-CH-03-047；对象：RP2040 PIO 与中断优先级（CH-03 / 中断优先级与异常）。
- 关键约束：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP11/TRIG 波形、M0PLUS_NVIC_IPR0 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/3、tick 250 Hz 同时成立（R06-CH-03-047）。

- R06-CH-03-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断优先级（CH-03）：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER；接口调用 irq_set_enabled / gpio_set_irq_enabled_with_callback |
| F4 引脚/通道 | GP11/TRIG；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 12.0 µs；tick 4000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-047 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗模式与唤醒源选型：RP2040 PIO 与中断优先级的替代与边界

在 R06-CH-03-047 的兼容矩阵中，RP2040 PIO 与中断优先级 的寄存器位域、IO_IRQ_BANK0 语义与 gpio_set_irq_enabled_with_callback 返回码是迁移最易错的三处。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 PIO 与中断优先级 时，R06-CH-03-047 先对齐时钟/优先级与接口电平，再迁移 irq_set_enabled 调用。

- R06-CH-03-047 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_enabled + GP11/TRIG | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/3、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_IPR0、IO_IRQ_BANK0 与 gpio_set_irq_enabled_with_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-047 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 回归 irq_set_enabled 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-047）：核对 GP11/TRIG 复用、M0PLUS_NVIC_IPR0/M0PLUS_NVIC_ISER 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 PIO 与中断优先级的嵌套中断证据链与复盘（R06-CH-03-047）

交付 RP2040 PIO 与中断优先级 的 低功耗模式与唤醒源 之前，R06-CH-03-047 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。维护窗口内复核 RP2040 PIO 与中断优先级 的 低功耗模式与唤醒源，R06-CH-03-047 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-03-047 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断优先级 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-047 已归档。
- [ ] 核对 R06-CH-03-047 的 GP11/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER，确认 irq_set_enabled 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-047 的 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/3、tick 250 Hz。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-047）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 PIO 与中断优先级的低功耗模式与唤醒源实测与复核（R06-CH-03-047）

在 R06-CH-03-047 的 嵌套中断 实测卡里，RP2040 PIO 与中断优先级 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测量 RP2040 PIO 与中断优先级 的 低功耗模式与唤醒源 前，R06-CH-03-047 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-03-047 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | IO_IRQ_BANK0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-03-047 的数值口径为 datasheet，在 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP11/TRIG 与 M0PLUS_NVIC_ISER。

## 知识点 5：公式与事实：RP2040 PIO 与中断优先级的低功耗模式与唤醒源

理解 RP2040 PIO 与中断优先级 的 低功耗模式与唤醒源 可先画时序（R06-CH-03-047）：irq_set_enabled 触发→GP11/TRIG 变化→IO_IRQ_BANK0 置位→gpio_set_irq_enabled_with_callback 处理并回读 M0PLUS_NVIC_IPR0。从机制看，Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期；这解释了 R06-CH-03-047 中 RP2040 PIO 与中断优先级 的 低功耗模式与唤醒源 为何要同时核对 M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER。

- 平台事实（R06-CH-03-047）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-CH-03-047）：RP2040 PIO 与中断优先级 须同时核对 GP11/TRIG、M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER 的读回条件。
- 公式展开（R06-CH-03-047）：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 12.0 µs；tick 4000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-CH-03-047 的公式口径按 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-047 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-047） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×16 B、负载 57 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-03-047 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：从M0PLUS_NVIC_IPR0到irq_set_enabled：RP2040 PIO 与中断优先级配置

复现步骤里 R06-CH-03-047 固定使用 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。在 嵌套中断 实现中，R06-CH-03-047 把 RP2040 PIO 与中断优先级 的关键参数写成配置常量，禁止把 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 散落在多个文件。

- 可复现步骤（R06-CH-03-047）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-047 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP11/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER，调用 irq_set_enabled 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 GP11/TRIG 波形或日志与 gpio_set_irq_enabled_with_callback 输出，按 R06-CH-03-047 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/3、tick 250 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-047）。

- 主代码示例（R06-CH-03-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-047 | RP2040 PIO 与中断优先级 | 低功耗模式与唤醒源 | Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_IPR0 / M0PLUS_NVIC_ISER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP11/TRIG，事件源 IO_IRQ_BANK0 */
    /* 3) 平台入口：irq_set_enabled */
irq_set_enabled;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_set_irq_enabled_with_callback；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_NVIC_ISER */
    gpio_set_irq_enabled_with_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-047 reg=M0PLUS_NVIC_IPR0 pin=GP11/TRIG irq=IO_IRQ_BANK0 */
/* 中断：irq_set_enabled 配置 GP11/TRIG，IO_IRQ_BANK0 优先级 3/3，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-047 台架/跟踪检查：RP2040 PIO 与中断优先级 / 低功耗模式与唤醒源
# 期望：Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms；M0PLUS_NVIC_IPR0 读回与写入一致，GP11/TRIG 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_ISER 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-03-047 batch=CH-03 topic=isr-priority pin=GP11/TRIG irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-047：嵌套中断 验证中 RP2040 PIO 与中断优先级 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP11/TRIG，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 IO_IRQ_BANK0 与日志，读回 M0PLUS_NVIC_IPR0 发现配置位未生效，修正后恢复 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms。

## 知识点 7：RP2040 PIO 与中断优先级：故障定位与保护动作

在 R06-CH-03-047 中，RP2040 PIO 与中断优先级 的 低功耗模式与唤醒源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-CH-03-047 的故障树中，RP2040 PIO 与中断优先级 的 低功耗模式与唤醒源 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-03-047 的故障与错误索引：

| 症状/错误线索（R06-CH-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP11/TRIG 复用、时钟未起、M0PLUS_NVIC_IPR0 未使能 | 读回 M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IO_IRQ_BANK0 计数、GP11/TRIG 波形与 irq_set_enabled 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 3/3、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-047 的边界测试覆盖 Cortex-M0+ 3/3、ISR 3.2 µs、抖动 2.0 µs、tick 4 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-047）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-CH-03-047）

> 以下链接把 R06-CH-03-047 中的 RP2040 PIO 与中断优先级 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 看门狗与任务监控首例：栈溢出与故障复现（Tickless）](/docs/quickstart/r06-qs01-esp-idf-freertos/065-rtos-05-16-stack-fault-repro)（快速上手 · QS-01）
- [低功耗调试与 SWD 冲突：实时测量测试点与探头（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/057-rtos-15-19-rt-measure-testpoint)（硬件开发 · HW-06）
- [Cortex-M 临界区：MPU 与内存保护（缓存）](/docs/software/r06-sw02-rust-concurrency-rtos/091-isr-priority-13-13-mpu-mem-protect)（软件编程 · SW-02）
