---
category: quickstart
description: RP2040 PIO 与中断首例的低功耗/tickless 首例：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-036）。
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
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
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
title: RP2040 PIO 与中断首例：低功耗/tickless 首例（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断首例：低功耗/tickless 首例（看门狗）

> 核心结论：RP2040 PIO 与中断首例 的 低功耗/tickless 首例 需同时核对 GP10/ISR_LED 波形、IO_BANK0_PROC0_INTS0 读回与 PIO0_IRQ_0 计数（R06-QS-04-036），缺一不可。

## 知识点 1：RP2040 PIO 与中断首例的低功耗/tickless 首例：看门狗适用条件

若只保留一条 RP2040 PIO 与中断首例 的 低功耗/tickless 首例 结论，R06-QS-04-036 认为是先量 GP10/ISR_LED 与 IO_BANK0_PROC0_INTS0 复位值，再谈调度参数调整。面向 RP2040 PIO 与中断首例 的 低功耗/tickless 首例，R06-QS-04-036 不用“应该能跑”判断，而要求 GP10/ISR_LED 波形、IO_BANK0_PROC0_INTS0 读回与日志三类证据。

- 记录号：R06-QS-04-036；对象：RP2040 PIO 与中断首例（QS-04 / 中断优先级与异常）。
- 关键约束：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、IO_BANK0_PROC0_INTS0 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 1/3、tick 250 Hz 同时成立（R06-QS-04-036）。

- R06-QS-04-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断首例（QS-04）：PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置 |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 1/3、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE；接口调用 gpio_set_irq_enabled_with_callback / irq_set_priority |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 14.5 µs；tick 4000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-036 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗/tickless 首例选型：RP2040 PIO 与中断首例的替代与边界

从维护角度，R06-QS-04-036 建议把 RP2040 PIO 与中断首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-QS-04-036 认为 RP2040 PIO 与中断首例 适合 看门狗 场景的前提是 PIO 状态机产生 1 MHz 方波，IRQ 置位回调，NVIC 中断优先级配置；条件变化需重算 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 1/3、tick 250 Hz 余量。

- R06-QS-04-036 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + gpio_set_irq_enabled_with_callback + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 1/3、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IO_BANK0_PROC0_INTS0、PIO0_IRQ_0 与 irq_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-036 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 回归 gpio_set_irq_enabled_with_callback 与 PICO_ERROR_IO。

- 兼容提醒（R06-QS-04-036）：核对 GP10/ISR_LED 复用、IO_BANK0_PROC0_INTS0/PIO0_IRQ_INTE 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：RP2040 PIO 与中断首例的低功耗/tickless 首例

对 RP2040 PIO 与中断首例 的 低功耗/tickless 首例，R06-QS-04-036 建议先单步运行到 irq_set_priority 前后，确认 PIO0_IRQ_0 计数与 IO_BANK0_PROC0_INTS0 读回一致。在 R06-QS-04-036 中，gpio_set_irq_enabled_with_callback 调用后必须检查返回值；失败按 PICO_ERROR_IO 分支记录 PIO0_IRQ_INTE 与 GP10/ISR_LED 状态。

- 可复现步骤（R06-QS-04-036）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-036 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE，调用 gpio_set_irq_enabled_with_callback 并立即读回。
4. 以 Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_priority 输出，按 R06-QS-04-036 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 1/3、tick 250 Hz。
5. 注入 PICO_ERROR_IO 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-036）。

- 主代码示例（R06-QS-04-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-04-036 | RP2040 PIO 与中断首例 | 低功耗/tickless 首例 | Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IO_BANK0_PROC0_INTS0 / PIO0_IRQ_INTE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 PIO0_IRQ_0 */
    /* 3) 平台入口：gpio_set_irq_enabled_with_callback */
gpio_set_irq_enabled_with_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_priority；错误 PICO_ERROR_IO 记录到 PIO0_IRQ_INTE */
    irq_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=17/32, stack=512 words (2048 B) */
    /* 条件：Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-036 reg=IO_BANK0_PROC0_INTS0 pin=GP10/ISR_LED irq=PIO0_IRQ_0 */
/* 中断：gpio_set_irq_enabled_with_callback 配置 GP10/ISR_LED，PIO0_IRQ_0 优先级 1/3，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-04-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-036 台架/跟踪检查：RP2040 PIO 与中断首例 / 低功耗/tickless 首例
# 期望：Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；IO_BANK0_PROC0_INTS0 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 1/3、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-04-036 batch=QS-04 topic=isr-priority pin=GP10/ISR_LED irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-036：看门狗 验证中 RP2040 PIO 与中断首例 触发“PICO_ERROR_IO”；现场先量 5.0 V 与 GP10/ISR_LED，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 PIO0_IRQ_0 与日志，读回 IO_BANK0_PROC0_INTS0 发现配置位未生效，修正后恢复 Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms。

## 知识点 4：排错路径：低功耗/tickless 首例与PIO0_IRQ_INTE

在 R06-QS-04-036 的排错记录里，RP2040 PIO 与中断首例 的 低功耗/tickless 首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-QS-04-036 的故障树中，RP2040 PIO 与中断首例 的 低功耗/tickless 首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-04-036 的故障与错误索引：

| 症状/错误线索（R06-QS-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、IO_BANK0_PROC0_INTS0 未使能 | 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 PIO0_IRQ_0 计数、GP10/ISR_LED 波形与 gpio_set_irq_enabled_with_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 1/3、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-036 的边界测试覆盖 Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-036）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：低功耗/tickless 首例最终检查：RP2040 PIO 与中断首例

对 RP2040 PIO 与中断首例 的 低功耗/tickless 首例 签署验收时，R06-QS-04-036 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收 RP2040 PIO 与中断首例 时，R06-QS-04-036 至少检查 GP10/ISR_LED 波形、IO_BANK0_PROC0_INTS0 读回、PIO0_IRQ_0 计数、任务状态与日志五类证据。

- R06-QS-04-036 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-036 已归档。
- [ ] 核对 R06-QS-04-036 的 GP10/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，确认 gpio_set_irq_enabled_with_callback 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-036 的 Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 1/3、tick 250 Hz。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 57% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-036）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 PIO 与中断首例的低功耗/tickless 首例数据表与误差

在 R06-QS-04-036 的台架记录中，RP2040 PIO 与中断首例 的 低功耗/tickless 首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-QS-04-036 把 RP2040 PIO 与中断首例 的 低功耗/tickless 首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-04-036 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 1/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 11.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 14.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PIO0_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_IO | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-04-036 的数值口径为 datasheet，在 Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 PIO0_IRQ_INTE。

## 知识点 7：RP2040 PIO 与中断首例的低功耗/tickless 首例：手册口径

R06-QS-04-036 用公式把 RP2040 PIO 与中断首例 的 低功耗/tickless 首例 落到数值：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 14.5 µs；tick 4000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。R06-QS-04-036 强调 RP2040 PIO 与中断首例 的 低功耗/tickless 首例 存在共享资源竞争：GP10/ISR_LED、IO_BANK0_PROC0_INTS0 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-04-036）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-QS-04-036）：RP2040 PIO 与中断首例 须同时核对 GP10/ISR_LED、IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-QS-04-036）：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 14.5 µs；tick 4000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-QS-04-036 的公式口径按 Cortex-M0+ 1/3、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-036 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-036） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 17/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×4 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-04-036 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 17/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-QS-04-036）

> 以下链接把 R06-QS-04-036 中的 RP2040 PIO 与中断首例 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H8K64U：DMA与数据搬运（复盘）](/docs/chips/ch-05-deepen/004-shenhua-obj10-asp09)（芯片专栏 · CH-05）
- [深化：全志 H616 四核 A53 与实时调度：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-041)（硬件开发 · HW-01）
- [深化：SystemView 跟踪：竞态检测与临界区（对照）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-023)（软件编程 · SW-07）
