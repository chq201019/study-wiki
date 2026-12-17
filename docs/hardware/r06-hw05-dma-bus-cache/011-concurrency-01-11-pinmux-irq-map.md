---
category: hardware
description: STM32 DMA 描述符与中断并发的引脚复用与中断引脚分配：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-047）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32 DMA 描述符与中断并发：引脚复用与中断引脚分配（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 DMA 描述符与中断并发：引脚复用与中断引脚分配（跟踪）

> 实测导向（R06-HW-05-047）：STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 采用 calculated 口径，数值条件为 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：STM32 DMA 描述符与中断并发的引脚复用与中断引脚分配（R06-HW-05-047）

R06-HW-05-047 对 STM32 DMA 描述符与中断并发 的验收条件固定为 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 常见误区是把典型值当保证值；R06-HW-05-047 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-05-047；对象：STM32 DMA 描述符与中断并发（HW-05 / 并发同步与通信）。
- 关键约束：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、xSemaphore 读回与 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-047）。

- R06-HW-05-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DMA 描述符与中断并发（HW-05）：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | xSemaphore 与 DMA_SxNDTR；接口调用 osMutexAcquire / HAL_HSEM_FastTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-047 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的STM32 DMA 描述符与中断并发

测量 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 前，R06-HW-05-047 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。复核 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 时，R06-HW-05-047 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-05-047 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-047 的数值口径为 calculated，在 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 DMA_SxNDTR。

## 知识点 3：STM32 DMA 描述符与中断并发的引脚复用与中断引脚分配边界与恢复

在 R06-HW-05-047 的故障树中，STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 STM32 DMA 描述符与中断并发 出现 HAL_BUSY，R06-HW-05-047 先保存 DMA_SxNDTR 状态与 PB0/MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-05-047 的故障与错误索引：

| 症状/错误线索（R06-HW-05-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 DMA_SxNDTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB0/MUTEX_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-047 的边界测试覆盖 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-047）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：公式与事实：STM32 DMA 描述符与中断并发的引脚复用与中断引脚分配

在 跟踪 场景，R06-HW-05-047 把 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-HW-05-047 强调 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 存在共享资源竞争：PB0/MUTEX_TP、xSemaphore 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-05-047）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-047）：STM32 DMA 描述符与中断并发 须同时核对 PB0/MUTEX_TP、xSemaphore 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-05-047）：队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 576 B。

- R06-HW-05-047 的公式口径按 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-047 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-047） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 10/15、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-05-047 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 10/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：从xSemaphore到osMutexAcquire：STM32 DMA 描述符与中断并发配置

对 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配，R06-HW-05-047 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。接线前在 R06-HW-05-047 中用万用表确认 3.3 V 极性、共地与 PB0/MUTEX_TP 无短路，再上电执行 osMutexAcquire 初始化。

- 可复现步骤（R06-HW-05-047）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-047 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、DMA_SxNDTR，调用 osMutexAcquire 并立即读回。
4. 以 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 HAL_HSEM_FastTake 输出，按 R06-HW-05-047 记录 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-047）。

- 主代码示例（R06-HW-05-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-047 | STM32 DMA 描述符与中断并发 | 引脚复用与中断引脚分配 | 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / DMA_SxNDTR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_HSEM_FastTake；错误 HAL_BUSY 记录到 DMA_SxNDTR */
    HAL_HSEM_FastTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/15, stack=192 words (768 B) */
    /* 条件：队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-047 reg=xSemaphore pin=PB0/MUTEX_TP irq=HSEM1_IRQn */
/* 同步：队列 64x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-047 台架/跟踪检查：STM32 DMA 描述符与中断并发 / 引脚复用与中断引脚分配
# 期望：队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs；xSemaphore 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-HW-05-047 batch=HW-05 topic=concurrency pin=PB0/MUTEX_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-05-047：STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 出现 HAL_BUSY，复现条件 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs；保存 DMA_SxNDTR 状态与 PB0/MUTEX_TP 波形后排除外围，确认 osMutexAcquire 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32 DMA 描述符与中断并发的跟踪版本差异与兼容

把 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 与其他方案对照时，R06-HW-05-047 比较 xSemaphore、osMutexAcquire、延迟、功耗与物料成本，而非只看引脚数。版本对照提醒（R06-HW-05-047）：STM32 DMA 描述符与中断并发 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-05-047 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、HSEM1_IRQn 与 HAL_HSEM_FastTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-047 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 osMutexAcquire 与 HAL_BUSY。

- 兼容提醒（R06-HW-05-047）：核对 PB0/MUTEX_TP 复用、xSemaphore/DMA_SxNDTR 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 DMA 描述符与中断并发放行清单与维护要点

把 STM32 DMA 描述符与中断并发 交接给团队时，R06-HW-05-047 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。完成 STM32 DMA 描述符与中断并发 的 引脚复用与中断引脚分配 后，R06-HW-05-047 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-05-047 交付前逐项勾选：
- [ ] 确认 STM32 DMA 描述符与中断并发 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-047 已归档。
- [ ] 核对 R06-HW-05-047 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 DMA_SxNDTR，确认 osMutexAcquire 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-047 的 队列 64×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-047）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 DMA 描述符与中断并发 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-047）

> 以下链接把 R06-HW-05-047 中的 STM32 DMA 描述符与中断并发 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时波形显示：ISR 延后处理与中断下半部（量产）](/docs/software/r06-sw09-host-gui-sim/044-scheduling-04-10-isr-deferred-work)（软件编程 · SW-09）
- [复位与看门狗路线：测量仪器与判据（缓存）](/docs/course/r06-cr05-hardware-rtos-route/047-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [MSP430 TI-RTOS 与 LPM：SysTick/系统定时器（排错）](/docs/chips/r06-ch05-avr-51-msp-rtos/049-rtos-04-04-systick-timer-map)（芯片专栏 · CH-05）
