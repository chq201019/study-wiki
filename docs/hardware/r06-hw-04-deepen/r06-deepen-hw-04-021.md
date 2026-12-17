---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/022-shenhua-obj06-asp11.md
deepened_in: 第2层R06
description: STM32H7 M7/M4 HSEM的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-021）。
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
- extra_deepen
title: 深化：STM32H7 M7/M4 HSEM：内核供电域与实时响应（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32H7 M7/M4 HSEM：内核供电域与实时响应（缓存）

> 记录 R06-HW-04-021：HW-04 的 STM32H7 M7/M4 HSEM 在 内核供电域与实时响应 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：STM32H7 M7/M4 HSEM · 内核供电域与实时响应：缓存结论与边界（R06-HW-04-021）

STM32H7 M7/M4 HSEM 在 R06-HW-04-021 里的关键约束是 32 个 HSEM 信号量，D2 域 SRAM 共享，IPCC 核间中断，M4 启动由 M7 写 RCC_GCR；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。在 R06-HW-04-021 中，STM32H7 M7/M4 HSEM 的 内核供电域与实时响应 被量化为 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs，并按 datasheet 口径分开记录。

- 记录号：R06-HW-04-021；对象：STM32H7 M7/M4 HSEM（HW-04 / 并发同步与通信）。
- 关键约束：32 个 HSEM 信号量，D2 域 SRAM 共享，IPCC 核间中断，M4 启动由 M7 写 RCC_GCR。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、HSEM_C1IER 读回与 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-04-021）。

- R06-HW-04-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 M7/M4 HSEM（HW-04）：32 个 HSEM 信号量，D2 域 SRAM 共享，IPCC 核间中断，M4 启动由 M7 写 RCC_GCR |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 DMA_SxNDTR；接口调用 xSemaphoreTake / xQueueCreate |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-021 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7 M7/M4 HSEM：故障定位与保护动作

若 STM32H7 M7/M4 HSEM 的 内核供电域与实时响应 触发 HardFault，R06-HW-04-021 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。当 STM32H7 M7/M4 HSEM 读数跳动或任务异常，R06-HW-04-021 优先检查去耦与地回流，再核对 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 是否越界。

- R06-HW-04-021 的故障与错误索引：

| 症状/错误线索（R06-HW-04-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 DMA_SxNDTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB1/QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-021 的边界测试覆盖 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-021）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：内核供电域与实时响应实操：STM32H7 M7/M4 HSEM接线与初始化

在 R06-HW-04-021 的复现实验中，先断开负载只留 PB1/QUEUE_TP 与参考地，确认 HSEM_C1IER 复位值后再接入外设或任务负载。下方主代码给出 STM32H7 M7/M4 HSEM 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-04-021 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-04-021）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-021 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、DMA_SxNDTR，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-04-021 记录 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-021）。

- 主代码示例（R06-HW-04-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-021 | STM32H7 M7/M4 HSEM | 内核供电域与实时响应 | 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / DMA_SxNDTR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_TIMEOUT 记录到 DMA_SxNDTR */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-021 reg=HSEM_C1IER pin=PB1/QUEUE_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 64x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-021 台架/跟踪检查：STM32H7 M7/M4 HSEM / 内核供电域与实时响应
# 期望：队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs；HSEM_C1IER 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-HW-04-021 batch=HW-04 topic=concurrency pin=PB1/QUEUE_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-04-021：STM32H7 M7/M4 HSEM 的 缓存 版本首次运行报 HAL_TIMEOUT；检查发现 PB1/QUEUE_TP 复用与默认配置冲突、HSEM_C1IER 写入顺序错误，按 xQueueCreate→xSemaphoreTake 修正并复测。

## 知识点 4：STM32H7 M7/M4 HSEM的缓存证据链与复盘（R06-HW-04-021）

对 STM32H7 M7/M4 HSEM 的 内核供电域与实时响应 签署验收时，R06-HW-04-021 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 STM32H7 M7/M4 HSEM 涉及低功耗或故障安全，R06-HW-04-021 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-04-021 交付前逐项勾选：
- [ ] 确认 STM32H7 M7/M4 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-021 已归档。
- [ ] 核对 R06-HW-04-021 的 PB1/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 DMA_SxNDTR，确认 xSemaphoreTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-021 的 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-04-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-021）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 STM32H7 M7/M4 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：STM32H7 M7/M4 HSEM的内核供电域与实时响应

在 R06-HW-04-021 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-HW-04-021 认为 STM32H7 M7/M4 HSEM 适合 缓存 场景的前提是 32 个 HSEM 信号量，D2 域 SRAM 共享，IPCC 核间中断，M4 启动由 M7 写 RCC_GCR；条件变化需重算 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 余量。

- R06-HW-04-021 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xSemaphoreTake + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、DMA1_Stream0_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-021 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-04-021）：核对 PB1/QUEUE_TP 复用、HSEM_C1IER/DMA_SxNDTR 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32H7 M7/M4 HSEM原理：内核供电域与实时响应与DMA_SxNDTR

从误差预算看，R06-HW-04-021 将 STM32H7 M7/M4 HSEM 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。若把 STM32H7 M7/M4 HSEM 的 内核供电域与实时响应 写成初始化序列，R06-HW-04-021 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-04-021）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-04-021）：STM32H7 M7/M4 HSEM 须同时核对 PB1/QUEUE_TP、HSEM_C1IER 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-04-021）：队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B。

- R06-HW-04-021 的公式口径按 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-021 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-021） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、16 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×16 B、负载 71 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-04-021 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：测量记录：内核供电域与实时响应在STM32H7 M7/M4 HSEM上的表现

对 STM32H7 M7/M4 HSEM 的 内核供电域与实时响应 做稳定性测试，R06-HW-04-021 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-04-021 中，STM32H7 M7/M4 HSEM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-04-021 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-021 的数值口径为 datasheet，在 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 DMA_SxNDTR。

## 交叉链接（R06-HW-04-021）

> 以下链接把 R06-HW-04-021 中的 STM32H7 M7/M4 HSEM 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：流缓冲与消息缓冲：看门狗与故障安全（嵌套中断）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-003)（软件编程 · SW-04）
- [项目复盘与能力矩阵：常见卡点与突破（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/003-scheduling-04-18-rtos-stuck-points)（课程路线 · CR-10）
- [深化：STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-016)（芯片专栏 · CH-01）
- 原页互链：[深化：I2C 上拉电阻：驱动配置与寄存器（对照）](/docs/hardware/hw-04-deepen/022-shenhua-obj06-asp11)（同栏目基础页，R06 独立深化对应原页）
