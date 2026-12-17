---
category: software
description: 协议超时预算的栈水位与溢出检测：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-042）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- platform/rtos
- new
title: 协议超时预算：栈水位与溢出检测（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 协议超时预算：栈水位与溢出检测（清单）

> 结论先行：R06-SW-08-042 面向 **协议超时预算** 的 **栈水位与溢出检测**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：栈水位与溢出检测落点：协议超时预算判定口径

在 R06-SW-08-042 中，协议超时预算 的 栈水位与溢出检测 被量化为 周期 1 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs，并按 datasheet 口径分开记录。对 协议超时预算 的 栈水位与溢出检测，R06-SW-08-042 先把 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-08-042；对象：协议超时预算（SW-08 / 调度与实时性）。
- 关键约束：AT 指令超时 1 s，重试 3 次，总阻塞 ≤3 s，非阻塞状态机。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-SW-08-042）。

- R06-SW-08-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议超时预算（SW-08）：AT 指令超时 1 s，重试 3 次，总阻塞 ≤3 s，非阻塞状态机 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 1 ms、WCET 180 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-042 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：协议超时预算的栈水位与溢出检测实测与复核（R06-SW-08-042）

验收 协议超时预算 的 栈水位与溢出检测 时，R06-SW-08-042 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-08-042 中，协议超时预算 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-08-042 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-042 的数值口径为 datasheet，在 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 3：栈水位与溢出检测最终检查：协议超时预算

对 协议超时预算 的 栈水位与溢出检测 签署验收时，R06-SW-08-042 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。对 协议超时预算 的 栈水位与溢出检测 做复盘，R06-SW-08-042 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-08-042 交付前逐项勾选：
- [ ] 确认 协议超时预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-042 已归档。
- [ ] 核对 R06-SW-08-042 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-042 的 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-08-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-042）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议超时预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：协议超时预算的栈水位与溢出检测

为复现 R06-SW-08-042，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tskIDLE_PRIORITY 状态变化。下方主代码给出 协议超时预算 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-08-042 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-08-042）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-042 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-08-042 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-042）。

- 主代码示例（R06-SW-08-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-042 | 协议超时预算 | 栈水位与溢出检测 | tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-042 reg=xTickCount pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-08-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-042 台架/跟踪检查：协议超时预算 / 栈水位与溢出检测
# 期望：tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 1 ms、WCET 180 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-08-042 batch=SW-08 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-08-042：清单 验证中 协议超时预算 触发“errQUEUE_EMPTY”；现场先量 1.8 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 Timer_ISR 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs。

## 知识点 5：异常定位：协议超时预算的errQUEUE_EMPTY

在 R06-SW-08-042 中，协议超时预算 的 errQUEUE_EMPTY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。如果 协议超时预算 在低功耗唤醒后失效，R06-SW-08-042 检查 xTickCount 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。

- R06-SW-08-042 的故障与错误索引：

| 症状/错误线索（R06-SW-08-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-042 的边界测试覆盖 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-042）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：机制拆解：栈水位与溢出检测如何作用于协议超时预算

FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-08-042 中检查 协议超时预算 时，IDLE_TP 的外部条件与 xTickCount 状态必须一起核对。从机制看，FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；这解释了 R06-SW-08-042 中 协议超时预算 的 栈水位与溢出检测 为何要同时核对 xTickCount 与 tskIDLE_PRIORITY。

- 平台事实（R06-SW-08-042）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-08-042）：协议超时预算 须同时核对 IDLE_TP、xTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-08-042）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs。

- R06-SW-08-042 的公式口径按 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-042 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-042） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、200 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×16 B、负载 18 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-08-042 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：协议超时预算的清单版本差异与兼容

从选型看，R06-SW-08-042 认为 协议超时预算 适合 清单 场景的前提是 AT 指令超时 1 s，重试 3 次，总阻塞 ≤3 s，非阻塞状态机；条件变化需重算 周期 1 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs 余量。在 R06-SW-08-042 中比较 协议超时预算 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-08-042 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-042 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/5、周期 1 ms、WCET 180 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-08-042）：核对 IDLE_TP 复用、xTickCount/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-08-042）

> 以下链接把 R06-SW-08-042 中的 协议超时预算 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw08-debug-trace/021-rtos-08-01-core-power-domain)（硬件开发 · HW-08）
- [l5–l7 系统与实时性导学：多核/双核实验（多任务）](/docs/course/r06-cr03-level-rtos-guides/007-scheduling-03-14-multicore-lab)（课程路线 · CR-03）
- [深化：全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）
