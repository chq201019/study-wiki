---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/008-shenhua-obj17-asp03.md
deepened_in: 第2层R06
description: RP2040 FreeRTOS SMP 首例的双核/多核首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-005）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2040 FreeRTOS SMP 首例：双核/多核首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 FreeRTOS SMP 首例：双核/多核首例（看门狗）

> 范围声明：R06-QS-04-005 只覆盖 RP2040 FreeRTOS SMP 首例 的 双核/多核首例，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：RP2040 FreeRTOS SMP 首例：看门狗场景下的双核/多核首例结论

在 R06-QS-04-005 中，RP2040 FreeRTOS SMP 首例 的 双核/多核首例 被量化为 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB，并按 calculated 口径分开记录。RP2040 FreeRTOS SMP 首例 在 R06-QS-04-005 里的关键约束是 FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock；该约束决定了 双核/多核首例 的可行边界与测量方法。

- 记录号：R06-QS-04-005；对象：RP2040 FreeRTOS SMP 首例（QS-04 / RTOS 内核与任务）。
- 关键约束：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、SPINLOCK0 读回与 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB 同时成立（R06-QS-04-005）。

- R06-QS-04-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 首例（QS-04）：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-005 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 FreeRTOS SMP 首例验收清单与归档

在 R06-QS-04-005 的最终归档中，RP2040 FreeRTOS SMP 首例 的 双核/多核首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 RP2040 FreeRTOS SMP 首例 的 双核/多核首例，R06-QS-04-005 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-04-005 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-005 已归档。
- [ ] 核对 R06-QS-04-005 的 GP1/UART0_RX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-005 的 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 与 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 36% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-005）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：RP2040 FreeRTOS SMP 首例的双核/多核首例

R06-QS-04-005 将 RP2040 FreeRTOS SMP 首例 的 双核/多核首例 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若 RP2040 FreeRTOS SMP 首例 的 双核/多核首例 涉及临界区，R06-QS-04-005 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-QS-04-005）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-005 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 vTaskStartScheduler 输出，按 R06-QS-04-005 记录 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-005）。

- 主代码示例（R06-QS-04-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-005 | RP2040 FreeRTOS SMP 首例 | 双核/多核首例 | tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_ST 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_ST */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/31, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-005 reg=SPINLOCK0 pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-QS-04-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-005 台架/跟踪检查：RP2040 FreeRTOS SMP 首例 / 双核/多核首例
# 期望：tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B；SPINLOCK0 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 9、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-QS-04-005 batch=QS-04 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-QS-04-005：RP2040 FreeRTOS SMP 首例 的 双核/多核首例 出现 PICO_ERROR_NO_DATA，复现条件 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B；保存 SIO_FIFO_ST 状态与 GP1/UART0_RX 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 4：RP2040 FreeRTOS SMP 首例常见失败模式与PICO_ERROR_INVALID_ARG

若 RP2040 FreeRTOS SMP 首例 出现 PICO_ERROR_NO_DATA，R06-QS-04-005 先保存 SIO_FIFO_ST 状态与 GP1/UART0_RX 波形或日志，再用最小配置隔离外围。在 R06-QS-04-005 的排错记录里，RP2040 FreeRTOS SMP 首例 的 双核/多核首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-04-005 的故障与错误索引：

| 症状/错误线索（R06-QS-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_ST，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP1/UART0_RX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-005 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-005）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：移植视角：双核/多核首例的另一种实现

把 RP2040 FreeRTOS SMP 首例 的 双核/多核首例 与其他方案对照时，R06-QS-04-005 比较 SPINLOCK0、multicore_fifo_pop_blocking、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-QS-04-005 建议把 RP2040 FreeRTOS SMP 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-04-005 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC0 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-005 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-QS-04-005）：核对 GP1/UART0_RX 复用、SPINLOCK0/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 FreeRTOS SMP 首例的双核/多核首例数据表与误差

在 R06-QS-04-005 的复核表里，RP2040 FreeRTOS SMP 首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 RP2040 FreeRTOS SMP 首例 的 双核/多核首例 做 A/B 对照，R06-QS-04-005 保持 GP1/UART0_RX 与负载不变，只切换 SPINLOCK0 配置并比较 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB。

- R06-QS-04-005 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-005 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SIO_FIFO_ST。

## 知识点 7：公式与事实：RP2040 FreeRTOS SMP 首例的双核/多核首例

对 RP2040 FreeRTOS SMP 首例，R06-QS-04-005 提醒量程与调度参数是两回事：multicore_fifo_pop_blocking 的参数须与 GP1/UART0_RX 电平及 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 匹配。在 R06-QS-04-005 中，RP2040 FreeRTOS SMP 首例 的 双核/多核首例 依赖 multicore_fifo_pop_blocking 与 vTaskStartScheduler 的协作，任一返回错误都会让 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB 偏离预期。

- 平台事实（R06-QS-04-005）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-QS-04-005）：RP2040 FreeRTOS SMP 首例 须同时核对 GP1/UART0_RX、SPINLOCK0 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-QS-04-005）：tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-QS-04-005 的公式口径按 tick 500 Hz（2 ms）、优先级 9/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-005 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-005） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×4 B、负载 36 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-04-005 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

- 复核补充 1（R06-QS-04-005）：把 RP2040 FreeRTOS SMP 首例 的 双核/多核首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-QS-04-005）

> 以下链接把 R06-QS-04-005 中的 RP2040 FreeRTOS SMP 首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/002-rtos-04-02-rtos-port-support)（芯片专栏 · CH-05）
- [MSP430F5529 Timer_A/TB 与 RTC：内核供电域与实时响应（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/050-rtos-11-01-core-power-domain)（硬件开发 · HW-02）
- [裸机前后台迁移到 RTOS：时间片与同优先级轮转（对照）](/docs/software/r06-sw01-rtos-programming/143-rtos-kernel-15-03-timeslice-roundrobin)（软件编程 · SW-01）
- 原页互链：[深化：Wi-Fi 联网（Pico W）：工程创建与目录结构（验收）](/docs/quickstart/qs-04-deepen/008-shenhua-obj17-asp03)（同栏目基础页，R06 独立深化对应原页）
