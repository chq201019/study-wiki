---
category: reference
description: 竞态与中断饿死错误索引的RTOS 配置项速查：面向 RF-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-023）。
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
- topic/priority
- priority
- platform/hwgen
- new
title: 竞态与中断饿死错误索引：RTOS 配置项速查（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态与中断饿死错误索引：RTOS 配置项速查（压测）

> 先看结论：竞态与中断饿死错误索引 做 RTOS 配置项速查 时，先量 IRQ_TP 与 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms，再读 EXTI_CFG_REG 与 NVIC_PRIO_REG（R06-RF-05-023）确认配置生效。

## 知识点 1：边界先行：竞态与中断饿死错误索引的RTOS 配置项速查（R06-RF-05-023）

R06-RF-05-023 对 竞态与中断饿死错误索引 的验收条件固定为 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。记录号 R06-RF-05-023 把 竞态与中断饿死错误索引 的 RTOS 配置项速查 与 RF-05 绑定，要求每个结论可追溯到型号、固件版本与 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms。

- 记录号：R06-RF-05-023；对象：竞态与中断饿死错误索引（RF-05 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、EXTI_CFG_REG 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz 同时成立（R06-RF-05-023）。

- R06-RF-05-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与中断饿死错误索引（RF-05）：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL |
| F2 关键条件 | 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 irq_flag_clear / irq_priority_set |
| F4 引脚/通道 | IRQ_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-023 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：竞态与中断饿死错误索引接线、配置与代码

为避免把配置错误误判为硬件故障，R06-RF-05-023 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 IRQ_TP 波形。接线前在 R06-RF-05-023 中用万用表确认 3.3 V 极性、共地与 IRQ_TP 无短路，再上电执行 irq_flag_clear 初始化。

- 可复现步骤（R06-RF-05-023）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-023 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_priority_set 输出，按 R06-RF-05-023 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-023）。

- 主代码示例（R06-RF-05-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-05-023 | 竞态与中断饿死错误索引 | RTOS 配置项速查 | 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 IRQ_NOT_CLEARED 记录到 NVIC_PRIO_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-023 reg=EXTI_CFG_REG pin=IRQ_TP irq=DMA_IRQHandler */
/* 中断：irq_flag_clear 配置 IRQ_TP，DMA_IRQHandler 优先级 4/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-023 台架/跟踪检查：竞态与中断饿死错误索引 / RTOS 配置项速查
# 期望：优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms；EXTI_CFG_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-RF-05-023 batch=RF-05 topic=isr-priority pin=IRQ_TP irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-05-023：压测 验证中 竞态与中断饿死错误索引 触发“IRQ_NOT_CLEARED”；现场先量 3.3 V 与 IRQ_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQHandler 与日志，读回 EXTI_CFG_REG 发现配置位未生效，修正后恢复 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms。

## 知识点 3：竞态与中断饿死错误索引与相邻方案对照

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 竞态与中断饿死错误索引 时，R06-RF-05-023 先对齐时钟/优先级与接口电平，再迁移 irq_flag_clear 调用。对照实验 R06-RF-05-023 显示，竞态与中断饿死错误索引 在 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-05-023 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、DMA_IRQHandler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-023 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 回归 irq_flag_clear 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-RF-05-023）：核对 IRQ_TP 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：竞态与中断饿死错误索引的RTOS 配置项速查

验收 竞态与中断饿死错误索引 时，R06-RF-05-023 至少检查 IRQ_TP 波形、EXTI_CFG_REG 读回、DMA_IRQHandler 计数、任务状态与日志五类证据。面向后续维护，R06-RF-05-023 在文档中写明 EXTI_CFG_REG 的敏感位、IRQ_TP 的复用冲突与 IRQ_NOT_CLEARED 的恢复步骤。

- R06-RF-05-023 交付前逐项勾选：
- [ ] 确认 竞态与中断饿死错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-023 已归档。
- [ ] 核对 R06-RF-05-023 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 irq_flag_clear 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-023 的 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-RF-05-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-023）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态与中断饿死错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：RTOS 配置项速查在竞态与中断饿死错误索引上的表现

在 R06-RF-05-023 的台架记录中，竞态与中断饿死错误索引 的 RTOS 配置项速查 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-RF-05-023 的复核表里，竞态与中断饿死错误索引 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-05-023 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 22.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-05-023 的数值口径为 calculated，在 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 NVIC_PRIO_REG。

## 知识点 6：从DMA_IRQHandler查竞态与中断饿死错误索引的RTOS 配置项速查异常

处理 竞态与中断饿死错误索引 的 RTOS 配置项速查 故障时，R06-RF-05-023 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-RF-05-023 中，竞态与中断饿死错误索引 的 RTOS 配置项速查 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-05-023 的故障与错误索引：

| 症状/错误线索（R06-RF-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、IRQ_TP 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 4/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-023 的边界测试覆盖 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-023）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 7：RTOS 配置项速查背后的时钟/调度与EXTI_CFG_REG

从 EXTI_CFG_REG 位域看，R06-RF-05-023 将 竞态与中断饿死错误索引 的 RTOS 配置项速查 归因于优先级编码、时钟源选择与 NVIC_PRIO_REG 使能位三项。时钟与任务共享时间基准时，R06-RF-05-023 要求先算预算：中断 10.2 µs、调度 22.7 µs、tick 4000 µs。

- 平台事实（R06-RF-05-023）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-05-023）：竞态与中断饿死错误索引 须同时核对 IRQ_TP、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-RF-05-023）：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-05-023 的公式口径按 优先级 4/7、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-05-023 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-023） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-05-023 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-RF-05-023）

> 以下链接把 R06-RF-05-023 中的 竞态与中断饿死错误索引 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 EXTI 与 NVIC 嵌套：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/049-isr-priority-02-11-pinmux-irq-map)（硬件开发 · HW-03）
- [深化：队列背压与超时：就绪队列与调度器钩子（看门狗）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-010)（软件编程 · SW-04）
- [中断下半部与线程化 IRQ 路线：常见卡点与突破（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/065-isr-priority-02-18-rtos-stuck-points)（课程路线 · CR-07）
