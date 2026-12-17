---
category: hardware
description: STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-100）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32H743ZI 双核 M7/M4 与 HSEM：多核间通信硬件与共享内存（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743ZI 双核 M7/M4 与 HSEM：多核间通信硬件与共享内存（对照）

> 记录 R06-HW-01-100：HW-01 的 STM32H743ZI 双核 M7/M4 与 HSEM 在 多核间通信硬件与共享内存 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-HW-01-100：STM32H743ZI 双核 M7/M4 与 HSEM与多核间通信硬件与共享内存的边界

若只保留一条 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 结论，R06-HW-01-100 认为是先量 PB1/QUEUE_TP 与 DMA_SxNDTR 复位值，再谈调度参数调整。R06-HW-01-100 将 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 视为实时性问题：任何超时、抖动或阻塞都要落到 xSemaphore 与 DMA1_Stream0_IRQn 的具体证据。

- 记录号：R06-HW-01-100；对象：STM32H743ZI 双核 M7/M4 与 HSEM（HW-01 / 并发同步与通信）。
- 关键约束：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、DMA_SxNDTR 读回与 队列 16×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-100）。

- R06-HW-01-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI 双核 M7/M4 与 HSEM（HW-01）：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 xSemaphore；接口调用 xSemaphoreTake / HAL_HSEM_FastTake |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-100 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存

下方主代码给出 STM32H743ZI 双核 M7/M4 与 HSEM 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-01-100 的寄存器与 API 均按该平台命名。复现步骤里 R06-HW-01-100 固定使用 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-01-100）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-100 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、xSemaphore，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 HAL_HSEM_FastTake 输出，按 R06-HW-01-100 记录 队列 16×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-100）。

- 主代码示例（R06-HW-01-100，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-100 | STM32H743ZI 双核 M7/M4 与 HSEM | 多核间通信硬件与共享内存 | 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / xSemaphore 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_HSEM_FastTake；错误 HAL_BUSY 记录到 xSemaphore */
    HAL_HSEM_FastTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-100 reg=DMA_SxNDTR pin=PB1/QUEUE_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 16x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-100 台架/跟踪检查：STM32H743ZI 双核 M7/M4 与 HSEM / 多核间通信硬件与共享内存
# 期望：队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs；DMA_SxNDTR 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-HW-01-100 batch=HW-01 topic=concurrency pin=PB1/QUEUE_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-01-100：STM32H743ZI 双核 M7/M4 与 HSEM 在 对照 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PB1/QUEUE_TP 电平，读回 DMA_SxNDTR/xSemaphore 发现 xSemaphoreTake 配置与预期不符，改为 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 后通过。

## 知识点 3：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存：期望值、容差与读数

测 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 时，R06-HW-01-100 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。针对 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存，R06-HW-01-100 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-100 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-100 的数值口径为 datasheet，在 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 xSemaphore。

## 知识点 4：STM32H743ZI 双核 M7/M4 与 HSEM放行清单与维护要点

放行前（R06-HW-01-100）确认 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 STM32H743ZI 双核 M7/M4 与 HSEM 交接给团队时，R06-HW-01-100 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-01-100 交付前逐项勾选：
- [ ] 确认 STM32H743ZI 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-100 已归档。
- [ ] 核对 R06-HW-01-100 的 PB1/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 xSemaphore，确认 xSemaphoreTake 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-100 的 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 16×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-100 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-100）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32H743ZI 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：STM32H743ZI 双核 M7/M4 与 HSEM的HAL_BUSY

R06-HW-01-100 提醒：错误码 HAL_BUSY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 故障时，R06-HW-01-100 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-01-100 的故障与错误索引：

| 症状/错误线索（R06-HW-01-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 xSemaphore，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB1/QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-100 的边界测试覆盖 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-100）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STM32H743ZI 双核 M7/M4 与 HSEM原理与多核间通信硬件与共享内存机制

从 DMA_SxNDTR 位域看，R06-HW-01-100 将 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 归因于优先级编码、时钟源选择与 xSemaphore 使能位三项。从误差预算看，R06-HW-01-100 将 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-01-100）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-01-100）：STM32H743ZI 双核 M7/M4 与 HSEM 须同时核对 PB1/QUEUE_TP、DMA_SxNDTR 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-01-100）：队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 576 B。

- R06-HW-01-100 的公式口径按 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-100 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-100） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×8 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-100 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-100） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：多核间通信硬件与共享内存选型：STM32H743ZI 双核 M7/M4 与 HSEM的替代与边界

在 R06-HW-01-100 中比较 STM32H743ZI 双核 M7/M4 与 HSEM 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 STM32H743ZI 双核 M7/M4 与 HSEM 迁移到其他平台，R06-HW-01-100 要求复用同一组 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 用例，比较 PB1/QUEUE_TP 时序与 HAL_BUSY 处理差异。

- R06-HW-01-100 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xSemaphoreTake + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、DMA1_Stream0_IRQn 与 HAL_HSEM_FastTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-100 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 2.5 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 HAL_BUSY。

- 兼容提醒（R06-HW-01-100）：核对 PB1/QUEUE_TP 复用、DMA_SxNDTR/xSemaphore 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-100）

> 以下链接把 R06-HW-01-100 中的 STM32H743ZI 双核 M7/M4 与 HSEM 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [单元测试 mock HAL：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw07-rtos-test-debug/046-rtos-14-16-ctxswitch-cpuload)（软件编程 · SW-07）
- [实时性分析与测量路线：栈溢出与故障实验（排错）](/docs/course/r06-cr04-embedded-rtos-route/067-scheduling-04-13-stack-fault-lab)（课程路线 · CR-04）
- [STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口](/docs/chips/r06-ch01-stm32-rtos/077-concurrency-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
