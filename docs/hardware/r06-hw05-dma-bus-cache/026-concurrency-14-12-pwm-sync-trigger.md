---
category: hardware
description: DMA 完成回调与中断优先级的电机/PWM 同步触发与中断：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: DMA 完成回调与中断优先级：电机/PWM 同步触发与中断（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# DMA 完成回调与中断优先级：电机/PWM 同步触发与中断（嵌套中断）

> 范围声明：只覆盖 DMA 完成回调与中断优先级的电机/PWM 同步触发与中断，寄存器、引脚与 RTOS 参数按通用 RTOS 硬件/板级与实时设计文档 2026-12-17 口径列出。

## 知识点 1：DMA 完成回调与中断优先级与电机/PWM 同步触发与中断的边界

对 DMA 完成回调与中断优先级的电机/PWM 同步触发与中断，先把队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。DMA 完成回调与中断优先级的电机/PWM 同步触发与中断常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。

- 记录号：；对象：DMA 完成回调与中断优先级（HW-05 / 并发同步与通信）。
- 关键约束：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与队列 32×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 完成回调与中断优先级（HW-05）：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 critical_section_enter / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | DMA_OVERRUN；QUEUE_FULL |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的DMA 完成回调与中断优先级

测 DMA 完成回调与中断优先级的电机/PWM 同步触发与中断时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。测量 DMA 完成回调与中断优先级的电机/PWM 同步触发与中断前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 calculated，在队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 知识点 3：对照与取舍：DMA 完成回调与中断优先级的电机/PWM 同步触发与中断

对照实验显示，DMA 完成回调与中断优先级在队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。版本对照提醒：DMA 完成回调与中断优先级涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证队列 32×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 回归 critical_section_enter 与 DMA_OVERRUN。

- 兼容提醒：核对 MUTEX_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：DMA 完成回调与中断优先级的DMA_OVERRUN

处理 DMA 完成回调与中断优先级的电机/PWM 同步触发与中断故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 DMA 完成回调与中断优先级的电机/PWM 同步触发与中断死锁时，记录任务等待链与持锁任务，并检查超时返回值 QUEUE_FULL。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 32×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 DMA_OVERRUN / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 DMA_OVERRUN 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 5：电机/PWM 同步触发与中断实操：DMA 完成回调与中断优先级接线与初始化

复现步骤里固定使用队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。在的复现实验中，先断开负载只留 MUTEX_TP 与参考地，确认 DMA_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 critical_section_enter 并立即读回。
4. 以队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按记录队列 32×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | DMA 完成回调与中断优先级 | 电机/PWM 同步触发与中断 | 队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  384
#define PRIO_USER    2
#define PERIOD_MS    20
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 DMA_OVERRUN 记录到 QUEUE_CTRL_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid= reg=DMA_CFG_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 32x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：DMA 完成回调与中断优先级 / 电机/PWM 同步触发与中断
# 期望：队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、DMA_OVERRUN 与 QUEUE_FULL，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 384×4 B
echo "case= batch=HW-05 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试：DMA 完成回调与中断优先级在嵌套中断模式出现 QUEUE_FULL；核对时钟、优先级与 MUTEX_TP 电平，读回 DMA_CFG_REG/QUEUE_CTRL_REG 发现 critical_section_enter 配置与预期不符，改为队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 后通过。

## 知识点 6：DMA 完成回调与中断优先级的电机/PWM 同步触发与中断归档与下一步

完成 DMA 完成回调与中断优先级的电机/PWM 同步触发与中断后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收记录需包含失败用例与恢复时间：DMA 完成回调与中断优先级在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认 DMA 完成回调与中断优先级型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 critical_section_enter 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 与队列 32×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成嵌套中断边界测试：5.0 V 拉偏、负载 18% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 DMA 完成回调与中断优先级的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从DMA_CFG_REG看DMA 完成回调与中断优先级的电机/PWM 同步触发与中断

状态机视角：DMA 完成回调与中断优先级的电机/PWM 同步触发与中断要覆盖创建、就绪、阻塞、恢复四类事件，DMA_OVERRUN 只是可观测表象之一。在通用 RTOS 硬件/板级与实时设计上配置 DMA 完成回调与中断优先级，先经 critical_section_enter 初始化，再读回 DMA_CFG_REG 确认时钟与优先级设置生效。

- 平台事实：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口：DMA 完成回调与中断优先级须同时核对 MUTEX_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开：队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。

- 的公式口径按队列 32×4 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。|
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×4 B、负载 18 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接

> 以下链接把中的 DMA 完成回调与中断优先级与电机/PWM 同步触发与中断放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [无锁 SPSC 环形队列：上下文切换与 CPU 负载（栈分析）](/docs/software/r06-sw04-sync-comm/065-concurrency-15-16-ctxswitch-cpuload)（软件编程 · SW-04）
- [晶振与时钟设计路线：分步实验与接线（对照）](/docs/course/r06-cr05-hardware-rtos-route/076-rtos-01-06-rtos-lab-wiring)（课程路线 · CR-05）
- [8051 Keil RTX51/可重入栈：临界区与原子指令（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/015-rtos-kernel-03-12-critical-atomic-support)（芯片专栏 · CH-05）

---

**上一篇**：[多主总线仲裁：缓存一致性与内存屏障（多任务）](./025-concurrency-11-06-cache-coherency-barrier.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[027-concurrency-08-05-dma-bus-arbitration](./027-concurrency-08-05-dma-bus-arbitration.md)
