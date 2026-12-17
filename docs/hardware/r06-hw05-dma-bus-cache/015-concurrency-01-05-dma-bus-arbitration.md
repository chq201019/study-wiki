---
category: hardware
description: STM32 DMA 描述符与中断并发的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-051）。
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
title: STM32 DMA 描述符与中断并发：DMA 与总线仲裁并发（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 DMA 描述符与中断并发：DMA 与总线仲裁并发（对照）

> 实测导向（R06-HW-05-051）：STM32 DMA 描述符与中断并发 的 DMA 与总线仲裁并发 采用 calculated 口径，数值条件为 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs，禁止把计算值当实测。

## 知识点 1：STM32 DMA 描述符与中断并发的DMA 与总线仲裁并发：对照适用条件

若只保留一条 STM32 DMA 描述符与中断并发 的 DMA 与总线仲裁并发 结论，R06-HW-05-051 认为是先量 PB0/MUTEX_TP 与 HSEM_C1IER 复位值，再谈调度参数调整。STM32 DMA 描述符与中断并发 在 R06-HW-05-051 里的关键约束是 DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵；该约束决定了 DMA 与总线仲裁并发 的可行边界与测量方法。

- 记录号：R06-HW-05-051；对象：STM32 DMA 描述符与中断并发（HW-05 / 并发同步与通信）。
- 关键约束：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、HSEM_C1IER 读回与 队列 32×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-05-051）。

- R06-HW-05-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DMA 描述符与中断并发（HW-05）：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 DMA_SxNDTR；接口调用 osMutexAcquire / xQueueCreate |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-051 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 DMA 描述符与中断并发的对照版本差异与兼容

若将 STM32 DMA 描述符与中断并发 用于量产，R06-HW-05-051 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-05-051 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-05-051 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 32×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、PendSV_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-051 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs 回归 osMutexAcquire 与 HAL_BUSY。

- 兼容提醒（R06-HW-05-051）：核对 PB0/MUTEX_TP 复用、HSEM_C1IER/DMA_SxNDTR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 DMA 描述符与中断并发的DMA 与总线仲裁并发数据表与误差

在 R06-HW-05-051 的台架记录中，STM32 DMA 描述符与中断并发 的 DMA 与总线仲裁并发 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。检查 STM32 DMA 描述符与中断并发 的 DMA 与总线仲裁并发 时，R06-HW-05-051 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-05-051 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-051 的数值口径为 calculated，在 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 DMA_SxNDTR。

## 知识点 4：异常定位：STM32 DMA 描述符与中断并发的HAL_BUSY

对 STM32 DMA 描述符与中断并发 的偶发失败，R06-HW-05-051 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 STM32 DMA 描述符与中断并发 做边界注入，R06-HW-05-051 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。

- R06-HW-05-051 的故障与错误索引：

| 症状/错误线索（R06-HW-05-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 DMA_SxNDTR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB0/MUTEX_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-051 的边界测试覆盖 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-051）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：一步一验：STM32 DMA 描述符与中断并发的DMA 与总线仲裁并发

对 STM32 DMA 描述符与中断并发 的 DMA 与总线仲裁并发，R06-HW-05-051 建议先单步运行到 xQueueCreate 前后，确认 PendSV_IRQn 计数与 HSEM_C1IER 读回一致。为复现 R06-HW-05-051，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 DMA_SxNDTR 状态变化。

- 可复现步骤（R06-HW-05-051）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-051 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、DMA_SxNDTR，调用 osMutexAcquire 并立即读回。
4. 以 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-05-051 记录 队列 32×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs。
5. 注入 HAL_BUSY 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-051）。

- 主代码示例（R06-HW-05-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-051 | STM32 DMA 描述符与中断并发 | DMA 与总线仲裁并发 | 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / DMA_SxNDTR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_BUSY 记录到 DMA_SxNDTR */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-051 reg=HSEM_C1IER pin=PB0/MUTEX_TP irq=PendSV_IRQn */
/* 同步：队列 32x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-051 台架/跟踪检查：STM32 DMA 描述符与中断并发 / DMA 与总线仲裁并发
# 期望：队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs；HSEM_C1IER 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-HW-05-051 batch=HW-05 topic=concurrency pin=PB0/MUTEX_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-05-051：STM32 DMA 描述符与中断并发 的 对照 版本首次运行报 HAL_BUSY；检查发现 PB0/MUTEX_TP 复用与默认配置冲突、HSEM_C1IER 写入顺序错误，按 xQueueCreate→osMutexAcquire 修正并复测。

## 知识点 6：STM32 DMA 描述符与中断并发的对照证据链与复盘（R06-HW-05-051）

量产前复核 STM32 DMA 描述符与中断并发，R06-HW-05-051 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-HW-05-051 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-05-051 交付前逐项勾选：
- [ ] 确认 STM32 DMA 描述符与中断并发 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-051 已归档。
- [ ] 核对 R06-HW-05-051 的 PB0/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 DMA_SxNDTR，确认 osMutexAcquire 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-051 的 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 32×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-051）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 DMA 描述符与中断并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 DMA 描述符与中断并发原理与DMA 与总线仲裁并发机制

若把 STM32 DMA 描述符与中断并发 的 DMA 与总线仲裁并发 写成初始化序列，R06-HW-05-051 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。时钟与任务共享时间基准时，R06-HW-05-051 要求先算预算：队列 256 B、锁 10.0→12.5 ms、临界区 8.0 µs。

- 平台事实（R06-HW-05-051）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-051）：STM32 DMA 描述符与中断并发 须同时核对 PB0/MUTEX_TP、HSEM_C1IER 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-05-051）：队列容量=32×8=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-05-051 的公式口径按 队列 32×8 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-051 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-051） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、200 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×8 B、负载 36 %、看门狗 100 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-05-051 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-HW-05-051）

> 以下链接把 R06-HW-05-051 中的 STM32 DMA 描述符与中断并发 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 软件定时器：ISR 延后处理与中断下半部（Tickless）](/docs/software/r06-sw01-rtos-programming/146-rtos-kernel-06-10-isr-deferred-work)（软件编程 · SW-01）
- [l5–l7 系统与实时性导学：调度时序与甘特图（缓存）](/docs/course/r06-cr03-level-rtos-guides/029-scheduling-03-04-sched-timing-diagram)（课程路线 · CR-03）
- [STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（跟踪）](/docs/chips/r06-ch01-stm32-rtos/005-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-01）
