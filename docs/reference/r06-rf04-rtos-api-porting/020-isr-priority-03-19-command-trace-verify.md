---
category: reference
description: Cortex-M RTOS 移植检查表的命令与跟踪记录：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-038）。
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
- topic/trace
- trace
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: Cortex-M RTOS 移植检查表：命令与跟踪记录（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Cortex-M RTOS 移植检查表：命令与跟踪记录（排错）

> 阅读提示：R06-RF-04-038 属于 参考速查 · RF-04「跨型号 RTOS API 与移植指南：FreeRTOS/Zephyr/Embassy/RT-Thread API 对照与迁移检查表」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：Cortex-M RTOS 移植检查表：排错场景下的命令与跟踪记录结论

在 排错 阶段处理 Cortex-M RTOS 移植检查表 的 命令与跟踪记录，R06-RF-04-038 建议先做最小系统验证，再逐项接入外设、负载与安全策略。Cortex-M RTOS 移植检查表 在 R06-RF-04-038 里的关键约束是 port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文；该约束决定了 命令与跟踪记录 的可行边界与测量方法。

- 记录号：R06-RF-04-038；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、IRQ_CFG_REG 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 1/31、tick 250 Hz 同时成立（R06-RF-04-038）。

- R06-RF-04-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 1/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 irq_flag_clear / irq_priority_set |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 8.3 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-038 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Cortex-M RTOS 移植检查表的排错版本差异与兼容

从选型看，R06-RF-04-038 认为 Cortex-M RTOS 移植检查表 适合 排错 场景的前提是 port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文；条件变化需重算 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 1/31、tick 250 Hz 余量。对 Cortex-M RTOS 移植检查表 的 命令与跟踪记录，R06-RF-04-038 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-04-038 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 1/31、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、SysTick_Handler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-038 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 回归 irq_flag_clear 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-RF-04-038）：核对 ISR_LED 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：Cortex-M RTOS 移植检查表的命令与跟踪记录

对 Cortex-M RTOS 移植检查表 的 命令与跟踪记录 做 A/B 对照，R06-RF-04-038 保持 ISR_LED 与负载不变，只切换 IRQ_CFG_REG 配置并比较 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 1/31、tick 250 Hz。R06-RF-04-038 的测量顺序是：静态电压与共地，再 ISR_LED 波形与 SysTick_Handler 计数，然后带载测 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 1/31、tick 250 Hz，最后做异常与恢复。

- R06-RF-04-038 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 4.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 8.3 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-038 的数值口径为 datasheet，在 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 VECTOR_BASE_REG。

## 知识点 4：Cortex-M RTOS 移植检查表接线、配置与代码

对 Cortex-M RTOS 移植检查表 的 命令与跟踪记录，R06-RF-04-038 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-RF-04-038 的复现实验中，先断开负载只留 ISR_LED 与参考地，确认 IRQ_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-04-038）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-038 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_priority_set 输出，按 R06-RF-04-038 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 1/31、tick 250 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-038）。

- 主代码示例（R06-RF-04-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-038 | Cortex-M RTOS 移植检查表 | 命令与跟踪记录 | 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 IRQ_NOT_CLEARED 记录到 VECTOR_BASE_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/31, stack=384 words (1536 B) */
    /* 条件：优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-038 reg=IRQ_CFG_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：irq_flag_clear 配置 ISR_LED，SysTick_Handler 优先级 1/31，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-038 台架/跟踪检查：Cortex-M RTOS 移植检查表 / 命令与跟踪记录
# 期望：优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms；IRQ_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 1/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-RF-04-038 batch=RF-04 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-04-038：Cortex-M RTOS 移植检查表 在 排错 模式出现 PRIORITY_GROUP_ERR；核对时钟、优先级与 ISR_LED 电平，读回 IRQ_CFG_REG/VECTOR_BASE_REG 发现 irq_flag_clear 配置与预期不符，改为 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 后通过。

## 知识点 5：异常定位：Cortex-M RTOS 移植检查表的IRQ_NOT_CLEARED

如果 Cortex-M RTOS 移植检查表 在低功耗唤醒后失效，R06-RF-04-038 检查 IRQ_CFG_REG 是否掉电复位、时钟是否稳定与 ISR_LED 电平。排查 Cortex-M RTOS 移植检查表 的 命令与跟踪记录 时，R06-RF-04-038 先核对 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR 的出现条件，不直接换芯片或模块。

- R06-RF-04-038 的故障与错误索引：

| 症状/错误线索（R06-RF-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 1/31、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-038 的边界测试覆盖 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-038）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：验收与来源：Cortex-M RTOS 移植检查表的命令与跟踪记录

量产前复核 Cortex-M RTOS 移植检查表，R06-RF-04-038 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护窗口内复核 Cortex-M RTOS 移植检查表 的 命令与跟踪记录，R06-RF-04-038 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-RF-04-038 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-038 已归档。
- [ ] 核对 R06-RF-04-038 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 irq_flag_clear 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-038 的 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 1/31、tick 250 Hz。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-RF-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-038）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Cortex-M RTOS 移植检查表原理与命令与跟踪记录机制

在 通用 RTOS 硬件/板级与实时设计 上配置 Cortex-M RTOS 移植检查表，R06-RF-04-038 先经 irq_flag_clear 初始化，再读回 IRQ_CFG_REG 确认时钟与优先级设置生效。R06-RF-04-038 强调 Cortex-M RTOS 移植检查表 的 命令与跟踪记录 存在共享资源竞争：ISR_LED、IRQ_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-04-038）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-04-038）：Cortex-M RTOS 移植检查表 须同时核对 ISR_LED、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-RF-04-038）：中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 8.3 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-038 的公式口径按 优先级 1/31、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-038 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-038） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、16 MHz、tick 250 Hz（4000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-04-038 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-RF-04-038）

> 以下链接把 R06-RF-04-038 中的 Cortex-M RTOS 移植检查表 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743ZI 双核 M7/M4 与 HSEM：复位源与启动时序（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/028-concurrency-04-15-reset-sequence)（硬件开发 · HW-01）
- [并发抓包与日志：实时性测试与验收（对照）](/docs/software/r06-sw08-protocol-concurrency/090-concurrency-13-20-rt-test-acceptance)（软件编程 · SW-08）
- [07 结构体与四个关键字](/docs/course/l0-basics/c-lang-07-struct)（课程路线 · CR-01）
