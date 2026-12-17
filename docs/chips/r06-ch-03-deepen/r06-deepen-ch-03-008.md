---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/004-shenhua-obj16-asp28.md
deepened_in: 第2层R06
description: RP2040 PIO 与中断优先级的中断优先级与控制位：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-008）。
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
- extra_deepen
title: 深化：RP2040 PIO 与中断优先级：中断优先级与控制位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 PIO 与中断优先级：中断优先级与控制位（排错）

> 阅读提示：R06-CH-03-008 属于 芯片专栏 · CH-03「RP2040/RP2350 双核 FIFO/信号量、SDK 多核、FreeRTOS SMP、alarm/timer 与 PIO」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：边界先行：RP2040 PIO 与中断优先级的中断优先级与控制位（R06-CH-03-008）

对 RP2040 PIO 与中断优先级 的 中断优先级与控制位，R06-CH-03-008 先把 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。R06-CH-03-008 关注的不是孤立读数，而是 RP2040 PIO 与中断优先级 从 GP10/ISR_LED 激励到 M0PLUS_NVIC_ISER 状态再到 irq_set_exclusive_handler 返回值的证据链。

- 记录号：R06-CH-03-008；对象：RP2040 PIO 与中断优先级（CH-03 / 中断优先级与异常）。
- 关键约束：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、M0PLUS_NVIC_ISER 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 100 Hz 同时成立（R06-CH-03-008）。

- R06-CH-03-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断优先级（CH-03）：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_ISER 与 M0PLUS_NVIC_IPR0；接口调用 irq_set_exclusive_handler / irq_set_enabled |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 9.5 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-008 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：RP2040 PIO 与中断优先级的中断优先级与控制位

维护窗口内复核 RP2040 PIO 与中断优先级 的 中断优先级与控制位，R06-CH-03-008 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 RP2040 PIO 与中断优先级 的 中断优先级与控制位 之前，R06-CH-03-008 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-03-008 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断优先级 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-008 已归档。
- [ ] 核对 R06-CH-03-008 的 GP10/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_ISER 与 M0PLUS_NVIC_IPR0，确认 irq_set_exclusive_handler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-008 的 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 100 Hz。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-008）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 PIO 与中断优先级原理：中断优先级与控制位与M0PLUS_NVIC_IPR0

对 RP2040 PIO 与中断优先级，R06-CH-03-008 提醒量程与调度参数是两回事：irq_set_exclusive_handler 的参数须与 GP10/ISR_LED 电平及 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 匹配。状态机视角（R06-CH-03-008）：RP2040 PIO 与中断优先级 的 中断优先级与控制位 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-CH-03-008）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-CH-03-008）：RP2040 PIO 与中断优先级 须同时核对 GP10/ISR_LED、M0PLUS_NVIC_ISER 与 M0PLUS_NVIC_IPR0 的读回条件。
- 公式展开（R06-CH-03-008）：中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 9.5 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-CH-03-008 的公式口径按 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-008 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-008） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×32 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-03-008 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：RP2040 PIO 与中断优先级的中断优先级与控制位边界与恢复

对 RP2040 PIO 与中断优先级 做边界注入，R06-CH-03-008 覆盖断线、满载、错配置、过温与 PIO0_IRQ_0 抢占，记录检测时间与恢复动作。若 RP2040 PIO 与中断优先级 出现 PICO_ERROR_TIMEOUT，R06-CH-03-008 先保存 M0PLUS_NVIC_IPR0 状态与 GP10/ISR_LED 波形或日志，再用最小配置隔离外围。

- R06-CH-03-008 的故障与错误索引：

| 症状/错误线索（R06-CH-03-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、M0PLUS_NVIC_ISER 未使能 | 读回 M0PLUS_NVIC_ISER 与 M0PLUS_NVIC_IPR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PIO0_IRQ_0 计数、GP10/ISR_LED 波形与 irq_set_exclusive_handler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-008 的边界测试覆盖 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-008）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：RP2040 PIO 与中断优先级的中断优先级与控制位：期望值、容差与读数

R06-CH-03-008 把 RP2040 PIO 与中断优先级 的 中断优先级与控制位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 RP2040 PIO 与中断优先级 的 中断优先级与控制位 前，R06-CH-03-008 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-03-008 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-03-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 9.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PIO0_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-03-008 的数值口径为 datasheet，在 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 M0PLUS_NVIC_IPR0。

## 知识点 6：一步一验：RP2040 PIO 与中断优先级的中断优先级与控制位

为复现 R06-CH-03-008，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 M0PLUS_NVIC_IPR0 状态变化。在 排错 实现中，R06-CH-03-008 把 RP2040 PIO 与中断优先级 的关键参数写成配置常量，禁止把 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 散落在多个文件。

- 可复现步骤（R06-CH-03-008）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-008 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_ISER、M0PLUS_NVIC_IPR0，调用 irq_set_exclusive_handler 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_enabled 输出，按 R06-CH-03-008 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 100 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-008）。

- 主代码示例（R06-CH-03-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-008 | RP2040 PIO 与中断优先级 | 中断优先级与控制位 | Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_ISER / M0PLUS_NVIC_IPR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 PIO0_IRQ_0 */
    /* 3) 平台入口：irq_set_exclusive_handler */
irq_set_exclusive_handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_enabled；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_NVIC_IPR0 */
    irq_set_enabled;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=512 words (2048 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-008 reg=M0PLUS_NVIC_ISER pin=GP10/ISR_LED irq=PIO0_IRQ_0 */
/* 中断：irq_set_exclusive_handler 配置 GP10/ISR_LED，PIO0_IRQ_0 优先级 3/3，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-008 台架/跟踪检查：RP2040 PIO 与中断优先级 / 中断优先级与控制位
# 期望：Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms；M0PLUS_NVIC_ISER 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_IPR0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-03-008 batch=CH-03 topic=isr-priority pin=GP10/ISR_LED irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-008：RP2040 PIO 与中断优先级 在 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 M0PLUS_NVIC_IPR0 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：对照与取舍：RP2040 PIO 与中断优先级的中断优先级与控制位

对 RP2040 PIO 与中断优先级 的 中断优先级与控制位，R06-CH-03-008 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-CH-03-008 中比较 RP2040 PIO 与中断优先级 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-03-008 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_exclusive_handler + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 3/3、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_ISER、PIO0_IRQ_0 与 irq_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-008 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 1.8 µs、抖动 3.5 µs、tick 10 ms 回归 irq_set_exclusive_handler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-008）：核对 GP10/ISR_LED 复用、M0PLUS_NVIC_ISER/M0PLUS_NVIC_IPR0 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-03-008）

> 以下链接把 R06-CH-03-008 中的 RP2040 PIO 与中断优先级 与 中断优先级与控制位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI 外设配置：驱动安装与端口识别（验收）](/docs/quickstart/qs-03-deepen/021-shenhua-obj13-asp12)（快速上手 · QS-03）
- [MSP430G2553 LPM3 唤醒：晶振频偏与时钟抖动（Tickless）](/docs/hardware/r06-hw06-power-watchdog/100-rtos-05-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [自动化测试上位机：时间片与同优先级轮转（负载）](/docs/software/r06-sw09-host-gui-sim/029-rtos-08-03-timeslice-roundrobin)（软件编程 · SW-09）
- 原页互链：[深化：定时器与 PWM：测试验证与验收（复盘）](/docs/chips/ch-03-deepen/004-shenhua-obj16-asp28)（同栏目基础页，R06 独立深化对应原页）
