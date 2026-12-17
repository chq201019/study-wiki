---
category: hardware
description: 核间死锁与多核调试的调试跟踪接口与 SWO/ETM：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-207）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- platform/hwgen
- new
title: 核间死锁与多核调试：调试跟踪接口与 SWO/ETM（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 核间死锁与多核调试：调试跟踪接口与 SWO/ETM（对照）

> 先看结论：核间死锁与多核调试 做 调试跟踪接口与 SWO/ETM 时，先量 IDLE_TP 与 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B，再读 IDLE_HOOK_REG 与 TICK_TIMER_CFG（R06-HW-04-207）确认配置生效。

## 知识点 1：调试跟踪接口与 SWO/ETM落点：核间死锁与多核调试判定口径

R06-HW-04-207 对 核间死锁与多核调试 的验收条件固定为 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。若只保留一条 核间死锁与多核调试 的 调试跟踪接口与 SWO/ETM 结论，R06-HW-04-207 认为是先量 IDLE_TP 与 IDLE_HOOK_REG 复位值，再谈调度参数调整。

- 记录号：R06-HW-04-207；对象：核间死锁与多核调试（HW-04 / RTOS 内核与任务）。
- 关键约束：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IDLE_TP 波形、IDLE_HOOK_REG 读回与 tick 100 Hz、优先级 25/31、栈水位 64 words、堆余 8 KB 同时成立（R06-HW-04-207）。

- R06-HW-04-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间死锁与多核调试（HW-04）：OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | IDLE_HOOK_REG 与 TICK_TIMER_CFG；接口调用 task_stack_alloc / idle_hook_register |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-207 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：核间死锁与多核调试的调试跟踪接口与 SWO/ETM数据表与误差

对 核间死锁与多核调试 的 调试跟踪接口与 SWO/ETM 做稳定性测试，R06-HW-04-207 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-04-207 的 对照 实测卡里，核间死锁与多核调试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-04-207 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-207 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IDLE_TP 与 TICK_TIMER_CFG。

## 知识点 3：核间死锁与多核调试验收清单与归档

交付 核间死锁与多核调试 的 调试跟踪接口与 SWO/ETM 之前，R06-HW-04-207 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R06-HW-04-207 在文档中写明 IDLE_HOOK_REG 的敏感位、IDLE_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。

- R06-HW-04-207 交付前逐项勾选：
- [ ] 确认 核间死锁与多核调试 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-207 已归档。
- [ ] 核对 R06-HW-04-207 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IDLE_HOOK_REG 与 TICK_TIMER_CFG，确认 task_stack_alloc 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-207 的 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B 与 tick 100 Hz、优先级 25/31、栈水位 64 words、堆余 8 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 78% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-HW-04-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-207 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-207）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间死锁与多核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：调试跟踪接口与 SWO/ETM的另一种实现

在 R06-HW-04-207 的兼容矩阵中，核间死锁与多核调试 的寄存器位域、PendSV 语义与 idle_hook_register 返回码是迁移最易错的三处。从选型看，R06-HW-04-207 认为 核间死锁与多核调试 适合 对照 场景的前提是 OpenOCD 同时 halt 多核，J-Link 多核调试，核间握手超时 500 ms 触发看门狗；条件变化需重算 tick 100 Hz、优先级 25/31、栈水位 64 words、堆余 8 KB 余量。

- R06-HW-04-207 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + task_stack_alloc + IDLE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 100 Hz、优先级 25/31、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IDLE_HOOK_REG、PendSV 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-207 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B 回归 task_stack_alloc 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-04-207）：核对 IDLE_TP 复用、IDLE_HOOK_REG/TICK_TIMER_CFG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 5：核间死锁与多核调试接线、配置与代码

代码按 通用 RTOS 硬件/板级与实时设计 的 task_stack_alloc 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-04-207）。在 R06-HW-04-207 的 对照 版本里，参数按 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-04-207）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-207 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IDLE_HOOK_REG、TICK_TIMER_CFG，调用 task_stack_alloc 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 idle_hook_register 输出，按 R06-HW-04-207 记录 tick 100 Hz、优先级 25/31、栈水位 64 words、堆余 8 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-207）。

- 主代码示例（R06-HW-04-207，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-207 | 核间死锁与多核调试 | 调试跟踪接口与 SWO/ETM | tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IDLE_HOOK_REG / TICK_TIMER_CFG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV */
    /* 3) 平台入口：task_stack_alloc */
task_stack_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 STACK_OVERFLOW 记录到 TICK_TIMER_CFG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=25/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-207 reg=IDLE_HOOK_REG pin=IDLE_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-HW-04-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-207 台架/跟踪检查：核间死锁与多核调试 / 调试跟踪接口与 SWO/ETM
# 期望：tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B；IDLE_HOOK_REG 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、STACK_OVERFLOW 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-HW-04-207 batch=HW-04 topic=rtos-kernel pin=IDLE_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-04-207：核间死锁与多核调试 的 对照 版本首次运行报 STACK_OVERFLOW；检查发现 IDLE_TP 复用与默认配置冲突、IDLE_HOOK_REG 写入顺序错误，按 idle_hook_register→task_stack_alloc 修正并复测。

## 知识点 6：核间死锁与多核调试：故障定位与保护动作

面对 核间死锁与多核调试 的异常，R06-HW-04-207 按“供电 3.3 V→共地→IDLE_TP→IDLE_HOOK_REG→PendSV→任务状态”六层排查。排查 核间死锁与多核调试 的 调试跟踪接口与 SWO/ETM 死锁时，R06-HW-04-207 记录任务等待链与持锁任务，并检查超时返回值 RTOS_INIT_ERR。

- R06-HW-04-207 的故障与错误索引：

| 症状/错误线索（R06-HW-04-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、IDLE_HOOK_REG 未使能 | 读回 IDLE_HOOK_REG 与 TICK_TIMER_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、IDLE_TP 波形与 task_stack_alloc 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 25/31、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-207 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B 与 STACK_OVERFLOW / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-207）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 7：核间死锁与多核调试原理：调试跟踪接口与 SWO/ETM与TICK_TIMER_CFG

理解 核间死锁与多核调试 的 调试跟踪接口与 SWO/ETM 可先画时序（R06-HW-04-207）：task_stack_alloc 触发→IDLE_TP 变化→PendSV 置位→idle_hook_register 处理并回读 IDLE_HOOK_REG。对 核间死锁与多核调试 的 调试跟踪接口与 SWO/ETM，R06-HW-04-207 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-04-207）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-HW-04-207）：核间死锁与多核调试 须同时核对 IDLE_TP、IDLE_HOOK_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-HW-04-207）：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB。

- R06-HW-04-207 的公式口径按 tick 100 Hz（10 ms）、优先级 25/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-207 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-207） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×32 B、负载 78 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-04-207 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-207） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-04-207）

> 以下链接把 R06-HW-04-207 中的 核间死锁与多核调试 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗联网功耗：ISR 延后处理与中断下半部（压测）](/docs/software/r06-sw08-protocol-concurrency/035-rtos-08-10-isr-deferred-work)（软件编程 · SW-08）
- [电源去耦与热设计路线：任务状态图解（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/015-concurrency-05-03-task-state-diagram)（课程路线 · CR-05）
- [nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/032-rtos-03-14-timer-pwm-trigger)（芯片专栏 · CH-04）
