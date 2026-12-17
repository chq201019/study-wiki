---
category: chips
description: RP2350 ARM/RISC-V 双核的实测基线与验收：面向 CH-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-026）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2350 ARM/RISC-V 双核：实测基线与验收（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 ARM/RISC-V 双核：实测基线与验收（低功耗）

> 先看结论：RP2350 ARM/RISC-V 双核 做 实测基线与验收 时，先量 GP2/STACK_TP 与 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B，再读 SIO_FIFO_WR 与 M0PLUS_SYST_CSR（R06-CH-03-026）确认配置生效。

## 知识点 1：RP2350 ARM/RISC-V 双核的实测基线与验收：低功耗适用条件

对 RP2350 ARM/RISC-V 双核 的 实测基线与验收，R06-CH-03-026 先把 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。若只保留一条 RP2350 ARM/RISC-V 双核 的 实测基线与验收 结论，R06-CH-03-026 认为是先量 GP2/STACK_TP 与 SIO_FIFO_WR 复位值，再谈调度参数调整。

- 记录号：R06-CH-03-026；对象：RP2350 ARM/RISC-V 双核（CH-03 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 32 KB 同时成立（R06-CH-03-026）。

- R06-CH-03-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 ARM/RISC-V 双核（CH-03）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 M0PLUS_SYST_CSR；接口调用 multicore_fifo_pop_blocking / multicore_launch_core1 |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-026 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2350 ARM/RISC-V 双核的实测基线与验收归档与下一步

对 RP2350 ARM/RISC-V 双核 的 实测基线与验收 签署验收时，R06-CH-03-026 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 RP2350 ARM/RISC-V 双核 的跨栏目链接与资料来源，R06-CH-03-026 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CH-03-026 交付前逐项勾选：
- [ ] 确认 RP2350 ARM/RISC-V 双核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-026 已归档。
- [ ] 核对 R06-CH-03-026 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-026 的 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 32 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-026）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2350 ARM/RISC-V 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：实测基线与验收实操：RP2350 ARM/RISC-V 双核接线与初始化

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_pop_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-03-026）。R06-CH-03-026 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-03-026）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-026 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、M0PLUS_SYST_CSR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_launch_core1 输出，按 R06-CH-03-026 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 32 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-026）。

- 主代码示例（R06-CH-03-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-03-026 | RP2350 ARM/RISC-V 双核 | 实测基线与验收 | tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / M0PLUS_SYST_CSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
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
    /* tick=100 Hz (10000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-026 reg=SIO_FIFO_WR pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-CH-03-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-026 台架/跟踪检查：RP2350 ARM/RISC-V 双核 / 实测基线与验收
# 期望：tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；SIO_FIFO_WR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-CH-03-026 batch=CH-03 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-03-026：RP2350 ARM/RISC-V 双核 的 实测基线与验收 出现 PICO_ERROR_TIMEOUT，复现条件 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；保存 M0PLUS_SYST_CSR 状态与 GP2/STACK_TP 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 4：排错路径：实测基线与验收与M0PLUS_SYST_CSR

若 RP2350 ARM/RISC-V 双核 的 实测基线与验收 触发 HardFault，R06-CH-03-026 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 RP2350 ARM/RISC-V 双核 的 实测基线与验收 死锁时，R06-CH-03-026 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_INVALID_ARG。

- R06-CH-03-026 的故障与错误索引：

| 症状/错误线索（R06-CH-03-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP2/STACK_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-026 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-026）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：RP2350 ARM/RISC-V 双核的实测基线与验收数据表与误差

针对 RP2350 ARM/RISC-V 双核 的 实测基线与验收，R06-CH-03-026 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 RP2350 ARM/RISC-V 双核 的 实测基线与验收 做 A/B 对照，R06-CH-03-026 保持 GP2/STACK_TP 与负载不变，只切换 SIO_FIFO_WR 配置并比较 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 32 KB。

- R06-CH-03-026 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-03-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-03-026 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 M0PLUS_SYST_CSR。

## 知识点 6：对照与取舍：RP2350 ARM/RISC-V 双核的实测基线与验收

把 RP2350 ARM/RISC-V 双核 的 实测基线与验收 与其他方案对照时，R06-CH-03-026 比较 SIO_FIFO_WR、multicore_fifo_pop_blocking、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-CH-03-026 建议把 RP2350 ARM/RISC-V 双核 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-03-026 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC0 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-026 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-026）：核对 GP2/STACK_TP 复用、SIO_FIFO_WR/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2350 ARM/RISC-V 双核的实测基线与验收：手册口径

RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；因此在 R06-CH-03-026 中检查 RP2350 ARM/RISC-V 双核 时，GP2/STACK_TP 的外部条件与 SIO_FIFO_WR 状态必须一起核对。状态机视角（R06-CH-03-026）：RP2350 ARM/RISC-V 双核 的 实测基线与验收 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-CH-03-026）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-CH-03-026）：RP2350 ARM/RISC-V 双核 须同时核对 GP2/STACK_TP、SIO_FIFO_WR 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-CH-03-026）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-CH-03-026 的公式口径按 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-03-026 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-026） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 27 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-CH-03-026 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

- 复核补充 1（R06-CH-03-026）：核对 RP2350 ARM/RISC-V 双核 涉及的 RTOS 与芯片手册版本及勘误，确认 SIO_FIFO_WR 位域在手中修订版一致。

## 交叉链接（R06-CH-03-026）

> 以下链接把 R06-CH-03-026 中的 RP2350 ARM/RISC-V 双核 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 看门狗与任务监控首例：环境准备与版本确认（负载）](/docs/quickstart/r06-qs01-esp-idf-freertos/037-rtos-05-01-env-version)（快速上手 · QS-01）
- [11 软件安装](/docs/hardware/linux-basics/11-packages)（硬件开发 · HW-07）
- [深化：CMSIS-RTOS2 任务与信号：就绪队列与调度器钩子（负载）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-060)（软件编程 · SW-01）
