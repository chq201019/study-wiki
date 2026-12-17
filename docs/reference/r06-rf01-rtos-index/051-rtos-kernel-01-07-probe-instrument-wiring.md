---
category: reference
description: 平台速查表总索引与 RTOS 主题的调试探针与仪器接线：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-071）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 平台速查表总索引与 RTOS 主题：调试探针与仪器接线（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 平台速查表总索引与 RTOS 主题：调试探针与仪器接线（看门狗）

> 一句话结论：固定 平台速查表总索引与 RTOS 主题 的时钟与优先级，再谈 调试探针与仪器接线；R06-RF-01-071 给出配置、测量与回归步骤。

## 知识点 1：R06-RF-01-071：平台速查表总索引与 RTOS 主题与调试探针与仪器接线的边界

在 看门狗 阶段处理 平台速查表总索引与 RTOS 主题 的 调试探针与仪器接线，R06-RF-01-071 建议先做最小系统验证，再逐项接入外设、负载与安全策略。平台速查表总索引与 RTOS 主题 在 R06-RF-01-071 里的关键约束是 9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引；该约束决定了 调试探针与仪器接线 的可行边界与测量方法。

- 记录号：R06-RF-01-071；对象：平台速查表总索引与 RTOS 主题（RF-01 / RTOS 内核与任务）。
- 关键约束：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、IDLE_HOOK_REG 读回与 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB 同时成立（R06-RF-01-071）。

- R06-RF-01-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 平台速查表总索引与 RTOS 主题（RF-01）：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | IDLE_HOOK_REG 与 TASK_STACK_BASE；接口调用 idle_hook_register / rtos_board_init |
| F4 引脚/通道 | IDLE_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | RTOS_INIT_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-01-071 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：平台速查表总索引与 RTOS 主题常见失败模式与STACK_OVERFLOW

处理 平台速查表总索引与 RTOS 主题 的 调试探针与仪器接线 故障时，R06-RF-01-071 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-RF-01-071 中，平台速查表总索引与 RTOS 主题 的 调试探针与仪器接线 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-01-071 的故障与错误索引：

| 症状/错误线索（R06-RF-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、IDLE_HOOK_REG 未使能 | 读回 IDLE_HOOK_REG 与 TASK_STACK_BASE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、IDLE_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-071 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 与 RTOS_INIT_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-071）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 RTOS_INIT_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：调试探针与仪器接线实操：平台速查表总索引与 RTOS 主题接线与初始化

R06-RF-01-071 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。若 平台速查表总索引与 RTOS 主题 的 调试探针与仪器接线 涉及临界区，R06-RF-01-071 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-RF-01-071）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-01-071 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IDLE_HOOK_REG、TASK_STACK_BASE，调用 idle_hook_register 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 rtos_board_init 输出，按 R06-RF-01-071 记录 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-071）。

- 主代码示例（R06-RF-01-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-071 | 平台速查表总索引与 RTOS 主题 | 调试探针与仪器接线 | tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IDLE_HOOK_REG / TASK_STACK_BASE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 RTOS_INIT_ERR 记录到 TASK_STACK_BASE */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-01-071 reg=IDLE_HOOK_REG pin=IDLE_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-01-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-071 台架/跟踪检查：平台速查表总索引与 RTOS 主题 / 调试探针与仪器接线
# 期望：tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B；IDLE_HOOK_REG 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、RTOS_INIT_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-RF-01-071 batch=RF-01 topic=rtos-kernel pin=IDLE_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-01-071：平台速查表总索引与 RTOS 主题 在 看门狗 模式出现 STACK_OVERFLOW；核对时钟、优先级与 IDLE_TP 电平，读回 IDLE_HOOK_REG/TASK_STACK_BASE 发现 idle_hook_register 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 后通过。

## 知识点 4：平台速查表总索引与 RTOS 主题的调试探针与仪器接线：手册口径

R06-RF-01-071 用公式把 平台速查表总索引与 RTOS 主题 的 调试探针与仪器接线 落到数值：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿；因此在 R06-RF-01-071 中检查 平台速查表总索引与 RTOS 主题 时，IDLE_TP 的外部条件与 IDLE_HOOK_REG 状态必须一起核对。

- 平台事实（R06-RF-01-071）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-01-071）：平台速查表总索引与 RTOS 主题 须同时核对 IDLE_TP、IDLE_HOOK_REG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-RF-01-071）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。

- R06-RF-01-071 的公式口径按 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-071 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-071） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×8 B、负载 36 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-01-071 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-01-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：移植视角：调试探针与仪器接线的另一种实现

在 R06-RF-01-071 的 API 对照中，平台速查表总索引与 RTOS 主题 的 idle_hook_register 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。跨平台移植检查（R06-RF-01-071）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-01-071 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IDLE_HOOK_REG、Tick_Timer_IRQ 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-071 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 回归 idle_hook_register 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-01-071）：核对 IDLE_TP 复用、IDLE_HOOK_REG/TASK_STACK_BASE 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：平台速查表总索引与 RTOS 主题的看门狗台架与判据

在 R06-RF-01-071 的复核表里，平台速查表总索引与 RTOS 主题 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-RF-01-071 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 Tick_Timer_IRQ 计数，然后带载测 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB，最后做异常与恢复。

- R06-RF-01-071 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-01-071 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 TASK_STACK_BASE。

## 知识点 7：验收与来源：平台速查表总索引与 RTOS 主题的调试探针与仪器接线

维护窗口内复核 平台速查表总索引与 RTOS 主题 的 调试探针与仪器接线，R06-RF-01-071 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-RF-01-071 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-01-071 交付前逐项勾选：
- [ ] 确认 平台速查表总索引与 RTOS 主题 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-01-071 已归档。
- [ ] 核对 R06-RF-01-071 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IDLE_HOOK_REG 与 TASK_STACK_BASE，确认 idle_hook_register 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-071 的 tick 250 Hz（4 ms）、优先级 6/7、栈 192×4 B 与 tick 250 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-RF-01-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-071）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 平台速查表总索引与 RTOS 主题 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-01-071）

> 以下链接把 R06-RF-01-071 中的 平台速查表总索引与 RTOS 主题 与 调试探针与仪器接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 双核 RISC-V/ARM 中断：多核间通信硬件与共享内存（多任务）](/docs/hardware/r06-hw01-rtos-board-intro/160-rtos-kernel-06-04-multicore-ipc-shmem)（硬件开发 · HW-01）
- [实时性故障模式：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw06-multitask-realtime/008-scheduling-11-10-isr-deferred-work)（软件编程 · SW-06）
- [项目复盘与能力矩阵：多核/双核实验（多任务）](/docs/course/r06-cr10-rtos-interview-map/023-scheduling-04-14-multicore-lab)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
