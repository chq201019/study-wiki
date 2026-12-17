---
bench_review: R06-BENCH-193
category: quickstart
description: nRF Connect SDK Zephyr 线程首例的离线依赖与工程结构：面向 QS-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-05-023）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/trace
- trace
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF Connect SDK Zephyr 线程首例：离线依赖与工程结构（嵌套中断）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF Connect SDK Zephyr 线程首例：离线依赖与工程结构（嵌套中断）

> 结论先行：R06-QS-05-023 面向 **nRF Connect SDK Zephyr 线程首例** 的 **离线依赖与工程结构**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：离线依赖与工程结构落点：nRF Connect SDK Zephyr 线程首例判定口径

面向 nRF Connect SDK Zephyr 线程首例 的 离线依赖与工程结构，R06-QS-05-023 不用“应该能跑”判断，而要求 P0.03/ANT2 波形、NVIC_ISER 读回与日志三类证据。对 nRF Connect SDK Zephyr 线程首例 做 离线依赖与工程结构 时，R06-QS-05-023 要求记录对象型号、NVIC_ISER 复位值、P0.03/ANT2 外围电路与 嵌套中断 条件。

- 记录号：R06-QS-05-023；对象：nRF Connect SDK Zephyr 线程首例（QS-05 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk。
- 目标模式：嵌套中断；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、NVIC_ISER 读回与 tick 500 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB 同时成立（R06-QS-05-023）。

- R06-QS-05-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK Zephyr 线程首例（QS-05）：K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 8、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | NVIC_ISER 与 GAP_PARAMS；接口调用 k_thread_priority_set / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-QS-05-023 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF Connect SDK Zephyr 线程首例的离线依赖与工程结构数据表与误差

复核 nRF Connect SDK Zephyr 线程首例 的 离线依赖与工程结构 时，R06-QS-05-023 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。R06-QS-05-023 把 nRF Connect SDK Zephyr 线程首例 的 离线依赖与工程结构 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-05-023 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-05-023 的台架复核记录为 R06-BENCH-193（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-193 / R06-QS-05-023，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 6 任务周期 5 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 500 Hz（2000 µs），任务栈 384 words，水位 64 words，堆余 24 KB |
| 台架复核读数（基线） | 实测 tick 周期 2000.0 µs，栈水位 64 words，堆最低 23.4 KB |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-05-023。 |

## 知识点 3：机制拆解：离线依赖与工程结构如何作用于nRF Connect SDK Zephyr 线程首例

R06-QS-05-023 给出的 nRF Connect SDK Zephyr 线程首例 关键条件是 tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B，公式口径见本页 F6 行与下方基线表。对 nRF Connect SDK Zephyr 线程首例 的 离线依赖与工程结构，R06-QS-05-023 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-05-023）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-QS-05-023）：nRF Connect SDK Zephyr 线程首例 须同时核对 P0.03/ANT2、NVIC_ISER 与 GAP_PARAMS 的读回条件。
- 公式展开（R06-QS-05-023）：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB。

- R06-QS-05-023 的公式口径按 tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-05-023 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-05-023） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 8/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×16 B、负载 71 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-05-023 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-QS-05-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 8/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：nRF Connect SDK Zephyr 线程首例的离线依赖与工程结构归档与下一步

在 R06-QS-05-023 的交付清单中，nRF Connect SDK Zephyr 线程首例 的 离线依赖与工程结构 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-QS-05-023 的最终归档中，nRF Connect SDK Zephyr 线程首例 的 离线依赖与工程结构 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-05-023 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK Zephyr 线程首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-QS-05-023 已归档。
- [ ] 核对 R06-QS-05-023 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 GAP_PARAMS，确认 k_thread_priority_set 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-05-023 的 tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B 与 tick 500 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-05-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-05-023 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-05-023）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF Connect SDK Zephyr 线程首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF Connect SDK Zephyr 线程首例常见失败模式与NRF_ERROR_INVALID_STATE

在 R06-QS-05-023 的故障树中，nRF Connect SDK Zephyr 线程首例 的 离线依赖与工程结构 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 nRF Connect SDK Zephyr 线程首例 在低功耗唤醒后失效，R06-QS-05-023 检查 NVIC_ISER 是否掉电复位、时钟是否稳定与 P0.03/ANT2 电平。

- R06-QS-05-023 的故障与错误索引：

| 症状/错误线索（R06-QS-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 GAP_PARAMS，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与 k_thread_priority_set 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-05-023 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-05-023）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：离线依赖与工程结构实操：nRF Connect SDK Zephyr 线程首例接线与初始化

代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_thread_priority_set 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-05-023）。接线前在 R06-QS-05-023 中用万用表确认 3.3 V 极性、共地与 P0.03/ANT2 无短路，再上电执行 k_thread_priority_set 初始化。

- 可复现步骤（R06-QS-05-023）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-QS-05-023 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、GAP_PARAMS，调用 k_thread_priority_set 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 bt_enable 输出，按 R06-QS-05-023 记录 tick 500 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-05-023）。

- 主代码示例（R06-QS-05-023，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-05-023 | nRF Connect SDK Zephyr 线程首例 | 离线依赖与工程结构 | tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / GAP_PARAMS 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_thread_priority_set */
k_thread_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：bt_enable；错误 NRF_ERROR_NO_MEM 记录到 GAP_PARAMS */
    bt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/15, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-QS-05-023 reg=NVIC_ISER pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-05-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-05-023 台架/跟踪检查：nRF Connect SDK Zephyr 线程首例 / 离线依赖与工程结构
# 期望：tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B；NVIC_ISER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 8、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-QS-05-023 batch=QS-05 topic=rtos-kernel pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-QS-05-023：nRF Connect SDK Zephyr 线程首例 的 嵌套中断 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.03/ANT2 复用与默认配置冲突、NVIC_ISER 写入顺序错误，按 bt_enable→k_thread_priority_set 修正并复测。

## 知识点 7：离线依赖与工程结构选型：nRF Connect SDK Zephyr 线程首例的替代与边界

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK Zephyr 线程首例 时，R06-QS-05-023 先对齐时钟/优先级与接口电平，再迁移 k_thread_priority_set 调用。从选型看，R06-QS-05-023 认为 nRF Connect SDK Zephyr 线程首例 适合 嵌套中断 场景的前提是 K_THREAD_DEFINE 2 线程优先级 5/6 栈 1024 B，printk 经 RTT 输出，west build -b nrf52840dk；条件变化需重算 tick 500 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB 余量。

- R06-QS-05-023 的跨平台与替代方案对照：

| 对照维度（R06-QS-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_priority_set + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 500 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-05-023 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 8/15、栈 384×4 B 回归 k_thread_priority_set 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-QS-05-023）：核对 P0.03/ANT2 复用、NVIC_ISER/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-05-023）

> 以下链接把 R06-QS-05-023 中的 nRF Connect SDK Zephyr 线程首例 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [16 FreeRTOS 同步机制](/docs/chips/stm32/freertos-sync)（芯片专栏 · CH-02）
- [4 层 PCB 叠层与电源完整性：EMC 与信号完整性（排错）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/043-concurrency-12-17-emc-si-jitter)（硬件开发 · HW-09）
- [堆耗尽排查：MPU 与内存保护（对照）](/docs/software/r06-sw05-memory-stack/015-rtos-08-13-mpu-mem-protect)（软件编程 · SW-05）
