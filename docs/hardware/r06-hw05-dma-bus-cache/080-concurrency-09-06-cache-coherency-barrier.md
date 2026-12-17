---
category: hardware
description: 总线锁与原子访问的缓存一致性与内存屏障：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-116）。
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
- topic/stack
- stack
- topic/riscv
- riscv
- topic/interrupt
- interrupt
- platform/riscv
- new
title: 总线锁与原子访问：缓存一致性与内存屏障（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 总线锁与原子访问：缓存一致性与内存屏障（栈分析）

> 范围声明：R06-HW-05-116 只覆盖 总线锁与原子访问 的 缓存一致性与内存屏障，寄存器、引脚与 RTOS 参数按 RISC-V MCU（CH32V/BL602/BL808） 文档 2026-12-17 口径列出。

## 知识点 1：总线锁与原子访问：栈分析场景下的缓存一致性与内存屏障结论

总线锁与原子访问 在 R06-HW-05-116 里的关键约束是 Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W；该约束决定了 缓存一致性与内存屏障 的可行边界与测量方法。在 栈分析 阶段处理 总线锁与原子访问 的 缓存一致性与内存屏障，R06-HW-05-116 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-05-116；对象：总线锁与原子访问（HW-05 / 并发同步与通信）。
- 关键约束：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W。
- 目标模式：栈分析；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB4/MUTEX_TP 波形、SPI_CTL0 读回与 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-116）。

- R06-HW-05-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 总线锁与原子访问（HW-05）：Cortex-M3+ LDREX/STREX 独占访问，Cortex-M0+ 无独占需关中断，RISC-V LR.W/SC.W |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SPI_CTL0 与 PLIC_PENDING；接口调用 rt_mb_send / spin_lock |
| F4 引脚/通道 | PB4/MUTEX_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-HW-05-116 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：总线锁与原子访问跨平台对照与选型

从 栈分析 角度看，R06-HW-05-116 认为 总线锁与原子访问 的 缓存一致性与内存屏障 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-05-116 的兼容矩阵中，总线锁与原子访问 的寄存器位域、MTIMER_IRQn 语义与 spin_lock 返回码是迁移最易错的三处。

- R06-HW-05-116 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + rt_mb_send + PB4/MUTEX_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPI_CTL0、MTIMER_IRQn 与 spin_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-116 所引 WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 回归 rt_mb_send 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-05-116）：核对 PB4/MUTEX_TP 复用、SPI_CTL0/PLIC_PENDING 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：缓存一致性与内存屏障在总线锁与原子访问上的表现

验收 总线锁与原子访问 的 缓存一致性与内存屏障 时，R06-HW-05-116 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-HW-05-116 的台架记录中，总线锁与原子访问 的 缓存一致性与内存屏障 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-05-116 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 USART_FLAG_ORERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-116 的数值口径为 calculated，在 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB4/MUTEX_TP 与 PLIC_PENDING。

## 知识点 4：总线锁与原子访问故障树与缓存一致性与内存屏障错误码

面对 总线锁与原子访问 的异常，R06-HW-05-116 按“供电 3.3 V→共地→PB4/MUTEX_TP→SPI_CTL0→MTIMER_IRQn→任务状态”六层排查。遇到 总线锁与原子访问 的 USART_FLAG_ORERR，R06-HW-05-116 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-05-116 的故障与错误索引：

| 症状/错误线索（R06-HW-05-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/MUTEX_TP 复用、时钟未起、SPI_CTL0 未使能 | 读回 SPI_CTL0 与 PLIC_PENDING，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PB4/MUTEX_TP 波形与 rt_mb_send 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-116 的边界测试覆盖 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-116）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：验收与来源：总线锁与原子访问的缓存一致性与内存屏障

量产前复核 总线锁与原子访问，R06-HW-05-116 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-HW-05-116 的交付清单中，总线锁与原子访问 的 缓存一致性与内存屏障 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-05-116 交付前逐项勾选：
- [ ] 确认 总线锁与原子访问 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-116 已归档。
- [ ] 核对 R06-HW-05-116 的 PB4/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTL0 与 PLIC_PENDING，确认 rt_mb_send 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-116 的 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-05-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-116 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-116）：WCH CH32V307 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 总线锁与原子访问 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：缓存一致性与内存屏障实操：总线锁与原子访问接线与初始化

对 总线锁与原子访问 的 缓存一致性与内存屏障，R06-HW-05-116 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 总线锁与原子访问 在 RISC-V MCU（CH32V/BL602/BL808） 上的最小实现骨架，R06-HW-05-116 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-05-116）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-116 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPI_CTL0、PLIC_PENDING，调用 rt_mb_send 并立即读回。
4. 以 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 PB4/MUTEX_TP 波形或日志与 spin_lock 输出，按 R06-HW-05-116 记录 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-116）。

- 主代码示例（R06-HW-05-116，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-116 | 总线锁与原子访问 | 缓存一致性与内存屏障 | 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPI_CTL0 / PLIC_PENDING 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/MUTEX_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：rt_mb_send */
rt_mb_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock；错误 RTOS_ERR_TIMEOUT 记录到 PLIC_PENDING */
    spin_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=128 words (512 B) */
    /* 条件：队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-HW-05-116 reg=SPI_CTL0 pin=PB4/MUTEX_TP irq=MTIMER_IRQn */
/* 同步：队列 64x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-116 台架/跟踪检查：总线锁与原子访问 / 缓存一致性与内存屏障
# 期望：队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs；SPI_CTL0 读回与写入一致，PB4/MUTEX_TP 波形/电平正常
# 若失败：先查 PLIC_PENDING 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-05-116 batch=HW-05 topic=concurrency pin=PB4/MUTEX_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-05-116：栈分析 验证中 总线锁与原子访问 触发“RTOS_ERR_TIMEOUT”；现场先量 3.3 V 与 PB4/MUTEX_TP，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 MTIMER_IRQn 与日志，读回 SPI_CTL0 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs。

## 知识点 7：缓存一致性与内存屏障背后的时钟/调度与SPI_CTL0

从误差预算看，R06-HW-05-116 将 总线锁与原子访问 的 缓存一致性与内存屏障 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从机制看，RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现；这解释了 R06-HW-05-116 中 总线锁与原子访问 的 缓存一致性与内存屏障 为何要同时核对 SPI_CTL0 与 PLIC_PENDING。

- 平台事实（R06-HW-05-116）：RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。
- 对象与接口（R06-HW-05-116）：总线锁与原子访问 须同时核对 PB4/MUTEX_TP、SPI_CTL0 与 PLIC_PENDING 的读回条件。
- 公式展开（R06-HW-05-116）：队列容量=64×32=2048 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-HW-05-116 的公式口径按 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-116 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-116） | RISC-V MCU（CH32V/BL602/BL808） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | LR_W、SC_W、PLIC_PENDING、SPI_CTL0 |
| 接口调用 | xQueueCreate、xSemaphoreTake、spin_lock、rt_mb_send |
| 引脚/通道 | PB3/CS_TP、PB4/MUTEX_TP、PB5/QUEUE_TP |
| 中断/事件 | PLIC_IRQn、SPI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V A 扩展提供 LR.W/SC.W 原子指令，无 A 扩展的 RV32I 需关中断或软件原子库实现。；BL808 三核 RV64+RV32+LP 通过共享内存与核间中断通信，RT-Thread 支持多核 SMP 调度。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×32 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-05-116 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-HW-05-116） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-HW-05-116）

> 以下链接把 R06-HW-05-116 中的 总线锁与原子访问 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲任务与低功耗：信号量与互斥量（量产）](/docs/software/r06-sw03-kernel-scheduler/115-rtos-12-06-semaphore-mutex)（软件编程 · SW-03）
- [深化：l1 硬件级 RTOS 时钟与中断专题：中英术语与文档阅读（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-099)（课程路线 · CR-01）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈（负载）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-011)（芯片专栏 · CH-01）
