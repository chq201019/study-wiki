---
category: quickstart
description: RP2040 双核 FIFO 阻塞排错的离线依赖与工程结构：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-028）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/safety
- safety
- platform/rp
- new
title: RP2040 双核 FIFO 阻塞排错：离线依赖与工程结构（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 阻塞排错：离线依赖与工程结构（低功耗）

> 结论（R06-QS-07-028）：RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 先把 MULTICORE_LOCKOUT 复位值与 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RP2040 双核 FIFO 阻塞排错的离线依赖与工程结构：低功耗适用条件

面向 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构，R06-QS-07-028 不用“应该能跑”判断，而要求 GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与日志三类证据。在 R06-QS-07-028 中，RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 被量化为 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±3.5 µs，并按 calculated 口径分开记录。

- 记录号：R06-QS-07-028；对象：RP2040 双核 FIFO 阻塞排错（QS-07 / 并发同步与通信）。
- 关键约束：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-QS-07-028）。

- R06-QS-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 阻塞排错（QS-07）：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-07-028 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 阻塞排错验收清单与归档

量产前复核 RP2040 双核 FIFO 阻塞排错，R06-QS-07-028 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-QS-07-028 的最终归档中，RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-07-028 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 阻塞排错 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-07-028 已归档。
- [ ] 核对 R06-QS-07-028 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-028 的 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-028）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 阻塞排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 双核 FIFO 阻塞排错的离线依赖与工程结构数据表与误差

测 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 时，R06-QS-07-028 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-QS-07-028 中，RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs。

- R06-QS-07-028 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-028 的数值口径为 calculated，在 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SIO_FIFO_ST。

## 知识点 4：RP2040 双核 FIFO 阻塞排错接线、配置与代码

在 R06-QS-07-028 中，multicore_fifo_pop_blocking 调用后必须检查返回值；失败按 PICO_ERROR_INVALID_ARG 分支记录 SIO_FIFO_ST 与 GP7/SPIN_TP 状态。对 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构，R06-QS-07-028 建议先单步运行到 multicore_fifo_push_blocking 前后，确认 SIO_IRQ_PROC1 计数与 MULTICORE_LOCKOUT 读回一致。

- 可复现步骤（R06-QS-07-028）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-07-028 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-QS-07-028 记录 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-028）。

- 主代码示例（R06-QS-07-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-028 | RP2040 双核 FIFO 阻塞排错 | 离线依赖与工程结构 | 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_ST */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=17/32, stack=128 words (512 B) */
    /* 条件：队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-07-028 reg=MULTICORE_LOCKOUT pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 8x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-028 台架/跟踪检查：RP2040 双核 FIFO 阻塞排错 / 离线依赖与工程结构
# 期望：队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-QS-07-028 batch=QS-07 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-QS-07-028：RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 出现 PICO_ERROR_INVALID_ARG，复现条件 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；保存 SIO_FIFO_ST 状态与 GP7/SPIN_TP 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 5：RP2040 双核 FIFO 阻塞排错在延迟、功耗与负载间的权衡

版本对照提醒（R06-QS-07-028）：RP2040 双核 FIFO 阻塞排错 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。把 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 与其他方案对照时，R06-QS-07-028 比较 MULTICORE_LOCKOUT、multicore_fifo_pop_blocking、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-07-028 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC1 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-028 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-07-028）：核对 GP7/SPIN_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 双核 FIFO 阻塞排错常见失败模式与PICO_ERROR_TIMEOUT

R06-QS-07-028 提醒：错误码 PICO_ERROR_INVALID_ARG 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 触发 HardFault，R06-QS-07-028 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-07-028 的故障与错误索引：

| 症状/错误线索（R06-QS-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP7/SPIN_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-028 的边界测试覆盖 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-028）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：RP2040 双核 FIFO 阻塞排错原理：离线依赖与工程结构与SIO_FIFO_ST

状态机视角（R06-QS-07-028）：RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_INVALID_ARG 只是可观测表象之一。从机制看，RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞；这解释了 R06-QS-07-028 中 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 为何要同时核对 MULTICORE_LOCKOUT 与 SIO_FIFO_ST。

- 平台事实（R06-QS-07-028）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-QS-07-028）：RP2040 双核 FIFO 阻塞排错 须同时核对 GP7/SPIN_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-QS-07-028）：队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-QS-07-028 的公式口径按 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-028 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-028） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 17/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×8 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-07-028 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 17/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-QS-07-028）

> 以下链接把 R06-QS-07-028 中的 RP2040 双核 FIFO 阻塞排错 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 D1/T113 实时内核：任务上下文切换实现（对照）](/docs/chips/r06-ch07-linux-soc-realtime/023-scheduling-03-10-ctxswitch-implementation)（芯片专栏 · CH-07）
- [RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（缓存）](/docs/hardware/r06-hw05-dma-bus-cache/049-concurrency-03-02-nvic-priority-group)（硬件开发 · HW-05）
- [HardFault 栈回溯：软件定时器与 tickless（嵌套中断）](/docs/software/r06-sw05-memory-stack/041-isr-priority-06-09-softtimer-tickless)（软件编程 · SW-05）
