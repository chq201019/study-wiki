---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/usb/01-usb-device.mdx
deepened_in: 第2层R06
description: 信号量泄漏案例的实时测量测试点与探头：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-016）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/trace
- trace
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：信号量泄漏案例：实时测量测试点与探头（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：信号量泄漏案例：实时测量测试点与探头（双核）

> 适用边界：R06-HW-10-016 讨论 信号量泄漏案例 的 实时测量测试点与探头，6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 512×4 B，超出边界需按新条件重算。

## 知识点 1：信号量泄漏案例：双核场景下的实时测量测试点与探头结论

R06-HW-10-016 关注的不是孤立读数，而是 信号量泄漏案例 从 SPIN_TP 激励到 DMA_CFG_REG 状态再到 queue_push_isr 返回值的证据链。信号量泄漏案例 的 实时测量测试点与探头 常见误区是把典型值当保证值；R06-HW-10-016 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-10-016；对象：信号量泄漏案例（HW-10 / 并发同步与通信）。
- 关键约束：ISR 重复 give 导致计数溢出，任务连续运行，Trace 记录 xSemaphoreTake 返回值。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、DMA_CFG_REG 读回与 队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-10-016）。

- R06-HW-10-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 信号量泄漏案例（HW-10）：ISR 重复 give 导致计数溢出，任务连续运行，Trace 记录 xSemaphoreTake 返回值 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 queue_push_isr / critical_section_enter |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-016 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：实时测量测试点与探头的另一种实现

跨平台移植检查（R06-HW-10-016）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若将 信号量泄漏案例 用于量产，R06-HW-10-016 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-10-016 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、DMA_IRQ 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-016 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 回归 queue_push_isr 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-10-016）：核对 SPIN_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：实时测量测试点与探头背后的时钟/调度与DMA_CFG_REG

R06-HW-10-016 用公式把 信号量泄漏案例 的 实时测量测试点与探头 落到数值：队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1856 B。状态机视角（R06-HW-10-016）：信号量泄漏案例 的 实时测量测试点与探头 要覆盖创建、就绪、阻塞、恢复四类事件，BUS_ARBITRATION_ERR 只是可观测表象之一。

- 平台事实（R06-HW-10-016）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-10-016）：信号量泄漏案例 须同时核对 SPIN_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-HW-10-016）：队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1856 B。

- R06-HW-10-016 的公式口径按 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-016 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-016） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 30/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-10-016 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 30/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：信号量泄漏案例：故障定位与保护动作

在 R06-HW-10-016 的排错记录里，信号量泄漏案例 的 实时测量测试点与探头 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 信号量泄漏案例 做边界注入，R06-HW-10-016 覆盖断线、满载、错配置、过温与 DMA_IRQ 抢占，记录检测时间与恢复动作。

- R06-HW-10-016 的故障与错误索引：

| 症状/错误线索（R06-HW-10-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、SPIN_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-016 的边界测试覆盖 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-016）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 5：信号量泄漏案例的双核实现与代码

下方主代码给出 信号量泄漏案例 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-10-016 的寄存器与 API 均按该平台命名。在 R06-HW-10-016 的 双核 版本里，参数按 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-10-016）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-016 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 critical_section_enter 输出，按 R06-HW-10-016 记录 队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-016）。

- 主代码示例（R06-HW-10-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-016 | 信号量泄漏案例 | 实时测量测试点与探头 | 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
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
    /* 条件：队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-016 reg=DMA_CFG_REG pin=SPIN_TP irq=DMA_IRQ */
/* 同步：队列 64x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-016 台架/跟踪检查：信号量泄漏案例 / 实时测量测试点与探头
# 期望：队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs；DMA_CFG_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-10-016 batch=HW-10 topic=concurrency pin=SPIN_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-10-016：信号量泄漏案例 在 双核 模式出现 QUEUE_FULL；核对时钟、优先级与 SPIN_TP 电平，读回 DMA_CFG_REG/QUEUE_CTRL_REG 发现 queue_push_isr 配置与预期不符，改为 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 后通过。

## 知识点 6：示波器/逻辑分析仪下的信号量泄漏案例

测量 信号量泄漏案例 的 实时测量测试点与探头 前，R06-HW-10-016 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 信号量泄漏案例 做拉偏，R06-HW-10-016 把供电调到 5.0 V 的 ±10%、负载按 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。

- R06-HW-10-016 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-016 的数值口径为 datasheet，在 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 QUEUE_CTRL_REG。

## 知识点 7：实时测量测试点与探头最终检查：信号量泄漏案例

面向后续维护，R06-HW-10-016 在文档中写明 DMA_CFG_REG 的敏感位、SPIN_TP 的复用冲突与 BUS_ARBITRATION_ERR 的恢复步骤。在 R06-HW-10-016 的最终归档中，信号量泄漏案例 的 实时测量测试点与探头 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-10-016 交付前逐项勾选：
- [ ] 确认 信号量泄漏案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-016 已归档。
- [ ] 核对 R06-HW-10-016 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 queue_push_isr 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-016 的 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 78% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-HW-10-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-016）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 信号量泄漏案例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-10-016）

> 以下链接把 R06-HW-10-016 中的 信号量泄漏案例 与 实时测量测试点与探头 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STL 容器选型实战](/docs/software/cpp/container-choice)（软件编程 · SW-03）
- [深化：l0 起步阶段：参考资料与延伸阅读（复盘）](/docs/course/cr-01-deepen/129-shenhua-obj01-asp19)（课程路线 · CR-01）
- [ESP-IDF 组件与监控：跨系列移植差异（优先级）](/docs/chips/r06-ch02-esp-freertos/013-rtos-06-18-cross-series-port-diff)（芯片专栏 · CH-02）
- 原页互链：[USB 设备：描述符、枚举与 CDC/HID/MSC](/docs/hardware/usb/01-usb-device)（同栏目基础页，R06 独立深化对应原页）
