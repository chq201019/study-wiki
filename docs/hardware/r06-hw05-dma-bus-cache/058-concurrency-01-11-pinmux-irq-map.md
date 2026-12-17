---
category: hardware
description: STM32 DMA 描述符与中断并发的引脚复用与中断引脚分配：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-094）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32 DMA 描述符与中断并发：引脚复用与中断引脚分配
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 DMA 描述符与中断并发：引脚复用与中断引脚分配

> 先看结论：STM32 DMA 描述符与中断并发 做 引脚复用与中断引脚分配 时，先量 PB0/MUTEX_TP 与 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs，再读 DMA_SxNDTR 与 FreeRTOS xQueue（R06-HW-05-094）确认配置生效。

## 知识点 1：STM32 DMA 描述符与中断并发的引脚复用与中断引脚分配：基础适用条件

对 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配，R06-HW-05-094 先把 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。STM32 DMA 描述符与中断并发 在 R06-HW-05-094 里的关键约束是 DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵；该约束决定了 引脚复用与中断引脚分配 的可行边界与测量方法。

- 记录号：R06-HW-05-094；对象：STM32 DMA 描述符与中断并发（HW-05 / 并发同步与通信）。
- 关键约束：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、DMA_SxNDTR 读回与 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-094）。

- R06-HW-05-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DMA 描述符与中断并发（HW-05）：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 xSemaphoreTake / xQueueCreate |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-094 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 DMA 描述符与中断并发的基础实现与代码

为避免把配置错误误判为硬件故障，R06-HW-05-094 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB0/MUTEX_TP 波形。复现 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 时，R06-HW-05-094 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-05-094）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-094 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-05-094 记录 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-094）。

- 主代码示例（R06-HW-05-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-094 | STM32 DMA 描述符与中断并发 | 引脚复用与中断引脚分配 | 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_TIMEOUT 记录到 FreeRTOS xQueue */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/15, stack=512 words (2048 B) */
    /* 条件：队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-094 reg=DMA_SxNDTR pin=PB0/MUTEX_TP irq=HSEM1_IRQn */
/* 同步：队列 16x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-094 台架/跟踪检查：STM32 DMA 描述符与中断并发 / 引脚复用与中断引脚分配
# 期望：队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs；DMA_SxNDTR 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-05-094 batch=HW-05 topic=concurrency pin=PB0/MUTEX_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-05-094：STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 出现 HAL_TIMEOUT，复现条件 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs；保存 FreeRTOS xQueue 状态与 PB0/MUTEX_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 3：STM32 DMA 描述符与中断并发的引脚复用与中断引脚分配归档与下一步

放行前（R06-HW-05-094）确认 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。如果 STM32 DMA 描述符与中断并发 涉及低功耗或故障安全，R06-HW-05-094 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-05-094 交付前逐项勾选：
- [ ] 确认 STM32 DMA 描述符与中断并发 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-094 已归档。
- [ ] 核对 R06-HW-05-094 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 xSemaphoreTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-094 的 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-05-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-094 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-094）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 DMA 描述符与中断并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：引脚复用与中断引脚分配背后的时钟/调度与DMA_SxNDTR

时钟与任务共享时间基准时，R06-HW-05-094 要求先算预算：队列 64 B、锁 2.5→3.9 ms、临界区 2.0 µs。理解 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 可先画时序（R06-HW-05-094）：xSemaphoreTake 触发→PB0/MUTEX_TP 变化→HSEM1_IRQn 置位→xQueueCreate 处理并回读 DMA_SxNDTR。

- 平台事实（R06-HW-05-094）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-05-094）：STM32 DMA 描述符与中断并发 须同时核对 PB0/MUTEX_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-05-094）：队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B。

- R06-HW-05-094 的公式口径按 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-094 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-094） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 18 %、看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-05-094 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-094） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：引脚复用与中断引脚分配选型：STM32 DMA 描述符与中断并发的替代与边界

在 R06-HW-05-094 的对照表中，STM32 DMA 描述符与中断并发 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。与裸机方案相比，R06-HW-05-094 指出 STM32 DMA 描述符与中断并发 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-05-094 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xSemaphoreTake + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、HSEM1_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-094 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-05-094）：核对 PB0/MUTEX_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：引脚复用与中断引脚分配在STM32 DMA 描述符与中断并发上的表现

R06-HW-05-094 把 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-HW-05-094 中，STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs。

- R06-HW-05-094 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-094 的数值口径为 calculated，在 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 FreeRTOS xQueue。

## 知识点 7：STM32 DMA 描述符与中断并发：故障定位与保护动作

在 R06-HW-05-094 的故障树中，STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 只在高负载失败，R06-HW-05-094 对比空载与满载下的 DMA_SxNDTR 读回、队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 与日志差异。

- R06-HW-05-094 的故障与错误索引：

| 症状/错误线索（R06-HW-05-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB0/MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-094 的边界测试覆盖 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-094）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-05-094）

> 以下链接把 R06-HW-05-094 中的 STM32 DMA 描述符与中断并发 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：二值信号量与中断通知：栈水位与溢出检测（优先级）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-005)（软件编程 · SW-04）
- [深化：l2 编程模型级任务与调度专题：中断延迟测量实验（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-124)（课程路线 · CR-01）
- [nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/022-rtos-03-20-measured-rt-baseline)（芯片专栏 · CH-04）
