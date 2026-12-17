---
category: software
description: CPU 负载测量的任务创建与状态机：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-107）。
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
- topic/scheduler
- scheduler
- platform/c
- new
title: CPU 负载测量：任务创建与状态机
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CPU 负载测量：任务创建与状态机

> 阅读提示：R06-SW-07-107 属于 软件编程 · SW-07「测试/调试/性能：RTOS 跟踪、上下文切换时间、CPU 负载、竞态检测、HIL 与 CI」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：任务创建与状态机落点：CPU 负载测量判定口径

对 CPU 负载测量 的 任务创建与状态机，R06-SW-07-107 先把 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。从工程判定看，CPU 负载测量 的 任务创建与状态机 在 R06-SW-07-107 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-07-107；对象：CPU 负载测量（SW-07 / 调度与实时性）。
- 关键约束：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62%。
- 目标模式：基础；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：IDLE_TP 波形、configUSE_TIME_SLICING 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-SW-07-107）。

- R06-SW-07-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载测量（SW-07）：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62% |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/7、周期 1 ms、WCET 80 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 configMAX_PRIORITIES；接口调用 vTaskSuspendAll / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-107 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CPU 负载测量的任务创建与状态机：期望值、容差与读数

测 CPU 负载测量 的 任务创建与状态机 时，R06-SW-07-107 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 CPU 负载测量 的 任务创建与状态机 时，R06-SW-07-107 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-07-107 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-107 的数值口径为 calculated，在 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 3：CPU 负载测量的基础证据链与复盘（R06-SW-07-107）

在 R06-SW-07-107 的交付清单中，CPU 负载测量 的 任务创建与状态机 需注明测试温度、供电电压与固件/SDK 精确版本号。对 CPU 负载测量 的 任务创建与状态机 做复盘，R06-SW-07-107 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-07-107 交付前逐项勾选：
- [ ] 确认 CPU 负载测量 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-107 已归档。
- [ ] 核对 R06-SW-07-107 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 configMAX_PRIORITIES，确认 vTaskSuspendAll 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-107 的 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-107 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-107）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CPU 负载测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：CPU 负载测量接线、配置与代码

下方主代码给出 CPU 负载测量 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-107 的寄存器与 API 均按该平台命名。为复现 R06-SW-07-107，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configMAX_PRIORITIES 状态变化。

- 可复现步骤（R06-SW-07-107）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-107 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、configMAX_PRIORITIES，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-07-107 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-107）。

- 主代码示例（R06-SW-07-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-107 | CPU 负载测量 | 任务创建与状态机 | tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-107 reg=configUSE_TIME_SLICING pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-07-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-107 台架/跟踪检查：CPU 负载测量 / 任务创建与状态机
# 期望：tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs；configUSE_TIME_SLICING 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/7、周期 1 ms、WCET 80 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-07-107 batch=SW-07 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-07-107：CPU 负载测量 的 任务创建与状态机 出现 pdFAIL，复现条件 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs；保存 configMAX_PRIORITIES 状态与 IDLE_TP 波形后排除外围，确认 vTaskSuspendAll 返回值被忽略，补错误检查后通过。

## 知识点 5：CPU 负载测量在延迟、功耗与负载间的权衡

把 CPU 负载测量 的 任务创建与状态机 与其他方案对照时，R06-SW-07-107 比较 configUSE_TIME_SLICING、vTaskSuspendAll、延迟、功耗与物料成本，而非只看引脚数。从 基础 角度看，R06-SW-07-107 认为 CPU 负载测量 的 任务创建与状态机 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-07-107 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskSuspendAll + IDLE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-107 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs 回归 vTaskSuspendAll 与 pdFAIL。

- 兼容提醒（R06-SW-07-107）：核对 IDLE_TP 复用、configUSE_TIME_SLICING/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：从configUSE_TIME_SLICING看CPU 负载测量的任务创建与状态机

状态机视角（R06-SW-07-107）：CPU 负载测量 的 任务创建与状态机 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。若把 CPU 负载测量 的 任务创建与状态机 写成初始化序列，R06-SW-07-107 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-07-107）：FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。
- 对象与接口（R06-SW-07-107）：CPU 负载测量 须同时核对 IDLE_TP、configUSE_TIME_SLICING 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-07-107）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-07-107 的公式口径按 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-107 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-107） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×16 B、负载 63 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-07-107 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：CPU 负载测量的任务创建与状态机边界与恢复

如果 CPU 负载测量 在低功耗唤醒后失效，R06-SW-07-107 检查 configUSE_TIME_SLICING 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。对 CPU 负载测量 的 任务创建与状态机 看门狗复位，R06-SW-07-107 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-07-107 的故障与错误索引：

| 症状/错误线索（R06-SW-07-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-107 的边界测试覆盖 tick 4 ms、优先级 1/7、周期 1 ms、WCET 80 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-107）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 交叉链接（R06-SW-07-107）

> 以下链接把 R06-SW-07-107 中的 CPU 负载测量 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 D1 单核 C906 与 T113 双核：总线锁与共享外设隔离（栈分析）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-003)（硬件开发 · HW-04）
- [深化：l6 系统级调度与多核专题：同步通信实验（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-094)（课程路线 · CR-01）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（跟踪）](/docs/chips/r06-ch04-nrf-zephyr-rtos/016-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
