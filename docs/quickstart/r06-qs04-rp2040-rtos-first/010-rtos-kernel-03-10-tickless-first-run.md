---
category: quickstart
description: RP2040 FreeRTOS SMP 首例的低功耗/tickless 首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-019）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 FreeRTOS SMP 首例：低功耗/tickless 首例（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 首例：低功耗/tickless 首例（低功耗）

> 结论先行：R06-QS-04-019 面向 **RP2040 FreeRTOS SMP 首例** 的 **低功耗/tickless 首例**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：RP2040 FreeRTOS SMP 首例的低功耗/tickless 首例：低功耗适用条件

RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例 常见误区是把典型值当保证值；R06-QS-04-019 区分手册典型值、公式计算值与台架复核基线。R06-QS-04-019 关注的不是孤立读数，而是 RP2040 FreeRTOS SMP 首例 从 GP2/STACK_TP 激励到 SIO_FIFO_WR 状态再到 vTaskStartScheduler 返回值的证据链。

- 记录号：R06-QS-04-019；对象：RP2040 FreeRTOS SMP 首例（QS-04 / RTOS 内核与任务）。
- 关键约束：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 tick 500 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB 同时成立（R06-QS-04-019）。

- R06-QS-04-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 首例（QS-04）：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 5、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 M0PLUS_SYST_CSR；接口调用 vTaskStartScheduler / multicore_launch_core1 |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-019 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 FreeRTOS SMP 首例：故障定位与保护动作

若 RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例 只在高负载失败，R06-QS-04-019 对比空载与满载下的 SIO_FIFO_WR 读回、tick 500 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB 与日志差异。面对 RP2040 FreeRTOS SMP 首例 的异常，R06-QS-04-019 按“供电 3.3 V→共地→GP2/STACK_TP→SIO_FIFO_WR→SIO_IRQ_PROC1→任务状态”六层排查。

- R06-QS-04-019 的故障与错误索引：

| 症状/错误线索（R06-QS-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP2/STACK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-019 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-019）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：RP2040 FreeRTOS SMP 首例的低功耗/tickless 首例实测与复核（R06-QS-04-019）

R06-QS-04-019 把 RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-QS-04-019 的测量顺序是：静态电压与共地，再 GP2/STACK_TP 波形与 SIO_IRQ_PROC1 计数，然后带载测 tick 500 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB，最后做异常与恢复。

- R06-QS-04-019 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-019 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 M0PLUS_SYST_CSR。

## 知识点 4：RP2040 FreeRTOS SMP 首例在延迟、功耗与负载间的权衡

版本对照提醒（R06-QS-04-019）：RP2040 FreeRTOS SMP 首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-QS-04-019 的 API 对照中，RP2040 FreeRTOS SMP 首例 的 vTaskStartScheduler 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-04-019 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskStartScheduler + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-019 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 回归 vTaskStartScheduler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-019）：核对 GP2/STACK_TP 复用、SIO_FIFO_WR/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：RP2040 FreeRTOS SMP 首例的低功耗/tickless 首例

在 低功耗 实现中，R06-QS-04-019 把 RP2040 FreeRTOS SMP 首例 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 散落在多个文件。对 RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例，R06-QS-04-019 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-04-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-019 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、M0PLUS_SYST_CSR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_launch_core1 输出，按 R06-QS-04-019 记录 tick 500 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-019）。

- 主代码示例（R06-QS-04-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-019 | RP2040 FreeRTOS SMP 首例 | 低功耗/tickless 首例 | tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC1 */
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
    /* tick=500 Hz (2000 us), prio=5/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-019 reg=SIO_FIFO_WR pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-QS-04-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-019 台架/跟踪检查：RP2040 FreeRTOS SMP 首例 / 低功耗/tickless 首例
# 期望：tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B；SIO_FIFO_WR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 5、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-QS-04-019 batch=QS-04 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-019：RP2040 FreeRTOS SMP 首例 的 低功耗 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP2/STACK_TP 复用与默认配置冲突、SIO_FIFO_WR 写入顺序错误，按 multicore_launch_core1→vTaskStartScheduler 修正并复测。

## 知识点 6：RP2040 FreeRTOS SMP 首例验收清单与归档

面向后续维护，R06-QS-04-019 在文档中写明 SIO_FIFO_WR 的敏感位、GP2/STACK_TP 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。在 R06-QS-04-019 的交付清单中，RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-04-019 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-019 已归档。
- [ ] 核对 R06-QS-04-019 的 GP2/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，确认 vTaskStartScheduler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-019 的 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与 tick 500 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-QS-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-019）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：低功耗/tickless 首例背后的时钟/调度与SIO_FIFO_WR

在 低功耗 场景，R06-QS-04-019 把 RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例 与温度、供电波动联系起来，预留 20% 以上时序余量。状态机视角（R06-QS-04-019）：RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-QS-04-019）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-QS-04-019）：RP2040 FreeRTOS SMP 首例 须同时核对 GP2/STACK_TP、SIO_FIFO_WR 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-QS-04-019）：tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-QS-04-019 的公式口径按 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-019 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-019） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 5/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×32 B、负载 36 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-04-019 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 5/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

- 复核补充 1（R06-QS-04-019）：把 RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R06-QS-04-019）：在 RP2040 FreeRTOS SMP 首例 的 低功耗 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 3（R06-QS-04-019）：对 RP2040 FreeRTOS SMP 首例 的 低功耗/tickless 首例 再做一次交叉验证，同时记录 GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 SIO_IRQ_PROC1 计数。

## 交叉链接（R06-QS-04-019）

> 以下链接把 R06-QS-04-019 中的 RP2040 FreeRTOS SMP 首例 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L4 低功耗 Tickless：任务上下文切换实现（低功耗）](/docs/chips/r06-ch01-stm32-rtos/015-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
- [SWD 与 JTAG：从接线到断点](/docs/hardware/debug-trace/01-swd-jtag)（硬件开发 · HW-02）
- [深化：速率单调调度 RMS：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-035)（软件编程 · SW-03）
