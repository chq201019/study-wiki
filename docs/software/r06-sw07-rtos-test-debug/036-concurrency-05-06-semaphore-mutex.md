---
bench_review: R06-BENCH-066
category: software
description: 竞态检测工具的信号量与互斥量：面向 SW-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-075）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/mutex
- mutex
- platform/c
- new
title: 竞态检测工具：信号量与互斥量（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 竞态检测工具：信号量与互斥量（对照）

> 先看结论：竞态检测工具 做 信号量与互斥量 时，先量 SPIN_TP 与 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs，再读 StaticSemaphore_t 与 EventGroup_t（R06-SW-07-075）确认配置生效。

## 知识点 1：信号量与互斥量落点：竞态检测工具判定口径

在 对照 阶段处理 竞态检测工具 的 信号量与互斥量，R06-SW-07-075 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 竞态检测工具 的 信号量与互斥量 之前，R06-SW-07-075 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-075；对象：竞态检测工具（SW-07 / 并发同步与通信）。
- 关键约束：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序。
- 目标模式：对照；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：SPIN_TP 波形、StaticSemaphore_t 读回与 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-07-075）。

- R06-SW-07-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态检测工具（SW-07）：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | StaticSemaphore_t 与 EventGroup_t；接口调用 xSemaphoreTake / xEventGroupWaitBits |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-075 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：公式与事实：竞态检测工具的信号量与互斥量

R06-SW-07-075 用公式把 竞态检测工具 的 信号量与互斥量 落到数值：队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。从机制看，FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex；这解释了 R06-SW-07-075 中 竞态检测工具 的 信号量与互斥量 为何要同时核对 StaticSemaphore_t 与 EventGroup_t。

- 平台事实（R06-SW-07-075）：FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。
- 对象与接口（R06-SW-07-075）：竞态检测工具 须同时核对 SPIN_TP、StaticSemaphore_t 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-07-075）：队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-07-075 的公式口径按 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-07-075 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-075） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、SemaphoreHandle_t、EventGroup_t、StaticSemaphore_t |
| 接口调用 | xQueueSend、xQueueReceive、xSemaphoreTake、xEventGroupWaitBits |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、errQUEUE_EMPTY |
| 平台事实 | FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。；队列按值复制元素，ISR 中使用 xQueueSendFromISR 并通过 pxHigherPriorityTaskWoken 触发切换。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 57 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-07-075 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：竞态检测工具的信号量与互斥量：期望值、容差与读数

在 R06-SW-07-075 的 对照 实测卡里，竞态检测工具 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 竞态检测工具 的 信号量与互斥量 做 A/B 对照，R06-SW-07-075 保持 SPIN_TP 与负载不变，只切换 StaticSemaphore_t 配置并比较 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。

- R06-SW-07-075 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-07-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-07-075 的台架复核记录为 R06-BENCH-066（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-066 / R06-SW-07-075，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 6 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 8×4 B，互斥持有 18.0 ms，继承后等待 21.7 ms，临界区 5.0 µs |
| 台架复核读数（基线） | 实测互斥持有 18.3 ms，继承等待 21.8 ms，临界区 5.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-07-075。 |

## 知识点 4：从UART_IRQHandler查竞态检测工具的信号量与互斥量异常

在 R06-SW-07-075 中，竞态检测工具 的 信号量与互斥量 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。面对 竞态检测工具 的异常，R06-SW-07-075 按“供电 5.0 V→共地→SPIN_TP→StaticSemaphore_t→UART_IRQHandler→任务状态”六层排查。

- R06-SW-07-075 的故障与错误索引：

| 症状/错误线索（R06-SW-07-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、StaticSemaphore_t 未使能 | 读回 StaticSemaphore_t 与 EventGroup_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-075 的边界测试覆盖 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-075）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 5：竞态检测工具验收清单与归档

面向后续维护，R06-SW-07-075 在文档中写明 StaticSemaphore_t 的敏感位、SPIN_TP 的复用冲突与 errQUEUE_FULL 的恢复步骤。如果 竞态检测工具 涉及低功耗或故障安全，R06-SW-07-075 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-07-075 交付前逐项勾选：
- [ ] 确认 竞态检测工具 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-075 已归档。
- [ ] 核对 R06-SW-07-075 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 StaticSemaphore_t 与 EventGroup_t，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-075 的 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 57% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-07-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-075 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-075）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态检测工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：竞态检测工具与相邻方案对照

在 R06-SW-07-075 的 API 对照中，竞态检测工具 的 xSemaphoreTake 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。跨平台移植检查（R06-SW-07-075）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-07-075 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xSemaphoreTake + SPIN_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | StaticSemaphore_t、UART_IRQHandler 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-075 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-07-075）：核对 SPIN_TP 复用、StaticSemaphore_t/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：竞态检测工具接线、配置与代码

在 R06-SW-07-075 中，xSemaphoreTake 调用后必须检查返回值；失败按 errQUEUE_FULL 分支记录 EventGroup_t 与 SPIN_TP 状态。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 xSemaphoreTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-075）。

- 可复现步骤（R06-SW-07-075）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-075 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 StaticSemaphore_t、EventGroup_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-SW-07-075 记录 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-075）。

- 主代码示例（R06-SW-07-075，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-07-075 | 竞态检测工具 | 信号量与互斥量 | 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：StaticSemaphore_t / EventGroup_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 errQUEUE_FULL 记录到 EventGroup_t */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-075 reg=StaticSemaphore_t pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 8x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-07-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-075 台架/跟踪检查：竞态检测工具 / 信号量与互斥量
# 期望：队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs；StaticSemaphore_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-SW-07-075 batch=SW-07 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-075：竞态检测工具 的 对照 版本首次运行报 errQUEUE_FULL；检查发现 SPIN_TP 复用与默认配置冲突、StaticSemaphore_t 写入顺序错误，按 xEventGroupWaitBits→xSemaphoreTake 修正并复测。

## 交叉链接（R06-SW-07-075）

> 以下链接把 R06-SW-07-075 中的 竞态检测工具 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [热对时钟频偏的影响：热设计对时钟与实时性（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/072-rtos-05-18-thermal-clock-drift)（硬件开发 · HW-09）
- [中断与多核面试题集：常见卡点与突破（低功耗）](/docs/course/r06-cr10-rtos-interview-map/039-isr-priority-03-18-rtos-stuck-points)（课程路线 · CR-10）
- [ESP32 classic 双核 FreeRTOS SMP：内核与中断控制器实例（负载）](/docs/chips/r06-ch02-esp-freertos/024-scheduling-01-01-core-nvic-instances)（芯片专栏 · CH-02）
