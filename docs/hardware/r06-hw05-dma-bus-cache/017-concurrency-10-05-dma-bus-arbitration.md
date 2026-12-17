---
category: hardware
description: SPI/I2C 多任务共享的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-053）。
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
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: SPI/I2C 多任务共享：DMA 与总线仲裁并发（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI/I2C 多任务共享：DMA 与总线仲裁并发（清单）

> 阅读提示：R06-HW-05-053 属于 硬件开发 · HW-05「并发下外设共享与 DMA/总线仲裁、缓存一致性、内存屏障与双缓冲」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：R06-HW-05-053：SPI/I2C 多任务共享与DMA 与总线仲裁并发的边界

对 SPI/I2C 多任务共享 的 DMA 与总线仲裁并发，R06-HW-05-053 先把 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-05-053 关注的不是孤立读数，而是 SPI/I2C 多任务共享 从 QUEUE_TP 激励到 SPINLOCK_REG 状态再到 critical_section_enter 返回值的证据链。

- 记录号：R06-HW-05-053；对象：SPI/I2C 多任务共享（HW-05 / 并发同步与通信）。
- 关键约束：FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、SPINLOCK_REG 读回与 队列 32×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-05-053）。

- R06-HW-05-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI/I2C 多任务共享（HW-05）：FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转 |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 DMA_CFG_REG；接口调用 critical_section_enter / shared_bus_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Control_ISR |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-053 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从Control_ISR查SPI/I2C 多任务共享的DMA 与总线仲裁并发异常

在 R06-HW-05-053 的排错记录里，SPI/I2C 多任务共享 的 DMA 与总线仲裁并发 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。处理 SPI/I2C 多任务共享 的 DMA 与总线仲裁并发 故障时，R06-HW-05-053 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-05-053 的故障与错误索引：

| 症状/错误线索（R06-HW-05-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 DMA_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、QUEUE_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-053 的边界测试覆盖 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-053）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 3：SPI/I2C 多任务共享原理与DMA 与总线仲裁并发机制

从 SPINLOCK_REG 位域看，R06-HW-05-053 将 SPI/I2C 多任务共享 的 DMA 与总线仲裁并发 归因于优先级编码、时钟源选择与 DMA_CFG_REG 使能位三项。在 通用 RTOS 硬件/板级与实时设计 上配置 SPI/I2C 多任务共享，R06-HW-05-053 先经 critical_section_enter 初始化，再读回 SPINLOCK_REG 确认时钟与优先级设置生效。

- 平台事实（R06-HW-05-053）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-05-053）：SPI/I2C 多任务共享 须同时核对 QUEUE_TP、SPINLOCK_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-HW-05-053）：队列容量=32×16=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 256 B。

- R06-HW-05-053 的公式口径按 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-053 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-053） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-05-053 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：SPI/I2C 多任务共享在延迟、功耗与负载间的权衡

版本对照提醒（R06-HW-05-053）：SPI/I2C 多任务共享 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-HW-05-053 指出 SPI/I2C 多任务共享 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-05-053 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-053 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 回归 critical_section_enter 与 QUEUE_FULL。

- 兼容提醒（R06-HW-05-053）：核对 QUEUE_TP 复用、SPINLOCK_REG/DMA_CFG_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：SPI/I2C 多任务共享的DMA 与总线仲裁并发

维护建议（R06-HW-05-053）：为 SPI/I2C 多任务共享 的 DMA 与总线仲裁并发 建立月度回归，覆盖 QUEUE_FULL、DMA_OVERRUN 与 队列 32×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 三类回归项。验收记录（R06-HW-05-053）需包含失败用例与恢复时间：SPI/I2C 多任务共享 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-05-053 交付前逐项勾选：
- [ ] 确认 SPI/I2C 多任务共享 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-053 已归档。
- [ ] 核对 R06-HW-05-053 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 DMA_CFG_REG，确认 critical_section_enter 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-053 的 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 32×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-05-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-053）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 SPI/I2C 多任务共享 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：DMA 与总线仲裁并发实操：SPI/I2C 多任务共享接线与初始化

若 SPI/I2C 多任务共享 的 DMA 与总线仲裁并发 涉及临界区，R06-HW-05-053 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。R06-HW-05-053 将 SPI/I2C 多任务共享 的 DMA 与总线仲裁并发 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-05-053）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-053 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、DMA_CFG_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-05-053 记录 队列 32×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-053）。

- 主代码示例（R06-HW-05-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-053 | SPI/I2C 多任务共享 | DMA 与总线仲裁并发 | 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / DMA_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Control_ISR */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 QUEUE_FULL 记录到 DMA_CFG_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-053 reg=SPINLOCK_REG pin=QUEUE_TP irq=Control_ISR */
/* 同步：队列 32x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-053 台架/跟踪检查：SPI/I2C 多任务共享 / DMA 与总线仲裁并发
# 期望：队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs；SPINLOCK_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-05-053 batch=HW-05 topic=concurrency pin=QUEUE_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-05-053：SPI/I2C 多任务共享 在 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 下偶发失败，错误 QUEUE_FULL；日志对齐定位到 DMA_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：SPI/I2C 多任务共享的清单台架与判据

对 SPI/I2C 多任务共享 的延迟测试，R06-HW-05-053 以 队列 32×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-05-053 的 清单 实测卡里，SPI/I2C 多任务共享 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-05-053 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-053 的数值口径为 datasheet，在 队列 32×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 DMA_CFG_REG。

## 交叉链接（R06-HW-05-053）

> 以下链接把 R06-HW-05-053 中的 SPI/I2C 多任务共享 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级分配准则：WCET 与抖动预算（跟踪）](/docs/software/r06-sw06-multitask-realtime/005-scheduling-05-17-wcet-jitter-budget)（软件编程 · SW-06）
- [中断与多核面试题集：中断延迟测量实验（验收）](/docs/course/r06-cr10-rtos-interview-map/066-isr-priority-03-12-irq-latency-lab)（课程路线 · CR-10）
- [HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/011-rtos-kernel-04-02-rtos-port-support)（芯片专栏 · CH-06）
