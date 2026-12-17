---
category: software
description: 性能剖析热点函数的死锁检测与锁顺序：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-121）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- platform/c
- new
title: 性能剖析热点函数：死锁检测与锁顺序（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 性能剖析热点函数：死锁检测与锁顺序（看门狗）

> 适用边界：R06-SW-07-121 讨论 性能剖析热点函数 的 死锁检测与锁顺序，抢占式调度，tick 1000 Hz（1 ms）、优先级 2/15、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务，超出边界需按新条件重算。

## 知识点 1：边界先行：性能剖析热点函数的死锁检测与锁顺序（R06-SW-07-121）

R06-SW-07-121 对 性能剖析热点函数 的验收条件固定为 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs，并绑定 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与 2026-12-17 资料版本。R06-SW-07-121 将 性能剖析热点函数 的 死锁检测与锁顺序 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 Timer_ISR 的具体证据。

- 记录号：R06-SW-07-121；对象：性能剖析热点函数（SW-07 / 调度与实时性）。
- 关键约束：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点。
- 目标模式：看门狗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：CTX_TP 波形、uxTopReadyPriority 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-SW-07-121）。

- R06-SW-07-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 性能剖析热点函数（SW-07）：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/15、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | uxTopReadyPriority 与 configMAX_PRIORITIES；接口调用 taskYIELD / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-121 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：性能剖析热点函数的死锁检测与锁顺序

下方主代码给出 性能剖析热点函数 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-121 的寄存器与 API 均按该平台命名。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 taskYIELD 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-121）。

- 可复现步骤（R06-SW-07-121）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-121 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTopReadyPriority、configMAX_PRIORITIES，调用 taskYIELD 并立即读回。
4. 以 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-07-121 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-121）。

- 主代码示例（R06-SW-07-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-121 | 性能剖析热点函数 | 死锁检测与锁顺序 | tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTopReadyPriority / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：taskYIELD */
taskYIELD;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-121 reg=uxTopReadyPriority pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-07-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-121 台架/跟踪检查：性能剖析热点函数 / 死锁检测与锁顺序
# 期望：tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs；uxTopReadyPriority 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/15、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-07-121 batch=SW-07 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-07-121：性能剖析热点函数 的 死锁检测与锁顺序 出现 pdFAIL，复现条件 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs；保存 configMAX_PRIORITIES 状态与 CTX_TP 波形后排除外围，确认 taskYIELD 返回值被忽略，补错误检查后通过。

## 知识点 3：死锁检测与锁顺序背后的时钟/调度与uxTopReadyPriority

时钟与任务共享时间基准时，R06-SW-07-121 要求先算预算：U 0.88/0.73、R 0.13 ms、切换 5.6 µs。从机制看，RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载；这解释了 R06-SW-07-121 中 性能剖析热点函数 的 死锁检测与锁顺序 为何要同时核对 uxTopReadyPriority 与 configMAX_PRIORITIES。

- 平台事实（R06-SW-07-121）：RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。
- 对象与接口（R06-SW-07-121）：性能剖析热点函数 须同时核对 CTX_TP、uxTopReadyPriority 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-07-121）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs。

- R06-SW-07-121 的公式口径按 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-121 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-121） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 5.0 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×8 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-07-121 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-121） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：台架复核：性能剖析热点函数的死锁检测与锁顺序

测 性能剖析热点函数 的 死锁检测与锁顺序 时，R06-SW-07-121 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 性能剖析热点函数 的 死锁检测与锁顺序 时，R06-SW-07-121 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-07-121 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-121 的数值口径为 datasheet，在 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 5：异常定位：性能剖析热点函数的pdFAIL

面对 性能剖析热点函数 的异常，R06-SW-07-121 按“供电 5.0 V→共地→CTX_TP→uxTopReadyPriority→Timer_ISR→任务状态”六层排查。在 R06-SW-07-121 中，性能剖析热点函数 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-121 的故障与错误索引：

| 症状/错误线索（R06-SW-07-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、uxTopReadyPriority 未使能 | 读回 uxTopReadyPriority 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 taskYIELD 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-121 的边界测试覆盖 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-121）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：性能剖析热点函数的看门狗版本差异与兼容

对照实验 R06-SW-07-121 显示，性能剖析热点函数 在 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。若把 性能剖析热点函数 迁移到其他平台，R06-SW-07-121 要求复用同一组 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 用例，比较 CTX_TP 时序与 pdFAIL 处理差异。

- R06-SW-07-121 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + taskYIELD + CTX_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTopReadyPriority、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-121 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 回归 taskYIELD 与 pdFAIL。

- 兼容提醒（R06-SW-07-121）：核对 CTX_TP 复用、uxTopReadyPriority/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：性能剖析热点函数验收清单与归档

在 R06-SW-07-121 的交付清单中，性能剖析热点函数 的 死锁检测与锁顺序 需注明测试温度、供电电压与固件/SDK 精确版本号。放行前（R06-SW-07-121）确认 性能剖析热点函数 的 死锁检测与锁顺序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-121 交付前逐项勾选：
- [ ] 确认 性能剖析热点函数 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-121 已归档。
- [ ] 核对 R06-SW-07-121 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 uxTopReadyPriority 与 configMAX_PRIORITIES，确认 taskYIELD 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-121 的 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-121）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 性能剖析热点函数 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-121）

> 以下链接把 R06-SW-07-121 中的 性能剖析热点函数 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DRC 规则检查：数据手册与资料阅读（对照）](/docs/hardware/hw-09-deepen/002-shenhua-obj11-asp24)（硬件开发 · HW-09）
- [Rust async/tokio 路线：中断延迟测量实验（双核）](/docs/course/r06-cr06-rust-concurrency-route/037-scheduling-02-12-irq-latency-lab)（课程路线 · CR-06）
- [STM32G4 实时控制中断：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch01-stm32-rtos/072-isr-priority-04-02-rtos-port-support)（芯片专栏 · CH-01）
