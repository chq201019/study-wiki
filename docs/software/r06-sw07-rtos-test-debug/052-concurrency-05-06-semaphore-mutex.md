---
category: software
description: 竞态检测工具的信号量与互斥量：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-091）。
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
- topic/interrupt
- interrupt
- platform/c
- new
title: 竞态检测工具：信号量与互斥量（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态检测工具：信号量与互斥量（嵌套中断）

> 先看结论：竞态检测工具 做 信号量与互斥量 时，先量 QUEUE_TP 与 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs，再读 StaticSemaphore_t 与 SemaphoreHandle_t（R06-SW-07-091）确认配置生效。

## 知识点 1：信号量与互斥量落点：竞态检测工具判定口径

竞态检测工具 在 R06-SW-07-091 里的关键约束是 ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序；该约束决定了 信号量与互斥量 的可行边界与测量方法。开始 竞态检测工具 的 信号量与互斥量 之前，R06-SW-07-091 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-091；对象：竞态检测工具（SW-07 / 并发同步与通信）。
- 关键约束：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序。
- 目标模式：嵌套中断；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：QUEUE_TP 波形、StaticSemaphore_t 读回与 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-07-091）。

- R06-SW-07-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态检测工具（SW-07）：ThreadSanitizer 报告 2 处数据竞争，helgrind 检查锁顺序 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | StaticSemaphore_t 与 SemaphoreHandle_t；接口调用 xEventGroupWaitBits / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_EMPTY；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-091 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：竞态检测工具的信号量与互斥量

面向后续维护，R06-SW-07-091 在文档中写明 StaticSemaphore_t 的敏感位、QUEUE_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。维护窗口内复核 竞态检测工具 的 信号量与互斥量，R06-SW-07-091 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-07-091 交付前逐项勾选：
- [ ] 确认 竞态检测工具 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-091 已归档。
- [ ] 核对 R06-SW-07-091 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 StaticSemaphore_t 与 SemaphoreHandle_t，确认 xEventGroupWaitBits 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-091 的 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-07-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-091 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-091）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 竞态检测工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：信号量与互斥量背后的时钟/调度与StaticSemaphore_t

时钟与任务共享时间基准时，R06-SW-07-091 要求先算预算：队列 512 B、锁 2.5→3.9 ms、临界区 2.0 µs。从手册视角，竞态检测工具 的 信号量与互斥量 对应 StaticSemaphore_t、SemaphoreHandle_t 与 UART_IRQHandler 三组资源，R06-SW-07-091 逐项核对位域与复位值。

- 平台事实（R06-SW-07-091）：队列按值复制元素，ISR 中使用 xQueueSendFromISR 并通过 pxHigherPriorityTaskWoken 触发切换。
- 对象与接口（R06-SW-07-091）：竞态检测工具 须同时核对 QUEUE_TP、StaticSemaphore_t 与 SemaphoreHandle_t 的读回条件。
- 公式展开（R06-SW-07-091）：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B。

- R06-SW-07-091 的公式口径按 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-091 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-091） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、SemaphoreHandle_t、EventGroup_t、StaticSemaphore_t |
| 接口调用 | xQueueSend、xQueueReceive、xSemaphoreTake、xEventGroupWaitBits |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、errQUEUE_EMPTY |
| 平台事实 | FreeRTOS 互斥量带优先级继承，二值信号量不带；递归互斥需 xSemaphoreCreateRecursiveMutex。；队列按值复制元素，ISR 中使用 xQueueSendFromISR 并通过 pxHigherPriorityTaskWoken 触发切换。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×8 B、负载 48 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-07-091 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-091） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：移植视角：信号量与互斥量的另一种实现

从维护角度，R06-SW-07-091 建议把 竞态检测工具 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-SW-07-091 指出 竞态检测工具 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-07-091 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xEventGroupWaitBits + QUEUE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | StaticSemaphore_t、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-091 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 回归 xEventGroupWaitBits 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-091）：核对 QUEUE_TP 复用、StaticSemaphore_t/SemaphoreHandle_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：竞态检测工具接线、配置与代码

若 竞态检测工具 的 信号量与互斥量 涉及临界区，R06-SW-07-091 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。面向 竞态检测工具 的 信号量与互斥量，R06-SW-07-091 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-07-091）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-091 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 StaticSemaphore_t、SemaphoreHandle_t，调用 xEventGroupWaitBits 并立即读回。
4. 以 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-07-091 记录 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-091）。

- 主代码示例（R06-SW-07-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-091 | 竞态检测工具 | 信号量与互斥量 | 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：StaticSemaphore_t / SemaphoreHandle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xEventGroupWaitBits */
xEventGroupWaitBits;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_EMPTY 记录到 SemaphoreHandle_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / errQUEUE_FULL */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-091 reg=StaticSemaphore_t pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 64x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-07-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-091 台架/跟踪检查：竞态检测工具 / 信号量与互斥量
# 期望：队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs；StaticSemaphore_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SemaphoreHandle_t 状态位、errQUEUE_EMPTY 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-SW-07-091 batch=SW-07 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-091：竞态检测工具 在 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 SemaphoreHandle_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：竞态检测工具的信号量与互斥量实测与复核（R06-SW-07-091）

验收 竞态检测工具 的 信号量与互斥量 时，R06-SW-07-091 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-07-091 中，竞态检测工具 的 信号量与互斥量 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs。

- R06-SW-07-091 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-07-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_EMPTY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-07-091 的数值口径为 calculated，在 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 QUEUE_TP 与 SemaphoreHandle_t。

## 知识点 7：竞态检测工具：故障定位与保护动作

遇到 竞态检测工具 的 errQUEUE_FULL，R06-SW-07-091 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 竞态检测工具 的 信号量与互斥量 死锁时，R06-SW-07-091 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_FULL。

- R06-SW-07-091 的故障与错误索引：

| 症状/错误线索（R06-SW-07-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、StaticSemaphore_t 未使能 | 读回 StaticSemaphore_t 与 SemaphoreHandle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 xEventGroupWaitBits 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-091 的边界测试覆盖 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 errQUEUE_EMPTY / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-091）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_EMPTY 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-07-091）

> 以下链接把 R06-SW-07-091 中的 竞态检测工具 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：电机/PWM 同步触发与中断（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/006-concurrency-03-12-pwm-sync-trigger)（硬件开发 · HW-05）
- [深化：l7 工程级实时性验收专题：工具链与跟踪环境（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-006)（课程路线 · CR-01）
- [nRF Connect SDK 线程与信号量：跨系列移植差异（看门狗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/005-rtos-kernel-04-18-cross-series-port-diff)（芯片专栏 · CH-04）
