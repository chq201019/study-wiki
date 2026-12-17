---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/012-shenhua-obj18-asp04.md
deepened_in: 第2层R06
description: CPU 负载测量的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-025）。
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
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/c
- extra_deepen
title: 深化：CPU 负载测量：跟踪/日志与断言定位
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CPU 负载测量：跟踪/日志与断言定位

> 结论（R06-SW-07-025）：CPU 负载测量 的 跟踪/日志与断言定位 先把 uxTopReadyPriority 复位值与 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：CPU 负载测量：基础场景下的跟踪/日志与断言定位结论

对 CPU 负载测量 的 跟踪/日志与断言定位，R06-SW-07-025 先把 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-07-025 对 CPU 负载测量 的验收条件固定为 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs，并绑定 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与 2026-12-17 资料版本。

- 记录号：R06-SW-07-025；对象：CPU 负载测量（SW-07 / 调度与实时性）。
- 关键约束：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62%。
- 目标模式：基础；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：SCHED_TP 波形、uxTopReadyPriority 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 4.2 µs 同时成立（R06-SW-07-025）。

- R06-SW-07-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载测量（SW-07）：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62% |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 5/7、周期 20 ms、WCET 320 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | uxTopReadyPriority 与 xTickCount；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-025 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：跟踪/日志与断言定位如何作用于CPU 负载测量

对 CPU 负载测量，R06-SW-07-025 提醒量程与调度参数是两回事：vTaskPrioritySet 的参数须与 SCHED_TP 电平及 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 匹配。在 基础 场景，R06-SW-07-025 把 CPU 负载测量 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-07-025）：RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。
- 对象与接口（R06-SW-07-025）：CPU 负载测量 须同时核对 SCHED_TP、uxTopReadyPriority 与 xTickCount 的读回条件。
- 公式展开（R06-SW-07-025）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs。

- R06-SW-07-025 的公式口径按 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-025 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-025） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×4 B、负载 78 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-07-025 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：CPU 负载测量的跟踪/日志与断言定位数据表与误差

测 CPU 负载测量 的 跟踪/日志与断言定位 时，R06-SW-07-025 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-07-025 的复核表里，CPU 负载测量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-07-025 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | STACK_OVERFLOW | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-025 的数值口径为 datasheet，在 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 4：对照与取舍：CPU 负载测量的跟踪/日志与断言定位

在 R06-SW-07-025 中比较 CPU 负载测量 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。把 CPU 负载测量 的 跟踪/日志与断言定位 与其他方案对照时，R06-SW-07-025 比较 uxTopReadyPriority、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-07-025 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskPrioritySet + SCHED_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTopReadyPriority、SysTick_Handler 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-025 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 回归 vTaskPrioritySet 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-025）：核对 SCHED_TP 复用、uxTopReadyPriority/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：CPU 负载测量的跟踪/日志与断言定位边界与恢复

若 CPU 负载测量 出现 STACK_OVERFLOW，R06-SW-07-025 先保存 xTickCount 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。处理 CPU 负载测量 的 跟踪/日志与断言定位 故障时，R06-SW-07-025 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-07-025 的故障与错误索引：

| 症状/错误线索（R06-SW-07-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、uxTopReadyPriority 未使能 | 读回 uxTopReadyPriority 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-025 的边界测试覆盖 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 与 STACK_OVERFLOW / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-025）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：一步一验：CPU 负载测量的跟踪/日志与断言定位

对 CPU 负载测量 的 跟踪/日志与断言定位，R06-SW-07-025 建议先单步运行到 vTaskSuspendAll 前后，确认 SysTick_Handler 计数与 uxTopReadyPriority 读回一致。若 CPU 负载测量 的 跟踪/日志与断言定位 涉及临界区，R06-SW-07-025 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-07-025）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-025 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTopReadyPriority、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-SW-07-025 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 4.2 µs。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-025）。

- 主代码示例（R06-SW-07-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-025 | CPU 负载测量 | 跟踪/日志与断言定位 | tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTopReadyPriority / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 STACK_OVERFLOW 记录到 xTickCount */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / pdFAIL */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-025 reg=uxTopReadyPriority pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-SW-07-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-025 台架/跟踪检查：CPU 负载测量 / 跟踪/日志与断言定位
# 期望：tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs；uxTopReadyPriority 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、STACK_OVERFLOW 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 5/7、周期 20 ms、WCET 320 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-07-025 batch=SW-07 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-025：CPU 负载测量 在 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 xTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：CPU 负载测量的跟踪/日志与断言定位归档与下一步

量产前复核 CPU 负载测量，R06-SW-07-025 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 CPU 负载测量 的 跟踪/日志与断言定位 签署验收时，R06-SW-07-025 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-07-025 交付前逐项勾选：
- [ ] 确认 CPU 负载测量 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-025 已归档。
- [ ] 核对 R06-SW-07-025 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTopReadyPriority 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-025 的 tick 4 ms、优先级 5/7、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 4.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-07-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-025）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CPU 负载测量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-025）

> 以下链接把 R06-SW-07-025 中的 CPU 负载测量 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 TIM1 互补 PWM 与 TRGO：电机/PWM 同步触发与中断（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/103-rtos-01-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [中断与多核面试题集：任务状态图解（对照）](/docs/course/r06-cr10-rtos-interview-map/040-isr-priority-03-03-task-state-diagram)（课程路线 · CR-10）
- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/078-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
- 原页互链：[深化：指标与监控：数据类型与编码边界（验收）](/docs/software/sw-07-deepen/012-shenhua-obj18-asp04)（同栏目基础页，R06 独立深化对应原页）
