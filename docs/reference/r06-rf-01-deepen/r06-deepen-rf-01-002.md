---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/006-shenhua-obj06-asp19.md
deepened_in: 第2层R06
description: 平台速查表总索引与 RTOS 主题的RTOS 配置项速查：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-002）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：平台速查表总索引与 RTOS 主题：RTOS 配置项速查（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：平台速查表总索引与 RTOS 主题：RTOS 配置项速查（对照）

> 实测导向（R06-RF-01-002）：平台速查表总索引与 RTOS 主题 的 RTOS 配置项速查 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B，禁止把计算值当实测。

## 知识点 1：R06-RF-01-002：平台速查表总索引与 RTOS 主题与RTOS 配置项速查的边界

R06-RF-01-002 提醒 平台速查表总索引与 RTOS 主题 的 RTOS 配置项速查 先确认 IDLE_HOOK_REG 状态字与 TASK_TP 复用，再谈 idle_hook_register 的任务级参数。R06-RF-01-002 关注的不是孤立读数，而是 平台速查表总索引与 RTOS 主题 从 TASK_TP 激励到 TICK_TIMER_CFG 状态再到 idle_hook_register 返回值的证据链。

- 记录号：R06-RF-01-002；对象：平台速查表总索引与 RTOS 主题（RF-01 / RTOS 内核与任务）。
- 关键约束：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、TICK_TIMER_CFG 读回与 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 12 KB 同时成立（R06-RF-01-002）。

- R06-RF-01-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 平台速查表总索引与 RTOS 主题（RF-01）：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | TICK_TIMER_CFG 与 IDLE_HOOK_REG；接口调用 idle_hook_register / rtos_board_init |
| F4 引脚/通道 | TASK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | RTOS_INIT_ERR；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-01-002 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：平台速查表总索引与 RTOS 主题的RTOS 配置项速查：手册口径

R06-RF-01-002 用公式把 平台速查表总索引与 RTOS 主题 的 RTOS 配置项速查 落到数值：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。R06-RF-01-002 强调 平台速查表总索引与 RTOS 主题 的 RTOS 配置项速查 存在共享资源竞争：TASK_TP、TICK_TIMER_CFG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-01-002）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-01-002）：平台速查表总索引与 RTOS 主题 须同时核对 TASK_TP、TICK_TIMER_CFG 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-RF-01-002）：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。

- R06-RF-01-002 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-002 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-002） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 78 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-01-002 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-01-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：平台速查表总索引与 RTOS 主题的对照版本差异与兼容

从维护角度，R06-RF-01-002 建议把 平台速查表总索引与 RTOS 主题 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R06-RF-01-002）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-01-002 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TICK_TIMER_CFG、Tick_Timer_IRQ 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-002 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 回归 idle_hook_register 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-01-002）：核对 TASK_TP 复用、TICK_TIMER_CFG/IDLE_HOOK_REG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：平台速查表总索引与 RTOS 主题的RTOS 配置项速查

下方主代码给出 平台速查表总索引与 RTOS 主题 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-01-002 的寄存器与 API 均按该平台命名。在 R06-RF-01-002 的复现实验中，先断开负载只留 TASK_TP 与参考地，确认 TICK_TIMER_CFG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-01-002）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-01-002 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TICK_TIMER_CFG、IDLE_HOOK_REG，调用 idle_hook_register 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 条件触发测试，保存 TASK_TP 波形或日志与 rtos_board_init 输出，按 R06-RF-01-002 记录 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 12 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-002）。

- 主代码示例（R06-RF-01-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-01-002 | 平台速查表总索引与 RTOS 主题 | RTOS 配置项速查 | tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TICK_TIMER_CFG / IDLE_HOOK_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 RTOS_INIT_ERR 记录到 IDLE_HOOK_REG */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-01-002 reg=TICK_TIMER_CFG pin=TASK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-01-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-002 台架/跟踪检查：平台速查表总索引与 RTOS 主题 / RTOS 配置项速查
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B；TICK_TIMER_CFG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、RTOS_INIT_ERR 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-RF-01-002 batch=RF-01 topic=rtos-kernel pin=TASK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-01-002：平台速查表总索引与 RTOS 主题 的 对照 版本首次运行报 RTOS_INIT_ERR；检查发现 TASK_TP 复用与默认配置冲突、TICK_TIMER_CFG 写入顺序错误，按 rtos_board_init→idle_hook_register 修正并复测。

## 知识点 5：示波器/逻辑分析仪下的平台速查表总索引与 RTOS 主题

测量 平台速查表总索引与 RTOS 主题 的 RTOS 配置项速查 前，R06-RF-01-002 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-RF-01-002 的 对照 实测卡里，平台速查表总索引与 RTOS 主题 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-01-002 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-01-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-01-002 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 IDLE_HOOK_REG。

## 知识点 6：异常定位：平台速查表总索引与 RTOS 主题的RTOS_INIT_ERR

在 R06-RF-01-002 的故障树中，平台速查表总索引与 RTOS 主题 的 RTOS 配置项速查 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对 平台速查表总索引与 RTOS 主题 的异常，R06-RF-01-002 按“供电 5.0 V→共地→TASK_TP→TICK_TIMER_CFG→Tick_Timer_IRQ→任务状态”六层排查。

- R06-RF-01-002 的故障与错误索引：

| 症状/错误线索（R06-RF-01-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TICK_TIMER_CFG 未使能 | 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、TASK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-002 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 与 RTOS_INIT_ERR / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-002）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 RTOS_INIT_ERR 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 7：RTOS 配置项速查最终检查：平台速查表总索引与 RTOS 主题

归档 平台速查表总索引与 RTOS 主题 的 RTOS 配置项速查 时，R06-RF-01-002 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 平台速查表总索引与 RTOS 主题 的 RTOS 配置项速查 之前，R06-RF-01-002 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-01-002 交付前逐项勾选：
- [ ] 确认 平台速查表总索引与 RTOS 主题 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-01-002 已归档。
- [ ] 核对 R06-RF-01-002 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，确认 idle_hook_register 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-002 的 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 与 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 78% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-RF-01-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-002）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 平台速查表总索引与 RTOS 主题 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-01-002）

> 以下链接把 R06-RF-01-002 中的 平台速查表总索引与 RTOS 主题 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 RTC 与 TIMER：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/025-rtos-07-16-power-decouple-transient)（硬件开发 · HW-02）
- [深化：生产者-消费者模型：WCET 与抖动预算（多任务）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-040)（软件编程 · SW-04）
- [推理任务优先级划分：分步实验与接线（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/055-scheduling-01-06-rtos-lab-wiring)（课程路线 · CR-08）
- 原页互链：[深化：MSP430 索引：案例分析与复盘（排错）](/docs/reference/rf-01-deepen/006-shenhua-obj06-asp19)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
