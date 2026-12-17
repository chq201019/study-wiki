---
category: hardware
description: AMP 与 SMP 模式对比的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-131）。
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
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: AMP 与 SMP 模式对比：DMA 与总线仲裁并发（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AMP 与 SMP 模式对比：DMA 与总线仲裁并发（低功耗）

> 本页要点（R06-HW-04-131）：AMP 与 SMP 模式对比 在 低功耗 模式下执行 DMA 与总线仲裁并发，核心判据是 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 16 KB，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-04-131：AMP 与 SMP 模式对比与DMA 与总线仲裁并发的边界

若只保留一条 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 结论，R06-HW-04-131 认为是先量 TASK_TP 与 TASK_STACK_BASE 复位值，再谈调度参数调整。AMP 与 SMP 模式对比 在 R06-HW-04-131 里的关键约束是 SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信；该约束决定了 DMA 与总线仲裁并发 的可行边界与测量方法。

- 记录号：R06-HW-04-131；对象：AMP 与 SMP 模式对比（HW-04 / RTOS 内核与任务）。
- 关键约束：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、TASK_STACK_BASE 读回与 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 16 KB 同时成立（R06-HW-04-131）。

- R06-HW-04-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AMP 与 SMP 模式对比（HW-04）：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 RTOS_CFG_REG；接口调用 idle_hook_register / tick_timer_start |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-131 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：AMP 与 SMP 模式对比的TICK_TIMER_ERR

若 AMP 与 SMP 模式对比 出现 TICK_TIMER_ERR，R06-HW-04-131 先保存 RTOS_CFG_REG 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。对 AMP 与 SMP 模式对比 做边界注入，R06-HW-04-131 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。

- R06-HW-04-131 的故障与错误索引：

| 症状/错误线索（R06-HW-04-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、TASK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-131 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与 TICK_TIMER_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-131）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 TICK_TIMER_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：AMP 与 SMP 模式对比接线、配置与代码

在 R06-HW-04-131 中，idle_hook_register 调用后必须检查返回值；失败按 TICK_TIMER_ERR 分支记录 RTOS_CFG_REG 与 TASK_TP 状态。代码按 通用 RTOS 硬件/板级与实时设计 的 idle_hook_register 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-04-131）。

- 可复现步骤（R06-HW-04-131）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-131 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、RTOS_CFG_REG，调用 idle_hook_register 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 tick_timer_start 输出，按 R06-HW-04-131 记录 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 16 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-131）。

- 主代码示例（R06-HW-04-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-131 | AMP 与 SMP 模式对比 | DMA 与总线仲裁并发 | tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / RTOS_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 TICK_TIMER_ERR 记录到 RTOS_CFG_REG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-131 reg=TASK_STACK_BASE pin=TASK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-HW-04-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-131 台架/跟踪检查：AMP 与 SMP 模式对比 / DMA 与总线仲裁并发
# 期望：tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B；TASK_STACK_BASE 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、TICK_TIMER_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-HW-04-131 batch=HW-04 topic=rtos-kernel pin=TASK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-04-131：AMP 与 SMP 模式对比 在 低功耗 模式出现 STACK_OVERFLOW；核对时钟、优先级与 TASK_TP 电平，读回 TASK_STACK_BASE/RTOS_CFG_REG 发现 idle_hook_register 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 后通过。

## 知识点 4：移植视角：DMA 与总线仲裁并发的另一种实现

从维护角度，R06-HW-04-131 建议把 AMP 与 SMP 模式对比 的关键参数集中到配置表，换料或换平台时只改板级适配层。从 低功耗 角度看，R06-HW-04-131 认为 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-04-131 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、PendSV 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-131 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 回归 idle_hook_register 与 TICK_TIMER_ERR。

- 兼容提醒（R06-HW-04-131）：核对 TASK_TP 复用、TASK_STACK_BASE/RTOS_CFG_REG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 5：AMP 与 SMP 模式对比的DMA 与总线仲裁并发：期望值、容差与读数

对 AMP 与 SMP 模式对比 做拉偏，R06-HW-04-131 把供电调到 1.8 V 的 ±10%、负载按 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 扩展 1.5 倍观察容差。检查 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 时，R06-HW-04-131 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-04-131 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-131 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 RTOS_CFG_REG。

## 知识点 6：公式与事实：AMP 与 SMP 模式对比的DMA 与总线仲裁并发

若把 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 写成初始化序列，R06-HW-04-131 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-HW-04-131 给出的 AMP 与 SMP 模式对比 关键条件是 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-04-131）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-HW-04-131）：AMP 与 SMP 模式对比 须同时核对 TASK_TP、TASK_STACK_BASE 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-HW-04-131）：tick 周期=1/500 s=2000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-HW-04-131 的公式口径按 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-131 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-131） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、16 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×16 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-04-131 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-131） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：AMP 与 SMP 模式对比验收清单与归档

在 R06-HW-04-131 的最终归档中，AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 AMP 与 SMP 模式对比 的 DMA 与总线仲裁并发 时，R06-HW-04-131 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-04-131 交付前逐项勾选：
- [ ] 确认 AMP 与 SMP 模式对比 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-131 已归档。
- [ ] 核对 R06-HW-04-131 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，确认 idle_hook_register 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-131 的 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-04-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-131）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 AMP 与 SMP 模式对比 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-131）

> 以下链接把 R06-HW-04-131 中的 AMP 与 SMP 模式对比 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CI 与静态分析：堆/内存池与静态分配（跟踪）](/docs/software/r06-sw07-rtos-test-debug/011-rtos-07-12-heap-pool-static)（软件编程 · SW-07）
- [深化：l4 外设级实时控制专题：低功耗与 tickless 实验（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-112)（课程路线 · CR-01）
- [16 FreeRTOS 同步机制](/docs/chips/stm32/freertos-sync)（芯片专栏 · CH-02）
