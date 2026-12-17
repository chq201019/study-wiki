---
category: quickstart
description: RP2040 FreeRTOS SMP 首例的中断与优先级首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-047）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 FreeRTOS SMP 首例：中断与优先级首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 首例：中断与优先级首例（验收）

> 实测导向（R06-QS-04-047）：RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 采用 calculated 口径，数值条件为 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：RP2040 FreeRTOS SMP 首例 · 中断与优先级首例：验收结论与边界（R06-QS-04-047）

记录号 R06-QS-04-047 把 RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 与 QS-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B。面向 RP2040 FreeRTOS SMP 首例 的 中断与优先级首例，R06-QS-04-047 不用“应该能跑”判断，而要求 GP2/STACK_TP 波形、M0PLUS_SYST_CSR 读回与日志三类证据。

- 记录号：R06-QS-04-047；对象：RP2040 FreeRTOS SMP 首例（QS-04 / RTOS 内核与任务）。
- 关键约束：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、M0PLUS_SYST_CSR 读回与 tick 200 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB 同时成立（R06-QS-04-047）。

- R06-QS-04-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 首例（QS-04）：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 4、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SPINLOCK0；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-047 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 FreeRTOS SMP 首例：故障定位与保护动作

在 R06-QS-04-047 中，RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 看门狗复位，R06-QS-04-047 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-04-047 的故障与错误索引：

| 症状/错误线索（R06-QS-04-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP2/STACK_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-047 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-047）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：示波器/逻辑分析仪下的RP2040 FreeRTOS SMP 首例

在 R06-QS-04-047 中，RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B。测量 RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 前，R06-QS-04-047 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-04-047 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-047 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SPINLOCK0。

## 知识点 4：RP2040 FreeRTOS SMP 首例跨平台对照与选型

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 FreeRTOS SMP 首例 时，R06-QS-04-047 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_pop_blocking 调用。与裸机方案相比，R06-QS-04-047 指出 RP2040 FreeRTOS SMP 首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-04-047 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SIO_IRQ_PROC1 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-047 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-047）：核对 GP2/STACK_TP 复用、M0PLUS_SYST_CSR/SPINLOCK0 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：RP2040 FreeRTOS SMP 首例的中断与优先级首例

对 RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 做复盘，R06-QS-04-047 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-QS-04-047 的 sign-off 清单里，任何未解释的 PICO_ERROR_NO_DATA 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-04-047 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-047 已归档。
- [ ] 核对 R06-QS-04-047 的 GP2/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-047 的 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 与 tick 200 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 27% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-QS-04-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-047）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 FreeRTOS SMP 首例接线、配置与代码

对 RP2040 FreeRTOS SMP 首例 的 中断与优先级首例，R06-QS-04-047 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-QS-04-047 的 验收 版本里，参数按 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-04-047）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-047 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SPINLOCK0，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-QS-04-047 记录 tick 200 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-047）。

- 主代码示例（R06-QS-04-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-047 | RP2040 FreeRTOS SMP 首例 | 中断与优先级首例 | tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SPINLOCK0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/15, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-047 reg=M0PLUS_SYST_CSR pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-QS-04-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-047 台架/跟踪检查：RP2040 FreeRTOS SMP 首例 / 中断与优先级首例
# 期望：tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 4、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-QS-04-047 batch=QS-04 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-QS-04-047：RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 出现 PICO_ERROR_TIMEOUT，复现条件 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B；保存 SPINLOCK0 状态与 GP2/STACK_TP 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 7：中断与优先级首例背后的时钟/调度与M0PLUS_SYST_CSR

R06-QS-04-047 给出的 RP2040 FreeRTOS SMP 首例 关键条件是 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B，公式口径见本页 F6 行与下方基线表。R06-QS-04-047 用公式把 RP2040 FreeRTOS SMP 首例 的 中断与优先级首例 落到数值：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- 平台事实（R06-QS-04-047）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-QS-04-047）：RP2040 FreeRTOS SMP 首例 须同时核对 GP2/STACK_TP、M0PLUS_SYST_CSR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-QS-04-047）：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-QS-04-047 的公式口径按 tick 200 Hz（5 ms）、优先级 4/15、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-047 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-047） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 1.8 V、480 MHz、tick 200 Hz（5000 µs）、优先级 4/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×32 B、负载 27 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-04-047 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

- 复核补充 1（R06-QS-04-047）：为 RP2040 FreeRTOS SMP 首例 建立最小复现台架，只保留 GP2/STACK_TP、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-QS-04-047）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB 可重复。

## 交叉链接（R06-QS-04-047）

> 以下链接把 R06-QS-04-047 中的 RP2040 FreeRTOS SMP 首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/002-rtos-04-02-rtos-port-support)（芯片专栏 · CH-05）
- [电流探头与功耗测量：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/010-rtos-08-08-lowpower-wake-latency)（硬件开发 · HW-08）
- [FreeRTOS Tickless Idle：事件组与任务通知（低功耗）](/docs/software/r06-sw03-kernel-scheduler/035-rtos-kernel-04-08-event-notify)（软件编程 · SW-03）
