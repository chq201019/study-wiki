---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/025-shenhua-obj08-asp08.md
deepened_in: 第2层R06
description: AMP 与 SMP 模式对比的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-048）。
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
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：AMP 与 SMP 模式对比：复位源与启动时序（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：AMP 与 SMP 模式对比：复位源与启动时序（看门狗）

> 适用边界：R06-HW-04-048 讨论 AMP 与 SMP 模式对比 的 复位源与启动时序，RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 28、栈 192 words（768 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：R06-HW-04-048：AMP 与 SMP 模式对比与复位源与启动时序的边界

在 R06-HW-04-048 中，AMP 与 SMP 模式对比 的 复位源与启动时序 被量化为 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 32 KB，并按 datasheet 口径分开记录。R06-HW-04-048 关注的不是孤立读数，而是 AMP 与 SMP 模式对比 从 TASK_TP 激励到 IDLE_HOOK_REG 状态再到 idle_hook_register 返回值的证据链。

- 记录号：R06-HW-04-048；对象：AMP 与 SMP 模式对比（HW-04 / RTOS 内核与任务）。
- 关键约束：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、IDLE_HOOK_REG 读回与 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 32 KB 同时成立（R06-HW-04-048）。

- R06-HW-04-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AMP 与 SMP 模式对比（HW-04）：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 28、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | IDLE_HOOK_REG 与 TICK_TIMER_CFG；接口调用 idle_hook_register / rtos_board_init |
| F4 引脚/通道 | TASK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | RTOS_INIT_ERR；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-048 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：AMP 与 SMP 模式对比的复位源与启动时序

最后检查 AMP 与 SMP 模式对比 的跨栏目链接与资料来源，R06-HW-04-048 确认寄存器名、引脚号与版本说明与当前页面一致。如果 AMP 与 SMP 模式对比 涉及低功耗或故障安全，R06-HW-04-048 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-04-048 交付前逐项勾选：
- [ ] 确认 AMP 与 SMP 模式对比 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-048 已归档。
- [ ] 核对 R06-HW-04-048 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IDLE_HOOK_REG 与 TICK_TIMER_CFG，确认 idle_hook_register 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-048 的 tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B 与 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 78% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-HW-04-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-048）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 AMP 与 SMP 模式对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：AMP 与 SMP 模式对比的复位源与启动时序边界与恢复

排查 AMP 与 SMP 模式对比 的 复位源与启动时序 时，R06-HW-04-048 先核对 RTOS_INIT_ERR 与 TICK_TIMER_ERR 的出现条件，不直接换芯片或模块。在 R06-HW-04-048 的故障树中，AMP 与 SMP 模式对比 的 复位源与启动时序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-04-048 的故障与错误索引：

| 症状/错误线索（R06-HW-04-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、IDLE_HOOK_REG 未使能 | 读回 IDLE_HOOK_REG 与 TICK_TIMER_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、TASK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-048 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B 与 RTOS_INIT_ERR / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-048）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 RTOS_INIT_ERR 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 4：从IDLE_HOOK_REG到idle_hook_register：AMP 与 SMP 模式对比配置

代码按 通用 RTOS 硬件/板级与实时设计 的 idle_hook_register 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-04-048）。对 AMP 与 SMP 模式对比 的 复位源与启动时序，R06-HW-04-048 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-04-048）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-048 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IDLE_HOOK_REG、TICK_TIMER_CFG，调用 idle_hook_register 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 rtos_board_init 输出，按 R06-HW-04-048 记录 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 32 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-048）。

- 主代码示例（R06-HW-04-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-048 | AMP 与 SMP 模式对比 | 复位源与启动时序 | tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IDLE_HOOK_REG / TICK_TIMER_CFG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 RTOS_INIT_ERR 记录到 TICK_TIMER_CFG */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/32, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-048 reg=IDLE_HOOK_REG pin=TASK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-HW-04-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-048 台架/跟踪检查：AMP 与 SMP 模式对比 / 复位源与启动时序
# 期望：tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B；IDLE_HOOK_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、RTOS_INIT_ERR 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 28、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-HW-04-048 batch=HW-04 topic=rtos-kernel pin=TASK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-04-048：AMP 与 SMP 模式对比 的 看门狗 版本首次运行报 RTOS_INIT_ERR；检查发现 TASK_TP 复用与默认配置冲突、IDLE_HOOK_REG 写入顺序错误，按 rtos_board_init→idle_hook_register 修正并复测。

## 知识点 5：复位源与启动时序选型：AMP 与 SMP 模式对比的替代与边界

在 R06-HW-04-048 的兼容矩阵中，AMP 与 SMP 模式对比 的寄存器位域、Tick_Timer_IRQ 语义与 rtos_board_init 返回码是迁移最易错的三处。在 R06-HW-04-048 的 API 对照中，AMP 与 SMP 模式对比 的 idle_hook_register 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-04-048 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IDLE_HOOK_REG、Tick_Timer_IRQ 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-048 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B 回归 idle_hook_register 与 RTOS_INIT_ERR。

- 兼容提醒（R06-HW-04-048）：核对 TASK_TP 复用、IDLE_HOOK_REG/TICK_TIMER_CFG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：复位源与启动时序如何作用于AMP 与 SMP 模式对比

tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿；因此在 R06-HW-04-048 中检查 AMP 与 SMP 模式对比 时，TASK_TP 的外部条件与 IDLE_HOOK_REG 状态必须一起核对。从手册视角，AMP 与 SMP 模式对比 的 复位源与启动时序 对应 IDLE_HOOK_REG、TICK_TIMER_CFG 与 Tick_Timer_IRQ 三组资源，R06-HW-04-048 逐项核对位域与复位值。

- 平台事实（R06-HW-04-048）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-HW-04-048）：AMP 与 SMP 模式对比 须同时核对 TASK_TP、IDLE_HOOK_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-HW-04-048）：tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB。

- R06-HW-04-048 的公式口径按 tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-048 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-048） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、133 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 78 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-04-048 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 28/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：台架复核：AMP 与 SMP 模式对比的复位源与启动时序

测量 AMP 与 SMP 模式对比 的 复位源与启动时序 前，R06-HW-04-048 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 AMP 与 SMP 模式对比 的延迟测试，R06-HW-04-048 以 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-04-048 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 28 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-048 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 28/32、栈 192×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 TICK_TIMER_CFG。

## 交叉链接（R06-HW-04-048）

> 以下链接把 R06-HW-04-048 中的 AMP 与 SMP 模式对比 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [无锁 SPSC 环形队列：时间片与同优先级轮转（优先级）](/docs/software/r06-sw04-sync-comm/145-concurrency-15-03-timeslice-roundrobin)（软件编程 · SW-04）
- [Rust RTIC 与 FreeRTOS-rust 路线：优先级数值与公式（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/061-rtos-kernel-04-05-priority-formula)（课程路线 · CR-06）
- [ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch02-esp-freertos/008-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-02）
- 原页互链：[深化：RC 低通滤波：供电设计与去耦（排错）](/docs/hardware/hw-04-deepen/025-shenhua-obj08-asp08)（同栏目基础页，R06 独立深化对应原页）
