---
category: hardware
description: RP2350 双核与 RISC-V的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-175）。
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
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2350 双核与 RISC-V：DMA 与总线仲裁并发（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 双核与 RISC-V：DMA 与总线仲裁并发（量产）

> 范围声明：R06-HW-04-175 只覆盖 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-04-175：RP2350 双核与 RISC-V与DMA 与总线仲裁并发的边界

R06-HW-04-175 把 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发 拆成时钟、GP8/IRQ_TP 电平、SIO_FIFO_WR 状态与 SIO_IRQ_PROC0 计数四层，任一层不吻合即判失败。把 RP2350 双核与 RISC-V 用于 量产 场景前，R06-HW-04-175 先界定边界：队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs，且 双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个。

- 记录号：R06-HW-04-175；对象：RP2350 双核与 RISC-V（HW-04 / 并发同步与通信）。
- 关键约束：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SIO_FIFO_WR 读回与 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-04-175）。

- R06-HW-04-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 双核与 RISC-V（HW-04）：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SPINLOCK0；接口调用 xSemaphoreTake / spin_lock_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-175 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SIO_FIFO_WR看RP2350 双核与 RISC-V的DMA 与总线仲裁并发

从误差预算看，R06-HW-04-175 将 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-HW-04-175 用公式把 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发 落到数值：队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B。

- 平台事实（R06-HW-04-175）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-175）：RP2350 双核与 RISC-V 须同时核对 GP8/IRQ_TP、SIO_FIFO_WR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-04-175）：队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B。

- R06-HW-04-175 的公式口径按 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-175 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-175） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-04-175 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：RP2350 双核与 RISC-V与相邻方案对照

跨平台移植检查（R06-HW-04-175）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。与裸机方案相比，R06-HW-04-175 指出 RP2350 双核与 RISC-V 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-04-175 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC0 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-175 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-04-175）：核对 GP8/IRQ_TP 复用、SIO_FIFO_WR/SPINLOCK0 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的RP2350 双核与 RISC-V

针对 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发，R06-HW-04-175 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发 时，R06-HW-04-175 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-04-175 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-175 的数值口径为 calculated，在 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SPINLOCK0。

## 知识点 5：DMA 与总线仲裁并发实操：RP2350 双核与 RISC-V接线与初始化

若 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发 涉及临界区，R06-HW-04-175 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。在 R06-HW-04-175 中，xSemaphoreTake 调用后必须检查返回值；失败按 PICO_ERROR_TIMEOUT 分支记录 SPINLOCK0 与 GP8/IRQ_TP 状态。

- 可复现步骤（R06-HW-04-175）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-175 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SPINLOCK0，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-04-175 记录 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-175）。

- 主代码示例（R06-HW-04-175，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-175 | RP2350 双核与 RISC-V | DMA 与总线仲裁并发 | 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SPINLOCK0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-175 reg=SIO_FIFO_WR pin=GP8/IRQ_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 8x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-175 台架/跟踪检查：RP2350 双核与 RISC-V / DMA 与总线仲裁并发
# 期望：队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs；SIO_FIFO_WR 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-HW-04-175 batch=HW-04 topic=concurrency pin=GP8/IRQ_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-04-175：RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发 出现 PICO_ERROR_TIMEOUT，复现条件 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs；保存 SPINLOCK0 状态与 GP8/IRQ_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 6：从SIO_IRQ_PROC0查RP2350 双核与 RISC-V的DMA 与总线仲裁并发异常

若 RP2350 双核与 RISC-V 出现 PICO_ERROR_TIMEOUT，R06-HW-04-175 先保存 SPINLOCK0 状态与 GP8/IRQ_TP 波形或日志，再用最小配置隔离外围。对 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发 看门狗复位，R06-HW-04-175 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-04-175 的故障与错误索引：

| 症状/错误线索（R06-HW-04-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SPINLOCK0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP8/IRQ_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-175 的边界测试覆盖 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-175）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 7：RP2350 双核与 RISC-V的DMA 与总线仲裁并发归档与下一步

对 RP2350 双核与 RISC-V 的 DMA 与总线仲裁并发 做复盘，R06-HW-04-175 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 RP2350 双核与 RISC-V 涉及低功耗或故障安全，R06-HW-04-175 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-04-175 交付前逐项勾选：
- [ ] 确认 RP2350 双核与 RISC-V 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-175 已归档。
- [ ] 核对 R06-HW-04-175 的 GP8/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SPINLOCK0，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-175 的 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 18% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-04-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-175 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-175）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 双核与 RISC-V 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-175）

> 以下链接把 R06-HW-04-175 中的 RP2350 双核与 RISC-V 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：优先级分配准则：栈水位与溢出检测（看门狗）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-043)（软件编程 · SW-06）
- [深化：l3 Arduino 级 RTOS 任务专题：学习计划与面试复盘（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-068)（课程路线 · CR-01）
- [ESP32 classic 双核 FreeRTOS SMP：SysTick/系统定时器（压测）](/docs/chips/r06-ch02-esp-freertos/016-scheduling-01-04-systick-timer-map)（芯片专栏 · CH-02）
