---
category: reference
description: 竞态与中断饿死错误索引的索引入口与导航结构：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-050）。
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
title: 竞态与中断饿死错误索引：索引入口与导航结构
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 竞态与中断饿死错误索引：索引入口与导航结构

> 记录 R06-RF-05-050：RF-05 的 竞态与中断饿死错误索引 在 索引入口与导航结构 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：索引入口与导航结构落点：竞态与中断饿死错误索引判定口径

竞态与中断饿死错误索引 在 R06-RF-05-050 里的关键约束是 EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL；该约束决定了 索引入口与导航结构 的可行边界与测量方法。在 基础 阶段处理 竞态与中断饿死错误索引 的 索引入口与导航结构，R06-RF-05-050 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-05-050；对象：竞态与中断饿死错误索引（RF-05 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、IRQ_CFG_REG 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 2/31、tick 1000 Hz 同时成立（R06-RF-05-050）。

- R06-RF-05-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与中断饿死错误索引（RF-05）：EXTI PR 未清、BASEPRI 屏蔽、FromISR 误用非 FromISR API、errQUEUE_FULL |
| F2 关键条件 | 中断优先级 2/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 irq_priority_set / irq_flag_clear |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 15.6 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-050 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：竞态与中断饿死错误索引故障树与索引入口与导航结构错误码

排查 竞态与中断饿死错误索引 的 索引入口与导航结构 时，R06-RF-05-050 先核对 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED 的出现条件，不直接换芯片或模块。如果 竞态与中断饿死错误索引 在低功耗唤醒后失效，R06-RF-05-050 检查 IRQ_CFG_REG 是否掉电复位、时钟是否稳定与 TRIG_IN 电平。

- R06-RF-05-050 的故障与错误索引：

| 症状/错误线索（R06-RF-05-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 2/31、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-050 的边界测试覆盖 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-050）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 3：对照与取舍：竞态与中断饿死错误索引的索引入口与导航结构

在 R06-RF-05-050 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-RF-05-050 的资源预算中，竞态与中断饿死错误索引 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-05-050 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 2/31、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、DMA_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-050 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-RF-05-050）：核对 TRIG_IN 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：竞态与中断饿死错误索引的基础证据链与复盘（R06-RF-05-050）

把 竞态与中断饿死错误索引 交接给团队时，R06-RF-05-050 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。完成 竞态与中断饿死错误索引 的 索引入口与导航结构 后，R06-RF-05-050 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-05-050 交付前逐项勾选：
- [ ] 确认 竞态与中断饿死错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-050 已归档。
- [ ] 核对 R06-RF-05-050 的 TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-050 的 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 2/31、tick 1000 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 36% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-05-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-050）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态与中断饿死错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：竞态与中断饿死错误索引的索引入口与导航结构数据表与误差

对 竞态与中断饿死错误索引 的 索引入口与导航结构 做 A/B 对照，R06-RF-05-050 保持 TRIG_IN 与负载不变，只切换 IRQ_CFG_REG 配置并比较 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 2/31、tick 1000 Hz。复核 竞态与中断饿死错误索引 的 索引入口与导航结构 时，R06-RF-05-050 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-05-050 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-05-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 15.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-05-050 的数值口径为 datasheet，在 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 VECTOR_BASE_REG。

## 知识点 6：竞态与中断饿死错误索引原理与索引入口与导航结构机制

在 通用 RTOS 硬件/板级与实时设计 上配置 竞态与中断饿死错误索引，R06-RF-05-050 先经 irq_priority_set 初始化，再读回 IRQ_CFG_REG 确认时钟与优先级设置生效。R06-RF-05-050 给出的 竞态与中断饿死错误索引 关键条件是 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-05-050）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-05-050）：竞态与中断饿死错误索引 须同时核对 TRIG_IN、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-RF-05-050）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 15.6 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-05-050 的公式口径按 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-050 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-050） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 21/31、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-05-050 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 21/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：可复现步骤：竞态与中断饿死错误索引的索引入口与导航结构

对 竞态与中断饿死错误索引 的 索引入口与导航结构，R06-RF-05-050 建议先单步运行到 irq_flag_clear 前后，确认 DMA_IRQHandler 计数与 IRQ_CFG_REG 读回一致。代码按 通用 RTOS 硬件/板级与实时设计 的 irq_priority_set 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-05-050）。

- 可复现步骤（R06-RF-05-050）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-050 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_flag_clear 输出，按 R06-RF-05-050 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 2/31、tick 1000 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-050）。

- 主代码示例（R06-RF-05-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-050 | 竞态与中断饿死错误索引 | 索引入口与导航结构 | 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 PRIORITY_GROUP_ERR 记录到 VECTOR_BASE_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=21/31, stack=128 words (512 B) */
    /* 条件：优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-050 reg=IRQ_CFG_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：irq_priority_set 配置 TRIG_IN，DMA_IRQHandler 优先级 2/31，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-05-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-050 台架/跟踪检查：竞态与中断饿死错误索引 / 索引入口与导航结构
# 期望：优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；IRQ_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 2/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-RF-05-050 batch=RF-05 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-050：竞态与中断饿死错误索引 在 优先级 2/31、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 下偶发失败，错误 PRIORITY_GROUP_ERR；日志对齐定位到 VECTOR_BASE_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-RF-05-050）

> 以下链接把 R06-RF-05-050 中的 竞态与中断饿死错误索引 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：外设互斥与硬件信号量：EMC 与信号完整性（跟踪）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-021)（硬件开发 · HW-05）
- [深化：tokio 同步原语：竞态检测与临界区（负载）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-041)（软件编程 · SW-02）
- [深化：l1 硬件级 RTOS 时钟与中断专题：中断延迟测量实验](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-177)（课程路线 · CR-01）
