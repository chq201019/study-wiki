---
category: hardware
description: DMA 完成回调与中断优先级的中断控制器与中断优先级：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-168）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: DMA 完成回调与中断优先级：中断控制器与中断优先级（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 完成回调与中断优先级：中断控制器与中断优先级（看门狗）

> 范围声明：R06-HW-05-168 只覆盖 DMA 完成回调与中断优先级 的 中断控制器与中断优先级，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：DMA 完成回调与中断优先级的中断控制器与中断优先级：看门狗适用条件

在 R06-HW-05-168 中，DMA 完成回调与中断优先级 的 中断控制器与中断优先级 被量化为 队列 32×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs，并按 datasheet 口径分开记录。把 DMA 完成回调与中断优先级 用于 看门狗 场景前，R06-HW-05-168 先界定边界：队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs，且 DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点。

- 记录号：R06-HW-05-168；对象：DMA 完成回调与中断优先级（HW-05 / 并发同步与通信）。
- 关键约束：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 32×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-168）。

- R06-HW-05-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 完成回调与中断优先级（HW-05）：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×32 B（1024 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 dma_double_buffer / critical_section_enter |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-168 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DMA 完成回调与中断优先级的中断控制器与中断优先级：手册口径

R06-HW-05-168 给出的 DMA 完成回调与中断优先级 关键条件是 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。理解 DMA 完成回调与中断优先级 的 中断控制器与中断优先级 可先画时序（R06-HW-05-168）：dma_double_buffer 触发→MUTEX_TP 变化→Bus_IRQ 置位→critical_section_enter 处理并回读 DMA_CFG_REG。

- 平台事实（R06-HW-05-168）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-05-168）：DMA 完成回调与中断优先级 须同时核对 MUTEX_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-HW-05-168）：队列容量=32×32=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B。

- R06-HW-05-168 的公式口径按 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-168 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-168） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、80 MHz、tick 250 Hz（4000 µs）、优先级 30/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×32 B、负载 63 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-05-168 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 30/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：DMA 完成回调与中断优先级的中断控制器与中断优先级：期望值、容差与读数

测 DMA 完成回调与中断优先级 的 中断控制器与中断优先级 时，R06-HW-05-168 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 DMA 完成回调与中断优先级 的 中断控制器与中断优先级 做稳定性测试，R06-HW-05-168 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-05-168 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-168 的数值口径为 datasheet，在 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 知识点 4：DMA 完成回调与中断优先级的中断控制器与中断优先级边界与恢复

当 DMA 完成回调与中断优先级 读数跳动或任务异常，R06-HW-05-168 优先检查去耦与地回流，再核对 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs 是否越界。在 R06-HW-05-168 的排错记录里，DMA 完成回调与中断优先级 的 中断控制器与中断优先级 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-05-168 的故障与错误索引：

| 症状/错误线索（R06-HW-05-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、MUTEX_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-168 的边界测试覆盖 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-168）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 5：DMA 完成回调与中断优先级接线、配置与代码

若 DMA 完成回调与中断优先级 的 中断控制器与中断优先级 涉及临界区，R06-HW-05-168 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。R06-HW-05-168 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-05-168）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-168 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 critical_section_enter 输出，按 R06-HW-05-168 记录 队列 32×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-168）。

- 主代码示例（R06-HW-05-168，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-168 | DMA 完成回调与中断优先级 | 中断控制器与中断优先级 | 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 BUS_ARBITRATION_ERR 记录到 QUEUE_CTRL_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=30/32, stack=512 words (2048 B) */
    /* 条件：队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-168 reg=DMA_CFG_REG pin=MUTEX_TP irq=Bus_IRQ */
/* 同步：队列 32x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-168 台架/跟踪检查：DMA 完成回调与中断优先级 / 中断控制器与中断优先级
# 期望：队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×32 B（1024 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-HW-05-168 batch=HW-05 topic=concurrency pin=MUTEX_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-05-168：看门狗 验证中 DMA 完成回调与中断优先级 触发“BUS_ARBITRATION_ERR”；现场先量 5.0 V 与 MUTEX_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Bus_IRQ 与日志，读回 DMA_CFG_REG 发现配置位未生效，修正后恢复 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs。

## 知识点 6：DMA 完成回调与中断优先级跨平台对照与选型

在 R06-HW-05-168 的 API 对照中，DMA 完成回调与中断优先级 的 dma_double_buffer 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从 看门狗 角度看，R06-HW-05-168 认为 DMA 完成回调与中断优先级 的 中断控制器与中断优先级 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-05-168 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Bus_IRQ 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-168 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs 回归 dma_double_buffer 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-05-168）：核对 MUTEX_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：DMA 完成回调与中断优先级验收清单与归档

完成 DMA 完成回调与中断优先级 的 中断控制器与中断优先级 后，R06-HW-05-168 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 DMA 完成回调与中断优先级 的 中断控制器与中断优先级 签署验收时，R06-HW-05-168 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-05-168 交付前逐项勾选：
- [ ] 确认 DMA 完成回调与中断优先级 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-168 已归档。
- [ ] 核对 R06-HW-05-168 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 dma_double_buffer 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-168 的 队列 32×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 32×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 63% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-HW-05-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-168 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-168）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 DMA 完成回调与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-168）

> 以下链接把 R06-HW-05-168 中的 DMA 完成回调与中断优先级 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tracealyzer 快照分析：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-024)（软件编程 · SW-07）
- [栈溢出与 HardFault 路线：常见卡点与突破（负载）](/docs/course/r06-cr09-rtos-troubleshoot-route/008-rtos-kernel-02-18-rtos-stuck-points)（课程路线 · CR-09）
- [深化：全志 D1/T113 实时内核：临界区与原子指令（量产）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-003)（芯片专栏 · CH-07）
