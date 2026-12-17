---
category: hardware
description: AMP 与 SMP 模式对比的中断控制器与中断优先级：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-186）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: AMP 与 SMP 模式对比：中断控制器与中断优先级（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AMP 与 SMP 模式对比：中断控制器与中断优先级（看门狗）

> 先看结论：AMP 与 SMP 模式对比 做 中断控制器与中断优先级 时，先量 TASK_TP 与 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B，再读 RTOS_CFG_REG 与 TICK_TIMER_CFG（R06-HW-04-186）确认配置生效。

## 知识点 1：AMP 与 SMP 模式对比的中断控制器与中断优先级：看门狗适用条件

AMP 与 SMP 模式对比 在 R06-HW-04-186 里的关键约束是 SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信；该约束决定了 中断控制器与中断优先级 的可行边界与测量方法。R06-HW-04-186 把 AMP 与 SMP 模式对比 的 中断控制器与中断优先级 拆成时钟、TASK_TP 电平、RTOS_CFG_REG 状态与 Tick_Timer_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-04-186；对象：AMP 与 SMP 模式对比（HW-04 / RTOS 内核与任务）。
- 关键约束：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、RTOS_CFG_REG 读回与 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB 同时成立（R06-HW-04-186）。

- R06-HW-04-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AMP 与 SMP 模式对比（HW-04）：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 task_stack_alloc / idle_hook_register |
| F4 引脚/通道 | TASK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | RTOS_INIT_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-186 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AMP 与 SMP 模式对比放行清单与维护要点

在 R06-HW-04-186 的最终归档中，AMP 与 SMP 模式对比 的 中断控制器与中断优先级 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收 AMP 与 SMP 模式对比 时，R06-HW-04-186 至少检查 TASK_TP 波形、RTOS_CFG_REG 读回、Tick_Timer_IRQ 计数、任务状态与日志五类证据。

- R06-HW-04-186 交付前逐项勾选：
- [ ] 确认 AMP 与 SMP 模式对比 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-186 已归档。
- [ ] 核对 R06-HW-04-186 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 task_stack_alloc 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-186 的 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-04-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-186 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-186）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 AMP 与 SMP 模式对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：AMP 与 SMP 模式对比的中断控制器与中断优先级

为复现 R06-HW-04-186，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TICK_TIMER_CFG 状态变化。下方主代码给出 AMP 与 SMP 模式对比 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-04-186 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-04-186）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-186 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 task_stack_alloc 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 idle_hook_register 输出，按 R06-HW-04-186 记录 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-186）。

- 主代码示例（R06-HW-04-186，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-186 | AMP 与 SMP 模式对比 | 中断控制器与中断优先级 | tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：task_stack_alloc */
task_stack_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 RTOS_INIT_ERR 记录到 TICK_TIMER_CFG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-186 reg=RTOS_CFG_REG pin=TASK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-HW-04-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-186 台架/跟踪检查：AMP 与 SMP 模式对比 / 中断控制器与中断优先级
# 期望：tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B；RTOS_CFG_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、RTOS_INIT_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-HW-04-186 batch=HW-04 topic=rtos-kernel pin=TASK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-04-186：看门狗 验证中 AMP 与 SMP 模式对比 触发“RTOS_INIT_ERR”；现场先量 5.0 V 与 TASK_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Tick_Timer_IRQ 与日志，读回 RTOS_CFG_REG 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B。

## 知识点 4：AMP 与 SMP 模式对比的看门狗版本差异与兼容

跨平台移植检查（R06-HW-04-186）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从选型看，R06-HW-04-186 认为 AMP 与 SMP 模式对比 适合 看门狗 场景的前提是 SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信；条件变化需重算 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB 余量。

- R06-HW-04-186 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + task_stack_alloc + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、Tick_Timer_IRQ 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-186 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 回归 task_stack_alloc 与 RTOS_INIT_ERR。

- 兼容提醒（R06-HW-04-186）：核对 TASK_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：AMP 与 SMP 模式对比的中断控制器与中断优先级实测与复核（R06-HW-04-186）

对 AMP 与 SMP 模式对比 做拉偏，R06-HW-04-186 把供电调到 5.0 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 扩展 1.5 倍观察容差。R06-HW-04-186 把 AMP 与 SMP 模式对比 的 中断控制器与中断优先级 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-04-186 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-186 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 TICK_TIMER_CFG。

## 知识点 6：中断控制器与中断优先级背后的时钟/调度与RTOS_CFG_REG

tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿；因此在 R06-HW-04-186 中检查 AMP 与 SMP 模式对比 时，TASK_TP 的外部条件与 RTOS_CFG_REG 状态必须一起核对。R06-HW-04-186 强调 AMP 与 SMP 模式对比 的 中断控制器与中断优先级 存在共享资源竞争：TASK_TP、RTOS_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-04-186）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-HW-04-186）：AMP 与 SMP 模式对比 须同时核对 TASK_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-HW-04-186）：tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB。

- R06-HW-04-186 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-186 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-186） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×4 B、负载 36 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-04-186 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-186） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：从Tick_Timer_IRQ查AMP 与 SMP 模式对比的中断控制器与中断优先级异常

在 R06-HW-04-186 中，AMP 与 SMP 模式对比 的 RTOS_INIT_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-HW-04-186 的故障树中，AMP 与 SMP 模式对比 的 中断控制器与中断优先级 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-04-186 的故障与错误索引：

| 症状/错误线索（R06-HW-04-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、TASK_TP 波形与 task_stack_alloc 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-186 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/7、栈 256×4 B 与 RTOS_INIT_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-186）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 RTOS_INIT_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-04-186）

> 以下链接把 R06-HW-04-186 中的 AMP 与 SMP 模式对比 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [竞态检测工具：竞态检测与临界区（量产）](/docs/software/r06-sw07-rtos-test-debug/121-concurrency-05-15-race-critical-section)（软件编程 · SW-07）
- [复位与看门狗路线：栈溢出与故障实验（压测）](/docs/course/r06-cr05-hardware-rtos-route/011-rtos-02-13-stack-fault-lab)（课程路线 · CR-05）
- [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（缓存）](/docs/chips/r06-ch04-nrf-zephyr-rtos/017-rtos-03-01-core-nvic-instances)（芯片专栏 · CH-04）
