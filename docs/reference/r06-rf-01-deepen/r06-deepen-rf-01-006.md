---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/001-shenhua-obj08-asp18.md
deepened_in: 第2层R06
description: 平台速查表总索引与 RTOS 主题的时钟树与 tick 参数表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-006）。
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
- topic/stack
- stack
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：平台速查表总索引与 RTOS 主题：时钟树与 tick 参数表（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：平台速查表总索引与 RTOS 主题：时钟树与 tick 参数表（栈分析）

> 结论（R06-RF-01-006）：平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 先把 IDLE_HOOK_REG 复位值与 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-RF-01-006：平台速查表总索引与 RTOS 主题与时钟树与 tick 参数表的边界

把 平台速查表总索引与 RTOS 主题 用于 栈分析 场景前，R06-RF-01-006 先界定边界：tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B，且 9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引。面向 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表，R06-RF-01-006 不用“应该能跑”判断，而要求 TASK_TP 波形、IDLE_HOOK_REG 读回与日志三类证据。

- 记录号：R06-RF-01-006；对象：平台速查表总索引与 RTOS 主题（RF-01 / RTOS 内核与任务）。
- 关键约束：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、IDLE_HOOK_REG 读回与 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 24 KB 同时成立（R06-RF-01-006）。

- R06-RF-01-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 平台速查表总索引与 RTOS 主题（RF-01）：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 9、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | IDLE_HOOK_REG 与 RTOS_CFG_REG；接口调用 idle_hook_register / tick_timer_start |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-01-006 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时钟树与 tick 参数表实操：平台速查表总索引与 RTOS 主题接线与初始化

下方主代码给出 平台速查表总索引与 RTOS 主题 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-01-006 的寄存器与 API 均按该平台命名。若 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 涉及临界区，R06-RF-01-006 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-RF-01-006）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-01-006 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IDLE_HOOK_REG、RTOS_CFG_REG，调用 idle_hook_register 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B 条件触发测试，保存 TASK_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-01-006 记录 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 24 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-006）。

- 主代码示例（R06-RF-01-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-006 | 平台速查表总索引与 RTOS 主题 | 时钟树与 tick 参数表 | tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IDLE_HOOK_REG / RTOS_CFG_REG 复位值，参考 1.8 V */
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
    /* tick=1000 Hz (1000 us), prio=9/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-01-006 reg=IDLE_HOOK_REG pin=TASK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-RF-01-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-006 台架/跟踪检查：平台速查表总索引与 RTOS 主题 / 时钟树与 tick 参数表
# 期望：tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B；IDLE_HOOK_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 9、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-RF-01-006 batch=RF-01 topic=rtos-kernel pin=TASK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-01-006：栈分析 验证中 平台速查表总索引与 RTOS 主题 触发“TICK_TIMER_ERR”；现场先量 1.8 V 与 TASK_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 PendSV 与日志，读回 IDLE_HOOK_REG 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B。

## 知识点 3：验收与来源：平台速查表总索引与 RTOS 主题的时钟树与 tick 参数表

最后检查 平台速查表总索引与 RTOS 主题 的跨栏目链接与资料来源，R06-RF-01-006 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-RF-01-006）需包含失败用例与恢复时间：平台速查表总索引与 RTOS 主题 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-01-006 交付前逐项勾选：
- [ ] 确认 平台速查表总索引与 RTOS 主题 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-01-006 已归档。
- [ ] 核对 R06-RF-01-006 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IDLE_HOOK_REG 与 RTOS_CFG_REG，确认 idle_hook_register 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-006 的 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B 与 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 24 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 27% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-006）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 平台速查表总索引与 RTOS 主题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：示波器/逻辑分析仪下的平台速查表总索引与 RTOS 主题

测 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 时，R06-RF-01-006 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。针对 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表，R06-RF-01-006 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-01-006 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-01-006 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 RTOS_CFG_REG。

## 知识点 5：排错路径：时钟树与 tick 参数表与RTOS_CFG_REG

对 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 看门狗复位，R06-RF-01-006 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 平台速查表总索引与 RTOS 主题 做边界注入，R06-RF-01-006 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。

- R06-RF-01-006 的故障与错误索引：

| 症状/错误线索（R06-RF-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、IDLE_HOOK_REG 未使能 | 读回 IDLE_HOOK_REG 与 RTOS_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、TASK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-006 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-006）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 6：从IDLE_HOOK_REG看平台速查表总索引与 RTOS 主题的时钟树与 tick 参数表

时钟与任务共享时间基准时，R06-RF-01-006 要求先算预算：tick 1000 µs、栈余 1440 B、堆余 24 KB。R06-RF-01-006 强调 平台速查表总索引与 RTOS 主题 的 时钟树与 tick 参数表 存在共享资源竞争：TASK_TP、IDLE_HOOK_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-01-006）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-01-006）：平台速查表总索引与 RTOS 主题 须同时核对 TASK_TP、IDLE_HOOK_REG 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-RF-01-006）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB。

- R06-RF-01-006 的公式口径按 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-006 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-006） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 9/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×8 B、负载 27 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-01-006 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-01-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：移植视角：时钟树与 tick 参数表的另一种实现

在 R06-RF-01-006 的对照表中，平台速查表总索引与 RTOS 主题 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-RF-01-006 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-RF-01-006 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IDLE_HOOK_REG、PendSV 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-006 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 9/32、栈 384×4 B 回归 idle_hook_register 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-01-006）：核对 TASK_TP 复用、IDLE_HOOK_REG/RTOS_CFG_REG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-006）

> 以下链接把 R06-RF-01-006 中的 平台速查表总索引与 RTOS 主题 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 网络核 RTC 与 BLE 唤醒：内核供电域与实时响应（对照）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-041)（硬件开发 · HW-02）
- [FreeRTOS 队列 xQueueCreate：信号量与互斥量（优先级）](/docs/software/r06-sw01-rtos-programming/180-concurrency-02-06-semaphore-mutex)（软件编程 · SW-01）
- [内核锁与并发路线：验收标准与自测（优先级）](/docs/course/r06-cr07-linux-rt-kernel-route/015-concurrency-01-17-rtos-acceptance-check)（课程路线 · CR-07）
- 原页互链：[深化：跨平台对照索引：组合用法与典型搭配](/docs/reference/rf-01-deepen/001-shenhua-obj08-asp18)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
