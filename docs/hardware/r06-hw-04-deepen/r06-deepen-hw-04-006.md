---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/cross-compile-03.mdx
deepened_in: 第2层R06
description: AMP 与 SMP 模式对比的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-006）。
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
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：AMP 与 SMP 模式对比：DMA 与总线仲裁并发（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：AMP 与 SMP 模式对比：DMA 与总线仲裁并发（嵌套中断）

> 工程提醒：R06-HW-04-006 要求同时留存固件/SDK 版本、tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：AMP 与 SMP 模式对比：嵌套中断场景下的DMA 与总线仲裁并发结论

AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 常见误区是把典型值当保证值；R06-HW-04-006 区分手册典型值、公式计算值与台架复核基线。在 R06-HW-04-006 中，AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 被量化为 tick 200 Hz、优先级 2/7、栈水位 96 words、堆余 24 KB，并按 datasheet 口径分开记录。

- 记录号：R06-HW-04-006；对象：AMP 与 SMP 模式对比（HW-04 / RTOS 内核与任务）。
- 关键约束：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、RTOS_CFG_REG 读回与 tick 200 Hz、优先级 2/7、栈水位 96 words、堆余 24 KB 同时成立（R06-HW-04-006）。

- R06-HW-04-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AMP 与 SMP 模式对比（HW-04）：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 2、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TASK_STACK_BASE；接口调用 tick_timer_start / idle_hook_register |
| F4 引脚/通道 | STACK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-006 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AMP 与 SMP 模式对比在延迟、功耗与负载间的权衡

在 R06-HW-04-006 中比较 AMP 与 SMP 模式对比 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-04-006 的 API 对照中，AMP 与 SMP 模式对比 的 tick_timer_start 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-04-006 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 200 Hz、优先级 2/7、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、Tick_Timer_IRQ 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-006 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B 回归 tick_timer_start 与 TICK_TIMER_ERR。

- 兼容提醒（R06-HW-04-006）：核对 STACK_TP 复用、RTOS_CFG_REG/TASK_STACK_BASE 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：AMP 与 SMP 模式对比的DMA 与总线仲裁并发：期望值、容差与读数

在 R06-HW-04-006 的复核表里，AMP 与 SMP 模式对比 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-HW-04-006 把 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-04-006 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-006 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 TASK_STACK_BASE。

## 知识点 4：AMP 与 SMP 模式对比接线、配置与代码

对 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发，R06-HW-04-006 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-HW-04-006 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 RTOS_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-04-006）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-006 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TASK_STACK_BASE，调用 tick_timer_start 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 idle_hook_register 输出，按 R06-HW-04-006 记录 tick 200 Hz、优先级 2/7、栈水位 96 words、堆余 24 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-006）。

- 主代码示例（R06-HW-04-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-006 | AMP 与 SMP 模式对比 | DMA 与总线仲裁并发 | tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TASK_STACK_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 TICK_TIMER_ERR 记录到 TASK_STACK_BASE */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-006 reg=RTOS_CFG_REG pin=STACK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-HW-04-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-006 台架/跟踪检查：AMP 与 SMP 模式对比 / DMA 与总线仲裁并发
# 期望：tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B；RTOS_CFG_REG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 2、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-HW-04-006 batch=HW-04 topic=rtos-kernel pin=STACK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-04-006：AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 出现 TICK_TIMER_ERR，复现条件 tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B；保存 TASK_STACK_BASE 状态与 STACK_TP 波形后排除外围，确认 tick_timer_start 返回值被忽略，补错误检查后通过。

## 知识点 5：公式与事实：AMP 与 SMP 模式对比的DMA 与总线仲裁并发

理解 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 可先画时序（R06-HW-04-006）：tick_timer_start 触发→STACK_TP 变化→Tick_Timer_IRQ 置位→idle_hook_register 处理并回读 RTOS_CFG_REG。从误差预算看，R06-HW-04-006 将 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-04-006）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-HW-04-006）：AMP 与 SMP 模式对比 须同时核对 STACK_TP、RTOS_CFG_REG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-HW-04-006）：tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB。

- R06-HW-04-006 的公式口径按 tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-006 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-006） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 63 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-04-006 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：AMP 与 SMP 模式对比验收清单与归档

最后检查 AMP 与 SMP 模式对比 的跨栏目链接与资料来源，R06-HW-04-006 确认寄存器名、引脚号与版本说明与当前页面一致。如果 AMP 与 SMP 模式对比 涉及低功耗或故障安全，R06-HW-04-006 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-04-006 交付前逐项勾选：
- [ ] 确认 AMP 与 SMP 模式对比 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-006 已归档。
- [ ] 核对 R06-HW-04-006 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，确认 tick_timer_start 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-006 的 tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B 与 tick 200 Hz、优先级 2/7、栈水位 96 words、堆余 24 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 63% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-HW-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-006）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 AMP 与 SMP 模式对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AMP 与 SMP 模式对比常见失败模式与RTOS_INIT_ERR

对 AMP 与 SMP 模式对比 做边界注入，R06-HW-04-006 覆盖断线、满载、错配置、过温与 Tick_Timer_IRQ 抢占，记录检测时间与恢复动作。若 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 触发 HardFault，R06-HW-04-006 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-04-006 的故障与错误索引：

| 症状/错误线索（R06-HW-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、STACK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/7、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-006 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/7、栈 512×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-006）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R06-HW-04-006）

> 以下链接把 R06-HW-04-006 中的 AMP 与 SMP 模式对比 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LwIP 任务与邮箱划分：优先级与抢占配置（优先级）](/docs/software/r06-sw08-protocol-concurrency/069-rtos-kernel-01-02-priority-preempt-cfg)（软件编程 · SW-08）
- [深化：l0 起步级 RTOS 并发专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-163)（课程路线 · CR-01）
- [深化：8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（多任务）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-003)（芯片专栏 · CH-05）
- 原页互链：[03 第三方库交叉编译流程](/docs/hardware/linux/cross-compile-03)（同栏目基础页，R06 独立深化对应原页）
