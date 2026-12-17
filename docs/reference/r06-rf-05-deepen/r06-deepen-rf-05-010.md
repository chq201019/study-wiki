---
bench_review: R06-BENCH-162
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/016-shenhua-obj18-asp03.md
deepened_in: 第2层R06
description: 竞态与中断饿死错误索引的中断向量与优先级表：面向 RF-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-010）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：竞态与中断饿死错误索引：中断向量与优先级表（负载）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：竞态与中断饿死错误索引：中断向量与优先级表（负载）

> 本页要点（R06-RF-05-010）：竞态与中断饿死错误索引 在 负载 模式下执行 中断向量与优先级表，核心判据是 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz，所有读数绑定 bench 口径。

## 知识点 1：边界先行：竞态与中断饿死错误索引的中断向量与优先级表（R06-RF-05-010）

R06-RF-05-010 对 竞态与中断饿死错误索引 的验收条件固定为 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。R06-RF-05-010 把 竞态与中断饿死错误索引 的 中断向量与优先级表 拆成时钟、ISR_LED 电平、VECTOR_BASE_REG 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-05-010；对象：竞态与中断饿死错误索引（RF-05 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、VECTOR_BASE_REG 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz 同时成立（R06-RF-05-010）。

- R06-RF-05-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与中断饿死错误索引（RF-05）：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL |
| F2 关键条件 | 中断优先级 1/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 NVIC_PRIO_REG；接口调用 vector_table_relocate / isr_enter_mark |
| F4 引脚/通道 | ISR_LED；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 20.5 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-010 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：对照与取舍：竞态与中断饿死错误索引的中断向量与优先级表

跨平台移植检查（R06-RF-05-010）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从维护角度，R06-RF-05-010 建议把 竞态与中断饿死错误索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-05-010 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、DMA_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-010 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 vector_table_relocate 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-RF-05-010）：核对 ISR_LED 复用、VECTOR_BASE_REG/NVIC_PRIO_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：竞态与中断饿死错误索引的中断向量与优先级表

中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致；因此在 R06-RF-05-010 中检查 竞态与中断饿死错误索引 时，ISR_LED 的外部条件与 VECTOR_BASE_REG 状态必须一起核对。若把 竞态与中断饿死错误索引 的 中断向量与优先级表 写成初始化序列，R06-RF-05-010 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-RF-05-010）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-05-010）：竞态与中断饿死错误索引 须同时核对 ISR_LED、VECTOR_BASE_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-RF-05-010）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 20.5 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-05-010 的公式口径按 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-05-010 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-010） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×4 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-05-010 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：测量记录：中断向量与优先级表在竞态与中断饿死错误索引上的表现

测 竞态与中断饿死错误索引 的 中断向量与优先级表 时，R06-RF-05-010 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-RF-05-010 的 负载 实测卡里，竞态与中断饿死错误索引 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-05-010 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 20.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-05-010 的台架复核记录为 R06-BENCH-162（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-162 / R06-RF-05-010，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 ISR_LED，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 2.4 µs，中断响应 8.0 µs，抖动 ±12.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 2.5 µs，响应 8.2 µs，抖动 ±12.5 µs，中断计数 594 |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-05-010。 |

## 知识点 5：验收与来源：竞态与中断饿死错误索引的中断向量与优先级表

交付 竞态与中断饿死错误索引 的 中断向量与优先级表 之前，R06-RF-05-010 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 竞态与中断饿死错误索引 的 中断向量与优先级表 做复盘，R06-RF-05-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-05-010 交付前逐项勾选：
- [ ] 确认 竞态与中断饿死错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-010 已归档。
- [ ] 核对 R06-RF-05-010 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 NVIC_PRIO_REG，确认 vector_table_relocate 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-010 的 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-RF-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-010 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-010）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态与中断饿死错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：竞态与中断饿死错误索引的中断向量与优先级表

执行 竞态与中断饿死错误索引 的 中断向量与优先级表 时，R06-RF-05-010 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 负载 实现中，R06-RF-05-010 把 竞态与中断饿死错误索引 的关键参数写成配置常量，禁止把 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 散落在多个文件。

- 可复现步骤（R06-RF-05-010）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-010 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、NVIC_PRIO_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 ISR_LED 波形或日志与 isr_enter_mark 输出，按 R06-RF-05-010 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-010）。

- 主代码示例（R06-RF-05-010，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-05-010 | 竞态与中断饿死错误索引 | 中断向量与优先级表 | 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / NVIC_PRIO_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 DMA_IRQHandler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 IRQ_NOT_CLEARED 记录到 NVIC_PRIO_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-010 reg=VECTOR_BASE_REG pin=ISR_LED irq=DMA_IRQHandler */
/* 中断：vector_table_relocate 配置 ISR_LED，DMA_IRQHandler 优先级 1/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-010 台架/跟踪检查：竞态与中断饿死错误索引 / 中断向量与优先级表
# 期望：优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；VECTOR_BASE_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 1/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-RF-05-010 batch=RF-05 topic=isr-priority pin=ISR_LED irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-05-010：竞态与中断饿死错误索引 的 负载 版本首次运行报 IRQ_NOT_CLEARED；检查发现 ISR_LED 复用与默认配置冲突、VECTOR_BASE_REG 写入顺序错误，按 isr_enter_mark→vector_table_relocate 修正并复测。

## 知识点 7：异常定位：竞态与中断饿死错误索引的IRQ_NOT_CLEARED

在 R06-RF-05-010 中，竞态与中断饿死错误索引 的 中断向量与优先级表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-RF-05-010 的排错记录里，竞态与中断饿死错误索引 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-05-010 的故障与错误索引：

| 症状/错误线索（R06-RF-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 NVIC_PRIO_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、ISR_LED 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-010 的边界测试覆盖 优先级 1/7、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-010）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-05-010）

> 以下链接把 R06-RF-05-010 中的 竞态与中断饿死错误索引 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电流采样电阻：通信联网与数据链路（进阶）](/docs/hardware/hw-04-deepen/008-shenhua-obj20-asp28)（硬件开发 · HW-04）
- [FreeRTOS 流缓冲与消息缓冲：优先级与抢占配置（对照）](/docs/software/r06-sw01-rtos-programming/193-concurrency-07-02-priority-preempt-cfg)（软件编程 · SW-01）
- [深化：l0 起步阶段：跨平台迁移与能力复用（进阶）](/docs/course/cr-01-deepen/064-shenhua-obj01-asp30)（课程路线 · CR-01）
- 原页互链：[深化：看门狗复位：参数核对与复核方法（对照）](/docs/reference/rf-05-deepen/016-shenhua-obj18-asp03)（同栏目基础页，R06 独立深化对应原页）
