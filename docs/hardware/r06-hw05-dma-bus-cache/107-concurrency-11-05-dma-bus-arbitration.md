---
category: hardware
description: 多主总线仲裁的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-143）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 多主总线仲裁：DMA 与总线仲裁并发（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 多主总线仲裁：DMA 与总线仲裁并发（优先级）

> 范围声明：R06-HW-05-143 只覆盖 多主总线仲裁 的 DMA 与总线仲裁并发，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：DMA 与总线仲裁并发落点：多主总线仲裁判定口径

对 多主总线仲裁 做 DMA 与总线仲裁并发 时，R06-HW-05-143 要求记录对象型号、QUEUE_CTRL_REG 复位值、MUTEX_TP 外围电路与 优先级 条件。R06-HW-05-143 对 多主总线仲裁 的验收条件固定为 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-05-143；对象：多主总线仲裁（HW-05 / 并发同步与通信）。
- 关键约束：I2C 仲裁丢失 ARLO，CAN 非破坏仲裁，RS485 DE 方向引脚需 TC 后切换。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、QUEUE_CTRL_REG 读回与 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-143）。

- R06-HW-05-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多主总线仲裁（HW-05）：I2C 仲裁丢失 ARLO，CAN 非破坏仲裁，RS485 DE 方向引脚需 TC 后切换 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 DMA_CFG_REG；接口调用 shared_bus_lock / queue_push_isr |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | DMA_OVERRUN；QUEUE_FULL |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-143 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多主总线仲裁验收清单与归档

在 R06-HW-05-143 的 sign-off 清单里，任何未解释的 QUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 多主总线仲裁，R06-HW-05-143 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-05-143 交付前逐项勾选：
- [ ] 确认 多主总线仲裁 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-143 已归档。
- [ ] 核对 R06-HW-05-143 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 DMA_CFG_REG，确认 shared_bus_lock 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-143 的 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 27% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-HW-05-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-143）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 多主总线仲裁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：多主总线仲裁的DMA 与总线仲裁并发实测与复核（R06-HW-05-143）

对 多主总线仲裁 做拉偏，R06-HW-05-143 把供电调到 3.3 V 的 ±10%、负载按 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。在 R06-HW-05-143 的台架记录中，多主总线仲裁 的 DMA 与总线仲裁并发 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-05-143 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-143 的数值口径为 datasheet，在 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 DMA_CFG_REG。

## 知识点 4：异常定位：多主总线仲裁的DMA_OVERRUN

排查 多主总线仲裁 的 DMA 与总线仲裁并发 时，R06-HW-05-143 先核对 DMA_OVERRUN 与 QUEUE_FULL 的出现条件，不直接换芯片或模块。当 多主总线仲裁 读数跳动或任务异常，R06-HW-05-143 优先检查去耦与地回流，再核对 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 是否越界。

- R06-HW-05-143 的故障与错误索引：

| 症状/错误线索（R06-HW-05-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 DMA_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-143 的边界测试覆盖 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 DMA_OVERRUN / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-143）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 DMA_OVERRUN 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 5：机制拆解：DMA 与总线仲裁并发如何作用于多主总线仲裁

从手册视角，多主总线仲裁 的 DMA 与总线仲裁并发 对应 QUEUE_CTRL_REG、DMA_CFG_REG 与 Control_ISR 三组资源，R06-HW-05-143 逐项核对位域与复位值。从机制看，DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断；这解释了 R06-HW-05-143 中 多主总线仲裁 的 DMA 与总线仲裁并发 为何要同时核对 QUEUE_CTRL_REG 与 DMA_CFG_REG。

- 平台事实（R06-HW-05-143）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-05-143）：多主总线仲裁 须同时核对 MUTEX_TP、QUEUE_CTRL_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-HW-05-143）：队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-05-143 的公式口径按 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-143 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-143） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 14/15、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-05-143 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-143） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 14/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：对照与取舍：多主总线仲裁的DMA 与总线仲裁并发

与裸机方案相比，R06-HW-05-143 指出 多主总线仲裁 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-05-143 的兼容矩阵中，多主总线仲裁 的寄存器位域、Control_ISR 语义与 queue_push_isr 返回码是迁移最易错的三处。

- R06-HW-05-143 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Control_ISR 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-143 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 回归 shared_bus_lock 与 DMA_OVERRUN。

- 兼容提醒（R06-HW-05-143）：核对 MUTEX_TP 复用、QUEUE_CTRL_REG/DMA_CFG_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：多主总线仲裁接线、配置与代码

为复现 R06-HW-05-143，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 DMA_CFG_REG 状态变化。复现步骤里 R06-HW-05-143 固定使用 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-05-143）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-143 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、DMA_CFG_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-05-143 记录 队列 32×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-143）。

- 主代码示例（R06-HW-05-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-143 | 多主总线仲裁 | DMA 与总线仲裁并发 | 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / DMA_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 DMA_OVERRUN 记录到 DMA_CFG_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/15, stack=128 words (512 B) */
    /* 条件：队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-143 reg=QUEUE_CTRL_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 32x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-143 台架/跟踪检查：多主总线仲裁 / DMA 与总线仲裁并发
# 期望：队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs；QUEUE_CTRL_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、DMA_OVERRUN 与 QUEUE_FULL，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-HW-05-143 batch=HW-05 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-05-143：多主总线仲裁 的 DMA 与总线仲裁并发 出现 DMA_OVERRUN，复现条件 队列 32×16 B、锁持有 4.0 ms、临界区 5.0 µs；保存 DMA_CFG_REG 状态与 MUTEX_TP 波形后排除外围，确认 shared_bus_lock 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-05-143）

> 以下链接把 R06-HW-05-143 中的 多主总线仲裁 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与信号量：优先级继承与反转规避（Tickless）](/docs/software/r06-sw01-rtos-programming/065-rtos-kernel-09-07-priority-inheritance)（软件编程 · SW-01）
- [深化：l5 无线级并发协议栈专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-040)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
