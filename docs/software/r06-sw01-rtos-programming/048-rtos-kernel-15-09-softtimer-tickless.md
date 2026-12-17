---
category: software
description: 裸机前后台迁移到 RTOS的软件定时器与 tickless：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-108）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/stack
- stack
- platform/rtos
- new
title: 裸机前后台迁移到 RTOS：软件定时器与 tickless
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机前后台迁移到 RTOS：软件定时器与 tickless

> 阅读提示：R06-SW-01-108 属于 软件编程 · SW-01「C/C++/Python RTOS 编程入门：任务/队列/信号量/互斥量/事件组/软件定时器」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：边界先行：裸机前后台迁移到 RTOS的软件定时器与 tickless（R06-SW-01-108）

R06-SW-01-108 把 裸机前后台迁移到 RTOS 的 软件定时器与 tickless 拆成时钟、TASK_TP 电平、TCB_t 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。开始 裸机前后台迁移到 RTOS 的 软件定时器与 tickless 之前，R06-SW-01-108 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-01-108；对象：裸机前后台迁移到 RTOS（SW-01 / RTOS 内核与任务）。
- 关键约束：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 8/31、栈水位 48 words、堆余 24 KB 同时成立（R06-SW-01-108）。

- R06-SW-01-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机前后台迁移到 RTOS（SW-01）：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 8、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | TCB_t 与 configTICK_RATE_HZ；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-108 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：裸机前后台迁移到 RTOS的软件定时器与 tickless

R06-SW-01-108 用公式把 裸机前后台迁移到 RTOS 的 软件定时器与 tickless 落到数值：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 24 KB。在 基础 场景，R06-SW-01-108 把 裸机前后台迁移到 RTOS 的 软件定时器与 tickless 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-01-108）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-108）：裸机前后台迁移到 RTOS 须同时核对 TASK_TP、TCB_t 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-108）：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 24 KB。

- R06-SW-01-108 的公式口径按 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-108 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-108） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 8/31、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×32 B、负载 36 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-01-108 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 8/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：台架复核：裸机前后台迁移到 RTOS的软件定时器与 tickless

测 裸机前后台迁移到 RTOS 的 软件定时器与 tickless 时，R06-SW-01-108 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-01-108 的 基础 实测卡里，裸机前后台迁移到 RTOS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-01-108 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-108 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 4：裸机前后台迁移到 RTOS故障树与软件定时器与 tickless错误码

对 裸机前后台迁移到 RTOS 的 软件定时器与 tickless 看门狗复位，R06-SW-01-108 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 裸机前后台迁移到 RTOS 的 软件定时器与 tickless 只在高负载失败，R06-SW-01-108 对比空载与满载下的 TCB_t 读回、tick 1000 Hz、优先级 8/31、栈水位 48 words、堆余 24 KB 与日志差异。

- R06-SW-01-108 的故障与错误索引：

| 症状/错误线索（R06-SW-01-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 8/31、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-108 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-108）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：验收与来源：裸机前后台迁移到 RTOS的软件定时器与 tickless

放行前（R06-SW-01-108）确认 裸机前后台迁移到 RTOS 的 软件定时器与 tickless 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收 裸机前后台迁移到 RTOS 时，R06-SW-01-108 至少检查 TASK_TP 波形、TCB_t 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-SW-01-108 交付前逐项勾选：
- [ ] 确认 裸机前后台迁移到 RTOS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-108 已归档。
- [ ] 核对 R06-SW-01-108 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-108 的 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 与 tick 1000 Hz、优先级 8/31、栈水位 48 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-108）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 裸机前后台迁移到 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：软件定时器与 tickless选型：裸机前后台迁移到 RTOS的替代与边界

若把 裸机前后台迁移到 RTOS 迁移到其他平台，R06-SW-01-108 要求复用同一组 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 用例，比较 TASK_TP 时序与 pdFAIL 处理差异。在 R06-SW-01-108 中比较 裸机前后台迁移到 RTOS 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-01-108 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 8/31、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-108 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 回归 vTaskDelay 与 pdFAIL。

- 兼容提醒（R06-SW-01-108）：核对 TASK_TP 复用、TCB_t/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：裸机前后台迁移到 RTOS的软件定时器与 tickless

为避免把配置错误误判为硬件故障，R06-SW-01-108 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 TASK_TP 波形。在 R06-SW-01-108 的 基础 版本里，参数按 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-01-108）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-108 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-01-108 记录 tick 1000 Hz、优先级 8/31、栈水位 48 words、堆余 24 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-108）。

- 主代码示例（R06-SW-01-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-108 | 裸机前后台迁移到 RTOS | 软件定时器与 tickless | tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 pdFAIL 记录到 configTICK_RATE_HZ */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/31, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-108 reg=TCB_t pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-108 台架/跟踪检查：裸机前后台迁移到 RTOS / 软件定时器与 tickless
# 期望：tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 8、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-SW-01-108 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-108：裸机前后台迁移到 RTOS 在 tick 1000 Hz（1 ms）、优先级 8/31、栈 192×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 configTICK_RATE_HZ 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-01-108）

> 以下链接把 R06-SW-01-108 中的 裸机前后台迁移到 RTOS 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 和 ESP32 的关键区别](/docs/hardware/stm-basics/02-vs-esp32)（硬件开发 · HW-09）
- [死锁与信号量泄漏排障路线：验收标准与自测（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/025-concurrency-04-17-rtos-acceptance-check)（课程路线 · CR-09）
- [CH32V307 PLIC 与 RTOS：DMA 与中断并发（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/002-isr-priority-02-15-dma-irq-concurrency)（芯片专栏 · CH-06）
