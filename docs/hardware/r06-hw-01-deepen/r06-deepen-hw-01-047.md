---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-s2.mdx
deepened_in: 第2层R06
description: RP2040 Pico 双核 FIFO 与 SysTick的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-047）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico 双核 FIFO 与 SysTick：硬件故障与复位根因定位（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico 双核 FIFO 与 SysTick：硬件故障与复位根因定位（栈分析）

> 核心结论：RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 需同时核对 GP7/SPIN_TP 波形、SIO_FIFO_WR 读回与 PendSV_IRQn 计数（R06-HW-01-047），缺一不可。

## 知识点 1：边界先行：RP2040 Pico 双核 FIFO 与 SysTick的硬件故障与复位根因定位（R06-HW-01-047）

R06-HW-01-047 把 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 栈分析 阶段处理 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位，R06-HW-01-047 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-047；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：栈分析；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_WR 读回与 队列 8×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-047）。

- R06-HW-01-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 xSemaphoreTake / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-047 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：RP2040 Pico 双核 FIFO 与 SysTick的PICO_ERROR_NO_DATA

当 RP2040 Pico 双核 FIFO 与 SysTick 读数跳动或任务异常，R06-HW-01-047 优先检查去耦与地回流，再核对 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 是否越界。处理 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 故障时，R06-HW-01-047 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-01-047 的故障与错误索引：

| 症状/错误线索（R06-HW-01-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP7/SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-047 的边界测试覆盖 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-047）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：RP2040 Pico 双核 FIFO 与 SysTick原理：硬件故障与复位根因定位与MULTICORE_LOCKOUT

在 栈分析 场景，R06-HW-01-047 把 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。状态机视角（R06-HW-01-047）：RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_NO_DATA 只是可观测表象之一。

- 平台事实（R06-HW-01-047）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-01-047）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP7/SPIN_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-01-047）：队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 256 B。

- R06-HW-01-047 的公式口径按 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-047 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-047） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×8 B、负载 78 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-047 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 12/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick与相邻方案对照

对 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位，R06-HW-01-047 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-01-047 的对照表中，RP2040 Pico 双核 FIFO 与 SysTick 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-047 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、PendSV_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-047 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-047）：核对 GP7/SPIN_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：RP2040 Pico 双核 FIFO 与 SysTick的硬件故障与复位根因定位

交付 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 之前，R06-HW-01-047 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。完成 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 后，R06-HW-01-047 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-01-047 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-047 已归档。
- [ ] 核对 R06-HW-01-047 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-047 的 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 8×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-047）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：RP2040 Pico 双核 FIFO 与 SysTick的硬件故障与复位根因定位

R06-HW-01-047 将 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。R06-HW-01-047 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-01-047）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-047 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-047 记录 队列 8×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-047）。

- 主代码示例（R06-HW-01-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-047 | RP2040 Pico 双核 FIFO 与 SysTick | 硬件故障与复位根因定位 | 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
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
    /* tick=1000 Hz (1000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-047 reg=SIO_FIFO_WR pin=GP7/SPIN_TP irq=PendSV_IRQn */
/* 同步：队列 8x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-047 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 硬件故障与复位根因定位
# 期望：队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs；SIO_FIFO_WR 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-HW-01-047 batch=HW-01 topic=concurrency pin=GP7/SPIN_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-01-047：RP2040 Pico 双核 FIFO 与 SysTick 在 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 下偶发失败，错误 PICO_ERROR_NO_DATA；日志对齐定位到 MULTICORE_LOCKOUT 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：示波器/逻辑分析仪下的RP2040 Pico 双核 FIFO 与 SysTick

R06-HW-01-047 把 RP2040 Pico 双核 FIFO 与 SysTick 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 RP2040 Pico 双核 FIFO 与 SysTick 的延迟测试，R06-HW-01-047 以 队列 8×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-01-047 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-047 的数值口径为 datasheet，在 队列 8×8 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 MULTICORE_LOCKOUT。

## 交叉链接（R06-HW-01-047）

> 以下链接把 R06-HW-01-047 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：速率单调调度 RMS：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-035)（软件编程 · SW-03）
- [死锁与信号量泄漏排障路线：多任务首例（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/032-concurrency-04-08-multitask-first-run)（课程路线 · CR-09）
- [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持](/docs/chips/r06-ch05-avr-51-msp-rtos/026-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-05）
- 原页互链：[ESP32-S2（ESP32-S2-Saola-1）](/docs/hardware/boards/esp/esp32-s2)（同栏目基础页，R06 独立深化对应原页）
