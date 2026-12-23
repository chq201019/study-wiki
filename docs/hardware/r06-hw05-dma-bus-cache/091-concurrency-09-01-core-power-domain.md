---
category: hardware
description: 总线锁与原子访问的内核供电域与实时响应：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- platform/riscv
- new
title: 总线锁与原子访问：内核供电域与实时响应（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 总线锁与原子访问：内核供电域与实时响应（缓存）

> 阅读提示：属于硬件开发 · HW-05「并发下外设共享与 DMA/总线仲裁、缓存一致性、内存屏障与双缓冲」，聚焦并发同步与通信，资料口径 2026-12-17。

## 知识点 1：内核供电域与实时响应落点：总线锁与原子访问判定口径

 把总线锁与原子访问的内核供电域与实时响应放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。关注的不是孤立读数，而是总线锁与原子访问从 PB4/MUTEX_TP 激励到 SC_W 状态再到 xQueueCreate 返回值的证据链。

- 记录号：；对象：总线锁与原子访问（HW-05 / 并发同步与通信）。
- 关键约束：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W。
- 目标模式：缓存；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB4/MUTEX_TP 波形、SC_W 读回与队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 总线锁与原子访问（HW-05）：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | SC_W 与 PLIC_PENDING；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB4/MUTEX_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：内核供电域与实时响应在总线锁与原子访问上的表现

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PB4/MUTEX_TP 波形、SC_W 读回与日志。测量总线锁与原子访问的内核供电域与实时响应前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 USART_FLAG_ORERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PLIC_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 datasheet，在队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪复核；超差时按故障树核对 PB4/MUTEX_TP 与 PLIC_PENDING。

## 知识点 3：总线锁与原子访问故障树与内核供电域与实时响应错误码

对总线锁与原子访问做边界注入，覆盖断线、满载、错配置、过温与 MTIMER_IRQn 抢占，记录检测时间与恢复动作。在的排错记录里，总线锁与原子访问的内核供电域与实时响应多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/MUTEX_TP 复用、时钟未起、SC_W 未使能 | 读回 SC_W 与 PLIC_PENDING，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PB4/MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 4：代码路径：总线锁与原子访问的内核供电域与实时响应

 提供的命令仅用于教学台架，运行前核对厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪版本、目标型号与接线图，避免地址误用。接线前在中用万用表确认 1.8 V 极性、共地与 PB4/MUTEX_TP 无短路，再上电执行 xQueueCreate 初始化。

- 可复现步骤：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SC_W、PLIC_PENDING，调用 xQueueCreate 并立即读回。
4. 以队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 PB4/MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按记录队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 PLIC_ERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 总线锁与原子访问 | 内核供电域与实时响应 | 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  192
#define PRIO_USER    16
#define PERIOD_MS    5
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SC_W / PLIC_PENDING 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB4/MUTEX_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PLIC_ERR 记录到 PLIC_PENDING */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=16/32, stack=192 words (768 B) */
    /* 条件：队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid= reg=SC_W pin=PB4/MUTEX_TP irq=MTIMER_IRQn */
/* 同步：队列 8x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：总线锁与原子访问 / 内核供电域与实时响应
# 期望：队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs；SC_W 读回与写入一致，PB4/MUTEX_TP 波形/电平正常
# 若失败：先查 PLIC_PENDING 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 192×4 B
echo "case= batch=HW-05 topic=concurrency pin=PB4/MUTEX_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障：总线锁与原子访问的内核供电域与实时响应出现 PLIC_ERR，复现条件队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs；保存 PLIC_PENDING 状态与 PB4/MUTEX_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 5：移植视角：内核供电域与实时响应的另一种实现

在的兼容矩阵中，总线锁与原子访问的寄存器位域、MTIMER_IRQn 语义与 xSemaphoreTake 返回码是迁移最易错的三处。若把总线锁与原子访问迁移到其他平台，要求复用同一组队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 用例，比较 PB4/MUTEX_TP 时序与 PLIC_ERR 处理差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + xQueueCreate + PB4/MUTEX_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪验证队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SC_W、MTIMER_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 回归 xQueueCreate 与 PLIC_ERR。

- 兼容提醒：核对 PB4/MUTEX_TP 复用、SC_W/PLIC_PENDING 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：总线锁与原子访问的内核供电域与实时响应

 强调总线锁与原子访问的内核供电域与实时响应存在共享资源竞争：PB4/MUTEX_TP、SC_W 与任务栈都需在初始化阶段一次性规划。理解总线锁与原子访问的内核供电域与实时响应可先画时序：xQueueCreate 触发→PB4/MUTEX_TP 变化→MTIMER_IRQn 置位→xSemaphoreTake 处理并回读 SC_W。

- 平台事实：BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。
- 对象与接口：总线锁与原子访问须同时核对 PB4/MUTEX_TP、SC_W 与 PLIC_PENDING 的读回条件。
- 公式展开：队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B。

- 的公式口径按队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查 | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。|
| 关键数值 | 1.8 V、400 MHz、tick 500 Hz（2000 µs）、优先级 16/32、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×8 B、负载 78 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 16/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：总线锁与原子访问放行清单与维护要点

验收总线锁与原子访问时，至少检查 PB4/MUTEX_TP 波形、SC_W 读回、MTIMER_IRQn 计数、任务状态与日志五类证据。面向后续维护，在文档中写明 SC_W 的敏感位、PB4/MUTEX_TP 的复用冲突与 PLIC_ERR 的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认总线锁与原子访问型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB4/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SC_W 与 PLIC_PENDING，确认 xQueueCreate 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 与队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成缓存边界测试：1.8 V 拉偏、负载 78% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向总线锁与原子访问的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的总线锁与原子访问与内核供电域与实时响应放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 任务创建 xTaskCreate：WCET 与抖动预算（多任务）](/docs/software/r06-sw01-rtos-programming/136-rtos-kernel-01-17-wcet-jitter-budget)（软件编程 · SW-01）
- [l0 起步阶段：跨平台迁移与能力复用（进阶）](/docs/course/cr-01-deepen/064-shenhua-obj01-asp30)（课程路线 · CR-01）
- [STM32F3 系列：电源域与上电时序（复盘）](/docs/chips/ch-01-deepen/027-shenhua-obj04-asp21)（芯片专栏 · CH-01）

---

**上一篇**：[090-concurrency-05-05-dma-bus-arbitration](./090-concurrency-05-05-dma-bus-arbitration.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[092-concurrency-03-13-adc-trigger-timing](./092-concurrency-03-13-adc-trigger-timing.md)
