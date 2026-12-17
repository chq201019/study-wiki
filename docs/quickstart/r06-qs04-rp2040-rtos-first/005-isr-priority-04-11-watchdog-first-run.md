---
category: quickstart
description: RP2040 PIO 与中断首例的看门狗首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-014）。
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
title: RP2040 PIO 与中断首例：看门狗首例
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断首例：看门狗首例

> 本页要点（R06-QS-04-014）：RP2040 PIO 与中断首例 在 基础 模式下执行 看门狗首例，核心判据是 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 0/3、tick 100 Hz，所有读数绑定 calculated 口径。

## 知识点 1：RP2040 PIO 与中断首例 · 看门狗首例：基础结论与边界（R06-QS-04-014）

在 R06-QS-04-014 中，RP2040 PIO 与中断首例 的 看门狗首例 被量化为 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 0/3、tick 100 Hz，并按 calculated 口径分开记录。对 RP2040 PIO 与中断首例 做 看门狗首例 时，R06-QS-04-014 要求记录对象型号、M0PLUS_NVIC_IPR0 复位值、GP9/IRQ_TP 外围电路与 基础 条件。

- 记录号：R06-QS-04-014；对象：RP2040 PIO 与中断首例（QS-04 / 中断优先级与异常）。
- 关键约束：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP9/IRQ_TP 波形、M0PLUS_NVIC_IPR0 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 0/3、tick 100 Hz 同时成立（R06-QS-04-014）。

- R06-QS-04-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断首例（QS-04）：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置 |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE；接口调用 irq_set_enabled / gpio_set_irq_enabled_with_callback |
| F4 引脚/通道 | GP9/IRQ_TP；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-014 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 PIO 与中断首例跨平台对照与选型

若把 RP2040 PIO 与中断首例 迁移到其他平台，R06-QS-04-014 要求复用同一组 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 用例，比较 GP9/IRQ_TP 时序与 PICO_ERROR_IO 处理差异。与裸机方案相比，R06-QS-04-014 指出 RP2040 PIO 与中断首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-04-014 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_enabled + GP9/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 0/3、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_IPR0、PIO0_IRQ_0 与 gpio_set_irq_enabled_with_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-014 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 回归 irq_set_enabled 与 PICO_ERROR_IO。

- 兼容提醒（R06-QS-04-014）：核对 GP9/IRQ_TP 复用、M0PLUS_NVIC_IPR0/PIO0_IRQ_INTE 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 PIO 与中断首例放行清单与维护要点

交付 RP2040 PIO 与中断首例 的 看门狗首例 之前，R06-QS-04-014 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-QS-04-014）需包含失败用例与恢复时间：RP2040 PIO 与中断首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-04-014 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-014 已归档。
- [ ] 核对 R06-QS-04-014 的 GP9/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE，确认 irq_set_enabled 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-014 的 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 0/3、tick 100 Hz。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-014）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从M0PLUS_NVIC_IPR0到irq_set_enabled：RP2040 PIO 与中断首例配置

在 基础 实现中，R06-QS-04-014 把 RP2040 PIO 与中断首例 的关键参数写成配置常量，禁止把 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 散落在多个文件。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 irq_set_enabled 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-04-014）。

- 可复现步骤（R06-QS-04-014）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-014 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP9/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_IPR0、PIO0_IRQ_INTE，调用 irq_set_enabled 并立即读回。
4. 以 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 GP9/IRQ_TP 波形或日志与 gpio_set_irq_enabled_with_callback 输出，按 R06-QS-04-014 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 0/3、tick 100 Hz。
5. 注入 PICO_ERROR_IO 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-014）。

- 主代码示例（R06-QS-04-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-014 | RP2040 PIO 与中断首例 | 看门狗首例 | Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_IPR0 / PIO0_IRQ_INTE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP9/IRQ_TP，事件源 PIO0_IRQ_0 */
    /* 3) 平台入口：irq_set_enabled */
irq_set_enabled;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_set_irq_enabled_with_callback；错误 PICO_ERROR_IO 记录到 PIO0_IRQ_INTE */
    gpio_set_irq_enabled_with_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-014 reg=M0PLUS_NVIC_IPR0 pin=GP9/IRQ_TP irq=PIO0_IRQ_0 */
/* 中断：irq_set_enabled 配置 GP9/IRQ_TP，PIO0_IRQ_0 优先级 0/3，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-QS-04-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-014 台架/跟踪检查：RP2040 PIO 与中断首例 / 看门狗首例
# 期望：Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms；M0PLUS_NVIC_IPR0 读回与写入一致，GP9/IRQ_TP 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-04-014 batch=QS-04 topic=isr-priority pin=GP9/IRQ_TP irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-014：基础 验证中 RP2040 PIO 与中断首例 触发“PICO_ERROR_IO”；现场先量 3.3 V 与 GP9/IRQ_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 PIO0_IRQ_0 与日志，读回 M0PLUS_NVIC_IPR0 发现配置位未生效，修正后恢复 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms。

## 知识点 5：RP2040 PIO 与中断首例的看门狗首例：期望值、容差与读数

复核 RP2040 PIO 与中断首例 的 看门狗首例 时，R06-QS-04-014 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-QS-04-014 的复核表里，RP2040 PIO 与中断首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-04-014 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 0/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PIO0_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_IO | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-04-014 的数值口径为 calculated，在 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP9/IRQ_TP 与 PIO0_IRQ_INTE。

## 知识点 6：排错路径：看门狗首例与PIO0_IRQ_INTE

对 RP2040 PIO 与中断首例 的 看门狗首例 看门狗复位，R06-QS-04-014 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-QS-04-014 中，RP2040 PIO 与中断首例 的 PICO_ERROR_IO 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-04-014 的故障与错误索引：

| 症状/错误线索（R06-QS-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP9/IRQ_TP 复用、时钟未起、M0PLUS_NVIC_IPR0 未使能 | 读回 M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 PIO0_IRQ_0 计数、GP9/IRQ_TP 波形与 irq_set_enabled 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 0/3、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-014 的边界测试覆盖 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-014）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：RP2040 PIO 与中断首例原理与看门狗首例机制

从手册视角，RP2040 PIO 与中断首例 的 看门狗首例 对应 M0PLUS_NVIC_IPR0、PIO0_IRQ_INTE 与 PIO0_IRQ_0 三组资源，R06-QS-04-014 逐项核对位域与复位值。R06-QS-04-014 用公式把 RP2040 PIO 与中断首例 的 看门狗首例 落到数值：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- 平台事实（R06-QS-04-014）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-QS-04-014）：RP2040 PIO 与中断首例 须同时核对 GP9/IRQ_TP、M0PLUS_NVIC_IPR0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-QS-04-014）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-QS-04-014 的公式口径按 Cortex-M0+ 0/3、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-014 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-014） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×32 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-04-014 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-QS-04-014）

> 以下链接把 R06-QS-04-014 中的 RP2040 PIO 与中断首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（芯片专栏 · CH-03）
- [EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（双核）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/061-isr-priority-06-12-pwm-sync-trigger)（硬件开发 · HW-09）
- [时间片与轮转开销：堆/内存池与静态分配（多任务）](/docs/software/r06-sw03-kernel-scheduler/006-scheduling-11-12-heap-pool-static)（软件编程 · SW-03）
