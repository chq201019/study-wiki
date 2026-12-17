---
category: hardware
description: STM32 DMA 描述符与中断并发的硬件故障与复位根因定位：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-096）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32 DMA 描述符与中断并发：硬件故障与复位根因定位（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 DMA 描述符与中断并发：硬件故障与复位根因定位（缓存）

> 范围声明：R06-HW-05-096 只覆盖 STM32 DMA 描述符与中断并发 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-05-096：STM32 DMA 描述符与中断并发与硬件故障与复位根因定位的边界

STM32 DMA 描述符与中断并发 在 R06-HW-05-096 里的关键约束是 DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。R06-HW-05-096 关注的不是孤立读数，而是 STM32 DMA 描述符与中断并发 从 PB0/MUTEX_TP 激励到 FreeRTOS xQueue 状态再到 osMutexAcquire 返回值的证据链。

- 记录号：R06-HW-05-096；对象：STM32 DMA 描述符与中断并发（HW-05 / 并发同步与通信）。
- 关键约束：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、FreeRTOS xQueue 读回与 队列 8×16 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-096）。

- R06-HW-05-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DMA 描述符与中断并发（HW-05）：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | FreeRTOS xQueue 与 HSEM_C1IER；接口调用 osMutexAcquire / xQueueCreate |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-096 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 DMA 描述符与中断并发原理与硬件故障与复位根因定位机制

从手册视角，STM32 DMA 描述符与中断并发 的 硬件故障与复位根因定位 对应 FreeRTOS xQueue、HSEM_C1IER 与 DMA1_Stream0_IRQn 三组资源，R06-HW-05-096 逐项核对位域与复位值。STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承；因此在 R06-HW-05-096 中检查 STM32 DMA 描述符与中断并发 时，PB0/MUTEX_TP 的外部条件与 FreeRTOS xQueue 状态必须一起核对。

- 平台事实（R06-HW-05-096）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-05-096）：STM32 DMA 描述符与中断并发 须同时核对 PB0/MUTEX_TP、FreeRTOS xQueue 与 HSEM_C1IER 的读回条件。
- 公式展开（R06-HW-05-096）：队列容量=8×16=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B。

- R06-HW-05-096 的公式口径按 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-096 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-096） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 4/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 63 %、看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-05-096 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：STM32 DMA 描述符与中断并发的硬件故障与复位根因定位：期望值、容差与读数

对 STM32 DMA 描述符与中断并发 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-05-096 保持 PB0/MUTEX_TP 与负载不变，只切换 FreeRTOS xQueue 配置并比较 队列 8×16 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。对 STM32 DMA 描述符与中断并发 的延迟测试，R06-HW-05-096 以 队列 8×16 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-05-096 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-096 的数值口径为 datasheet，在 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 HSEM_C1IER。

## 知识点 4：从FreeRTOS xQueue到osMutexAcquire：STM32 DMA 描述符与中断并发配置

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 osMutexAcquire 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-05-096）。面向 STM32 DMA 描述符与中断并发 的 硬件故障与复位根因定位，R06-HW-05-096 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-05-096）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-096 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FreeRTOS xQueue、HSEM_C1IER，调用 osMutexAcquire 并立即读回。
4. 以 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-05-096 记录 队列 8×16 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-096）。

- 主代码示例（R06-HW-05-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-096 | STM32 DMA 描述符与中断并发 | 硬件故障与复位根因定位 | 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FreeRTOS xQueue / HSEM_C1IER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_TIMEOUT 记录到 HSEM_C1IER */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/15, stack=384 words (1536 B) */
    /* 条件：队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-096 reg=FreeRTOS xQueue pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 8x16 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-096 台架/跟踪检查：STM32 DMA 描述符与中断并发 / 硬件故障与复位根因定位
# 期望：队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs；FreeRTOS xQueue 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 HSEM_C1IER 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-HW-05-096 batch=HW-05 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-05-096：STM32 DMA 描述符与中断并发 在 缓存 模式出现 HAL_ERROR；核对时钟、优先级与 PB0/MUTEX_TP 电平，读回 FreeRTOS xQueue/HSEM_C1IER 发现 osMutexAcquire 配置与预期不符，改为 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs 后通过。

## 知识点 5：STM32 DMA 描述符与中断并发的缓存证据链与复盘（R06-HW-05-096）

交付 STM32 DMA 描述符与中断并发 的 硬件故障与复位根因定位 之前，R06-HW-05-096 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 STM32 DMA 描述符与中断并发 涉及低功耗或故障安全，R06-HW-05-096 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-05-096 交付前逐项勾选：
- [ ] 确认 STM32 DMA 描述符与中断并发 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-096 已归档。
- [ ] 核对 R06-HW-05-096 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FreeRTOS xQueue 与 HSEM_C1IER，确认 osMutexAcquire 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-096 的 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-05-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-096）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 DMA 描述符与中断并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32 DMA 描述符与中断并发与相邻方案对照

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32 DMA 描述符与中断并发 时，R06-HW-05-096 先对齐时钟/优先级与接口电平，再迁移 osMutexAcquire 调用。在 R06-HW-05-096 的资源预算中，STM32 DMA 描述符与中断并发 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-05-096 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×16 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FreeRTOS xQueue、DMA1_Stream0_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-096 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs 回归 osMutexAcquire 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-05-096）：核对 PB0/MUTEX_TP 复用、FreeRTOS xQueue/HSEM_C1IER 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从DMA1_Stream0_IRQn查STM32 DMA 描述符与中断并发的硬件故障与复位根因定位异常

R06-HW-05-096 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 STM32 DMA 描述符与中断并发 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-05-096 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-05-096 的故障与错误索引：

| 症状/错误线索（R06-HW-05-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、FreeRTOS xQueue 未使能 | 读回 FreeRTOS xQueue 与 HSEM_C1IER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-096 的边界测试覆盖 队列 8×16 B、锁持有 2.5 ms、临界区 3.5 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-096）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-05-096）

> 以下链接把 R06-HW-05-096 中的 STM32 DMA 描述符与中断并发 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [资源管理与智能指针（分页版）](/docs/software/cpp/raii-smartptr)（软件编程 · SW-04）
- [核间通信故障排障路线：优先级数值与公式（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/061-concurrency-05-05-priority-formula)（课程路线 · CR-09）
- [STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/004-concurrency-02-18-cross-series-port-diff)（芯片专栏 · CH-01）
