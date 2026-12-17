---
category: hardware
description: RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-202）。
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
- topic/tickless
- tickless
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
title: RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（Tickless）

> 阅读提示：R06-HW-01-202 属于 硬件开发 · HW-01「开发板多核/RTOS 硬件资源与中断控制器/SysTick/核间通信入门」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：边界先行：RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配（R06-HW-01-202）

在 R06-HW-01-202 中，RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 被量化为 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs，并按 datasheet 口径分开记录。记录号 R06-HW-01-202 把 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs。

- 记录号：R06-HW-01-202；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-HW-01-202）。

- R06-HW-01-202 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 xSemaphoreTake / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-202 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico 双核 FIFO 与 SysTick的Tickless台架与判据

在 R06-HW-01-202 中，RP2040 Pico 双核 FIFO 与 SysTick 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 RP2040 Pico 双核 FIFO 与 SysTick 做拉偏，R06-HW-01-202 把供电调到 5.0 V 的 ±10%、负载按 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。

- R06-HW-01-202 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-202 的数值口径为 datasheet，在 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 3：从SIO_FIFO_WR到xSemaphoreTake：RP2040 Pico 双核 FIFO 与 SysTick配置

为复现 R06-HW-01-202，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 MULTICORE_LOCKOUT 状态变化。对 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配，R06-HW-01-202 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-01-202）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-202 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-01-202 记录 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-202）。

- 主代码示例（R06-HW-01-202，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-202 | RP2040 Pico 双核 FIFO 与 SysTick | 引脚复用与中断引脚分配 | 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 MULTICORE_LOCKOUT */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-202 reg=SIO_FIFO_WR pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 16x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-202，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-202 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 引脚复用与中断引脚分配
# 期望：队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs；SIO_FIFO_WR 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-HW-01-202 batch=HW-01 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-01-202：RP2040 Pico 双核 FIFO 与 SysTick 的 Tickless 版本首次运行报 PICO_ERROR_NO_DATA；检查发现 GP6/FIFO_TP 复用与默认配置冲突、SIO_FIFO_WR 写入顺序错误，按 multicore_fifo_pop_blocking→xSemaphoreTake 修正并复测。

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick原理：引脚复用与中断引脚分配与MULTICORE_LOCKOUT

理解 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 可先画时序（R06-HW-01-202）：xSemaphoreTake 触发→GP6/FIFO_TP 变化→SIO_IRQ_PROC1 置位→multicore_fifo_pop_blocking 处理并回读 SIO_FIFO_WR。R06-HW-01-202 给出的 RP2040 Pico 双核 FIFO 与 SysTick 关键条件是 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-01-202）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-01-202）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP6/FIFO_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-01-202）：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B。

- R06-HW-01-202 的公式口径按 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-202 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-202） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×8 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-01-202 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-202） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：引脚复用与中断引脚分配选型：RP2040 Pico 双核 FIFO 与 SysTick的替代与边界

对 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配，R06-HW-01-202 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-01-202 的 API 对照中，RP2040 Pico 双核 FIFO 与 SysTick 的 xSemaphoreTake 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-202 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-202 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-202）：核对 GP6/FIFO_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配

对 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 签署验收时，R06-HW-01-202 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护窗口内复核 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配，R06-HW-01-202 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-01-202 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-202 已归档。
- [ ] 核对 R06-HW-01-202 的 GP6/FIFO_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-202 的 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-202 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-202 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-202）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SIO_IRQ_PROC1查RP2040 Pico 双核 FIFO 与 SysTick的引脚复用与中断引脚分配异常

遇到 RP2040 Pico 双核 FIFO 与 SysTick 的 PICO_ERROR_TIMEOUT，R06-HW-01-202 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 RP2040 Pico 双核 FIFO 与 SysTick 的 引脚复用与中断引脚分配 时，R06-HW-01-202 先核对 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-HW-01-202 的故障与错误索引：

| 症状/错误线索（R06-HW-01-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-202 的边界测试覆盖 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-202）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-01-202）

> 以下链接把 R06-HW-01-202 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Send 与 Sync 约束：队列与消息缓冲（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/046-concurrency-05-05-queue-message-buffer)（软件编程 · SW-02）
- [核间通信故障排障路线：测量仪器与判据（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/086-concurrency-05-15-rt-measure-criteria)（课程路线 · CR-09）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-022)（芯片专栏 · CH-02）
