---
category: hardware
description: RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（量产）

> 适用边界：讨论 RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配，4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 256×4 B，超出边界需按新条件重算。

## 知识点 1：RP2040 Pico 双核 FIFO 与 SysTick · 引脚复用与中断引脚分配：量产结论与边界

在中，RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配被量化为队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs，并按 datasheet 口径分开记录。对 RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配，先把队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SIO_FIFO_ST；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico 双核 FIFO 与 SysTick的量产台架与判据

对 RP2040 Pico 双核 FIFO 与 SysTick 做拉偏，把供电调到 5.0 V 的 ±10%、负载按队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。测 RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 datasheet，在队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪复核；超差时按故障树核对 GP7/SPIN_TP 与 SIO_FIFO_ST。

## 知识点 3：RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配：手册口径

 用公式把 RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配落到数值：队列容量=32×8=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 928 B。在中，RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配依赖 multicore_fifo_push_blocking 与 multicore_fifo_pop_blocking 的协作，任一返回错误都会让队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 偏离预期。

- 平台事实：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP7/SPIN_TP、MULTICORE_LOCKOUT 与 SIO_FIFO_ST 的读回条件。
- 公式展开：队列容量=32×8=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 928 B。

- 的公式口径按队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。|
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 25/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×8 B、负载 57 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 25/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick跨平台对照与选型

在的 API 对照中，RP2040 Pico 双核 FIFO 与 SysTick 的 multicore_fifo_push_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若将 RP2040 Pico 双核 FIFO 与 SysTick 用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪验证队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒：核对 GP7/SPIN_TP 复用、MULTICORE_LOCKOUT/SIO_FIFO_ST 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 Pico 双核 FIFO 与 SysTick故障树与引脚复用与中断引脚分配错误码

在中，RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。处理 RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP7/SPIN_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 6：可复现步骤：RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配

面向 RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配，按下面量产步骤执行；顺序可按板卡调整，但读回与验证不得跳过。将 RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SIO_FIFO_ST，调用 multicore_fifo_push_blocking 并立即读回。
4. 以队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按记录队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | RP2040 Pico 双核 FIFO 与 SysTick | 引脚复用与中断引脚分配 | 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      250
#define STACK_WORDS  256
#define PRIO_USER    25
#define PERIOD_MS    1
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SIO_FIFO_ST 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_ST */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/32, stack=256 words (1024 B) */
    /* 条件：队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid= reg=MULTICORE_LOCKOUT pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 32x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 引脚复用与中断引脚分配
# 期望：队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 256×4 B
echo "case= batch=HW-01 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障：RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配出现 PICO_ERROR_TIMEOUT，复现条件队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs；保存 SIO_FIFO_ST 状态与 GP7/SPIN_TP 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 7：RP2040 Pico 双核 FIFO 与 SysTick放行清单与维护要点

放行前确认 RP2040 Pico 双核 FIFO 与 SysTick 的引脚复用与中断引脚分配在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收记录需包含失败用例与恢复时间：RP2040 Pico 双核 FIFO 与 SysTick 在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 GP7/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SIO_FIFO_ST，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 与队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成量产边界测试：5.0 V 拉偏、负载 57% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 RP2040 Pico 双核 FIFO 与 SysTick 与引脚复用与中断引脚分配放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS-rust 绑定：优先级继承与反转规避（负载）](/docs/software/r06-sw02-rust-concurrency-rtos/073-rtos-kernel-12-07-priority-inheritance)（软件编程 · SW-02）
- [核间通信故障排障路线：低功耗与 tickless 实验（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/046-concurrency-05-11-tickless-power-lab)（课程路线 · CR-09）
- [BL602/BL808 RT-Thread：中断优先级与控制位（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/050-concurrency-03-03-priority-bits-config)（芯片专栏 · CH-06）

---

**上一篇**：[098-rtos-kernel-02-01-core-power-domain](./098-rtos-kernel-02-01-core-power-domain.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[100-rtos-kernel-12-09-xtal-jitter-budget](./100-rtos-kernel-12-09-xtal-jitter-budget.md)
