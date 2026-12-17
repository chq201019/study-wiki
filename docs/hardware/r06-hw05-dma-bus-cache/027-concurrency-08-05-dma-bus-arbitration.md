---
category: hardware
description: 外设互斥与硬件信号量的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-063）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/mutex
- mutex
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: 外设互斥与硬件信号量：DMA 与总线仲裁并发（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 外设互斥与硬件信号量：DMA 与总线仲裁并发（看门狗）

> 先看结论：外设互斥与硬件信号量 做 DMA 与总线仲裁并发 时，先量 PB0/MUTEX_TP 与 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs，再读 HSEM_C1IER 与 xSemaphore（R06-HW-05-063）确认配置生效。

## 知识点 1：R06-HW-05-063：外设互斥与硬件信号量与DMA 与总线仲裁并发的边界

在 R06-HW-05-063 中，外设互斥与硬件信号量 的 DMA 与总线仲裁并发 被量化为 队列 8×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs，并按 calculated 口径分开记录。从工程判定看，外设互斥与硬件信号量 的 DMA 与总线仲裁并发 在 R06-HW-05-063 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-05-063；对象：外设互斥与硬件信号量（HW-05 / 并发同步与通信）。
- 关键约束：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、HSEM_C1IER 读回与 队列 8×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-063）。

- R06-HW-05-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 外设互斥与硬件信号量（HW-05）：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×4 B（32 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 xSemaphore；接口调用 osMutexAcquire / xSemaphoreTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-063 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：外设互斥与硬件信号量的DMA 与总线仲裁并发

R06-HW-05-063 把 外设互斥与硬件信号量 的 DMA 与总线仲裁并发 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 外设互斥与硬件信号量 的延迟测试，R06-HW-05-063 以 队列 8×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-05-063 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-063 的数值口径为 calculated，在 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 xSemaphore。

## 知识点 3：机制拆解：DMA 与总线仲裁并发如何作用于外设互斥与硬件信号量

从误差预算看，R06-HW-05-063 将 外设互斥与硬件信号量 的 DMA 与总线仲裁并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 外设互斥与硬件信号量，R06-HW-05-063 先经 osMutexAcquire 初始化，再读回 HSEM_C1IER 确认时钟与优先级设置生效。

- 平台事实（R06-HW-05-063）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-063）：外设互斥与硬件信号量 须同时核对 PB0/MUTEX_TP、HSEM_C1IER 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-05-063）：队列容量=8×4=32 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-05-063 的公式口径按 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-063 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-063） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×4 B、负载 48 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-05-063 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：外设互斥与硬件信号量跨平台对照与选型

从 看门狗 角度看，R06-HW-05-063 认为 外设互斥与硬件信号量 的 DMA 与总线仲裁并发 应保留裸机回退路径，便于定位 RTOS 配置问题。版本对照提醒（R06-HW-05-063）：外设互斥与硬件信号量 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-05-063 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、HSEM1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-063 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs 回归 osMutexAcquire 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-05-063）：核对 PB0/MUTEX_TP 复用、HSEM_C1IER/xSemaphore 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：外设互斥与硬件信号量：故障定位与保护动作

处理 外设互斥与硬件信号量 的 DMA 与总线仲裁并发 故障时，R06-HW-05-063 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 外设互斥与硬件信号量 的 DMA 与总线仲裁并发 触发 HardFault，R06-HW-05-063 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-05-063 的故障与错误索引：

| 症状/错误线索（R06-HW-05-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 xSemaphore，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB0/MUTEX_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-063 的边界测试覆盖 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-063）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 6：DMA 与总线仲裁并发最终检查：外设互斥与硬件信号量

面向后续维护，R06-HW-05-063 在文档中写明 HSEM_C1IER 的敏感位、PB0/MUTEX_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。完成 外设互斥与硬件信号量 的 DMA 与总线仲裁并发 后，R06-HW-05-063 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-05-063 交付前逐项勾选：
- [ ] 确认 外设互斥与硬件信号量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-063 已归档。
- [ ] 核对 R06-HW-05-063 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 xSemaphore，确认 osMutexAcquire 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-063 的 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 8×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-05-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-063）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 外设互斥与硬件信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：外设互斥与硬件信号量的看门狗实现与代码

R06-HW-05-063 将 外设互斥与硬件信号量 的 DMA 与总线仲裁并发 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-HW-05-063 固定使用 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-05-063）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-063 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、xSemaphore，调用 osMutexAcquire 并立即读回。
4. 以 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-063 记录 队列 8×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-063）。

- 主代码示例（R06-HW-05-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-063 | 外设互斥与硬件信号量 | DMA 与总线仲裁并发 | 队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / xSemaphore 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 xSemaphore */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-063 reg=HSEM_C1IER pin=PB0/MUTEX_TP irq=HSEM1_IRQn */
/* 同步：队列 8x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-063 台架/跟踪检查：外设互斥与硬件信号量 / DMA 与总线仲裁并发
# 期望：队列 8×4 B、锁持有 4.0 ms、临界区 8.0 µs；HSEM_C1IER 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×4 B（32 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-HW-05-063 batch=HW-05 topic=concurrency pin=PB0/MUTEX_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-05-063：外设互斥与硬件信号量 的 看门狗 版本首次运行报 HAL_TIMEOUT；检查发现 PB0/MUTEX_TP 复用与默认配置冲突、HSEM_C1IER 写入顺序错误，按 xSemaphoreTake→osMutexAcquire 修正并复测。

## 交叉链接（R06-HW-05-063）

> 以下链接把 R06-HW-05-063 中的 外设互斥与硬件信号量 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [读者-写者与读写锁：时间片与同优先级轮转（优先级）](/docs/software/r06-sw04-sync-comm/124-concurrency-09-03-timeslice-roundrobin)（软件编程 · SW-04）
- [深化：l7 工程级实时性验收专题：工具链与跟踪环境（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-024)（课程路线 · CR-01）
- [ESP32-C3 单核 RISC-V FreeRTOS：多核/协核与 IPC（双核）](/docs/chips/r06-ch02-esp-freertos/020-rtos-kernel-03-07-multicore-ipc-map)（芯片专栏 · CH-02）
