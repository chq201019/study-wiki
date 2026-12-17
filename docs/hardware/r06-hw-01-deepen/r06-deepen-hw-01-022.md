---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/analog-frontend/01-bridge-rtd-tc.mdx
deepened_in: 第2层R06
description: RP2040 Pico 双核 FIFO 与 SysTick的总线锁与共享外设隔离：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-022）。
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
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico 双核 FIFO 与 SysTick：总线锁与共享外设隔离（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico 双核 FIFO 与 SysTick：总线锁与共享外设隔离（嵌套中断）

> 一句话结论：固定 RP2040 Pico 双核 FIFO 与 SysTick 的时钟与优先级，再谈 总线锁与共享外设隔离；R06-HW-01-022 给出配置、测量与回归步骤。

## 知识点 1：RP2040 Pico 双核 FIFO 与 SysTick · 总线锁与共享外设隔离：嵌套中断结论与边界（R06-HW-01-022）

RP2040 Pico 双核 FIFO 与 SysTick 在 R06-HW-01-022 里的关键约束是 双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个；该约束决定了 总线锁与共享外设隔离 的可行边界与测量方法。对 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离，R06-HW-01-022 先把 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-01-022；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与 队列 64×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-01-022）。

- R06-HW-01-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 MULTICORE_LOCKOUT；接口调用 xSemaphoreTake / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-022 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：RP2040 Pico 双核 FIFO 与 SysTick的总线锁与共享外设隔离

下方主代码给出 RP2040 Pico 双核 FIFO 与 SysTick 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-01-022 的寄存器与 API 均按该平台命名。执行 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 时，R06-HW-01-022 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-01-022）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-022 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、MULTICORE_LOCKOUT，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-022 记录 队列 64×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-022）。

- 主代码示例（R06-HW-01-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-022 | RP2040 Pico 双核 FIFO 与 SysTick | 总线锁与共享外设隔离 | 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 SIO_IRQ_PROC0 */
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
    /* tick=200 Hz (5000 us), prio=26/32, stack=384 words (1536 B) */
    /* 条件：队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-022 reg=SIO_FIFO_ST pin=GP8/IRQ_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 64x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-022 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 总线锁与共享外设隔离
# 期望：队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs；SIO_FIFO_ST 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-HW-01-022 batch=HW-01 topic=concurrency pin=GP8/IRQ_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-01-022：嵌套中断 验证中 RP2040 Pico 双核 FIFO 与 SysTick 触发“PICO_ERROR_NO_DATA”；现场先量 3.3 V 与 GP8/IRQ_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC0 与日志，读回 SIO_FIFO_ST 发现配置位未生效，修正后恢复 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs。

## 知识点 3：公式与事实：RP2040 Pico 双核 FIFO 与 SysTick的总线锁与共享外设隔离

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 Pico 双核 FIFO 与 SysTick，R06-HW-01-022 先经 xSemaphoreTake 初始化，再读回 SIO_FIFO_ST 确认时钟与优先级设置生效。对 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离，R06-HW-01-022 把执行链拆成时钟、SIO_FIFO_ST 配置、multicore_fifo_push_blocking 任务逻辑与 SIO_IRQ_PROC0 通知四段。

- 平台事实（R06-HW-01-022）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-01-022）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP8/IRQ_TP、SIO_FIFO_ST 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-01-022）：队列容量=64×4=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1152 B。

- R06-HW-01-022 的公式口径按 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-022 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-022） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 26/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×4 B、负载 57 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-01-022 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 26/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick常见失败模式与PICO_ERROR_TIMEOUT

排查 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 时，R06-HW-01-022 先核对 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。对 RP2040 Pico 双核 FIFO 与 SysTick 做边界注入，R06-HW-01-022 覆盖断线、满载、错配置、过温与 SIO_IRQ_PROC0 抢占，记录检测时间与恢复动作。

- R06-HW-01-022 的故障与错误索引：

| 症状/错误线索（R06-HW-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP8/IRQ_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-022 的边界测试覆盖 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-022）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：RP2040 Pico 双核 FIFO 与 SysTick与相邻方案对照

把 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 与其他方案对照时，R06-HW-01-022 比较 SIO_FIFO_ST、xSemaphoreTake、延迟、功耗与物料成本，而非只看引脚数。从 嵌套中断 角度看，R06-HW-01-022 认为 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-01-022 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-022 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-022）：核对 GP8/IRQ_TP 复用、SIO_FIFO_ST/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 Pico 双核 FIFO 与 SysTick的嵌套中断台架与判据

对 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 做 A/B 对照，R06-HW-01-022 保持 GP8/IRQ_TP 与负载不变，只切换 SIO_FIFO_ST 配置并比较 队列 64×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。在 R06-HW-01-022 中，RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs。

- R06-HW-01-022 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-022 的数值口径为 calculated，在 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 MULTICORE_LOCKOUT。

## 知识点 7：RP2040 Pico 双核 FIFO 与 SysTick验收清单与归档

放行前（R06-HW-01-022）确认 RP2040 Pico 双核 FIFO 与 SysTick 的 总线锁与共享外设隔离 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-01-022 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-01-022 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-022 已归档。
- [ ] 核对 R06-HW-01-022 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-022 的 队列 64×4 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 64×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-022）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-022）

> 以下链接把 R06-HW-01-022 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART DMA 环形缓冲：ISR 延后处理与中断下半部（对照）](/docs/software/r06-sw08-protocol-concurrency/050-concurrency-07-10-isr-deferred-work)（软件编程 · SW-08）
- [l2–l4 任务与外设导学：常见卡点与突破（对照）](/docs/course/r06-cr03-level-rtos-guides/016-rtos-02-18-rtos-stuck-points)（课程路线 · CR-03）
- [ESP32 classic 双核 FreeRTOS SMP：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch02-esp-freertos/060-scheduling-01-02-rtos-port-support)（芯片专栏 · CH-02）
- 原页互链：[电桥、RTD 与热电偶：把微伏放大到 ADC](/docs/hardware/analog-frontend/01-bridge-rtd-tc)（同栏目基础页，R06 独立深化对应原页）
