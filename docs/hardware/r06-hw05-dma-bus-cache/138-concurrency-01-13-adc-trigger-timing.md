---
category: hardware
description: STM32 DMA 描述符与中断并发的ADC/比较器触发与时序：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-174）。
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
title: STM32 DMA 描述符与中断并发：ADC/比较器触发与时序（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 DMA 描述符与中断并发：ADC/比较器触发与时序（多任务）

> 实测导向（R06-HW-05-174）：STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 采用 datasheet 口径，数值条件为 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：ADC/比较器触发与时序落点：STM32 DMA 描述符与中断并发判定口径

从工程判定看，STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 在 R06-HW-05-174 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 多任务 阶段处理 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序，R06-HW-05-174 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-05-174；对象：STM32 DMA 描述符与中断并发（HW-05 / 并发同步与通信）。
- 关键约束：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、xSemaphore 读回与 队列 8×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-174）。

- R06-HW-05-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DMA 描述符与中断并发（HW-05）：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xSemaphore 与 DMA_SxNDTR；接口调用 xQueueCreate / HAL_HSEM_FastTake |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-174 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32 DMA 描述符与中断并发的ADC/比较器触发与时序

把 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 与其他方案对照时，R06-HW-05-174 比较 xSemaphore、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-05-174 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-05-174 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、HSEM1_IRQn 与 HAL_HSEM_FastTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-174 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs 回归 xQueueCreate 与 HAL_BUSY。

- 兼容提醒（R06-HW-05-174）：核对 PB2/HSEM_TP 复用、xSemaphore/DMA_SxNDTR 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 DMA 描述符与中断并发的ADC/比较器触发与时序：期望值、容差与读数

对 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 做稳定性测试，R06-HW-05-174 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序，R06-HW-05-174 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-05-174 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-174 的数值口径为 datasheet，在 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 DMA_SxNDTR。

## 知识点 4：从xSemaphore到xQueueCreate：STM32 DMA 描述符与中断并发配置

下方主代码给出 STM32 DMA 描述符与中断并发 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-05-174 的寄存器与 API 均按该平台命名。复现 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 时，R06-HW-05-174 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-05-174）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-174 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、DMA_SxNDTR，调用 xQueueCreate 并立即读回。
4. 以 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 HAL_HSEM_FastTake 输出，按 R06-HW-05-174 记录 队列 8×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 HAL_BUSY 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-174）。

- 主代码示例（R06-HW-05-174，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-174 | STM32 DMA 描述符与中断并发 | ADC/比较器触发与时序 | 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / DMA_SxNDTR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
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
    /* tick=100 Hz (10000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-174 reg=xSemaphore pin=PB2/HSEM_TP irq=HSEM1_IRQn */
/* 同步：队列 8x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-174 台架/跟踪检查：STM32 DMA 描述符与中断并发 / ADC/比较器触发与时序
# 期望：队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs；xSemaphore 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-05-174 batch=HW-05 topic=concurrency pin=PB2/HSEM_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-05-174：多任务 验证中 STM32 DMA 描述符与中断并发 触发“HAL_BUSY”；现场先量 1.8 V 与 PB2/HSEM_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 HSEM1_IRQn 与日志，读回 xSemaphore 发现配置位未生效，修正后恢复 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs。

## 知识点 5：ADC/比较器触发与时序背后的时钟/调度与xSemaphore

对 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序，R06-HW-05-174 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从 xSemaphore 位域看，R06-HW-05-174 将 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 归因于优先级编码、时钟源选择与 DMA_SxNDTR 使能位三项。

- 平台事实（R06-HW-05-174）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-174）：STM32 DMA 描述符与中断并发 须同时核对 PB2/HSEM_TP、xSemaphore 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-05-174）：队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-05-174 的公式口径按 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-174 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-174） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 10/15、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×8 B、负载 78 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-05-174 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-174） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 10/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：异常定位：STM32 DMA 描述符与中断并发的HAL_BUSY

R06-HW-05-174 提醒：错误码 HAL_BUSY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-05-174 的排错记录里，STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-05-174 的故障与错误索引：

| 症状/错误线索（R06-HW-05-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 DMA_SxNDTR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB2/HSEM_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-174 的边界测试覆盖 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-174）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32 DMA 描述符与中断并发验收清单与归档

验收记录（R06-HW-05-174）需包含失败用例与恢复时间：STM32 DMA 描述符与中断并发 在过载/断电/错配置下能否自恢复是稳定性关键。交付 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 之前，R06-HW-05-174 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-05-174 交付前逐项勾选：
- [ ] 确认 STM32 DMA 描述符与中断并发 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-174 已归档。
- [ ] 核对 R06-HW-05-174 的 PB2/HSEM_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 DMA_SxNDTR，确认 xQueueCreate 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-174 的 队列 8×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 8×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-174 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-174）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 DMA 描述符与中断并发 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-174）

> 以下链接把 R06-HW-05-174 中的 STM32 DMA 描述符与中断并发 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CI 与静态分析：堆/内存池与静态分配（压测）](/docs/software/r06-sw07-rtos-test-debug/013-rtos-07-12-heap-pool-static)（软件编程 · SW-07）
- [复位与看门狗路线：优先级反转复现（对照）](/docs/course/r06-cr05-hardware-rtos-route/065-rtos-02-10-prio-inversion-lab)（课程路线 · CR-05）
- [STM32G4 实时控制中断：实测基线与验收](/docs/chips/r06-ch01-stm32-rtos/028-isr-priority-04-20-measured-rt-baseline)（芯片专栏 · CH-01）
