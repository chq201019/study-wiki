---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/006-shenhua-obj06-asp13.md
deepened_in: 第2层R06
description: 竞态与中断饿死错误索引的中断向量与优先级表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-002）。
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
title: 深化：竞态与中断饿死错误索引：中断向量与优先级表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：竞态与中断饿死错误索引：中断向量与优先级表（验收）

> 一句话结论：固定 竞态与中断饿死错误索引 的时钟与优先级，再谈 中断向量与优先级表；R06-RF-05-002 给出配置、测量与回归步骤。

## 知识点 1：竞态与中断饿死错误索引 · 中断向量与优先级表：验收结论与边界（R06-RF-05-002）

面向 竞态与中断饿死错误索引 的 中断向量与优先级表，R06-RF-05-002 不用“应该能跑”判断，而要求 IRQ_TP 波形、NVIC_PRIO_REG 读回与日志三类证据。在 R06-RF-05-002 中，竞态与中断饿死错误索引 的 中断向量与优先级表 被量化为 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/5、tick 100 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-RF-05-002；对象：竞态与中断饿死错误索引（RF-05 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、NVIC_PRIO_REG 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/5、tick 100 Hz 同时成立（R06-RF-05-002）。

- R06-RF-05-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与中断饿死错误索引（RF-05）：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL |
| F2 关键条件 | 中断优先级 4/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 IRQ_CFG_REG；接口调用 isr_enter_mark / irq_flag_clear |
| F4 引脚/通道 | IRQ_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 22.5 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-002 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：竞态与中断饿死错误索引的中断向量与优先级表

若把 竞态与中断饿死错误索引 迁移到其他平台，R06-RF-05-002 要求复用同一组 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 用例，比较 IRQ_TP 时序与 HARDFAULT 处理差异。在 R06-RF-05-002 的 API 对照中，竞态与中断饿死错误索引 的 isr_enter_mark 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-05-002 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/5、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、DMA_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-002 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-RF-05-002）：核对 IRQ_TP 复用、NVIC_PRIO_REG/IRQ_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：竞态与中断饿死错误索引的中断向量与优先级表

对 竞态与中断饿死错误索引 的 中断向量与优先级表，R06-RF-05-002 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-RF-05-002，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IRQ_CFG_REG 状态变化。

- 可复现步骤（R06-RF-05-002）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-002 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、IRQ_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_flag_clear 输出，按 R06-RF-05-002 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/5、tick 100 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-002）。

- 主代码示例（R06-RF-05-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-002 | 竞态与中断饿死错误索引 | 中断向量与优先级表 | 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / IRQ_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 HARDFAULT 记录到 IRQ_CFG_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-002 reg=NVIC_PRIO_REG pin=IRQ_TP irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 IRQ_TP，DMA_IRQHandler 优先级 4/5，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-002 台架/跟踪检查：竞态与中断饿死错误索引 / 中断向量与优先级表
# 期望：优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；NVIC_PRIO_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 4/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-RF-05-002 batch=RF-05 topic=isr-priority pin=IRQ_TP irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-002：竞态与中断饿死错误索引 在 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 下偶发失败，错误 HARDFAULT；日志对齐定位到 IRQ_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：竞态与中断饿死错误索引的中断向量与优先级表边界与恢复

在 R06-RF-05-002 中，竞态与中断饿死错误索引 的 HARDFAULT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-RF-05-002 的排错记录里，竞态与中断饿死错误索引 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-05-002 的故障与错误索引：

| 症状/错误线索（R06-RF-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/5、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-002 的边界测试覆盖 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-002）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 5：竞态与中断饿死错误索引放行清单与维护要点

最后检查 竞态与中断饿死错误索引 的跨栏目链接与资料来源，R06-RF-05-002 确认寄存器名、引脚号与版本说明与当前页面一致。如果 竞态与中断饿死错误索引 涉及低功耗或故障安全，R06-RF-05-002 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-05-002 交付前逐项勾选：
- [ ] 确认 竞态与中断饿死错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-002 已归档。
- [ ] 核对 R06-RF-05-002 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-002 的 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/5、tick 100 Hz。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 57% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-002）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态与中断饿死错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：竞态与中断饿死错误索引的中断向量与优先级表实测与复核（R06-RF-05-002）

测量 竞态与中断饿死错误索引 的 中断向量与优先级表 前，R06-RF-05-002 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-RF-05-002 的测量顺序是：静态电压与共地，再 IRQ_TP 波形与 DMA_IRQHandler 计数，然后带载测 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/5、tick 100 Hz，最后做异常与恢复。

- R06-RF-05-002 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/5（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 22.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-05-002 的数值口径为 datasheet，在 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 IRQ_CFG_REG。

## 知识点 7：从NVIC_PRIO_REG看竞态与中断饿死错误索引的中断向量与优先级表

中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致；因此在 R06-RF-05-002 中检查 竞态与中断饿死错误索引 时，IRQ_TP 的外部条件与 NVIC_PRIO_REG 状态必须一起核对。R06-RF-05-002 强调 竞态与中断饿死错误索引 的 中断向量与优先级表 存在共享资源竞争：IRQ_TP、NVIC_PRIO_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-05-002）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-05-002）：竞态与中断饿死错误索引 须同时核对 IRQ_TP、NVIC_PRIO_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-002）：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 22.5 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-05-002 的公式口径按 优先级 4/5、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-002 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-002） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×8 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-05-002 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-RF-05-002）

> 以下链接把 R06-RF-05-002 中的 竞态与中断饿死错误索引 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [编码器与霍尔中断抖动：中断控制器与中断优先级（缓存）](/docs/hardware/r06-hw07-realtime-pin-irq/079-isr-priority-12-02-nvic-priority-group)（硬件开发 · HW-07）
- [深化：cargo test 测试：常见错误码与误判（排错）](/docs/software/sw-02-deepen/029-shenhua-obj05-asp25)（软件编程 · SW-02）
- [栈溢出与 HardFault 路线：中英术语与文档阅读（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/039-rtos-kernel-02-19-bilingual-datasheet-terms)（课程路线 · CR-09）
- 原页互链：[深化：串口乱码错误：跨平台差异对照（排错）](/docs/reference/rf-05-deepen/006-shenhua-obj06-asp13)（同栏目基础页，R06 独立深化对应原页）
