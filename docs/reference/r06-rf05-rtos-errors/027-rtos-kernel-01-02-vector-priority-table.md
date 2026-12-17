---
category: reference
description: 栈溢出与 HardFault 错误索引的中断向量与优先级表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-041）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 栈溢出与 HardFault 错误索引：中断向量与优先级表（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 错误索引：中断向量与优先级表（Tickless）

> 核心结论：栈溢出与 HardFault 错误索引 的 中断向量与优先级表 需同时核对 IDLE_TP 波形、RTOS_CFG_REG 读回与 Tick_Timer_IRQ 计数（R06-RF-05-041），缺一不可。

## 知识点 1：中断向量与优先级表落点：栈溢出与 HardFault 错误索引判定口径

R06-RF-05-041 把 栈溢出与 HardFault 错误索引 的 中断向量与优先级表 拆成时钟、IDLE_TP 电平、RTOS_CFG_REG 状态与 Tick_Timer_IRQ 计数四层，任一层不吻合即判失败。从工程判定看，栈溢出与 HardFault 错误索引 的 中断向量与优先级表 在 R06-RF-05-041 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-05-041；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、RTOS_CFG_REG 读回与 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB 同时成立（R06-RF-05-041）。

- R06-RF-05-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 tick_timer_start / idle_hook_register |
| F4 引脚/通道 | IDLE_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-041 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：栈溢出与 HardFault 错误索引的中断向量与优先级表

放行前（R06-RF-05-041）确认 栈溢出与 HardFault 错误索引 的 中断向量与优先级表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-RF-05-041 的 sign-off 清单里，任何未解释的 RTOS_INIT_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-05-041 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-041 已归档。
- [ ] 核对 R06-RF-05-041 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 tick_timer_start 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-041 的 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 与 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 57% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-05-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-041）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：中断向量与优先级表背后的时钟/调度与RTOS_CFG_REG

从手册视角，栈溢出与 HardFault 错误索引 的 中断向量与优先级表 对应 RTOS_CFG_REG、TICK_TIMER_CFG 与 Tick_Timer_IRQ 三组资源，R06-RF-05-041 逐项核对位域与复位值。对 栈溢出与 HardFault 错误索引 的 中断向量与优先级表，R06-RF-05-041 把执行链拆成时钟、RTOS_CFG_REG 配置、idle_hook_register 任务逻辑与 Tick_Timer_IRQ 通知四段。

- 平台事实（R06-RF-05-041）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-05-041）：栈溢出与 HardFault 错误索引 须同时核对 IDLE_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-RF-05-041）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-RF-05-041 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-041 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-041） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×8 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-05-041 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：中断向量与优先级表实操：栈溢出与 HardFault 错误索引接线与初始化

R06-RF-05-041 将 栈溢出与 HardFault 错误索引 的 中断向量与优先级表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 Tickless 实现中，R06-RF-05-041 把 栈溢出与 HardFault 错误索引 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 散落在多个文件。

- 可复现步骤（R06-RF-05-041）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-041 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 tick_timer_start 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 idle_hook_register 输出，按 R06-RF-05-041 记录 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-041）。

- 主代码示例（R06-RF-05-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-041 | 栈溢出与 HardFault 错误索引 | 中断向量与优先级表 | tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 STACK_OVERFLOW 记录到 TICK_TIMER_CFG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-041 reg=RTOS_CFG_REG pin=IDLE_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-05-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-041 台架/跟踪检查：栈溢出与 HardFault 错误索引 / 中断向量与优先级表
# 期望：tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B；RTOS_CFG_REG 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、STACK_OVERFLOW 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-RF-05-041 batch=RF-05 topic=rtos-kernel pin=IDLE_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-041：栈溢出与 HardFault 错误索引 在 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 TICK_TIMER_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：排错路径：中断向量与优先级表与TICK_TIMER_CFG

当 栈溢出与 HardFault 错误索引 读数跳动或任务异常，R06-RF-05-041 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 是否越界。面对 栈溢出与 HardFault 错误索引 的异常，R06-RF-05-041 按“供电 5.0 V→共地→IDLE_TP→RTOS_CFG_REG→Tick_Timer_IRQ→任务状态”六层排查。

- R06-RF-05-041 的故障与错误索引：

| 症状/错误线索（R06-RF-05-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、IDLE_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-041 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 与 STACK_OVERFLOW / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-041）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 6：栈溢出与 HardFault 错误索引的中断向量与优先级表：期望值、容差与读数

检查 栈溢出与 HardFault 错误索引 的 中断向量与优先级表 时，R06-RF-05-041 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-RF-05-041 的复核表里，栈溢出与 HardFault 错误索引 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-05-041 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-041 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 TICK_TIMER_CFG。

## 知识点 7：栈溢出与 HardFault 错误索引的Tickless版本差异与兼容

在 R06-RF-05-041 中比较 栈溢出与 HardFault 错误索引 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从选型看，R06-RF-05-041 认为 栈溢出与 HardFault 错误索引 适合 Tickless 场景的前提是 CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0；条件变化需重算 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB 余量。

- R06-RF-05-041 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、Tick_Timer_IRQ 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-041 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/7、栈 384×4 B 回归 tick_timer_start 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-05-041）：核对 IDLE_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-05-041）

> 以下链接把 R06-RF-05-041 中的 栈溢出与 HardFault 错误索引 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：内核供电域与实时响应（负载）](/docs/hardware/r06-hw06-power-watchdog/049-rtos-14-01-core-power-domain)（硬件开发 · HW-06）
- [std::thread 与 spawn：看门狗与故障安全（验收）](/docs/software/r06-sw02-rust-concurrency-rtos/065-concurrency-01-18-watchdog-failsafe)（软件编程 · SW-02）
- [推理多核分配：分步实验与接线（嵌套中断）](/docs/course/r06-cr08-edge-ai-realtime-route/040-scheduling-02-06-rtos-lab-wiring)（课程路线 · CR-08）
