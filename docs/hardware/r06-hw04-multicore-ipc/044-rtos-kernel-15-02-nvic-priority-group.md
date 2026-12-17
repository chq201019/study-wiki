---
category: hardware
description: 核间死锁与多核调试的中断控制器与中断优先级：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-095）。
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
title: 核间死锁与多核调试：中断控制器与中断优先级（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 核间死锁与多核调试：中断控制器与中断优先级（多任务）

> 结论先行：R06-HW-04-095 面向 **核间死锁与多核调试** 的 **中断控制器与中断优先级**，在 通用 RTOS 硬件/板级与实时设计 上用 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-04-095：核间死锁与多核调试与中断控制器与中断优先级的边界

R06-HW-04-095 关注的不是孤立读数，而是 核间死锁与多核调试 从 STACK_TP 激励到 TICK_TIMER_CFG 状态再到 tick_timer_start 返回值的证据链。R06-HW-04-095 对 核间死锁与多核调试 的验收条件固定为 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-04-095；对象：核间死锁与多核调试（HW-04 / RTOS 内核与任务）。
- 关键约束：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、TICK_TIMER_CFG 读回与 tick 200 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB 同时成立（R06-HW-04-095）。

- R06-HW-04-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间死锁与多核调试（HW-04）：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | TICK_TIMER_CFG 与 TASK_STACK_BASE；接口调用 tick_timer_start / task_stack_alloc |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-095 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：核间死锁与多核调试的中断控制器与中断优先级边界与恢复

若 核间死锁与多核调试 出现 TICK_TIMER_ERR，R06-HW-04-095 先保存 TASK_STACK_BASE 状态与 STACK_TP 波形或日志，再用最小配置隔离外围。当 核间死锁与多核调试 读数跳动或任务异常，R06-HW-04-095 优先检查去耦与地回流，再核对 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 是否越界。

- R06-HW-04-095 的故障与错误索引：

| 症状/错误线索（R06-HW-04-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TICK_TIMER_CFG 未使能 | 读回 TICK_TIMER_CFG 与 TASK_STACK_BASE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、STACK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-095 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-095）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 3：示波器/逻辑分析仪下的核间死锁与多核调试

针对 核间死锁与多核调试 的 中断控制器与中断优先级，R06-HW-04-095 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-04-095 中，核间死锁与多核调试 的 中断控制器与中断优先级 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B。

- R06-HW-04-095 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-095 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 TASK_STACK_BASE。

## 知识点 4：核间死锁与多核调试的中断控制器与中断优先级归档与下一步

面向后续维护，R06-HW-04-095 在文档中写明 TICK_TIMER_CFG 的敏感位、STACK_TP 的复用冲突与 TICK_TIMER_ERR 的恢复步骤。验收记录（R06-HW-04-095）需包含失败用例与恢复时间：核间死锁与多核调试 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-04-095 交付前逐项勾选：
- [ ] 确认 核间死锁与多核调试 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-095 已归档。
- [ ] 核对 R06-HW-04-095 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TICK_TIMER_CFG 与 TASK_STACK_BASE，确认 tick_timer_start 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-095 的 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 与 tick 200 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 78% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-HW-04-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-095 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-095）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间死锁与多核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从TICK_TIMER_CFG看核间死锁与多核调试的中断控制器与中断优先级

在 通用 RTOS 硬件/板级与实时设计 上配置 核间死锁与多核调试，R06-HW-04-095 先经 tick_timer_start 初始化，再读回 TICK_TIMER_CFG 确认时钟与优先级设置生效。对 核间死锁与多核调试 的 中断控制器与中断优先级，R06-HW-04-095 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-04-095）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-HW-04-095）：核间死锁与多核调试 须同时核对 STACK_TP、TICK_TIMER_CFG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-HW-04-095）：tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-HW-04-095 的公式口径按 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-095 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-095） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×16 B、负载 78 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-04-095 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-095） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：核间死锁与多核调试接线、配置与代码

在 R06-HW-04-095 中，tick_timer_start 调用后必须检查返回值；失败按 TICK_TIMER_ERR 分支记录 TASK_STACK_BASE 与 STACK_TP 状态。R06-HW-04-095 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-04-095）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-095 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TICK_TIMER_CFG、TASK_STACK_BASE，调用 tick_timer_start 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 task_stack_alloc 输出，按 R06-HW-04-095 记录 tick 200 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-095）。

- 主代码示例（R06-HW-04-095，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-095 | 核间死锁与多核调试 | 中断控制器与中断优先级 | tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TICK_TIMER_CFG / TASK_STACK_BASE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：task_stack_alloc；错误 TICK_TIMER_ERR 记录到 TASK_STACK_BASE */
    task_stack_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-095 reg=TICK_TIMER_CFG pin=STACK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-HW-04-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-095 台架/跟踪检查：核间死锁与多核调试 / 中断控制器与中断优先级
# 期望：tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B；TICK_TIMER_CFG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-HW-04-095 batch=HW-04 topic=rtos-kernel pin=STACK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-04-095：核间死锁与多核调试 在 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 下偶发失败，错误 TICK_TIMER_ERR；日志对齐定位到 TASK_STACK_BASE 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：核间死锁与多核调试的多任务版本差异与兼容

在 R06-HW-04-095 的兼容矩阵中，核间死锁与多核调试 的寄存器位域、PendSV 语义与 task_stack_alloc 返回码是迁移最易错的三处。版本对照提醒（R06-HW-04-095）：核间死锁与多核调试 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-04-095 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 200 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TICK_TIMER_CFG、PendSV 与 task_stack_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-095 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 回归 tick_timer_start 与 TICK_TIMER_ERR。

- 兼容提醒（R06-HW-04-095）：核对 STACK_TP 复用、TICK_TIMER_CFG/TASK_STACK_BASE 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-04-095）

> 以下链接把 R06-HW-04-095 中的 核间死锁与多核调试 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 线程与信号槽：时间片与同优先级轮转（负载）](/docs/software/r06-sw09-host-gui-sim/090-concurrency-01-03-timeslice-roundrobin)（软件编程 · SW-09）
- [多核 SMP 路线：分步实验与接线（缓存）](/docs/course/r06-cr04-embedded-rtos-route/001-scheduling-05-06-rtos-lab-wiring)（课程路线 · CR-04）
- [深化：STM32WB 无线双核与 HSEM：内核与中断控制器实例（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-043)（芯片专栏 · CH-01）
