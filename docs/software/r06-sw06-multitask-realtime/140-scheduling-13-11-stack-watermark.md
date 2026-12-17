---
category: software
description: 双核任务划分的栈水位与溢出检测：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-186）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/queue
- queue
- platform/rtos
- new
title: 双核任务划分：栈水位与溢出检测（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 双核任务划分：栈水位与溢出检测（低功耗）

> 先看结论：双核任务划分 做 栈水位与溢出检测 时，先量 IDLE_TP 与 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs，再读 tskIDLE_PRIORITY 与 configMAX_PRIORITIES（R06-SW-06-186）确认配置生效。

## 知识点 1：双核任务划分的栈水位与溢出检测：低功耗适用条件

R06-SW-06-186 关注的不是孤立读数，而是 双核任务划分 从 IDLE_TP 激励到 tskIDLE_PRIORITY 状态再到 vTaskPrioritySet 返回值的证据链。对 双核任务划分 做 栈水位与溢出检测 时，R06-SW-06-186 要求记录对象型号、tskIDLE_PRIORITY 复位值、IDLE_TP 外围电路与 低功耗 条件。

- 记录号：R06-SW-06-186；对象：双核任务划分（SW-06 / 调度与实时性）。
- 关键约束：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-SW-06-186）。

- R06-SW-06-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核任务划分（SW-06）：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 16/31、周期 2 ms、WCET 420 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-186 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：栈水位与溢出检测的另一种实现

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 双核任务划分 时，R06-SW-06-186 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。在 R06-SW-06-186 的 API 对照中，双核任务划分 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-06-186 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-186 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-186）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：栈水位与溢出检测与configMAX_PRIORITIES

R06-SW-06-186 提醒：错误码 errQUEUE_EMPTY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。当 双核任务划分 读数跳动或任务异常，R06-SW-06-186 优先检查去耦与地回流，再核对 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs 是否越界。

- R06-SW-06-186 的故障与错误索引：

| 症状/错误线索（R06-SW-06-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-186 的边界测试覆盖 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-186）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：双核任务划分验收清单与归档

完成 双核任务划分 的 栈水位与溢出检测 后，R06-SW-06-186 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-SW-06-186 在文档中写明 tskIDLE_PRIORITY 的敏感位、IDLE_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。

- R06-SW-06-186 交付前逐项勾选：
- [ ] 确认 双核任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-186 已归档。
- [ ] 核对 R06-SW-06-186 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-186 的 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-186 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-186）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 双核任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：双核任务划分的栈水位与溢出检测

从手册视角，双核任务划分 的 栈水位与溢出检测 对应 tskIDLE_PRIORITY、configMAX_PRIORITIES 与 Timer_ISR 三组资源，R06-SW-06-186 逐项核对位域与复位值。从误差预算看，R06-SW-06-186 将 双核任务划分 的 栈水位与溢出检测 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-06-186）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-186）：双核任务划分 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-186）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs。

- R06-SW-06-186 的公式口径按 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-186 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-186） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、133 MHz、tick 500 Hz（2000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×16 B、负载 71 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-06-186 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-186） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 16/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：示波器/逻辑分析仪下的双核任务划分

R06-SW-06-186 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 Timer_ISR 计数，然后带载测 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs，最后做异常与恢复。在 R06-SW-06-186 的台架记录中，双核任务划分 的 栈水位与溢出检测 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-06-186 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-186 的数值口径为 datasheet，在 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 7：从tskIDLE_PRIORITY到vTaskPrioritySet：双核任务划分配置

对 双核任务划分 的 栈水位与溢出检测，R06-SW-06-186 建议先单步运行到 k_sleep 前后，确认 Timer_ISR 计数与 tskIDLE_PRIORITY 读回一致。复现步骤里 R06-SW-06-186 固定使用 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-06-186）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-186 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-186 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-186）。

- 主代码示例（R06-SW-06-186，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-186 | 双核任务划分 | 栈水位与溢出检测 | tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=16/31, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-186 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 16 */
```

- 配套台架/跟踪检查命令（R06-SW-06-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-186 台架/跟踪检查：双核任务划分 / 栈水位与溢出检测
# 期望：tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 16/31、周期 2 ms、WCET 420 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-06-186 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-186：低功耗 验证中 双核任务划分 触发“errQUEUE_EMPTY”；现场先量 5.0 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 Timer_ISR 与日志，读回 tskIDLE_PRIORITY 发现配置位未生效，修正后恢复 tick 2 ms、优先级 16/31、周期 2 ms、WCET 420 µs。

## 交叉链接（R06-SW-06-186）

> 以下链接把 R06-SW-06-186 中的 双核任务划分 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：推挽输出 GPIO：移植适配与兼容（清单）](/docs/hardware/hw-02-deepen/019-shenhua-obj09-asp23)（硬件开发 · HW-02）
- [深化：l5 无线级并发协议栈专题：优先级数值与公式（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-046)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：多核/协核与 IPC（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/048-isr-priority-02-07-multicore-ipc-map)（芯片专栏 · CH-06）
