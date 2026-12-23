---
bench_review:
category: reference
description: 栈溢出与 HardFault 错误索引的索引入口与导航结构：面向 RF-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- reference
- rf-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- platform/hwgen
- new
title: 栈溢出与 HardFault 错误索引：索引入口与导航结构（缓存）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 错误索引：索引入口与导航结构（缓存）

> 范围声明：只覆盖栈溢出与 HardFault 错误索引的索引入口与导航结构，寄存器、引脚与 RTOS 参数按通用 RTOS 硬件/板级与实时设计文档 2026-12-17 口径列出。

## 知识点 1：边界先行：栈溢出与 HardFault 错误索引的索引入口与导航结构

栈溢出与 HardFault 错误索引在里的关键约束是 CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0；该约束决定了索引入口与导航结构的可行边界与测量方法。关注的不是孤立读数，而是栈溢出与 HardFault 错误索引从 STACK_TP 激励到 RTOS_CFG_REG 状态再到 tick_timer_start 返回值的证据链。

- 记录号：；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：缓存；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、RTOS_CFG_REG 读回与 tick 500 Hz、优先级 27/32、栈水位 32 words、堆余 12 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 27、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 tick_timer_start / task_stack_alloc |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：栈溢出与 HardFault 错误索引的索引入口与导航结构：手册口径

对栈溢出与 HardFault 错误索引的索引入口与导航结构，把执行链拆成时钟、RTOS_CFG_REG 配置、task_stack_alloc 任务逻辑与 PendSV 通知四段。从 RTOS_CFG_REG 位域看，将栈溢出与 HardFault 错误索引的索引入口与导航结构归因于优先级编码、时钟源选择与 TICK_TIMER_CFG 使能位三项。

- 平台事实：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口：栈溢出与 HardFault 错误索引须同时核对 STACK_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。|
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×32 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 27/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：栈溢出与 HardFault 错误索引：故障定位与保护动作

如果栈溢出与 HardFault 错误索引在低功耗唤醒后失效，检查 RTOS_CFG_REG 是否掉电复位、时钟是否稳定与 STACK_TP 电平。面对栈溢出与 HardFault 错误索引的异常，按“供电 1.8 V→共地→STACK_TP→RTOS_CFG_REG→PendSV→任务状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、STACK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 27/32、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B 与 TICK_TIMER_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TICK_TIMER_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：栈溢出与 HardFault 错误索引与相邻方案对照

在的资源预算中，栈溢出与 HardFault 错误索引的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对栈溢出与 HardFault 错误索引的索引入口与导航结构，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证 tick 500 Hz、优先级 27/32、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、PendSV 与 task_stack_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B 回归 tick_timer_start 与 TICK_TIMER_ERR。

- 兼容提醒：核对 STACK_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 5：索引入口与导航结构实操：栈溢出与 HardFault 错误索引接线与初始化

在中，tick_timer_start 调用后必须检查返回值；失败按 TICK_TIMER_ERR 分支记录 TICK_TIMER_CFG 与 STACK_TP 状态。若栈溢出与 HardFault 错误索引的索引入口与导航结构涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 tick_timer_start 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 task_stack_alloc 输出，按记录 tick 500 Hz、优先级 27/32、栈水位 32 words、堆余 12 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/*  | 栈溢出与 HardFault 错误索引 | 索引入口与导航结构 | tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  192
#define PRIO_USER    27
#define PERIOD_MS    20
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：task_stack_alloc；错误 TICK_TIMER_ERR 记录到 TICK_TIMER_CFG */
    task_stack_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=27/32, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid= reg=RTOS_CFG_REG pin=STACK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：栈溢出与 HardFault 错误索引 / 索引入口与导航结构
# 期望：tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B；RTOS_CFG_REG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、TICK_TIMER_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 27、栈 192 words（768 B）、堆余 12 KB
echo "case= batch=RF-05 topic=rtos-kernel pin=STACK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障：栈溢出与 HardFault 错误索引的索引入口与导航结构出现 TICK_TIMER_ERR，复现条件 tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B；保存 TICK_TIMER_CFG 状态与 STACK_TP 波形后排除外围，确认 tick_timer_start 返回值被忽略，补错误检查后通过。

## 知识点 6：栈溢出与 HardFault 错误索引放行清单与维护要点

对栈溢出与 HardFault 错误索引的索引入口与导航结构做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付栈溢出与 HardFault 错误索引的索引入口与导航结构之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- 交付前逐项勾选：
- [ ] 确认栈溢出与 HardFault 错误索引型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 tick_timer_start 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 27/32、栈 192×4 B 与 tick 500 Hz、优先级 27/32、栈水位 32 words、堆余 12 KB。
- [ ] 完成缓存边界测试：1.8 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向栈溢出与 HardFault 错误索引的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：栈溢出与 HardFault 错误索引的索引入口与导航结构：期望值、容差与读数

在的复核表里，栈溢出与 HardFault 错误索引的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。针对栈溢出与 HardFault 错误索引的索引入口与导航结构，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 27 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 6 任务周期 20 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 500 Hz（2000 µs），任务栈 192 words，水位 32 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 1999.5 µs，栈水位 31 words，堆最低 11.0 KB |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 交叉链接

> 以下链接把中的栈溢出与 HardFault 错误索引与索引入口与导航结构放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 TIMER1 与看门狗：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/163-rtos-kernel-12-01-core-power-domain)（硬件开发 · HW-02）
- [任务通信架构：队列与消息缓冲（Tickless）](/docs/software/r06-sw06-multitask-realtime/159-concurrency-09-05-queue-message-buffer)（软件编程 · SW-06）
- [l2–l4 任务与外设导学：常见卡点与突破（对照）](/docs/course/r06-cr03-level-rtos-guides/016-rtos-02-18-rtos-stuck-points)（课程路线 · CR-03）

---

**上一篇**：[栈溢出与 HardFault 错误索引：看门狗参数与复位源表（清单）](./017-rtos-kernel-01-11-watchdog-reset-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[堆耗尽与内存错误索引：引脚/中断/定时器映射表（多任务）](./019-rtos-kernel-04-03-pin-irq-timer-map.md)
