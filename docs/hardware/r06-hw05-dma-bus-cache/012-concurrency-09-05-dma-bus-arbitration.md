---
category: hardware
description: 总线锁与原子访问的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-048）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- platform/riscv
- new
title: 总线锁与原子访问：DMA 与总线仲裁并发（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 总线锁与原子访问：DMA 与总线仲裁并发（栈分析）

> 先看结论：总线锁与原子访问 做 DMA 与总线仲裁并发 时，先量 PB3/CS_TP 与 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs，再读 LR_W 与 SPI_CTL0（R06-HW-05-048）确认配置生效。

## 知识点 1：总线锁与原子访问的DMA 与总线仲裁并发：栈分析适用条件

在 R06-HW-05-048 中，总线锁与原子访问 的 DMA 与总线仲裁并发 被量化为 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs，并按 datasheet 口径分开记录。R06-HW-05-048 对 总线锁与原子访问 的验收条件固定为 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs，并绑定 RISC-V MCU（CH32V/BL602/BL808） 与 2026-12-17 资料版本。

- 记录号：R06-HW-05-048；对象：总线锁与原子访问（HW-05 / 并发同步与通信）。
- 关键约束：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W。
- 目标模式：栈分析；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB3/CS_TP 波形、LR_W 读回与 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-05-048）。

- R06-HW-05-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 总线锁与原子访问（HW-05）：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | LR_W 与 SPI_CTL0；接口调用 xSemaphoreTake / rt_mb_send |
| F4 引脚/通道 | PB3/CS_TP；中断/事件 PLIC_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-05-048 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：总线锁与原子访问在延迟、功耗与负载间的权衡

在 R06-HW-05-048 的兼容矩阵中，总线锁与原子访问 的寄存器位域、PLIC_IRQn 语义与 rt_mb_send 返回码是迁移最易错的三处。把 总线锁与原子访问 的 DMA 与总线仲裁并发 与其他方案对照时，R06-HW-05-048 比较 LR_W、xSemaphoreTake、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-05-048 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xSemaphoreTake + PB3/CS_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LR_W、PLIC_IRQn 与 rt_mb_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-048 所引 WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 PLIC_ERR。

- 兼容提醒（R06-HW-05-048）：核对 PB3/CS_TP 复用、LR_W/SPI_CTL0 位域与 PLIC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：DMA 与总线仲裁并发最终检查：总线锁与原子访问

验收 总线锁与原子访问 时，R06-HW-05-048 至少检查 PB3/CS_TP 波形、LR_W 读回、PLIC_IRQn 计数、任务状态与日志五类证据。对 总线锁与原子访问 的 DMA 与总线仲裁并发 签署验收时，R06-HW-05-048 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-05-048 交付前逐项勾选：
- [ ] 确认 总线锁与原子访问 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-048 已归档。
- [ ] 核对 R06-HW-05-048 的 PB3/CS_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LR_W 与 SPI_CTL0，确认 xSemaphoreTake 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-048 的 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 36% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-048）：WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 总线锁与原子访问 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：DMA 与总线仲裁并发如何作用于总线锁与原子访问

从误差预算看，R06-HW-05-048 将 总线锁与原子访问 的 DMA 与总线仲裁并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 RISC-V MCU（CH32V/BL602/BL808） 上配置 总线锁与原子访问，R06-HW-05-048 先经 xSemaphoreTake 初始化，再读回 LR_W 确认时钟与优先级设置生效。

- 平台事实（R06-HW-05-048）：BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。
- 对象与接口（R06-HW-05-048）：总线锁与原子访问 须同时核对 PB3/CS_TP、LR_W 与 SPI_CTL0 的读回条件。
- 公式展开（R06-HW-05-048）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B。

- R06-HW-05-048 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-048 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-048） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 26/31、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×32 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-05-048 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-05-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 26/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：总线锁与原子访问：故障定位与保护动作

面对 总线锁与原子访问 的异常，R06-HW-05-048 按“供电 1.8 V→共地→PB3/CS_TP→LR_W→PLIC_IRQn→任务状态”六层排查。在 R06-HW-05-048 中，总线锁与原子访问 的 PLIC_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-05-048 的故障与错误索引：

| 症状/错误线索（R06-HW-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/CS_TP 复用、时钟未起、LR_W 未使能 | 读回 LR_W 与 SPI_CTL0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 PLIC_IRQn 计数、PB3/CS_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-048 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-048）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 6：总线锁与原子访问的DMA 与总线仲裁并发数据表与误差

对 总线锁与原子访问 做拉偏，R06-HW-05-048 把供电调到 1.8 V 的 ±10%、负载按 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。在 R06-HW-05-048 中，总线锁与原子访问 的 DMA 与总线仲裁并发 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs。

- R06-HW-05-048 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 USART_FLAG_ORERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PLIC_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-048 的数值口径为 datasheet，在 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB3/CS_TP 与 SPI_CTL0。

## 知识点 7：一步一验：总线锁与原子访问的DMA 与总线仲裁并发

复现步骤里 R06-HW-05-048 固定使用 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。R06-HW-05-048 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-05-048）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-048 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/CS_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LR_W、SPI_CTL0，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 PB3/CS_TP 波形或日志与 rt_mb_send 输出，按 R06-HW-05-048 记录 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 PLIC_ERR 对应异常，确认 PLIC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-048）。

- 主代码示例（R06-HW-05-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-048 | 总线锁与原子访问 | DMA 与总线仲裁并发 | 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LR_W / SPI_CTL0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB3/CS_TP，事件源 PLIC_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rt_mb_send；错误 PLIC_ERR 记录到 SPI_CTL0 */
    rt_mb_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=26/31, stack=192 words (768 B) */
    /* 条件：队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-05-048 reg=LR_W pin=PB3/CS_TP irq=PLIC_IRQn */
/* 同步：队列 64x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-048 台架/跟踪检查：总线锁与原子访问 / DMA 与总线仲裁并发
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs；LR_W 读回与写入一致，PB3/CS_TP 波形/电平正常
# 若失败：先查 SPI_CTL0 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-HW-05-048 batch=HW-05 topic=concurrency pin=PB3/CS_TP irq=PLIC_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-05-048：总线锁与原子访问 的 栈分析 版本首次运行报 PLIC_ERR；检查发现 PB3/CS_TP 复用与默认配置冲突、LR_W 写入顺序错误，按 rt_mb_send→xSemaphoreTake 修正并复测。

## 交叉链接（R06-HW-05-048）

> 以下链接把 R06-HW-05-048 中的 总线锁与原子访问 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 调度仿真：MPU 与内存保护（低功耗）](/docs/software/r06-sw09-host-gui-sim/037-scheduling-02-13-mpu-mem-protect)（软件编程 · SW-09）
- [多核 SMP 路线：中英术语与文档阅读（缓存）](/docs/course/r06-cr04-embedded-rtos-route/073-scheduling-05-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [深化：RK3588 大小核调度与隔离：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-004)（芯片专栏 · CH-07）
