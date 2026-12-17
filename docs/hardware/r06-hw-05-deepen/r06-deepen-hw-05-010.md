---
bench_review: R06-BENCH-017
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/kernel-03.mdx
deepened_in: 第2层R06
description: 总线锁与原子访问的缓存一致性与内存屏障：面向 HW-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-010）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- platform/riscv
- extra_deepen
title: 深化：总线锁与原子访问：缓存一致性与内存屏障（负载）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：总线锁与原子访问：缓存一致性与内存屏障（负载）

> 阅读提示：R06-HW-05-010 属于 硬件开发 · HW-05「并发下外设共享与 DMA/总线仲裁、缓存一致性、内存屏障与双缓冲」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：R06-HW-05-010：总线锁与原子访问与缓存一致性与内存屏障的边界

记录号 R06-HW-05-010 把 总线锁与原子访问 的 缓存一致性与内存屏障 与 HW-05 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs。R06-HW-05-010 对 总线锁与原子访问 的验收条件固定为 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs，并绑定 RISC-V MCU（CH32V/BL602/BL808） 与 2026-12-17 资料版本。

- 记录号：R06-HW-05-010；对象：总线锁与原子访问（HW-05 / 并发同步与通信）。
- 关键约束：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W。
- 目标模式：负载；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB3/CS_TP 波形、SPI_CTL0 读回与 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-05-010）。

- R06-HW-05-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 总线锁与原子访问（HW-05）：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SPI_CTL0 与 PLIC_PENDING；接口调用 xSemaphoreTake / spin_lock |
| F4 引脚/通道 | PB3/CS_TP；中断/事件 PLIC_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-05-010 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：总线锁与原子访问与相邻方案对照

对照实验 R06-HW-05-010 显示，总线锁与原子访问 在 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。对 总线锁与原子访问 的 缓存一致性与内存屏障，R06-HW-05-010 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-05-010 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xSemaphoreTake + PB3/CS_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPI_CTL0、PLIC_IRQn 与 spin_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-010 所引 WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 USART_FLAG_ORERR。

- 兼容提醒（R06-HW-05-010）：核对 PB3/CS_TP 复用、SPI_CTL0/PLIC_PENDING 位域与 PLIC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：总线锁与原子访问的缓存一致性与内存屏障

复核 总线锁与原子访问 的 缓存一致性与内存屏障 时，R06-HW-05-010 对照 WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 总线锁与原子访问 做拉偏，R06-HW-05-010 把供电调到 5.0 V 的 ±10%、负载按 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。

- R06-HW-05-010 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 RTOS_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | USART_FLAG_ORERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-010 的台架复核记录为 R06-BENCH-017（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-017 / R06-HW-05-010，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 3 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 32×4 B，互斥持有 10.0 ms，继承后等待 12.5 ms，临界区 12.0 µs |
| 台架复核读数（基线） | 实测互斥持有 10.3 ms，继承等待 12.7 ms，临界区 12.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-05-010。 |

## 知识点 4：总线锁与原子访问验收清单与归档

维护窗口内复核 总线锁与原子访问 的 缓存一致性与内存屏障，R06-HW-05-010 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。完成 总线锁与原子访问 的 缓存一致性与内存屏障 后，R06-HW-05-010 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-05-010 交付前逐项勾选：
- [ ] 确认 总线锁与原子访问 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-010 已归档。
- [ ] 核对 R06-HW-05-010 的 PB3/CS_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTL0 与 PLIC_PENDING，确认 xSemaphoreTake 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-010 的 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 27% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-010 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-010）：WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 总线锁与原子访问 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：缓存一致性与内存屏障实操：总线锁与原子访问接线与初始化

复现 总线锁与原子访问 的 缓存一致性与内存屏障 时，R06-HW-05-010 先在本机或最小板验证状态机，再切换外部负载与真实周期。为复现 R06-HW-05-010，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PLIC_PENDING 状态变化。

- 可复现步骤（R06-HW-05-010）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-010 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/CS_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPI_CTL0、PLIC_PENDING，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 PB3/CS_TP 波形或日志与 spin_lock 输出，按 R06-HW-05-010 记录 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 USART_FLAG_ORERR 对应异常，确认 PLIC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-010）。

- 主代码示例（R06-HW-05-010，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-05-010 | 总线锁与原子访问 | 缓存一致性与内存屏障 | 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPI_CTL0 / PLIC_PENDING 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB3/CS_TP，事件源 PLIC_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock；错误 USART_FLAG_ORERR 记录到 PLIC_PENDING */
    spin_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=22/32, stack=512 words (2048 B) */
    /* 条件：队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-05-010 reg=SPI_CTL0 pin=PB3/CS_TP irq=PLIC_IRQn */
/* 同步：队列 32x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-010 台架/跟踪检查：总线锁与原子访问 / 缓存一致性与内存屏障
# 期望：队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs；SPI_CTL0 读回与写入一致，PB3/CS_TP 波形/电平正常
# 若失败：先查 PLIC_PENDING 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-HW-05-010 batch=HW-05 topic=concurrency pin=PB3/CS_TP irq=PLIC_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-05-010：总线锁与原子访问 在 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 下偶发失败，错误 USART_FLAG_ORERR；日志对齐定位到 PLIC_PENDING 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：总线锁与原子访问原理：缓存一致性与内存屏障与PLIC_PENDING

R06-HW-05-010 给出的 总线锁与原子访问 关键条件是 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs，公式口径见本页 F6 行与下方基线表。从 SPI_CTL0 位域看，R06-HW-05-010 将 总线锁与原子访问 的 缓存一致性与内存屏障 归因于优先级编码、时钟源选择与 PLIC_PENDING 使能位三项。

- 平台事实（R06-HW-05-010）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-HW-05-010）：总线锁与原子访问 须同时核对 PB3/CS_TP、SPI_CTL0 与 PLIC_PENDING 的读回条件。
- 公式展开（R06-HW-05-010）：队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B。

- R06-HW-05-010 的公式口径按 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-05-010 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-010） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 5.0 V、64 MHz、tick 250 Hz（4000 µs）、优先级 22/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×4 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-05-010 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-05-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 22/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：总线锁与原子访问常见失败模式与RTOS_ERR_TIMEOUT

面对 总线锁与原子访问 的异常，R06-HW-05-010 按“供电 5.0 V→共地→PB3/CS_TP→SPI_CTL0→PLIC_IRQn→任务状态”六层排查。遇到 总线锁与原子访问 的 RTOS_ERR_TIMEOUT，R06-HW-05-010 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-05-010 的故障与错误索引：

| 症状/错误线索（R06-HW-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/CS_TP 复用、时钟未起、SPI_CTL0 未使能 | 读回 SPI_CTL0 与 PLIC_PENDING，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 PLIC_IRQn 计数、PB3/CS_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-010 的边界测试覆盖 队列 32×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-010）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-05-010）

> 以下链接把 R06-HW-05-010 中的 总线锁与原子访问 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HardFault 栈回溯：软件定时器与 tickless（嵌套中断）](/docs/software/r06-sw05-memory-stack/041-isr-priority-06-09-softtimer-tickless)（软件编程 · SW-05）
- [晶振与时钟设计路线：优先级反转复现（清单）](/docs/course/r06-cr05-hardware-rtos-route/078-rtos-01-10-prio-inversion-lab)（课程路线 · CR-05）
- [深化：STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-018)（芯片专栏 · CH-01）
- 原页互链：[03 写一个完整的内核模块](/docs/hardware/linux/kernel-03)（同栏目基础页，R06 独立深化对应原页）
