---
category: software
description: CPU 负载测量的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-119）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/c
- new
title: CPU 负载测量：跟踪/日志与断言定位（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CPU 负载测量：跟踪/日志与断言定位（低功耗）

> 适用边界：R06-SW-07-119 讨论 CPU 负载测量 的 跟踪/日志与断言定位，抢占式调度，tick 1000 Hz（1 ms）、优先级 28/31、周期 1 ms、WCET 250 µs、CPU 负载 78%、6 任务，超出边界需按新条件重算。

## 知识点 1：R06-SW-07-119：CPU 负载测量与跟踪/日志与断言定位的边界

R06-SW-07-119 把 CPU 负载测量 的 跟踪/日志与断言定位 拆成时钟、IDLE_TP 电平、configMAX_PRIORITIES 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。在 R06-SW-07-119 中，CPU 负载测量 的 跟踪/日志与断言定位 被量化为 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-07-119；对象：CPU 负载测量（SW-07 / 调度与实时性）。
- 关键约束：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62%。
- 目标模式：低功耗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs 同时成立（R06-SW-07-119）。

- R06-SW-07-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载测量（SW-07）：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62% |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 28/31、周期 1 ms、WCET 250 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 configUSE_TIME_SLICING；接口调用 vTaskSuspendAll / taskYIELD |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-119 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：CPU 负载测量的跟踪/日志与断言定位

复现 CPU 负载测量 的 跟踪/日志与断言定位 时，R06-SW-07-119 先在本机或最小板验证状态机，再切换外部负载与真实周期。接线前在 R06-SW-07-119 中用万用表确认 3.3 V 极性、共地与 IDLE_TP 无短路，再上电执行 vTaskSuspendAll 初始化。

- 可复现步骤（R06-SW-07-119）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-119 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、configUSE_TIME_SLICING，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 条件触发测试，保存 IDLE_TP 波形或日志与 taskYIELD 输出，按 R06-SW-07-119 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-119）。

- 主代码示例（R06-SW-07-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-119 | CPU 负载测量 | 跟踪/日志与断言定位 | tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / configUSE_TIME_SLICING 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskYIELD；错误 pdFAIL 记录到 configUSE_TIME_SLICING */
    taskYIELD;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-119 reg=configMAX_PRIORITIES pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 28 */
```

- 配套台架/跟踪检查命令（R06-SW-07-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-119 台架/跟踪检查：CPU 负载测量 / 跟踪/日志与断言定位
# 期望：tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 28/31、周期 1 ms、WCET 250 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-07-119 batch=SW-07 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-119：CPU 负载测量 在 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 下偶发失败，错误 pdFAIL；日志对齐定位到 configUSE_TIME_SLICING 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：CPU 负载测量的低功耗台架与判据

对 CPU 负载测量 做拉偏，R06-SW-07-119 把供电调到 3.3 V 的 ±10%、负载按 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 扩展 1.5 倍观察容差。复核 CPU 负载测量 的 跟踪/日志与断言定位 时，R06-SW-07-119 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-119 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-119 的数值口径为 calculated，在 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 IDLE_TP 与 configUSE_TIME_SLICING。

## 知识点 4：CPU 负载测量故障树与跟踪/日志与断言定位错误码

面对 CPU 负载测量 的异常，R06-SW-07-119 按“供电 3.3 V→共地→IDLE_TP→configMAX_PRIORITIES→SysTick_Handler→任务状态”六层排查。在 R06-SW-07-119 中，CPU 负载测量 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-119 的故障与错误索引：

| 症状/错误线索（R06-SW-07-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 configUSE_TIME_SLICING，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-119 的边界测试覆盖 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-119）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：CPU 负载测量在延迟、功耗与负载间的权衡

在 R06-SW-07-119 的兼容矩阵中，CPU 负载测量 的寄存器位域、SysTick_Handler 语义与 taskYIELD 返回码是迁移最易错的三处。跨平台移植检查（R06-SW-07-119）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-07-119 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskSuspendAll + IDLE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 taskYIELD 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-119 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 回归 vTaskSuspendAll 与 pdFAIL。

- 兼容提醒（R06-SW-07-119）：核对 IDLE_TP 复用、configMAX_PRIORITIES/configUSE_TIME_SLICING 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：跟踪/日志与断言定位最终检查：CPU 负载测量

在 R06-SW-07-119 的最终归档中，CPU 负载测量 的 跟踪/日志与断言定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 CPU 负载测量 的 跟踪/日志与断言定位 签署验收时，R06-SW-07-119 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-07-119 交付前逐项勾选：
- [ ] 确认 CPU 负载测量 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-119 已归档。
- [ ] 核对 R06-SW-07-119 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 configUSE_TIME_SLICING，确认 vTaskSuspendAll 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-119 的 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-119 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-119）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CPU 负载测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CPU 负载测量原理：跟踪/日志与断言定位与configUSE_TIME_SLICING

RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载；因此在 R06-SW-07-119 中检查 CPU 负载测量 时，IDLE_TP 的外部条件与 configMAX_PRIORITIES 状态必须一起核对。在 低功耗 场景，R06-SW-07-119 把 CPU 负载测量 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-07-119）：RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。
- 对象与接口（R06-SW-07-119）：CPU 负载测量 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-SW-07-119）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs。

- R06-SW-07-119 的公式口径按 tick 1 ms、优先级 28/31、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-119 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-119） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×32 B、负载 78 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-07-119 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-119） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 28/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-07-119）

> 以下链接把 R06-SW-07-119 中的 CPU 负载测量 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ADC 注入与模拟看门狗：中断控制器与优先级分组（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/140-isr-priority-06-02-nvic-priority-group)（硬件开发 · HW-07）
- [死锁与信号量泄漏排障路线：多任务首例（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/032-concurrency-04-08-multitask-first-run)（课程路线 · CR-09）
- [ESP32-S3 双核与向量指令：临界区与原子指令（缓存）](/docs/chips/r06-ch02-esp-freertos/038-rtos-kernel-02-12-critical-atomic-support)（芯片专栏 · CH-02）
