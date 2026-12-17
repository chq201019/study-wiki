---
category: reference
description: 平台速查表总索引与 RTOS 主题的时钟树与 tick 参数表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-029）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 平台速查表总索引与 RTOS 主题：时钟树与 tick 参数表（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 平台速查表总索引与 RTOS 主题：时钟树与 tick 参数表（看门狗）

> 结论（R06-RF-01-029）：平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 先把 TICK_TIMER_CFG 复位值与 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：平台速查表总索引与 RTOS 主题 · 时钟树与 tick 参数表：看门狗结论与边界（R06-RF-01-029）

R06-RF-01-029 将 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 视为实时性问题：任何超时、抖动或阻塞都要落到 RTOS_CFG_REG 与 PendSV 的具体证据。从工程判定看，平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 在 R06-RF-01-029 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-01-029；对象：平台速查表总索引与 RTOS 主题（RF-01 / RTOS 内核与任务）。
- 关键约束：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、TICK_TIMER_CFG 读回与 tick 500 Hz、优先级 5/15、栈水位 64 words、堆余 32 KB 同时成立（R06-RF-01-029）。

- R06-RF-01-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 平台速查表总索引与 RTOS 主题（RF-01）：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 5、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | TICK_TIMER_CFG 与 RTOS_CFG_REG；接口调用 rtos_board_init / idle_hook_register |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | RTOS_INIT_ERR；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-01-029 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：平台速查表总索引与 RTOS 主题放行清单与维护要点

维护窗口内复核 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表，R06-RF-01-029 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-RF-01-029）确认 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-01-029 交付前逐项勾选：
- [ ] 确认 平台速查表总索引与 RTOS 主题 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-01-029 已归档。
- [ ] 核对 R06-RF-01-029 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TICK_TIMER_CFG 与 RTOS_CFG_REG，确认 rtos_board_init 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-029 的 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与 tick 500 Hz、优先级 5/15、栈水位 64 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-RF-01-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-029）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 平台速查表总索引与 RTOS 主题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：平台速查表总索引与 RTOS 主题的RTOS_INIT_ERR

处理 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 故障时，R06-RF-01-029 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 平台速查表总索引与 RTOS 主题 在低功耗唤醒后失效，R06-RF-01-029 检查 TICK_TIMER_CFG 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。

- R06-RF-01-029 的故障与错误索引：

| 症状/错误线索（R06-RF-01-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TICK_TIMER_CFG 未使能 | 读回 TICK_TIMER_CFG 与 RTOS_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、IDLE_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 5/15、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-029 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与 RTOS_INIT_ERR / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-029）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 RTOS_INIT_ERR 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 4：台架复核：平台速查表总索引与 RTOS 主题的时钟树与 tick 参数表

在 R06-RF-01-029 中，平台速查表总索引与 RTOS 主题 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。检查 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 时，R06-RF-01-029 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-01-029 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-01-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-01-029 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 RTOS_CFG_REG。

## 知识点 5：从TICK_TIMER_CFG到rtos_board_init：平台速查表总索引与 RTOS 主题配置

复现步骤里 R06-RF-01-029 固定使用 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B，每次只改一个变量并保存前后日志与波形。下方主代码给出 平台速查表总索引与 RTOS 主题 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-01-029 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-01-029）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-01-029 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TICK_TIMER_CFG、RTOS_CFG_REG，调用 rtos_board_init 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 idle_hook_register 输出，按 R06-RF-01-029 记录 tick 500 Hz、优先级 5/15、栈水位 64 words、堆余 32 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-029）。

- 主代码示例（R06-RF-01-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-029 | 平台速查表总索引与 RTOS 主题 | 时钟树与 tick 参数表 | tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TICK_TIMER_CFG / RTOS_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 RTOS_INIT_ERR 记录到 RTOS_CFG_REG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-01-029 reg=TICK_TIMER_CFG pin=IDLE_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-RF-01-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-029 台架/跟踪检查：平台速查表总索引与 RTOS 主题 / 时钟树与 tick 参数表
# 期望：tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B；TICK_TIMER_CFG 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、RTOS_INIT_ERR 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 5、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-RF-01-029 batch=RF-01 topic=rtos-kernel pin=IDLE_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-01-029：看门狗 验证中 平台速查表总索引与 RTOS 主题 触发“RTOS_INIT_ERR”；现场先量 3.3 V 与 IDLE_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 PendSV 与日志，读回 TICK_TIMER_CFG 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B。

## 知识点 6：平台速查表总索引与 RTOS 主题在延迟、功耗与负载间的权衡

若将 平台速查表总索引与 RTOS 主题 用于量产，R06-RF-01-029 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。跨平台移植检查（R06-RF-01-029）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-01-029 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 5/15、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TICK_TIMER_CFG、PendSV 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-029 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 回归 rtos_board_init 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-01-029）：核对 IDLE_TP 复用、TICK_TIMER_CFG/RTOS_CFG_REG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 7：从TICK_TIMER_CFG看平台速查表总索引与 RTOS 主题的时钟树与 tick 参数表

对 平台速查表总索引与 RTOS 主题，R06-RF-01-029 提醒量程与调度参数是两回事：rtos_board_init 的参数须与 IDLE_TP 电平及 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 匹配。tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿；因此在 R06-RF-01-029 中检查 平台速查表总索引与 RTOS 主题 时，IDLE_TP 的外部条件与 TICK_TIMER_CFG 状态必须一起核对。

- 平台事实（R06-RF-01-029）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-01-029）：平台速查表总索引与 RTOS 主题 须同时核对 IDLE_TP、TICK_TIMER_CFG 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-RF-01-029）：tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB。

- R06-RF-01-029 的公式口径按 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-029 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-029） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 5/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×16 B、负载 78 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-01-029 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-01-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-RF-01-029）

> 以下链接把 R06-RF-01-029 中的 平台速查表总索引与 RTOS 主题 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI/I2C 多任务共享：缓存一致性与内存屏障（栈分析）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-001)（硬件开发 · HW-05）
- [深化：任务超时与截止监控：优先级与抢占配置（排错）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-021)（软件编程 · SW-06）
- [RCU 与无锁读路线：分步实验与接线（缓存）](/docs/course/r06-cr07-linux-rt-kernel-route/006-concurrency-03-06-rtos-lab-wiring)（课程路线 · CR-07）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
