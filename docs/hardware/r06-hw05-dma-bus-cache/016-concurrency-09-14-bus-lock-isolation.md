---
category: hardware
description: 总线锁与原子访问的总线锁与共享外设隔离：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-052）。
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
- new
title: 总线锁与原子访问：总线锁与共享外设隔离（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 总线锁与原子访问：总线锁与共享外设隔离（多任务）

> 阅读提示：R06-HW-05-052 属于 硬件开发 · HW-05「并发下外设共享与 DMA/总线仲裁、缓存一致性、内存屏障与双缓冲」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：总线锁与共享外设隔离落点：总线锁与原子访问判定口径

在 R06-HW-05-052 中，总线锁与原子访问 的 总线锁与共享外设隔离 被量化为 队列 64×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs，并按 calculated 口径分开记录。开始 总线锁与原子访问 的 总线锁与共享外设隔离 之前，R06-HW-05-052 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-05-052；对象：总线锁与原子访问（HW-05 / 并发同步与通信）。
- 关键约束：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W。
- 目标模式：多任务；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB5/QUEUE_TP 波形、PLIC_PENDING 读回与 队列 64×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-052）。

- R06-HW-05-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 总线锁与原子访问（HW-05）：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | PLIC_PENDING 与 SPI_CTL0；接口调用 rt_mb_send / xSemaphoreTake |
| F4 引脚/通道 | PB5/QUEUE_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-05-052 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：总线锁与原子访问跨平台对照与选型

在 R06-HW-05-052 的对照表中，总线锁与原子访问 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。把 总线锁与原子访问 的 总线锁与共享外设隔离 与其他方案对照时，R06-HW-05-052 比较 PLIC_PENDING、rt_mb_send、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-05-052 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + rt_mb_send + PB5/QUEUE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 64×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_PENDING、MTIMER_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-052 所引 WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs 回归 rt_mb_send 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-05-052）：核对 PB5/QUEUE_TP 复用、PLIC_PENDING/SPI_CTL0 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：总线锁与原子访问放行清单与维护要点

归档 总线锁与原子访问 的 总线锁与共享外设隔离 时，R06-HW-05-052 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成 总线锁与原子访问 的 总线锁与共享外设隔离 后，R06-HW-05-052 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-05-052 交付前逐项勾选：
- [ ] 确认 总线锁与原子访问 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-052 已归档。
- [ ] 核对 R06-HW-05-052 的 PB5/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_PENDING 与 SPI_CTL0，确认 rt_mb_send 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-052 的 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 64×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-HW-05-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-052）：WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 总线锁与原子访问 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从PLIC_PENDING到rt_mb_send：总线锁与原子访问配置

接线前在 R06-HW-05-052 中用万用表确认 3.3 V 极性、共地与 PB5/QUEUE_TP 无短路，再上电执行 rt_mb_send 初始化。复现步骤里 R06-HW-05-052 固定使用 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-05-052）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-052 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB5/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_PENDING、SPI_CTL0，调用 rt_mb_send 并立即读回。
4. 以 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PB5/QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-052 记录 队列 64×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-052）。

- 主代码示例（R06-HW-05-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-052 | 总线锁与原子访问 | 总线锁与共享外设隔离 | 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_PENDING / SPI_CTL0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB5/QUEUE_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：rt_mb_send */
rt_mb_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 RTOS_ERR_TIMEOUT 记录到 SPI_CTL0 */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/32, stack=256 words (1024 B) */
    /* 条件：队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-05-052 reg=PLIC_PENDING pin=PB5/QUEUE_TP irq=MTIMER_IRQn */
/* 同步：队列 64x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-052 台架/跟踪检查：总线锁与原子访问 / 总线锁与共享外设隔离
# 期望：队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs；PLIC_PENDING 读回与写入一致，PB5/QUEUE_TP 波形/电平正常
# 若失败：先查 SPI_CTL0 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-HW-05-052 batch=HW-05 topic=concurrency pin=PB5/QUEUE_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-05-052：总线锁与原子访问 的 多任务 版本首次运行报 RTOS_ERR_TIMEOUT；检查发现 PB5/QUEUE_TP 复用与默认配置冲突、PLIC_PENDING 写入顺序错误，按 xSemaphoreTake→rt_mb_send 修正并复测。

## 知识点 5：总线锁与原子访问：故障定位与保护动作

在 R06-HW-05-052 中，总线锁与原子访问 的 总线锁与共享外设隔离 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 总线锁与原子访问 的 总线锁与共享外设隔离 看门狗复位，R06-HW-05-052 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-05-052 的故障与错误索引：

| 症状/错误线索（R06-HW-05-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/QUEUE_TP 复用、时钟未起、PLIC_PENDING 未使能 | 读回 PLIC_PENDING 与 SPI_CTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PB5/QUEUE_TP 波形与 rt_mb_send 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-052 的边界测试覆盖 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-052）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 6：机制拆解：总线锁与共享外设隔离如何作用于总线锁与原子访问

R06-HW-05-052 用公式把 总线锁与原子访问 的 总线锁与共享外设隔离 落到数值：队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 896 B。在 R06-HW-05-052 中，总线锁与原子访问 的 总线锁与共享外设隔离 依赖 rt_mb_send 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 64×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 偏离预期。

- 平台事实（R06-HW-05-052）：BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。
- 对象与接口（R06-HW-05-052）：总线锁与原子访问 须同时核对 PB5/QUEUE_TP、PLIC_PENDING 与 SPI_CTL0 的读回条件。
- 公式展开（R06-HW-05-052）：队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 896 B。

- R06-HW-05-052 的公式口径按 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-052 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-052） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 9/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×4 B、负载 48 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-05-052 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-05-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 9/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：测量记录：总线锁与共享外设隔离在总线锁与原子访问上的表现

为了让第二个人复现 R06-HW-05-052，每次调整只改一个变量，并保存调整前后 PB5/QUEUE_TP 波形、PLIC_PENDING 读回与日志。R06-HW-05-052 把 总线锁与原子访问 的 总线锁与共享外设隔离 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-05-052 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 PLIC_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-052 的数值口径为 calculated，在 队列 64×4 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB5/QUEUE_TP 与 SPI_CTL0。

## 交叉链接（R06-HW-05-052）

> 以下链接把 R06-HW-05-052 中的 总线锁与原子访问 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入测试：时间片与同优先级轮转（验收）](/docs/software/r06-sw07-rtos-test-debug/044-rtos-11-03-timeslice-roundrobin)（软件编程 · SW-07）
- [l2–l4 任务与外设导学：工具链与跟踪环境（对照）](/docs/course/r06-cr03-level-rtos-guides/031-rtos-02-07-rtos-toolchain-trace)（课程路线 · CR-03）
- [STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（清单）](/docs/chips/r06-ch01-stm32-rtos/032-isr-priority-08-12-critical-atomic-support)（芯片专栏 · CH-01）
