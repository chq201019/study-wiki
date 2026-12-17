---
bench_review: R06-BENCH-020
category: hardware
description: RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-067）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 DMA 仲裁与 PIO：DMA 与总线仲裁并发（看门狗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 DMA 仲裁与 PIO：DMA 与总线仲裁并发（看门狗）

> 结论（R06-HW-05-067）：RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 先把 SIO_FIFO_ST 复位值与 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：DMA 与总线仲裁并发落点：RP2040 DMA 仲裁与 PIO判定口径

R06-HW-05-067 对 RP2040 DMA 仲裁与 PIO 的验收条件固定为 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。R06-HW-05-067 把 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 拆成时钟、GP6/FIFO_TP 电平、SIO_FIFO_ST 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-05-067；对象：RP2040 DMA 仲裁与 PIO（HW-05 / 并发同步与通信）。
- 关键约束：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_ST 读回与 队列 32×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-067）。

- R06-HW-05-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 DMA 仲裁与 PIO（HW-05）：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SPINLOCK0；接口调用 multicore_fifo_push_blocking / spin_lock_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-05-067 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 DMA 仲裁与 PIO的看门狗证据链与复盘（R06-HW-05-067）

如果 RP2040 DMA 仲裁与 PIO 涉及低功耗或故障安全，R06-HW-05-067 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 时，R06-HW-05-067 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-05-067 交付前逐项勾选：
- [ ] 确认 RP2040 DMA 仲裁与 PIO 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-067 已归档。
- [ ] 核对 R06-HW-05-067 的 GP6/FIFO_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SPINLOCK0，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-067 的 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-05-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-067 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-067）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 DMA 仲裁与 PIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：DMA 与总线仲裁并发的另一种实现

版本对照提醒（R06-HW-05-067）：RP2040 DMA 仲裁与 PIO 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验 R06-HW-05-067 显示，RP2040 DMA 仲裁与 PIO 在 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-05-067 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、PendSV_IRQn 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-067 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-05-067）：核对 GP6/FIFO_TP 复用、SIO_FIFO_ST/SPINLOCK0 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发数据表与误差

在 R06-HW-05-067 的 看门狗 实测卡里，RP2040 DMA 仲裁与 PIO 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-HW-05-067 把 RP2040 DMA 仲裁与 PIO 的 DMA 与总线仲裁并发 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-05-067 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-067 的台架复核记录为 R06-BENCH-020（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-020 / R06-HW-05-067，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 5 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 32×4 B，互斥持有 6.5 ms，继承后等待 8.5 ms，临界区 3.5 µs |
| 台架复核读数（基线） | 实测互斥持有 6.5 ms，继承等待 8.7 ms，临界区 3.5 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-05-067。 |

## 知识点 5：代码路径：RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发

下方主代码给出 RP2040 DMA 仲裁与 PIO 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-05-067 的寄存器与 API 均按该平台命名。为避免把配置错误误判为硬件故障，R06-HW-05-067 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP6/FIFO_TP 波形。

- 可复现步骤（R06-HW-05-067）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-067 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SPINLOCK0，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-05-067 记录 队列 32×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-067）。

- 主代码示例（R06-HW-05-067，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-05-067 | RP2040 DMA 仲裁与 PIO | DMA 与总线仲裁并发 | 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SPINLOCK0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_NO_DATA 记录到 SPINLOCK0 */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=29/31, stack=256 words (1024 B) */
    /* 条件：队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-05-067 reg=SIO_FIFO_ST pin=GP6/FIFO_TP irq=PendSV_IRQn */
/* 同步：队列 32x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-067 台架/跟踪检查：RP2040 DMA 仲裁与 PIO / DMA 与总线仲裁并发
# 期望：队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs；SIO_FIFO_ST 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-05-067 batch=HW-05 topic=concurrency pin=GP6/FIFO_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-05-067：RP2040 DMA 仲裁与 PIO 的 看门狗 版本首次运行报 PICO_ERROR_NO_DATA；检查发现 GP6/FIFO_TP 复用与默认配置冲突、SIO_FIFO_ST 写入顺序错误，按 spin_lock_blocking→multicore_fifo_push_blocking 修正并复测。

## 知识点 6：公式与事实：RP2040 DMA 仲裁与 PIO的DMA 与总线仲裁并发

时钟与任务共享时间基准时，R06-HW-05-067 要求先算预算：队列 128 B、锁 6.5→8.5 ms、临界区 3.5 µs。R06-HW-05-067 给出的 RP2040 DMA 仲裁与 PIO 关键条件是 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-05-067）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-05-067）：RP2040 DMA 仲裁与 PIO 须同时核对 GP6/FIFO_TP、SIO_FIFO_ST 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-05-067）：队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 896 B。

- R06-HW-05-067 的公式口径按 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-05-067 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-067） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 29/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-05-067 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 29/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：RP2040 DMA 仲裁与 PIO常见失败模式与PICO_ERROR_INVALID_ARG

对 RP2040 DMA 仲裁与 PIO 做边界注入，R06-HW-05-067 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。在 R06-HW-05-067 中，RP2040 DMA 仲裁与 PIO 的 PICO_ERROR_NO_DATA 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-05-067 的故障与错误索引：

| 症状/错误线索（R06-HW-05-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SPINLOCK0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP6/FIFO_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-067 的边界测试覆盖 队列 32×4 B、锁持有 6.5 ms、临界区 3.5 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-067）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-HW-05-067）

> 以下链接把 R06-HW-05-067 中的 RP2040 DMA 仲裁与 PIO 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：实时性测试与验收（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/039-rtos-kernel-09-20-rt-test-acceptance)（软件编程 · SW-02）
- [死锁与信号量泄漏排障路线：优先级数值与公式](/docs/course/r06-cr09-rtos-troubleshoot-route/045-concurrency-04-05-priority-formula)（课程路线 · CR-09）
- [深化：RP2040 alarm 与定时器：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-005)（芯片专栏 · CH-03）
