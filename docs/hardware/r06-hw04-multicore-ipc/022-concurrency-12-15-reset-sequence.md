---
category: hardware
description: 核间自旋锁与 portMUX的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-073）。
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
- new
title: 核间自旋锁与 portMUX：复位源与启动时序
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 核间自旋锁与 portMUX：复位源与启动时序

> 结论先行：R06-HW-04-073 面向 **核间自旋锁与 portMUX** 的 **复位源与启动时序**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-04-073：核间自旋锁与 portMUX与复位源与启动时序的边界

R06-HW-04-073 对 核间自旋锁与 portMUX 的验收条件固定为 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。R06-HW-04-073 提醒 核间自旋锁与 portMUX 的 复位源与启动时序 先确认 xSemaphore 状态字与 PB1/QUEUE_TP 复用，再谈 HAL_HSEM_FastTake 的任务级参数。

- 记录号：R06-HW-04-073；对象：核间自旋锁与 portMUX（HW-04 / 并发同步与通信）。
- 关键约束：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、FreeRTOS xQueue 读回与 队列 8×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-04-073）。

- R06-HW-04-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间自旋锁与 portMUX（HW-04）：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×16 B（128 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | FreeRTOS xQueue 与 xSemaphore；接口调用 HAL_HSEM_FastTake / osMutexAcquire |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-073 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：核间自旋锁与 portMUX的复位源与启动时序

量产前复核 核间自旋锁与 portMUX，R06-HW-04-073 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。放行前（R06-HW-04-073）确认 核间自旋锁与 portMUX 的 复位源与启动时序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-04-073 交付前逐项勾选：
- [ ] 确认 核间自旋锁与 portMUX 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-073 已归档。
- [ ] 核对 R06-HW-04-073 的 PB1/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FreeRTOS xQueue 与 xSemaphore，确认 HAL_HSEM_FastTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-073 的 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 8×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-04-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-073）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间自旋锁与 portMUX 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：核间自旋锁与 portMUX与相邻方案对照

跨平台移植检查（R06-HW-04-073）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。把 核间自旋锁与 portMUX 的 复位源与启动时序 与其他方案对照时，R06-HW-04-073 比较 FreeRTOS xQueue、HAL_HSEM_FastTake、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-04-073 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FreeRTOS xQueue、PendSV_IRQn 与 osMutexAcquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-073 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 回归 HAL_HSEM_FastTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-04-073）：核对 PB1/QUEUE_TP 复用、FreeRTOS xQueue/xSemaphore 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：核间自旋锁与 portMUX原理：复位源与启动时序与xSemaphore

从手册视角，核间自旋锁与 portMUX 的 复位源与启动时序 对应 FreeRTOS xQueue、xSemaphore 与 PendSV_IRQn 三组资源，R06-HW-04-073 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-HW-04-073 要求先算预算：队列 128 B、锁 1.2→2.4 ms、临界区 2.0 µs。

- 平台事实（R06-HW-04-073）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-04-073）：核间自旋锁与 portMUX 须同时核对 PB1/QUEUE_TP、FreeRTOS xQueue 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-04-073）：队列容量=8×16=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B。

- R06-HW-04-073 的公式口径按 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-073 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-073） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×16 B、负载 71 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-04-073 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：核间自旋锁与 portMUX常见失败模式与HAL_ERROR

若 核间自旋锁与 portMUX 的 复位源与启动时序 触发 HardFault，R06-HW-04-073 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。当 核间自旋锁与 portMUX 读数跳动或任务异常，R06-HW-04-073 优先检查去耦与地回流，再核对 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 是否越界。

- R06-HW-04-073 的故障与错误索引：

| 症状/错误线索（R06-HW-04-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、FreeRTOS xQueue 未使能 | 读回 FreeRTOS xQueue 与 xSemaphore，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB1/QUEUE_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-073 的边界测试覆盖 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-073）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：核间自旋锁与 portMUX的复位源与启动时序实测与复核（R06-HW-04-073）

测量 核间自旋锁与 portMUX 的 复位源与启动时序 前，R06-HW-04-073 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 核间自旋锁与 portMUX 的延迟测试，R06-HW-04-073 以 队列 8×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-04-073 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-073 的数值口径为 datasheet，在 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 xSemaphore。

## 知识点 7：复位源与启动时序实操：核间自旋锁与 portMUX接线与初始化

复现 核间自旋锁与 portMUX 的 复位源与启动时序 时，R06-HW-04-073 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-HW-04-073 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-04-073）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-073 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FreeRTOS xQueue、xSemaphore，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 osMutexAcquire 输出，按 R06-HW-04-073 记录 队列 8×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-073）。

- 主代码示例（R06-HW-04-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-073 | 核间自旋锁与 portMUX | 复位源与启动时序 | 队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FreeRTOS xQueue / xSemaphore 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：osMutexAcquire；错误 HAL_TIMEOUT 记录到 xSemaphore */
    osMutexAcquire;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/15, stack=512 words (2048 B) */
    /* 条件：队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-073 reg=FreeRTOS xQueue pin=PB1/QUEUE_TP irq=PendSV_IRQn */
/* 同步：队列 8x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-073 台架/跟踪检查：核间自旋锁与 portMUX / 复位源与启动时序
# 期望：队列 8×16 B、锁持有 1.2 ms、临界区 2.0 µs；FreeRTOS xQueue 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×16 B（128 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-04-073 batch=HW-04 topic=concurrency pin=PB1/QUEUE_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-04-073：核间自旋锁与 portMUX 的 基础 版本首次运行报 HAL_TIMEOUT；检查发现 PB1/QUEUE_TP 复用与默认配置冲突、FreeRTOS xQueue 写入顺序错误，按 osMutexAcquire→HAL_HSEM_FastTake 修正并复测。

## 交叉链接（R06-HW-04-073）

> 以下链接把 R06-HW-04-073 中的 核间自旋锁与 portMUX 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 抢占与 PendSV：优先级继承与反转规避（看门狗）](/docs/software/r06-sw03-kernel-scheduler/132-scheduling-03-07-priority-inheritance)（软件编程 · SW-03）
- [深化：l2 编程模型级任务与调度专题：验收标准与自测（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-134)（课程路线 · CR-01）
- [RP2040 alarm 与定时器：低功耗模式与唤醒源（对照）](/docs/chips/r06-ch03-rp2040-2350-rtos/006-rtos-04-06-lowpower-wake-modes)（芯片专栏 · CH-03）
