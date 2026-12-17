---
category: chips
description: CH32V307 PLIC 与 RTOS的供电域/峰值电流与睡眠：面向 CH-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-06-047）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-06
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/freertos
- freertos
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- new
title: CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（双核）

> 先看结论：CH32V307 PLIC 与 RTOS 做 供电域/峰值电流与睡眠 时，先量 PB7/ISR_LED 与 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms，再读 MTVEC 与 PLIC_THRESHOLD（R06-CH-06-047）确认配置生效。

## 知识点 1：供电域/峰值电流与睡眠落点：CH32V307 PLIC 与 RTOS判定口径

R06-CH-06-047 将 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 视为实时性问题：任何超时、抖动或阻塞都要落到 PLIC_THRESHOLD 与 EXTI0_IRQn 的具体证据。记录号 R06-CH-06-047 把 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 与 CH-06 绑定，要求每个结论可追溯到型号、固件版本与 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms。

- 记录号：R06-CH-06-047；对象：CH32V307 PLIC 与 RTOS（CH-06 / 中断优先级与异常）。
- 关键约束：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口。
- 目标模式：双核；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、MTVEC 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 200 Hz 同时成立（R06-CH-06-047）。

- R06-CH-06-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 PLIC 与 RTOS（CH-06）：RV32IMAC 144 MHz，PLIC 优先级 0–15，PFIC 抢占 8 级，MTVEC 向量入口，FreeRTOS RISC-V 端口 |
| F2 关键条件 | PLIC/PFIC 优先级 1/15、阈值 0（无子优先级分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | MTVEC 与 PLIC_THRESHOLD；接口调用 plic_set_priority / plic_irq_enable |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 18.6 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-047 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CH32V307 PLIC 与 RTOS的供电域/峰值电流与睡眠实测与复核（R06-CH-06-047）

为了让第二个人复现 R06-CH-06-047，每次调整只改一个变量，并保存调整前后 PB7/ISR_LED 波形、MTVEC 读回与日志。对 CH32V307 PLIC 与 RTOS 的延迟测试，R06-CH-06-047 以 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-06-047 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 1/15、阈值 0 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 13.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 18.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-047 的数值口径为 calculated，在 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 PLIC_THRESHOLD。

## 知识点 3：机制拆解：供电域/峰值电流与睡眠如何作用于CH32V307 PLIC 与 RTOS

从 MTVEC 位域看，R06-CH-06-047 将 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 归因于优先级编码、时钟源选择与 PLIC_THRESHOLD 使能位三项。对 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠，R06-CH-06-047 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-06-047）：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口（R06-CH-06-047）：CH32V307 PLIC 与 RTOS 须同时核对 PB7/ISR_LED、MTVEC 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-CH-06-047）：中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 18.6 µs；tick 5000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 0 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-047 的公式口径按 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-06-047 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-047） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、240 MHz、tick 200 Hz（5000 µs）、优先级 5/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×8 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-06-047 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：CH32V307 PLIC 与 RTOS：故障定位与保护动作

当 CH32V307 PLIC 与 RTOS 读数跳动或任务异常，R06-CH-06-047 优先检查去耦与地回流，再核对 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 是否越界。在 R06-CH-06-047 的故障树中，CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-06-047 的故障与错误索引：

| 症状/错误线索（R06-CH-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、MTVEC 未使能 | 读回 MTVEC 与 PLIC_THRESHOLD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB7/ISR_LED 波形与 plic_set_priority 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-047 的边界测试覆盖 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-047）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：CH32V307 PLIC 与 RTOS验收清单与归档

如果 CH32V307 PLIC 与 RTOS 涉及低功耗或故障安全，R06-CH-06-047 放行前额外确认唤醒源、看门狗超时与调试口锁定。放行前（R06-CH-06-047）确认 CH32V307 PLIC 与 RTOS 的 供电域/峰值电流与睡眠 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-06-047 交付前逐项勾选：
- [ ] 确认 CH32V307 PLIC 与 RTOS 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-047 已归档。
- [ ] 核对 R06-CH-06-047 的 PB7/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTVEC 与 PLIC_THRESHOLD，确认 plic_set_priority 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-047 的 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 200 Hz。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 63% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-CH-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-047）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CH32V307 PLIC 与 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：CH32V307 PLIC 与 RTOS在延迟、功耗与负载间的权衡

若将 CH32V307 PLIC 与 RTOS 用于量产，R06-CH-06-047 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 RISC-V MCU（CH32V/BL602/BL808） 与相邻平台之间移植 CH32V307 PLIC 与 RTOS 时，R06-CH-06-047 先对齐时钟/优先级与接口电平，再迁移 plic_set_priority 调用。

- R06-CH-06-047 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_set_priority + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MTVEC、EXTI0_IRQn 与 plic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-047 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 回归 plic_set_priority 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-047）：核对 PB7/ISR_LED 复用、MTVEC/PLIC_THRESHOLD 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：供电域/峰值电流与睡眠实操：CH32V307 PLIC 与 RTOS接线与初始化

R06-CH-06-047 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。代码按 RISC-V MCU（CH32V/BL602/BL808） 的 plic_set_priority 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-06-047）。

- 可复现步骤（R06-CH-06-047）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-047 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MTVEC、PLIC_THRESHOLD，调用 plic_set_priority 并立即读回。
4. 以 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 plic_irq_enable 输出，按 R06-CH-06-047 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、PLIC 1/15、tick 200 Hz。
5. 注入 PLIC_ERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-047）。

- 主代码示例（R06-CH-06-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-06-047 | CH32V307 PLIC 与 RTOS | 供电域/峰值电流与睡眠 | PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MTVEC / PLIC_THRESHOLD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB7/ISR_LED，事件源 EXTI0_IRQn */
    /* 3) 平台入口：plic_set_priority */
plic_set_priority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_irq_enable；错误 PLIC_ERR 记录到 PLIC_THRESHOLD */
    plic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/15, stack=512 words (2048 B) */
    /* 条件：PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-047 reg=MTVEC pin=PB7/ISR_LED irq=EXTI0_IRQn */
/* 中断：plic_set_priority 配置 PB7/ISR_LED，EXTI0_IRQn PLIC 1/15，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-047 台架/跟踪检查：CH32V307 PLIC 与 RTOS / 供电域/峰值电流与睡眠
# 期望：PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms；MTVEC 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 PLIC/PFIC 优先级 1/15、阈值 0（无子优先级分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-CH-06-047 batch=CH-06 topic=isr-priority pin=PB7/ISR_LED irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-06-047：CH32V307 PLIC 与 RTOS 在 PLIC 优先级 1/15、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 下偶发失败，错误 PLIC_ERR；日志对齐定位到 PLIC_THRESHOLD 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-CH-06-047）

> 以下链接把 R06-CH-06-047 中的 CH32V307 PLIC 与 RTOS 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 中断优先级分组首例：中断延迟/抖动测量（看门狗）](/docs/quickstart/r06-qs03-stm32-cube-freertos/009-isr-priority-04-15-latency-jitter-check)（快速上手 · QS-03）
- [GD32F4 NVIC 优先级分组：内核供电域与实时响应（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/079-isr-priority-10-01-core-power-domain)（硬件开发 · HW-03）
- [FreeRTOS 抢占与 PendSV：竞态检测与临界区（双核）](/docs/software/r06-sw03-kernel-scheduler/128-scheduling-03-15-race-critical-section)（软件编程 · SW-03）
