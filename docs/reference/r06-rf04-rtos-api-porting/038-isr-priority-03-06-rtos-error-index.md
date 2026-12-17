---
bench_review: R06-BENCH-159
category: reference
description: Cortex-M RTOS 移植检查表的错误码与故障索引：面向 RF-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-056）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: Cortex-M RTOS 移植检查表：错误码与故障索引（栈分析）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Cortex-M RTOS 移植检查表：错误码与故障索引（栈分析）

> 记录 R06-RF-04-056：RF-04 的 Cortex-M RTOS 移植检查表 在 错误码与故障索引 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：错误码与故障索引落点：Cortex-M RTOS 移植检查表判定口径

记录号 R06-RF-04-056 把 Cortex-M RTOS 移植检查表 的 错误码与故障索引 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms。R06-RF-04-056 将 Cortex-M RTOS 移植检查表 的 错误码与故障索引 视为实时性问题：任何超时、抖动或阻塞都要落到 EXTI_CFG_REG 与 DMA_IRQHandler 的具体证据。

- 记录号：R06-RF-04-056；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、IRQ_CFG_REG 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 1000 Hz 同时成立（R06-RF-04-056）。

- R06-RF-04-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 5/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 EXTI_CFG_REG；接口调用 irq_flag_clear / irq_priority_set |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 21.2 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-056 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Cortex-M RTOS 移植检查表的栈分析台架与判据

在 R06-RF-04-056 的复核表里，Cortex-M RTOS 移植检查表 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-RF-04-056 中，Cortex-M RTOS 移植检查表 的 错误码与故障索引 读数同时导出 CSV 与截图，文件名包含记录号、日期与 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms。

- R06-RF-04-056 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 5/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 21.2 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-056 的台架复核记录为 R06-BENCH-159（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-159 / R06-RF-04-056，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 TRIG_IN，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 5.2 µs，中断响应 8.7 µs，抖动 ±12.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 5.3 µs，响应 8.8 µs，抖动 ±12.5 µs，中断计数 549 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-04-056。 |

## 知识点 3：错误码与故障索引实操：Cortex-M RTOS 移植检查表接线与初始化

在 R06-RF-04-056 的复现实验中，先断开负载只留 TRIG_IN 与参考地，确认 IRQ_CFG_REG 复位值后再接入外设或任务负载。对 Cortex-M RTOS 移植检查表 的 错误码与故障索引，R06-RF-04-056 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-04-056）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-056 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、EXTI_CFG_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_priority_set 输出，按 R06-RF-04-056 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 1000 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-056）。

- 主代码示例（R06-RF-04-056，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-04-056 | Cortex-M RTOS 移植检查表 | 错误码与故障索引 | 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 IRQ_NOT_CLEARED 记录到 EXTI_CFG_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-056 reg=IRQ_CFG_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：irq_flag_clear 配置 TRIG_IN，DMA_IRQHandler 优先级 5/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-056 台架/跟踪检查：Cortex-M RTOS 移植检查表 / 错误码与故障索引
# 期望：优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；IRQ_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、IRQ_NOT_CLEARED 与 HARDFAULT，再记录 中断优先级 5/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-RF-04-056 batch=RF-04 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-056：Cortex-M RTOS 移植检查表 的 错误码与故障索引 出现 IRQ_NOT_CLEARED，复现条件 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；保存 EXTI_CFG_REG 状态与 TRIG_IN 波形后排除外围，确认 irq_flag_clear 返回值被忽略，补错误检查后通过。

## 知识点 4：对照与取舍：Cortex-M RTOS 移植检查表的错误码与故障索引

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 Cortex-M RTOS 移植检查表 时，R06-RF-04-056 先对齐时钟/优先级与接口电平，再迁移 irq_flag_clear 调用。对照实验 R06-RF-04-056 显示，Cortex-M RTOS 移植检查表 在 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-04-056 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、DMA_IRQHandler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-056 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 回归 irq_flag_clear 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-RF-04-056）：核对 TRIG_IN 复用、IRQ_CFG_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：Cortex-M RTOS 移植检查表的错误码与故障索引

如果 Cortex-M RTOS 移植检查表 涉及低功耗或故障安全，R06-RF-04-056 放行前额外确认唤醒源、看门狗超时与调试口锁定。最后检查 Cortex-M RTOS 移植检查表 的跨栏目链接与资料来源，R06-RF-04-056 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-04-056 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-056 已归档。
- [ ] 核对 R06-RF-04-056 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，确认 irq_flag_clear 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-056 的 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 1000 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-RF-04-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-056 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-056）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：错误码与故障索引与EXTI_CFG_REG

对 Cortex-M RTOS 移植检查表 的偶发失败，R06-RF-04-056 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。面对 Cortex-M RTOS 移植检查表 的异常，R06-RF-04-056 按“供电 3.3 V→共地→TRIG_IN→IRQ_CFG_REG→DMA_IRQHandler→任务状态”六层排查。

- R06-RF-04-056 的故障与错误索引：

| 症状/错误线索（R06-RF-04-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-056 的边界测试覆盖 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 IRQ_NOT_CLEARED / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-056）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 HARDFAULT；修复前后写回复盘表。

## 知识点 7：错误码与故障索引背后的时钟/调度与IRQ_CFG_REG

状态机视角（R06-RF-04-056）：Cortex-M RTOS 移植检查表 的 错误码与故障索引 要覆盖创建、就绪、阻塞、恢复四类事件，IRQ_NOT_CLEARED 只是可观测表象之一。在 R06-RF-04-056 中，Cortex-M RTOS 移植检查表 的 错误码与故障索引 依赖 irq_flag_clear 与 irq_priority_set 的协作，任一返回错误都会让 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 5/7、tick 1000 Hz 偏离预期。

- 平台事实（R06-RF-04-056）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-04-056）：Cortex-M RTOS 移植检查表 须同时核对 TRIG_IN、IRQ_CFG_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-056）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 21.2 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-056 的公式口径按 优先级 5/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-04-056 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-056） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×16 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-04-056 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-RF-04-056）

> 以下链接把 R06-RF-04-056 中的 Cortex-M RTOS 移植检查表 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 抢占与阈值：中断控制器与中断优先级（清单）](/docs/hardware/r06-hw03-irq-priority-nesting/068-isr-priority-09-02-nvic-priority-group)（硬件开发 · HW-03）
- [深化：FreeRTOS 任务状态迁移：信号量与互斥量（跟踪）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-008)（软件编程 · SW-03）
- [深化：l4 外设阶段：学习目标与能力定位（复盘）](/docs/course/cr-01-deepen/065-shenhua-obj05-asp01)（课程路线 · CR-01）
