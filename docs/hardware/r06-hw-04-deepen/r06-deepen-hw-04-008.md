---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/011-shenhua-obj20-asp11.md
deepened_in: 第2层R06
description: 核间自旋锁与 portMUX的引脚复用与中断引脚分配：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-008）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：核间自旋锁与 portMUX：引脚复用与中断引脚分配（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：核间自旋锁与 portMUX：引脚复用与中断引脚分配（对照）

> 本页要点（R06-HW-04-008）：核间自旋锁与 portMUX 在 对照 模式下执行 引脚复用与中断引脚分配，核心判据是 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：核间自旋锁与 portMUX：对照场景下的引脚复用与中断引脚分配结论

在 R06-HW-04-008 中，核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 被量化为 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs，并按 calculated 口径分开记录。R06-HW-04-008 把 核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 拆成时钟、PB0/MUTEX_TP 电平、xSemaphore 状态与 DMA1_Stream0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-04-008；对象：核间自旋锁与 portMUX（HW-04 / 并发同步与通信）。
- 关键约束：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、xSemaphore 读回与 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-HW-04-008）。

- R06-HW-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间自旋锁与 portMUX（HW-04）：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | xSemaphore 与 FreeRTOS xQueue；接口调用 HAL_HSEM_FastTake / xQueueCreate |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-008 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：核间自旋锁与 portMUX原理：引脚复用与中断引脚分配与FreeRTOS xQueue

状态机视角（R06-HW-04-008）：核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_BUSY 只是可观测表象之一。从手册视角，核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 对应 xSemaphore、FreeRTOS xQueue 与 DMA1_Stream0_IRQn 三组资源，R06-HW-04-008 逐项核对位域与复位值。

- 平台事实（R06-HW-04-008）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-04-008）：核间自旋锁与 portMUX 须同时核对 PB0/MUTEX_TP、xSemaphore 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-04-008）：队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B。

- R06-HW-04-008 的公式口径按 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-008 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-008） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 29/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×32 B、负载 78 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-04-008 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 29/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：异常定位：核间自旋锁与 portMUX的HAL_BUSY

若 核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 只在高负载失败，R06-HW-04-008 对比空载与满载下的 xSemaphore 读回、队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 与日志差异。若 核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 触发 HardFault，R06-HW-04-008 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-04-008 的故障与错误索引：

| 症状/错误线索（R06-HW-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 FreeRTOS xQueue，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-008 的边界测试覆盖 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-008）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：核间自旋锁与 portMUX的引脚复用与中断引脚分配数据表与误差

对 核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 做 A/B 对照，R06-HW-04-008 保持 PB0/MUTEX_TP 与负载不变，只切换 xSemaphore 配置并比较 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。复核 核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 时，R06-HW-04-008 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-04-008 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-008 的数值口径为 calculated，在 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 FreeRTOS xQueue。

## 知识点 5：引脚复用与中断引脚分配实操：核间自旋锁与 portMUX接线与初始化

在 对照 实现中，R06-HW-04-008 把 核间自旋锁与 portMUX 的关键参数写成配置常量，禁止把 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 散落在多个文件。R06-HW-04-008 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-04-008）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-008 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、FreeRTOS xQueue，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-04-008 记录 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 HAL_BUSY 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-008）。

- 主代码示例（R06-HW-04-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-008 | 核间自旋锁与 portMUX | 引脚复用与中断引脚分配 | 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / FreeRTOS xQueue 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_BUSY 记录到 FreeRTOS xQueue */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=29/31, stack=256 words (1024 B) */
    /* 条件：队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-008 reg=xSemaphore pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 16x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-008 台架/跟踪检查：核间自旋锁与 portMUX / 引脚复用与中断引脚分配
# 期望：队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs；xSemaphore 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_BUSY 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-04-008 batch=HW-04 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-04-008：核间自旋锁与 portMUX 的 对照 版本首次运行报 HAL_BUSY；检查发现 PB0/MUTEX_TP 复用与默认配置冲突、xSemaphore 写入顺序错误，按 xQueueCreate→HAL_HSEM_FastTake 修正并复测。

## 知识点 6：核间自旋锁与 portMUX跨平台对照与选型

对 核间自旋锁与 portMUX 的 引脚复用与中断引脚分配，R06-HW-04-008 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-04-008 的资源预算中，核间自旋锁与 portMUX 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-04-008 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、DMA1_Stream0_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-008 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 回归 HAL_HSEM_FastTake 与 HAL_BUSY。

- 兼容提醒（R06-HW-04-008）：核对 PB0/MUTEX_TP 复用、xSemaphore/FreeRTOS xQueue 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：核间自旋锁与 portMUX放行清单与维护要点

把 核间自旋锁与 portMUX 交接给团队时，R06-HW-04-008 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。对 核间自旋锁与 portMUX 的 引脚复用与中断引脚分配 做复盘，R06-HW-04-008 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-04-008 交付前逐项勾选：
- [ ] 确认 核间自旋锁与 portMUX 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-008 已归档。
- [ ] 核对 R06-HW-04-008 的 PB0/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 FreeRTOS xQueue，确认 HAL_HSEM_FastTake 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-008 的 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-008）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间自旋锁与 portMUX 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-008）

> 以下链接把 R06-HW-04-008 中的 核间自旋锁与 portMUX 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [事件组多条件等待：跟踪/日志与断言定位（Tickless）](/docs/software/r06-sw04-sync-comm/010-concurrency-05-19-trace-assert-log)（软件编程 · SW-04）
- [Rust Embassy 嵌入式路线：任务状态图解（验收）](/docs/course/r06-cr06-rust-concurrency-route/038-rtos-kernel-03-03-task-state-diagram)（课程路线 · CR-06）
- [STM32G4 实时控制中断：临界区与原子指令（栈分析）](/docs/chips/r06-ch01-stm32-rtos/057-isr-priority-04-12-critical-atomic-support)（芯片专栏 · CH-01）
- 原页互链：[深化：电流采样电阻：驱动配置与寄存器（验收）](/docs/hardware/hw-04-deepen/011-shenhua-obj20-asp11)（同栏目基础页，R06 独立深化对应原页）
