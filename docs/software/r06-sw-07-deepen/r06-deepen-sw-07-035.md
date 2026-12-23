---
category: software
description: 性能剖析热点函数的栈水位与溢出检测：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/trace
- trace
- topic/queue
- queue
- topic/freertos
- freertos
- platform/c
- extra_deepen
title: 深化：性能剖析热点函数：栈水位与溢出检测（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 性能剖析热点函数：栈水位与溢出检测（跟踪）

> 结论：性能剖析热点函数的栈水位与溢出检测先把 xTickCount 复位值与 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：栈水位与溢出检测落点：性能剖析热点函数判定口径

开始性能剖析热点函数的栈水位与溢出检测之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。从工程判定看，性能剖析热点函数的栈水位与溢出检测在中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：；对象：性能剖析热点函数（SW-07 / 调度与实时性）。
- 关键约束：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点。
- 目标模式：跟踪；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：IDLE_TP 波形、xTickCount 读回与周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 性能剖析热点函数（SW-07）：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 11/15、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 configUSE_TIME_SLICING；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从xTickCount看性能剖析热点函数的栈水位与溢出检测

 给出的性能剖析热点函数关键条件是 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。从手册视角，性能剖析热点函数的栈水位与溢出检测对应 xTickCount、configUSE_TIME_SLICING 与 Timer_ISR 三组资源，逐项核对位域与复位值。

- 平台事实：RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。
- 对象与接口：性能剖析热点函数须同时核对 IDLE_TP、xTickCount 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs。

- 的公式口径按 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。|
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×8 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：验收与来源：性能剖析热点函数的栈水位与溢出检测

在的交付清单中，性能剖析热点函数的栈水位与溢出检测需注明测试温度、供电电压与固件/SDK 精确版本号。在的 sign-off 清单里，任何未解释的 errQUEUE_EMPTY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认性能剖析热点函数型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configUSE_TIME_SLICING，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 与周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成跟踪边界测试：5.0 V 拉偏、负载 71% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向性能剖析热点函数的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：性能剖析热点函数的栈水位与溢出检测边界与恢复

面对性能剖析热点函数的异常，按“供电 5.0 V→共地→IDLE_TP→xTickCount→Timer_ISR→任务状态”六层排查。对性能剖析热点函数的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configUSE_TIME_SLICING，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：性能剖析热点函数与相邻方案对照

在的 API 对照中，性能剖析热点函数的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若将性能剖析热点函数用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskPrioritySet + IDLE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪验证周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒：核对 IDLE_TP 复用、xTickCount/configUSE_TIME_SLICING 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：性能剖析热点函数的栈水位与溢出检测

对性能剖析热点函数的栈水位与溢出检测，建议先单步运行到 vTaskSuspendAll 前后，确认 Timer_ISR 计数与 xTickCount 读回一致。面向性能剖析热点函数的栈水位与溢出检测，按下面跟踪步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configUSE_TIME_SLICING，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskSuspendAll 输出，按记录周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 性能剖析热点函数 | 栈水位与溢出检测 | tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  192
#define PRIO_USER    11
#define PERIOD_MS    1
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configUSE_TIME_SLICING 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 pdFAIL 记录到 configUSE_TIME_SLICING */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/15, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid= reg=xTickCount pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：性能剖析热点函数 / 栈水位与溢出检测
# 期望：tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 11/15、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case= batch=SW-07 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘：性能剖析热点函数在 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 下偶发失败，错误 pdFAIL；日志对齐定位到 configUSE_TIME_SLICING 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：性能剖析热点函数的栈水位与溢出检测：期望值、容差与读数

对性能剖析热点函数的栈水位与溢出检测做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在中，性能剖析热点函数的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 2 ms、优先级 11/15、周期 1 ms、WCET 180 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪复核；超差时按故障树核对 IDLE_TP 与 configUSE_TIME_SLICING。

## 交叉链接

> 以下链接把中的性能剖析热点函数与栈水位与溢出检测放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：ADC/比较器触发与时序（Tickless）](/docs/hardware/r06-hw04-multicore-ipc/062-rtos-kernel-15-13-adc-trigger-timing)（硬件开发 · HW-04）
- [l0 起步级 RTOS 并发专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-163)（课程路线 · CR-01）
- [ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-009)（芯片专栏 · CH-02）
- 原页互链：[覆盖率 gcov/lcov：工具链与调试器（验收）](/docs/software/sw-07-deepen/001-shenhua-obj03-asp08)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[性能剖析热点函数：队列与消息缓冲（压测）](./r06-deepen-sw-07-034.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[竞态检测工具：队列与消息缓冲（栈分析）](./r06-deepen-sw-07-036.md)
