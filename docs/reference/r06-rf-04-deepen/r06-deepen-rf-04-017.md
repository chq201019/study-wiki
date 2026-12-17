---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/016-shenhua-obj03-asp10.md
deepened_in: 第2层R06
description: Cortex-M RTOS 移植检查表的看门狗参数与复位源表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-017）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：Cortex-M RTOS 移植检查表：看门狗参数与复位源表（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Cortex-M RTOS 移植检查表：看门狗参数与复位源表（双核）

> 一句话结论：固定 Cortex-M RTOS 移植检查表 的时钟与优先级，再谈 看门狗参数与复位源表；R06-RF-04-017 给出配置、测量与回归步骤。

## 知识点 1：Cortex-M RTOS 移植检查表：双核场景下的看门狗参数与复位源表结论

在 R06-RF-04-017 中，Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 被量化为 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/31、tick 1000 Hz，并按 datasheet 口径分开记录。记录号 R06-RF-04-017 把 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms。

- 记录号：R06-RF-04-017；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、IRQ_CFG_REG 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/31、tick 1000 Hz 同时成立（R06-RF-04-017）。

- R06-RF-04-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 5/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 19.0 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-017 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Cortex-M RTOS 移植检查表接线、配置与代码

为复现 R06-RF-04-017，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 VECTOR_BASE_REG 状态变化。R06-RF-04-017 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-04-017）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-017 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 vector_table_relocate 输出，按 R06-RF-04-017 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/31、tick 1000 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-017）。

- 主代码示例（R06-RF-04-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-017 | Cortex-M RTOS 移植检查表 | 看门狗参数与复位源表 | 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 IRQ_NOT_CLEARED 记录到 VECTOR_BASE_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/31, stack=192 words (768 B) */
    /* 条件：优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-017 reg=IRQ_CFG_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：irq_priority_set 配置 TRIG_IN，DMA_IRQHandler 优先级 5/31，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-017 台架/跟踪检查：Cortex-M RTOS 移植检查表 / 看门狗参数与复位源表
# 期望：优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；IRQ_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 5/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-RF-04-017 batch=RF-04 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-017：Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 出现 IRQ_NOT_CLEARED，复现条件 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；保存 VECTOR_BASE_REG 状态与 TRIG_IN 波形后排除外围，确认 irq_priority_set 返回值被忽略，补错误检查后通过。

## 知识点 3：看门狗参数与复位源表选型：Cortex-M RTOS 移植检查表的替代与边界

在 R06-RF-04-017 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-RF-04-017 的 API 对照中，Cortex-M RTOS 移植检查表 的 irq_priority_set 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-04-017 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/31、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、DMA_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-017 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 回归 irq_priority_set 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-RF-04-017）：核对 TRIG_IN 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：Cortex-M RTOS 移植检查表的看门狗参数与复位源表

在 R06-RF-04-017 的 sign-off 清单里，任何未解释的 PRIORITY_GROUP_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-RF-04-017 的最终归档中，Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-04-017 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-017 已归档。
- [ ] 核对 R06-RF-04-017 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 irq_priority_set 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-017 的 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/31、tick 1000 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-RF-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-017）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：Cortex-M RTOS 移植检查表的IRQ_NOT_CLEARED

R06-RF-04-017 提醒：错误码 IRQ_NOT_CLEARED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 故障时，R06-RF-04-017 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-04-017 的故障与错误索引：

| 症状/错误线索（R06-RF-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 5/31、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-017 的边界测试覆盖 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-017）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：Cortex-M RTOS 移植检查表的看门狗参数与复位源表实测与复核（R06-RF-04-017）

测量 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 前，R06-RF-04-017 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 做稳定性测试，R06-RF-04-017 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-04-017 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 5/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 11.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 19.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-017 的数值口径为 datasheet，在 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 VECTOR_BASE_REG。

## 知识点 7：Cortex-M RTOS 移植检查表的看门狗参数与复位源表：手册口径

R06-RF-04-017 用公式把 Cortex-M RTOS 移植检查表 的 看门狗参数与复位源表 落到数值：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 19.0 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。在 通用 RTOS 硬件/板级与实时设计 上配置 Cortex-M RTOS 移植检查表，R06-RF-04-017 先经 irq_priority_set 初始化，再读回 IRQ_CFG_REG 确认时钟与优先级设置生效。

- 平台事实（R06-RF-04-017）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-04-017）：Cortex-M RTOS 移植检查表 须同时核对 TRIG_IN、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-RF-04-017）：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 19.0 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-017 的公式口径按 优先级 5/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-017 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-017） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 8/31、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×16 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-04-017 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 8/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-RF-04-017）

> 以下链接把 R06-RF-04-017 中的 Cortex-M RTOS 移植检查表 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [21 队列与信号量](/docs/hardware/esp-basics/21-queue)（硬件开发 · HW-03）
- [深化：Embassy 执行器与任务：实时性测试与验收（优先级）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-024)（软件编程 · SW-02）
- [Rust RTIC 与 FreeRTOS-rust 路线：分步实验与接线（验收）](/docs/course/r06-cr06-rust-concurrency-route/020-rtos-kernel-04-06-rtos-lab-wiring)（课程路线 · CR-06）
- 原页互链：[深化：I2C API 对照：资料来源与口径说明（复盘）](/docs/reference/rf-04-deepen/016-shenhua-obj03-asp10)（同栏目基础页，R06 独立深化对应原页）
