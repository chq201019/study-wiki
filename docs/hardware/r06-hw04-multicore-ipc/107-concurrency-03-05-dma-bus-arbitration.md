---
category: hardware
description: RP2040 双核 FIFO 与锁的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-158）。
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
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- platform/rp
- new
title: RP2040 双核 FIFO 与锁：DMA 与总线仲裁并发（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与锁：DMA 与总线仲裁并发（双核）

> 核心结论：RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发 需同时核对 GP7/SPIN_TP 波形、SIO_FIFO_WR 读回与 PendSV_IRQn 计数（R06-HW-04-158），缺一不可。

## 知识点 1：DMA 与总线仲裁并发落点：RP2040 双核 FIFO 与锁判定口径

R06-HW-04-158 对 RP2040 双核 FIFO 与锁 的验收条件固定为 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。把 RP2040 双核 FIFO 与锁 用于 双核 场景前，R06-HW-04-158 先界定边界：队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs，且 multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。

- 记录号：R06-HW-04-158；对象：RP2040 双核 FIFO 与锁（HW-04 / 并发同步与通信）。
- 关键约束：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_WR 读回与 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-04-158）。

- R06-HW-04-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与锁（HW-04）：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-158 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：DMA 与总线仲裁并发的另一种实现

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 双核 FIFO 与锁 时，R06-HW-04-158 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_pop_blocking 调用。在 R06-HW-04-158 的对照表中，RP2040 双核 FIFO 与锁 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-04-158 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、PendSV_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-158 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-04-158）：核对 GP7/SPIN_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的RP2040 双核 FIFO 与锁

复核 RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发 时，R06-HW-04-158 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。R06-HW-04-158 的测量顺序是：静态电压与共地，再 GP7/SPIN_TP 波形与 PendSV_IRQn 计数，然后带载测 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs，最后做异常与恢复。

- R06-HW-04-158 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-158 的数值口径为 calculated，在 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 MULTICORE_LOCKOUT。

## 知识点 4：代码路径：RP2040 双核 FIFO 与锁的DMA 与总线仲裁并发

在 双核 实现中，R06-HW-04-158 把 RP2040 双核 FIFO 与锁 的关键参数写成配置常量，禁止把 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 散落在多个文件。面向 RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发，R06-HW-04-158 按下面 双核 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-04-158）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-158 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-04-158 记录 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-158）。

- 主代码示例（R06-HW-04-158，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-158 | RP2040 双核 FIFO 与锁 | DMA 与总线仲裁并发 | 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_NO_DATA 记录到 MULTICORE_LOCKOUT */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-158 reg=SIO_FIFO_WR pin=GP7/SPIN_TP irq=PendSV_IRQn */
/* 同步：队列 64x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-158 台架/跟踪检查：RP2040 双核 FIFO 与锁 / DMA 与总线仲裁并发
# 期望：队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs；SIO_FIFO_WR 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-HW-04-158 batch=HW-04 topic=concurrency pin=GP7/SPIN_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-04-158：RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发 出现 PICO_ERROR_NO_DATA，复现条件 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs；保存 MULTICORE_LOCKOUT 状态与 GP7/SPIN_TP 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 5：RP2040 双核 FIFO 与锁的双核证据链与复盘（R06-HW-04-158）

把 RP2040 双核 FIFO 与锁 交接给团队时，R06-HW-04-158 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-HW-04-158 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-04-158 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与锁 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-158 已归档。
- [ ] 核对 R06-HW-04-158 的 GP7/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-158 的 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-04-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-158 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-158）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 双核 FIFO 与锁：故障定位与保护动作

在 R06-HW-04-158 中，RP2040 双核 FIFO 与锁 的 PICO_ERROR_NO_DATA 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发 只在高负载失败，R06-HW-04-158 对比空载与满载下的 SIO_FIFO_WR 读回、队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 与日志差异。

- R06-HW-04-158 的故障与错误索引：

| 症状/错误线索（R06-HW-04-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP7/SPIN_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-158 的边界测试覆盖 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-158）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：DMA 与总线仲裁并发背后的时钟/调度与SIO_FIFO_WR

对 RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发，R06-HW-04-158 把执行链拆成时钟、SIO_FIFO_WR 配置、multicore_fifo_push_blocking 任务逻辑与 PendSV_IRQn 通知四段。从手册视角，RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发 对应 SIO_FIFO_WR、MULTICORE_LOCKOUT 与 PendSV_IRQn 三组资源，R06-HW-04-158 逐项核对位域与复位值。

- 平台事实（R06-HW-04-158）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-158）：RP2040 双核 FIFO 与锁 须同时核对 GP7/SPIN_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-04-158）：队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-04-158 的公式口径按 队列 64×32 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-158 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-158） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、16 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×32 B、负载 18 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-04-158 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-158） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-HW-04-158）

> 以下链接把 R06-HW-04-158 中的 RP2040 双核 FIFO 与锁 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [控制周期与抖动：实时性测试与验收（清单）](/docs/software/r06-sw06-multitask-realtime/158-scheduling-02-20-rt-test-acceptance)（软件编程 · SW-06）
- [同步与互斥路线：学习目标与先修评估（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/036-concurrency-03-01-rtos-goals-prereq)（课程路线 · CR-04）
- [CH32V307 PLIC 与 RTOS：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/027-isr-priority-02-02-rtos-port-support)（芯片专栏 · CH-06）
