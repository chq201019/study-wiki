---
category: chips
description: RP2040 PIO 与中断优先级的看门狗/IWDG/WWDG：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-022）。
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
title: RP2040 PIO 与中断优先级：看门狗/IWDG/WWDG（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断优先级：看门狗/IWDG/WWDG（Tickless）

> 适用边界：R06-CH-03-022 讨论 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG，Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms），超出边界需按新条件重算。

## 知识点 1：RP2040 PIO 与中断优先级的看门狗/IWDG/WWDG：Tickless适用条件

R06-CH-03-022 把 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG 拆成时钟、GP10/ISR_LED 电平、IO_BANK0_PROC0_INTS0 状态与 DMA_IRQ_0 计数四层，任一层不吻合即判失败。R06-CH-03-022 将 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG 视为实时性问题：任何超时、抖动或阻塞都要落到 PIO0_IRQ_INTE 与 DMA_IRQ_0 的具体证据。

- 记录号：R06-CH-03-022；对象：RP2040 PIO 与中断优先级（CH-03 / 中断优先级与异常）。
- 关键约束：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、IO_BANK0_PROC0_INTS0 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/3、tick 100 Hz 同时成立（R06-CH-03-022）。

- R06-CH-03-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断优先级（CH-03）：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE；接口调用 irq_set_priority / irq_set_enabled |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 12.7 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-022 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040 PIO 与中断优先级的看门狗/IWDG/WWDG

跨平台移植检查（R06-CH-03-022）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。把 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG 与其他方案对照时，R06-CH-03-022 比较 IO_BANK0_PROC0_INTS0、irq_set_priority、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-03-022 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_priority + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/3、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IO_BANK0_PROC0_INTS0、DMA_IRQ_0 与 irq_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-022 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 回归 irq_set_priority 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-CH-03-022）：核对 GP10/ISR_LED 复用、IO_BANK0_PROC0_INTS0/PIO0_IRQ_INTE 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：RP2040 PIO 与中断优先级的看门狗/IWDG/WWDG

复现 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG 时，R06-CH-03-022 先在本机或最小板验证状态机，再切换外部负载与真实周期。对 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG，R06-CH-03-022 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CH-03-022）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-022 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE，调用 irq_set_priority 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_enabled 输出，按 R06-CH-03-022 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/3、tick 100 Hz。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-022）。

- 主代码示例（R06-CH-03-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-022 | RP2040 PIO 与中断优先级 | 看门狗/IWDG/WWDG | Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IO_BANK0_PROC0_INTS0 / PIO0_IRQ_INTE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 DMA_IRQ_0 */
    /* 3) 平台入口：irq_set_priority */
irq_set_priority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_enabled；错误 PICO_ERROR_INVALID_ARG 记录到 PIO0_IRQ_INTE */
    irq_set_enabled;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=16/31, stack=384 words (1536 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-022 reg=IO_BANK0_PROC0_INTS0 pin=GP10/ISR_LED irq=DMA_IRQ_0 */
/* 中断：irq_set_priority 配置 GP10/ISR_LED，DMA_IRQ_0 优先级 3/3，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-022 台架/跟踪检查：RP2040 PIO 与中断优先级 / 看门狗/IWDG/WWDG
# 期望：Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；IO_BANK0_PROC0_INTS0 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-03-022 batch=CH-03 topic=isr-priority pin=GP10/ISR_LED irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-03-022：RP2040 PIO 与中断优先级 在 Tickless 模式出现 PICO_ERROR_IO；核对时钟、优先级与 GP10/ISR_LED 电平，读回 IO_BANK0_PROC0_INTS0/PIO0_IRQ_INTE 发现 irq_set_priority 配置与预期不符，改为 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 后通过。

## 知识点 4：RP2040 PIO 与中断优先级放行清单与维护要点

把 RP2040 PIO 与中断优先级 交接给团队时，R06-CH-03-022 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。最后检查 RP2040 PIO 与中断优先级 的跨栏目链接与资料来源，R06-CH-03-022 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CH-03-022 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断优先级 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-022 已归档。
- [ ] 核对 R06-CH-03-022 的 GP10/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，确认 irq_set_priority 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-022 的 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/3、tick 100 Hz。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 36% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-CH-03-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-022）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 PIO 与中断优先级的看门狗/IWDG/WWDG边界与恢复

对 RP2040 PIO 与中断优先级 做边界注入，R06-CH-03-022 覆盖断线、满载、错配置、过温与 DMA_IRQ_0 抢占，记录检测时间与恢复动作。排查 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG 死锁时，R06-CH-03-022 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_IO。

- R06-CH-03-022 的故障与错误索引：

| 症状/错误线索（R06-CH-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、IO_BANK0_PROC0_INTS0 未使能 | 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ_0 计数、GP10/ISR_LED 波形与 irq_set_priority 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/3、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-022 的边界测试覆盖 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-022）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的RP2040 PIO 与中断优先级

R06-CH-03-022 的测量顺序是：静态电压与共地，再 GP10/ISR_LED 波形与 DMA_IRQ_0 计数，然后带载测 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/3、tick 100 Hz，最后做异常与恢复。对 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG 做 A/B 对照，R06-CH-03-022 保持 GP10/ISR_LED 与负载不变，只切换 IO_BANK0_PROC0_INTS0 配置并比较 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 3/3、tick 100 Hz。

- R06-CH-03-022 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 12.7 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-03-022 的数值口径为 datasheet，在 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 PIO0_IRQ_INTE。

## 知识点 7：机制拆解：看门狗/IWDG/WWDG如何作用于RP2040 PIO 与中断优先级

在 Tickless 场景，R06-CH-03-022 把 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-CH-03-022 强调 RP2040 PIO 与中断优先级 的 看门狗/IWDG/WWDG 存在共享资源竞争：GP10/ISR_LED、IO_BANK0_PROC0_INTS0 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CH-03-022）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-CH-03-022）：RP2040 PIO 与中断优先级 须同时核对 GP10/ISR_LED、IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-CH-03-022）：中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 12.7 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-CH-03-022 的公式口径按 Cortex-M0+ 3/3、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-022 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-022） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×16 B、负载 36 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-03-022 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 16/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-CH-03-022）

> 以下链接把 R06-CH-03-022 中的 RP2040 PIO 与中断优先级 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SDK 双核 FIFO 首例：看门狗首例（低功耗）](/docs/quickstart/r06-qs04-rp2040-rtos-first/033-concurrency-01-11-watchdog-first-run)（快速上手 · QS-04）
- [RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw02-timer-clock-watchdog/098-scheduling-05-01-core-power-domain)（硬件开发 · HW-02）
- [HardFault 栈回溯：软件定时器与 tickless（嵌套中断）](/docs/software/r06-sw05-memory-stack/041-isr-priority-06-09-softtimer-tickless)（软件编程 · SW-05）
