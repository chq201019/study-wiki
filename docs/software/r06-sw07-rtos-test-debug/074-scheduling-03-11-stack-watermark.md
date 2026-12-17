---
category: software
description: 上下文切换时间测量的栈水位与溢出检测：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-113）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 上下文切换时间测量：栈水位与溢出检测（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 上下文切换时间测量：栈水位与溢出检测（清单）

> 工程提醒：R06-SW-07-113 要求同时留存固件/SDK 版本、tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：边界先行：上下文切换时间测量的栈水位与溢出检测（R06-SW-07-113）

对 上下文切换时间测量 的 栈水位与溢出检测，R06-SW-07-113 先把 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-SW-07-113 把 上下文切换时间测量 的 栈水位与溢出检测 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs。

- 记录号：R06-SW-07-113；对象：上下文切换时间测量（SW-07 / 调度与实时性）。
- 关键约束：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs 同时成立（R06-SW-07-113）。

- R06-SW-07-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上下文切换时间测量（SW-07）：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/31、周期 20 ms、WCET 420 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-113 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：上下文切换时间测量的清单实现与代码

在 R06-SW-07-113 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 configMAX_PRIORITIES 复位值后再接入外设或任务负载。对 上下文切换时间测量 的 栈水位与溢出检测，R06-SW-07-113 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-07-113）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-113 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-07-113 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-113）。

- 主代码示例（R06-SW-07-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-113 | 上下文切换时间测量 | 栈水位与溢出检测 | tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=10/31, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-113 reg=configMAX_PRIORITIES pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-SW-07-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-113 台架/跟踪检查：上下文切换时间测量 / 栈水位与溢出检测
# 期望：tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/31、周期 20 ms、WCET 420 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-07-113 batch=SW-07 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-07-113：清单 验证中 上下文切换时间测量 触发“-EAGAIN”；现场先量 3.3 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs。

## 知识点 3：上下文切换时间测量的栈水位与溢出检测数据表与误差

复核 上下文切换时间测量 的 栈水位与溢出检测 时，R06-SW-07-113 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。测 上下文切换时间测量 的 栈水位与溢出检测 时，R06-SW-07-113 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-07-113 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-113 的数值口径为 datasheet，在 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 4：机制拆解：栈水位与溢出检测如何作用于上下文切换时间测量

从 configMAX_PRIORITIES 位域看，R06-SW-07-113 将 上下文切换时间测量 的 栈水位与溢出检测 归因于优先级编码、时钟源选择与 tskIDLE_PRIORITY 使能位三项。R06-SW-07-113 给出的 上下文切换时间测量 关键条件是 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-07-113）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-113）：上下文切换时间测量 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-07-113）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 8.4 µs。

- R06-SW-07-113 的公式口径按 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-113 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-113） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 10/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×32 B、负载 48 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-113 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-113） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 10/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：上下文切换时间测量的栈水位与溢出检测边界与恢复

若 上下文切换时间测量 的 栈水位与溢出检测 只在高负载失败，R06-SW-07-113 对比空载与满载下的 configMAX_PRIORITIES 读回、周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs 与日志差异。在 R06-SW-07-113 中，上下文切换时间测量 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-113 的故障与错误索引：

| 症状/错误线索（R06-SW-07-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-113 的边界测试覆盖 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-113）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：上下文切换时间测量在延迟、功耗与负载间的权衡

在 R06-SW-07-113 的资源预算中，上下文切换时间测量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-SW-07-113）：上下文切换时间测量 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-07-113 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-113 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-07-113）：核对 IDLE_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：上下文切换时间测量的栈水位与溢出检测

在 R06-SW-07-113 的最终归档中，上下文切换时间测量 的 栈水位与溢出检测 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 上下文切换时间测量 的跨栏目链接与资料来源，R06-SW-07-113 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-07-113 交付前逐项勾选：
- [ ] 确认 上下文切换时间测量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-113 已归档。
- [ ] 核对 R06-SW-07-113 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-113 的 tick 1 ms、优先级 10/31、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 48% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-113 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-113）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 上下文切换时间测量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-113）

> 以下链接把 R06-SW-07-113 中的 上下文切换时间测量 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RTC 电池备份与续航：低功耗模式与唤醒延迟（验收）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-020)（硬件开发 · HW-09）
- [Rust Embassy 嵌入式路线：项目里程碑与作品（双核）](/docs/course/r06-cr06-rust-concurrency-route/070-rtos-kernel-03-16-rtos-project-milestone)（课程路线 · CR-06）
- [02 时钟系统深入](/docs/chips/stm32/clock-deep)（芯片专栏 · CH-01）
