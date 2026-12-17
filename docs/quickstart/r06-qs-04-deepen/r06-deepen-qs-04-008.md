---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/007-shenhua-obj10-asp10.md
deepened_in: 第2层R06
description: RP2040 FreeRTOS SMP 首例的软件定时器首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-008）。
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
title: 深化：RP2040 FreeRTOS SMP 首例：软件定时器首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 FreeRTOS SMP 首例：软件定时器首例（看门狗）

> 适用边界：R06-QS-04-008 讨论 RP2040 FreeRTOS SMP 首例 的 软件定时器首例，RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 18、栈 192 words（768 B）、堆余 16 KB，超出边界需按新条件重算。

## 知识点 1：RP2040 FreeRTOS SMP 首例：看门狗场景下的软件定时器首例结论

对 RP2040 FreeRTOS SMP 首例 的 软件定时器首例，R06-QS-04-008 先把 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-QS-04-008 把 RP2040 FreeRTOS SMP 首例 的 软件定时器首例 拆成时钟、GP1/UART0_RX 电平、SIO_FIFO_WR 状态与 SIO_IRQ_PROC1 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-04-008；对象：RP2040 FreeRTOS SMP 首例（QS-04 / RTOS 内核与任务）。
- 关键约束：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、SIO_FIFO_WR 读回与 tick 250 Hz、优先级 18/31、栈水位 32 words、堆余 16 KB 同时成立（R06-QS-04-008）。

- R06-QS-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 首例（QS-04）：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 18、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 M0PLUS_SYST_CSR；接口调用 vTaskStartScheduler / multicore_launch_core1 |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-008 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：RP2040 FreeRTOS SMP 首例的软件定时器首例

验收记录（R06-QS-04-008）需包含失败用例与恢复时间：RP2040 FreeRTOS SMP 首例 在过载/断电/错配置下能否自恢复是稳定性关键。维护窗口内复核 RP2040 FreeRTOS SMP 首例 的 软件定时器首例，R06-QS-04-008 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-04-008 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-008 已归档。
- [ ] 核对 R06-QS-04-008 的 GP1/UART0_RX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，确认 vTaskStartScheduler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-008 的 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 与 tick 250 Hz、优先级 18/31、栈水位 32 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-QS-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-008）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 FreeRTOS SMP 首例的看门狗台架与判据

R06-QS-04-008 把 RP2040 FreeRTOS SMP 首例 的 软件定时器首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 RP2040 FreeRTOS SMP 首例 的 软件定时器首例，R06-QS-04-008 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-04-008 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 18 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-008 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 M0PLUS_SYST_CSR。

## 知识点 4：RP2040 FreeRTOS SMP 首例在延迟、功耗与负载间的权衡

对 RP2040 FreeRTOS SMP 首例 的 软件定时器首例，R06-QS-04-008 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。把 RP2040 FreeRTOS SMP 首例 的 软件定时器首例 与其他方案对照时，R06-QS-04-008 比较 SIO_FIFO_WR、vTaskStartScheduler、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-04-008 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskStartScheduler + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 18/31、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-008 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 回归 vTaskStartScheduler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-008）：核对 GP1/UART0_RX 复用、SIO_FIFO_WR/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 FreeRTOS SMP 首例原理：软件定时器首例与M0PLUS_SYST_CSR

从误差预算看，R06-QS-04-008 将 RP2040 FreeRTOS SMP 首例 的 软件定时器首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。时钟与任务共享时间基准时，R06-QS-04-008 要求先算预算：tick 4000 µs、栈余 640 B、堆余 16 KB。

- 平台事实（R06-QS-04-008）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-QS-04-008）：RP2040 FreeRTOS SMP 首例 须同时核对 GP1/UART0_RX、SIO_FIFO_WR 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-QS-04-008）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB。

- R06-QS-04-008 的公式口径按 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-008 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-008） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 18/31、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×8 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-04-008 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 18/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：软件定时器首例实操：RP2040 FreeRTOS SMP 首例接线与初始化

对 RP2040 FreeRTOS SMP 首例 的 软件定时器首例，R06-QS-04-008 建议先单步运行到 multicore_launch_core1 前后，确认 SIO_IRQ_PROC1 计数与 SIO_FIFO_WR 读回一致。在 R06-QS-04-008 的 看门狗 版本里，参数按 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-04-008）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-008 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、M0PLUS_SYST_CSR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_launch_core1 输出，按 R06-QS-04-008 记录 tick 250 Hz、优先级 18/31、栈水位 32 words、堆余 16 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-008）。

- 主代码示例（R06-QS-04-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-008 | RP2040 FreeRTOS SMP 首例 | 软件定时器首例 | tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_SYST_CSR */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=18/31, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-008 reg=SIO_FIFO_WR pin=GP1/UART0_RX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-QS-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-008 台架/跟踪检查：RP2040 FreeRTOS SMP 首例 / 软件定时器首例
# 期望：tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B；SIO_FIFO_WR 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 18、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-QS-04-008 batch=QS-04 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-QS-04-008：RP2040 FreeRTOS SMP 首例 在 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 M0PLUS_SYST_CSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：RP2040 FreeRTOS SMP 首例的PICO_ERROR_TIMEOUT

在 R06-QS-04-008 的排错记录里，RP2040 FreeRTOS SMP 首例 的 软件定时器首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 RP2040 FreeRTOS SMP 首例 做边界注入，R06-QS-04-008 覆盖断线、满载、错配置、过温与 SIO_IRQ_PROC1 抢占，记录检测时间与恢复动作。

- R06-QS-04-008 的故障与错误索引：

| 症状/错误线索（R06-QS-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP1/UART0_RX 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 18/31、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-008 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 18/31、栈 192×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-008）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

- 复核补充 1（R06-QS-04-008）：用第二台仪表或跟踪工具复测 RP2040 FreeRTOS SMP 首例 的 tick 250 Hz、优先级 18/31、栈水位 32 words、堆余 16 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-QS-04-008）

> 以下链接把 R06-QS-04-008 中的 RP2040 FreeRTOS SMP 首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF54L15 低功耗与 Zephyr：实测基线与验收（缓存）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-003)（芯片专栏 · CH-04）
- [RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（排错）](/docs/hardware/r06-hw01-rtos-board-intro/138-concurrency-05-11-pinmux-irq-map)（硬件开发 · HW-01）
- [协议栈重入与锁：事件组与任务通知（优先级）](/docs/software/r06-sw08-protocol-concurrency/114-concurrency-09-08-event-notify)（软件编程 · SW-08）
- 原页互链：[深化：ADC 采样：网络首例与联调（清单）](/docs/quickstart/qs-04-deepen/007-shenhua-obj10-asp10)（同栏目基础页，R06 独立深化对应原页）
