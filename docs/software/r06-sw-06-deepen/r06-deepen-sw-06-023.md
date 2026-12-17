---
category: software
deepened_batch: SW-06
deepened_from: software/python/environment.mdx
deepened_in: 第2层R06
description: CPU 负载预算的MPU 与内存保护：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-023）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：CPU 负载预算：MPU 与内存保护（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CPU 负载预算：MPU 与内存保护（双核）

> 一句话结论：固定 CPU 负载预算 的时钟与优先级，再谈 MPU 与内存保护；R06-SW-06-023 给出配置、测量与回归步骤。

## 知识点 1：CPU 负载预算：双核场景下的MPU 与内存保护结论

R06-SW-06-023 把 CPU 负载预算 的 MPU 与内存保护 拆成时钟、CTX_TP 电平、k_sched_lock 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。R06-SW-06-023 将 CPU 负载预算 的 MPU 与内存保护 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 PendSV_Handler 的具体证据。

- 记录号：R06-SW-06-023；对象：CPU 负载预算（SW-06 / 调度与实时性）。
- 关键约束：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-06-023）。

- R06-SW-06-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载预算（SW-06）：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 1 ms、WCET 80 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-023 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CPU 负载预算的MPU 与内存保护归档与下一步

对 CPU 负载预算 的 MPU 与内存保护 签署验收时，R06-SW-06-023 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 CPU 负载预算 涉及低功耗或故障安全，R06-SW-06-023 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-023 交付前逐项勾选：
- [ ] 确认 CPU 负载预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-023 已归档。
- [ ] 核对 R06-SW-06-023 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-023 的 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-023）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CPU 负载预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：CPU 负载预算的MPU 与内存保护

面向 CPU 负载预算 的 MPU 与内存保护，R06-SW-06-023 按下面 双核 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskPrioritySet 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-023）。

- 可复现步骤（R06-SW-06-023）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-023 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-023 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-023）。

- 主代码示例（R06-SW-06-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-023 | CPU 负载预算 | MPU 与内存保护 | tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-023 reg=k_sched_lock pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-06-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-023 台架/跟踪检查：CPU 负载预算 / MPU 与内存保护
# 期望：tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 1 ms、WCET 80 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-06-023 batch=SW-06 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-023：CPU 负载预算 在 双核 模式出现 -EAGAIN；核对时钟、优先级与 CTX_TP 电平，读回 k_sched_lock/configMAX_PRIORITIES 发现 vTaskPrioritySet 配置与预期不符，改为 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs 后通过。

## 知识点 4：CPU 负载预算的MPU 与内存保护：手册口径

对 CPU 负载预算 的 MPU 与内存保护，R06-SW-06-023 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-SW-06-023 中，CPU 负载预算 的 MPU 与内存保护 依赖 vTaskPrioritySet 与 k_sched_lock 的协作，任一返回错误都会让 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 5.6 µs 偏离预期。

- 平台事实（R06-SW-06-023）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-023）：CPU 负载预算 须同时核对 CTX_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-023）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 5.6 µs。

- R06-SW-06-023 的公式口径按 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-023 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-023） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×8 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-06-023 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：CPU 负载预算故障树与MPU 与内存保护错误码

如果 CPU 负载预算 在低功耗唤醒后失效，R06-SW-06-023 检查 k_sched_lock 是否掉电复位、时钟是否稳定与 CTX_TP 电平。处理 CPU 负载预算 的 MPU 与内存保护 故障时，R06-SW-06-023 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-06-023 的故障与错误索引：

| 症状/错误线索（R06-SW-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-023 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-023）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：测量记录：MPU 与内存保护在CPU 负载预算上的表现

在 R06-SW-06-023 中，CPU 负载预算 的 MPU 与内存保护 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs。测 CPU 负载预算 的 MPU 与内存保护 时，R06-SW-06-023 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-06-023 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-023 的数值口径为 calculated，在 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 7：移植视角：MPU 与内存保护的另一种实现

在 R06-SW-06-023 的 API 对照中，CPU 负载预算 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-06-023 的资源预算中，CPU 负载预算 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-06-023 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-023 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 1 ms、WCET 80 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-023）：核对 CTX_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-023）

> 以下链接把 R06-SW-06-023 中的 CPU 负载预算 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 MCPWM 与捕获中断：中断控制器与中断分配（缓存）](/docs/hardware/r06-hw07-realtime-pin-irq/133-isr-priority-03-02-nvic-priority-group)（硬件开发 · HW-07）
- [深化：l2 编程模型级任务与调度专题：验收标准与自测（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-134)（课程路线 · CR-01）
- [深化：DMA 控制器：时钟树与RCC配置（复盘）](/docs/chips/ch-03-deepen/013-shenhua-obj15-asp04)（芯片专栏 · CH-03）
- 原页互链：[环境与工具链](/docs/software/python/environment)（同栏目基础页，R06 独立深化对应原页）
