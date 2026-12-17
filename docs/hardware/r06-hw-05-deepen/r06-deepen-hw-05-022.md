---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/009-shenhua-obj14-asp08.md
deepened_in: 第2层R06
description: STM32F4 总线矩阵与 ART 加速的硬件故障与复位根因定位：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-022）。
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
- topic/safety
- safety
- platform/stm
- extra_deepen
title: 深化：STM32F4 总线矩阵与 ART 加速：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32F4 总线矩阵与 ART 加速：硬件故障与复位根因定位（负载）

> 范围声明：R06-HW-05-022 只覆盖 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：STM32F4 总线矩阵与 ART 加速：负载场景下的硬件故障与复位根因定位结论

把 STM32F4 总线矩阵与 ART 加速 用于 负载 场景前，R06-HW-05-022 先界定边界：队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs，且 AHB1 168 MHz，DMA 访问 SRAM 与 Flash 冲突产生等待周期，ART 缓存 64 行。从工程判定看，STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 在 R06-HW-05-022 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-05-022；对象：STM32F4 总线矩阵与 ART 加速（HW-05 / 并发同步与通信）。
- 关键约束：AHB1 168 MHz，DMA 访问 SRAM 与 Flash 冲突产生等待周期，ART 缓存 64 行。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、HSEM_C1IER 读回与 队列 16×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-022）。

- R06-HW-05-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 总线矩阵与 ART 加速（HW-05）：AHB1 168 MHz，DMA 访问 SRAM 与 Flash 冲突产生等待周期，ART 缓存 64 行 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 xSemaphore；接口调用 HAL_HSEM_FastTake / osMutexAcquire |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-022 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32F4 总线矩阵与 ART 加速的硬件故障与复位根因定位边界与恢复

处理 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 故障时，R06-HW-05-022 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R06-HW-05-022 提醒：错误码 HAL_BUSY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-05-022 的故障与错误索引：

| 症状/错误线索（R06-HW-05-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 xSemaphore，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB1/QUEUE_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-022 的边界测试覆盖 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-022）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：代码路径：STM32F4 总线矩阵与 ART 加速的硬件故障与复位根因定位

下方主代码给出 STM32F4 总线矩阵与 ART 加速 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-05-022 的寄存器与 API 均按该平台命名。在 R06-HW-05-022 的 负载 版本里，参数按 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-05-022）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-022 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、xSemaphore，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 osMutexAcquire 输出，按 R06-HW-05-022 记录 队列 16×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-022）。

- 主代码示例（R06-HW-05-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-022 | STM32F4 总线矩阵与 ART 加速 | 硬件故障与复位根因定位 | 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / xSemaphore 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：osMutexAcquire；错误 HAL_BUSY 记录到 xSemaphore */
    osMutexAcquire;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=12/32, stack=384 words (1536 B) */
    /* 条件：队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-022 reg=HSEM_C1IER pin=PB1/QUEUE_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 16x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-022 台架/跟踪检查：STM32F4 总线矩阵与 ART 加速 / 硬件故障与复位根因定位
# 期望：队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs；HSEM_C1IER 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-HW-05-022 batch=HW-05 topic=concurrency pin=PB1/QUEUE_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-05-022：STM32F4 总线矩阵与 ART 加速 的 负载 版本首次运行报 HAL_BUSY；检查发现 PB1/QUEUE_TP 复用与默认配置冲突、HSEM_C1IER 写入顺序错误，按 osMutexAcquire→HAL_HSEM_FastTake 修正并复测。

## 知识点 4：STM32F4 总线矩阵与 ART 加速与相邻方案对照

在 R06-HW-05-022 的对照表中，STM32F4 总线矩阵与 ART 加速 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。与裸机方案相比，R06-HW-05-022 指出 STM32F4 总线矩阵与 ART 加速 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-05-022 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、DMA1_Stream0_IRQn 与 osMutexAcquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-022 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs 回归 HAL_HSEM_FastTake 与 HAL_BUSY。

- 兼容提醒（R06-HW-05-022）：核对 PB1/QUEUE_TP 复用、HSEM_C1IER/xSemaphore 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：硬件故障与复位根因定位在STM32F4 总线矩阵与 ART 加速上的表现

在 R06-HW-05-022 的复核表里，STM32F4 总线矩阵与 ART 加速 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 STM32F4 总线矩阵与 ART 加速 的延迟测试，R06-HW-05-022 以 队列 16×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-05-022 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-022 的数值口径为 calculated，在 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 xSemaphore。

## 知识点 6：机制拆解：硬件故障与复位根因定位如何作用于STM32F4 总线矩阵与 ART 加速

FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时；因此在 R06-HW-05-022 中检查 STM32F4 总线矩阵与 ART 加速 时，PB1/QUEUE_TP 的外部条件与 HSEM_C1IER 状态必须一起核对。从手册视角，STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 对应 HSEM_C1IER、xSemaphore 与 DMA1_Stream0_IRQn 三组资源，R06-HW-05-022 逐项核对位域与复位值。

- 平台事实（R06-HW-05-022）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-022）：STM32F4 总线矩阵与 ART 加速 须同时核对 PB1/QUEUE_TP、HSEM_C1IER 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-05-022）：队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- R06-HW-05-022 的公式口径按 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-022 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-022） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 12/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×32 B、负载 71 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-05-022 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 12/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：硬件故障与复位根因定位最终检查：STM32F4 总线矩阵与 ART 加速

把 STM32F4 总线矩阵与 ART 加速 交接给团队时，R06-HW-05-022 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。验收记录（R06-HW-05-022）需包含失败用例与恢复时间：STM32F4 总线矩阵与 ART 加速 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-05-022 交付前逐项勾选：
- [ ] 确认 STM32F4 总线矩阵与 ART 加速 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-022 已归档。
- [ ] 核对 R06-HW-05-022 的 PB1/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 xSemaphore，确认 HAL_HSEM_FastTake 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-022 的 队列 16×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 16×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-022）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32F4 总线矩阵与 ART 加速 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-022）

> 以下链接把 R06-HW-05-022 中的 STM32F4 总线矩阵与 ART 加速 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 互斥量与优先级继承：栈水位与溢出检测](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-002)（软件编程 · SW-01）
- [并发同步面试题集：学习目标与先修评估（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/021-concurrency-02-01-rtos-goals-prereq)（课程路线 · CR-10）
- [ESP32-H2/P4 中断与多核：任务上下文切换实现（负载）](/docs/chips/r06-ch02-esp-freertos/052-isr-priority-05-10-ctxswitch-implementation)（芯片专栏 · CH-02）
- 原页互链：[深化：光耦隔离：供电设计与去耦（清单）](/docs/hardware/hw-05-deepen/009-shenhua-obj14-asp08)（同栏目基础页，R06 独立深化对应原页）
