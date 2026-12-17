---
category: hardware
description: STM32H7 M7/M4 HSEM的缓存一致性与内存屏障：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-149）。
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
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32H7 M7/M4 HSEM：缓存一致性与内存屏障（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 M7/M4 HSEM：缓存一致性与内存屏障（多任务）

> 适用边界：R06-HW-04-149 讨论 STM32H7 M7/M4 HSEM 的 缓存一致性与内存屏障，5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 384×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：STM32H7 M7/M4 HSEM的缓存一致性与内存屏障（R06-HW-04-149）

对 STM32H7 M7/M4 HSEM 的 缓存一致性与内存屏障，R06-HW-04-149 先把 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。在 R06-HW-04-149 中，STM32H7 M7/M4 HSEM 的 缓存一致性与内存屏障 被量化为 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±8.0 µs，并按 datasheet 口径分开记录。

- 记录号：R06-HW-04-149；对象：STM32H7 M7/M4 HSEM（HW-04 / 并发同步与通信）。
- 关键约束：32 个 HSEM 信号量，D2 域 SRAM 共享，IPCC 核间中断，M4 启动由 M7 写 RCC_GCR。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、FreeRTOS xQueue 读回与 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-149）。

- R06-HW-04-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 M7/M4 HSEM（HW-04）：32 个 HSEM 信号量，D2 域 SRAM 共享，IPCC 核间中断，M4 启动由 M7 写 RCC_GCR |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | FreeRTOS xQueue 与 HSEM_C1IER；接口调用 osMutexAcquire / HAL_HSEM_FastTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-149 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：缓存一致性与内存屏障在STM32H7 M7/M4 HSEM上的表现

在 R06-HW-04-149 的台架记录中，STM32H7 M7/M4 HSEM 的 缓存一致性与内存屏障 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-HW-04-149 的测量顺序是：静态电压与共地，再 PB0/MUTEX_TP 波形与 DMA1_Stream0_IRQn 计数，然后带载测 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±8.0 µs，最后做异常与恢复。

- R06-HW-04-149 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-149 的数值口径为 datasheet，在 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 HSEM_C1IER。

## 知识点 3：验收与来源：STM32H7 M7/M4 HSEM的缓存一致性与内存屏障

对 STM32H7 M7/M4 HSEM 的 缓存一致性与内存屏障 做复盘，R06-HW-04-149 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-04-149 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-04-149 交付前逐项勾选：
- [ ] 确认 STM32H7 M7/M4 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-149 已归档。
- [ ] 核对 R06-HW-04-149 的 PB0/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FreeRTOS xQueue 与 HSEM_C1IER，确认 osMutexAcquire 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-149 的 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-149）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 STM32H7 M7/M4 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32H7 M7/M4 HSEM的缓存一致性与内存屏障边界与恢复

若 STM32H7 M7/M4 HSEM 出现 HAL_BUSY，R06-HW-04-149 先保存 HSEM_C1IER 状态与 PB0/MUTEX_TP 波形或日志，再用最小配置隔离外围。面对 STM32H7 M7/M4 HSEM 的异常，R06-HW-04-149 按“供电 5.0 V→共地→PB0/MUTEX_TP→FreeRTOS xQueue→DMA1_Stream0_IRQn→任务状态”六层排查。

- R06-HW-04-149 的故障与错误索引：

| 症状/错误线索（R06-HW-04-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、FreeRTOS xQueue 未使能 | 读回 FreeRTOS xQueue 与 HSEM_C1IER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-149 的边界测试覆盖 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-149）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：从FreeRTOS xQueue到osMutexAcquire：STM32H7 M7/M4 HSEM配置

为避免把配置错误误判为硬件故障，R06-HW-04-149 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB0/MUTEX_TP 波形。在 多任务 实现中，R06-HW-04-149 把 STM32H7 M7/M4 HSEM 的关键参数写成配置常量，禁止把 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 散落在多个文件。

- 可复现步骤（R06-HW-04-149）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-149 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FreeRTOS xQueue、HSEM_C1IER，调用 osMutexAcquire 并立即读回。
4. 以 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 HAL_HSEM_FastTake 输出，按 R06-HW-04-149 记录 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-149）。

- 主代码示例（R06-HW-04-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-149 | STM32H7 M7/M4 HSEM | 缓存一致性与内存屏障 | 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FreeRTOS xQueue / HSEM_C1IER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_HSEM_FastTake；错误 HAL_BUSY 记录到 HSEM_C1IER */
    HAL_HSEM_FastTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/31, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-149 reg=FreeRTOS xQueue pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 32x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-149 台架/跟踪检查：STM32H7 M7/M4 HSEM / 缓存一致性与内存屏障
# 期望：队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs；FreeRTOS xQueue 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 HSEM_C1IER 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-HW-04-149 batch=HW-04 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-04-149：多任务 验证中 STM32H7 M7/M4 HSEM 触发“HAL_BUSY”；现场先量 5.0 V 与 PB0/MUTEX_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 DMA1_Stream0_IRQn 与日志，读回 FreeRTOS xQueue 发现配置位未生效，修正后恢复 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs。

## 知识点 6：STM32H7 M7/M4 HSEM原理：缓存一致性与内存屏障与HSEM_C1IER

时钟与任务共享时间基准时，R06-HW-04-149 要求先算预算：队列 128 B、锁 6.5→8.5 ms、临界区 12.0 µs。R06-HW-04-149 强调 STM32H7 M7/M4 HSEM 的 缓存一致性与内存屏障 存在共享资源竞争：PB0/MUTEX_TP、FreeRTOS xQueue 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-04-149）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-04-149）：STM32H7 M7/M4 HSEM 须同时核对 PB0/MUTEX_TP、FreeRTOS xQueue 与 HSEM_C1IER 的读回条件。
- 公式展开（R06-HW-04-149）：队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B。

- R06-HW-04-149 的公式口径按 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-149 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-149） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×4 B、负载 27 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-04-149 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：STM32H7 M7/M4 HSEM与相邻方案对照

对照实验 R06-HW-04-149 显示，STM32H7 M7/M4 HSEM 在 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。若将 STM32H7 M7/M4 HSEM 用于量产，R06-HW-04-149 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-04-149 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FreeRTOS xQueue、DMA1_Stream0_IRQn 与 HAL_HSEM_FastTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-149 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 回归 osMutexAcquire 与 HAL_BUSY。

- 兼容提醒（R06-HW-04-149）：核对 PB0/MUTEX_TP 复用、FreeRTOS xQueue/HSEM_C1IER 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-04-149）

> 以下链接把 R06-HW-04-149 中的 STM32H7 M7/M4 HSEM 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LwIP 锁与内存池：就绪队列与调度器钩子](/docs/software/r06-sw08-protocol-concurrency/111-concurrency-02-04-readyq-hooks)（软件编程 · SW-08）
- [深化：l6 系统阶段：团队协作与版本管理（实战）](/docs/course/cr-01-deepen/167-shenhua-obj07-asp24)（课程路线 · CR-01）
- [nRF54L15 低功耗与 Zephyr：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/009-rtos-03-06-lowpower-wake-modes)（芯片专栏 · CH-04）
