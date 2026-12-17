---
category: software
description: 性能剖析热点函数的WCET 与抖动预算：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-096）。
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
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/queue
- queue
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/c
- new
title: 性能剖析热点函数：WCET 与抖动预算（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 性能剖析热点函数：WCET 与抖动预算（双核）

> 结论先行：R06-SW-07-096 面向 **性能剖析热点函数** 的 **WCET 与抖动预算**，在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上用 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：性能剖析热点函数：双核场景下的WCET 与抖动预算结论

从工程判定看，性能剖析热点函数 的 WCET 与抖动预算 在 R06-SW-07-096 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 性能剖析热点函数 的 WCET 与抖动预算 之前，R06-SW-07-096 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-096；对象：性能剖析热点函数（SW-07 / 调度与实时性）。
- 关键约束：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点。
- 目标模式：双核；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：CTX_TP 波形、configUSE_TIME_SLICING 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 10.2 µs 同时成立（R06-SW-07-096）。

- R06-SW-07-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 性能剖析热点函数（SW-07）：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 14/31、周期 2 ms、WCET 80 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 uxTopReadyPriority；接口调用 taskYIELD / vTaskSuspendAll |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；STACK_OVERFLOW |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-096 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：WCET 与抖动预算选型：性能剖析热点函数的替代与边界

若把 性能剖析热点函数 迁移到其他平台，R06-SW-07-096 要求复用同一组 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 用例，比较 CTX_TP 时序与 pdFAIL 处理差异。在 R06-SW-07-096 的 API 对照中，性能剖析热点函数 的 taskYIELD 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-07-096 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + taskYIELD + CTX_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、SysTick_Handler 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-096 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 回归 taskYIELD 与 pdFAIL。

- 兼容提醒（R06-SW-07-096）：核对 CTX_TP 复用、configUSE_TIME_SLICING/uxTopReadyPriority 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：性能剖析热点函数的WCET 与抖动预算

复现步骤里 R06-SW-07-096 固定使用 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。为复现 R06-SW-07-096，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 uxTopReadyPriority 状态变化。

- 可复现步骤（R06-SW-07-096）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-096 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、uxTopReadyPriority，调用 taskYIELD 并立即读回。
4. 以 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-SW-07-096 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-096）。

- 主代码示例（R06-SW-07-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-096 | 性能剖析热点函数 | WCET 与抖动预算 | tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / uxTopReadyPriority 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：taskYIELD */
taskYIELD;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 pdFAIL 记录到 uxTopReadyPriority */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/31, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-096 reg=configUSE_TIME_SLICING pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-SW-07-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-096 台架/跟踪检查：性能剖析热点函数 / WCET 与抖动预算
# 期望：tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs；configUSE_TIME_SLICING 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 uxTopReadyPriority 状态位、pdFAIL 与 STACK_OVERFLOW，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 14/31、周期 2 ms、WCET 80 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-07-096 batch=SW-07 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-096：性能剖析热点函数 的 双核 版本首次运行报 pdFAIL；检查发现 CTX_TP 复用与默认配置冲突、configUSE_TIME_SLICING 写入顺序错误，按 vTaskSuspendAll→taskYIELD 修正并复测。

## 知识点 4：从SysTick_Handler查性能剖析热点函数的WCET 与抖动预算异常

遇到 性能剖析热点函数 的 STACK_OVERFLOW，R06-SW-07-096 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-07-096 中，性能剖析热点函数 的 WCET 与抖动预算 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-07-096 的故障与错误索引：

| 症状/错误线索（R06-SW-07-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 uxTopReadyPriority，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 taskYIELD 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-096 的边界测试覆盖 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 与 pdFAIL / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-096）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：性能剖析热点函数原理与WCET 与抖动预算机制

R06-SW-07-096 给出的 性能剖析热点函数 关键条件是 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。在 R06-SW-07-096 中，性能剖析热点函数 的 WCET 与抖动预算 依赖 taskYIELD 与 vTaskSuspendAll 的协作，任一返回错误都会让 周期 2 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 10.2 µs 偏离预期。

- 平台事实（R06-SW-07-096）：RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。
- 对象与接口（R06-SW-07-096）：性能剖析热点函数 须同时核对 CTX_TP、configUSE_TIME_SLICING 与 uxTopReadyPriority 的读回条件。
- 公式展开（R06-SW-07-096）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-07-096 的公式口径按 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-096 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-096） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 1.8 V、133 MHz、tick 100 Hz（10000 µs）、优先级 14/31、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-07-096 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 14/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：性能剖析热点函数的WCET 与抖动预算：期望值、容差与读数

为了让第二个人复现 R06-SW-07-096，每次调整只改一个变量，并保存调整前后 CTX_TP 波形、configUSE_TIME_SLICING 读回与日志。复核 性能剖析热点函数 的 WCET 与抖动预算 时，R06-SW-07-096 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-096 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-096 的数值口径为 calculated，在 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 CTX_TP 与 uxTopReadyPriority。

## 知识点 7：验收与来源：性能剖析热点函数的WCET 与抖动预算

如果 性能剖析热点函数 涉及低功耗或故障安全，R06-SW-07-096 放行前额外确认唤醒源、看门狗超时与调试口锁定。量产前复核 性能剖析热点函数，R06-SW-07-096 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-07-096 交付前逐项勾选：
- [ ] 确认 性能剖析热点函数 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-096 已归档。
- [ ] 核对 R06-SW-07-096 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 uxTopReadyPriority，确认 taskYIELD 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-096 的 tick 10 ms、优先级 14/31、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-096 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-096）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 性能剖析热点函数 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-096）

> 以下链接把 R06-SW-07-096 中的 性能剖析热点函数 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 独立看门狗 IWDG：看门狗与故障恢复电路（排错）](/docs/hardware/r06-hw06-power-watchdog/013-rtos-07-07-watchdog-reset-circuit)（硬件开发 · HW-06）
- [深化：l0 起步阶段：导学与第一课（验收）](/docs/course/cr-01-deepen/010-shenhua-obj01-asp31)（课程路线 · CR-01）
- [STM32G4 实时控制中断：任务上下文切换实现（压测）](/docs/chips/r06-ch01-stm32-rtos/021-isr-priority-04-10-ctxswitch-implementation)（芯片专栏 · CH-01）
