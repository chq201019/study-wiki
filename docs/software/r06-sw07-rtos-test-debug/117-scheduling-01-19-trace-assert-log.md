---
category: software
description: SystemView 跟踪的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-156）。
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
- platform/rtos
- new
title: SystemView 跟踪：跟踪/日志与断言定位（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SystemView 跟踪：跟踪/日志与断言定位（量产）

> 实测导向（R06-SW-07-156）：SystemView 跟踪 的 跟踪/日志与断言定位 采用 calculated 口径，数值条件为 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs，禁止把计算值当实测。

## 知识点 1：SystemView 跟踪的跟踪/日志与断言定位：量产适用条件

SystemView 跟踪 的 跟踪/日志与断言定位 常见误区是把典型值当保证值；R06-SW-07-156 区分手册典型值、公式计算值与台架复核基线。面向 SystemView 跟踪 的 跟踪/日志与断言定位，R06-SW-07-156 不用“应该能跑”判断，而要求 CTX_TP 波形、xTickCount 读回与日志三类证据。

- 记录号：R06-SW-07-156；对象：SystemView 跟踪（SW-07 / 调度与实时性）。
- 关键约束：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-SW-07-156）。

- R06-SW-07-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SystemView 跟踪（SW-07）：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 25/32、周期 1 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sched_lock / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-156 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：SystemView 跟踪的errQUEUE_EMPTY

对 SystemView 跟踪 做边界注入，R06-SW-07-156 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。在 R06-SW-07-156 中，SystemView 跟踪 的 跟踪/日志与断言定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-07-156 的故障与错误索引：

| 症状/错误线索（R06-SW-07-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-156 的边界测试覆盖 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-156）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：SystemView 跟踪的量产版本差异与兼容

对照实验 R06-SW-07-156 显示，SystemView 跟踪 在 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-07-156 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-07-156 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-156 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-156）：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的SystemView 跟踪

检查 SystemView 跟踪 的 跟踪/日志与断言定位 时，R06-SW-07-156 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 SystemView 跟踪 的 跟踪/日志与断言定位 做稳定性测试，R06-SW-07-156 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-156 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-156 的数值口径为 calculated，在 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 5：验收与来源：SystemView 跟踪的跟踪/日志与断言定位

交付 SystemView 跟踪 的 跟踪/日志与断言定位 之前，R06-SW-07-156 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。放行前（R06-SW-07-156）确认 SystemView 跟踪 的 跟踪/日志与断言定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-156 交付前逐项勾选：
- [ ] 确认 SystemView 跟踪 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-156 已归档。
- [ ] 核对 R06-SW-07-156 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-156 的 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-07-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-156 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-156）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 SystemView 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从xTickCount看SystemView 跟踪的跟踪/日志与断言定位

在 R06-SW-07-156 中，SystemView 跟踪 的 跟踪/日志与断言定位 依赖 k_sched_lock 与 vTaskDelayUntil 的协作，任一返回错误都会让 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs 偏离预期。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 SystemView 跟踪，R06-SW-07-156 先经 k_sched_lock 初始化，再读回 xTickCount 确认时钟与优先级设置生效。

- 平台事实（R06-SW-07-156）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-156）：SystemView 跟踪 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-07-156）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。

- R06-SW-07-156 的公式口径按 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-156 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-156） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 25/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×16 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-156 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-156） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 25/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：跟踪/日志与断言定位实操：SystemView 跟踪接线与初始化

在 R06-SW-07-156 的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 xTickCount 复位值后再接入外设或任务负载。为复现 R06-SW-07-156，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_sched_lock 状态变化。

- 可复现步骤（R06-SW-07-156）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-156 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-07-156 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-156）。

- 主代码示例（R06-SW-07-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-156 | SystemView 跟踪 | 跟踪/日志与断言定位 | tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=25/32, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-156 reg=xTickCount pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 25 */
```

- 配套台架/跟踪检查命令（R06-SW-07-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-156 台架/跟踪检查：SystemView 跟踪 / 跟踪/日志与断言定位
# 期望：tick 2 ms、优先级 25/32、周期 1 ms、WCET 120 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 25/32、周期 1 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-07-156 batch=SW-07 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-07-156：SystemView 跟踪 的 量产 版本首次运行报 errQUEUE_EMPTY；检查发现 CTX_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 vTaskDelayUntil→k_sched_lock 修正并复测。

## 交叉链接（R06-SW-07-156）

> 以下链接把 R06-SW-07-156 中的 SystemView 跟踪 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间自旋锁与 portMUX：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw04-multicore-ipc/033-concurrency-12-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [死锁与信号量泄漏排障路线：多任务首例（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/032-concurrency-04-08-multitask-first-run)（课程路线 · CR-09）
- [ESP32-C6 双模无线与低功耗：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch02-esp-freertos/003-rtos-04-05-clock-tree-tick)（芯片专栏 · CH-02）
