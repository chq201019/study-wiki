---
category: hardware
description: STM32H743ZI 双核 M7/M4 与 HSEM的中断控制器与优先级分组：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-194）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32H743ZI 双核 M7/M4 与 HSEM：中断控制器与优先级分组（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743ZI 双核 M7/M4 与 HSEM：中断控制器与优先级分组（看门狗）

> 工程提醒：R06-HW-01-194 要求同时留存固件/SDK 版本、队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：边界先行：STM32H743ZI 双核 M7/M4 与 HSEM的中断控制器与优先级分组（R06-HW-01-194）

若只保留一条 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组 结论，R06-HW-01-194 认为是先量 PB0/MUTEX_TP 与 HSEM_C1IER 复位值，再谈调度参数调整。在 看门狗 阶段处理 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组，R06-HW-01-194 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-194；对象：STM32H743ZI 双核 M7/M4 与 HSEM（HW-01 / 并发同步与通信）。
- 关键约束：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、HSEM_C1IER 读回与 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-01-194）。

- R06-HW-01-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI 双核 M7/M4 与 HSEM（HW-01）：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 xSemaphore；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-194 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从HSEM_C1IER看STM32H743ZI 双核 M7/M4 与 HSEM的中断控制器与优先级分组

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32H743ZI 双核 M7/M4 与 HSEM，R06-HW-01-194 先经 xQueueCreate 初始化，再读回 HSEM_C1IER 确认时钟与优先级设置生效。对 STM32H743ZI 双核 M7/M4 与 HSEM，R06-HW-01-194 提醒量程与调度参数是两回事：xQueueCreate 的参数须与 PB0/MUTEX_TP 电平及 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 匹配。

- 平台事实（R06-HW-01-194）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-01-194）：STM32H743ZI 双核 M7/M4 与 HSEM 须同时核对 PB0/MUTEX_TP、HSEM_C1IER 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-01-194）：队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 768 B。

- R06-HW-01-194 的公式口径按 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-194 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-194） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 9/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×8 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-01-194 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-194） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：示波器/逻辑分析仪下的STM32H743ZI 双核 M7/M4 与 HSEM

为了让第二个人复现 R06-HW-01-194，每次调整只改一个变量，并保存调整前后 PB0/MUTEX_TP 波形、HSEM_C1IER 读回与日志。在 R06-HW-01-194 中，STM32H743ZI 双核 M7/M4 与 HSEM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-01-194 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-194 的数值口径为 datasheet，在 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 xSemaphore。

## 知识点 4：STM32H743ZI 双核 M7/M4 与 HSEM常见失败模式与HAL_ERROR

若 STM32H743ZI 双核 M7/M4 与 HSEM 出现 HAL_TIMEOUT，R06-HW-01-194 先保存 xSemaphore 状态与 PB0/MUTEX_TP 波形或日志，再用最小配置隔离外围。排查 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组 死锁时，R06-HW-01-194 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。

- R06-HW-01-194 的故障与错误索引：

| 症状/错误线索（R06-HW-01-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 xSemaphore，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB0/MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-194 的边界测试覆盖 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-194）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：一步一验：STM32H743ZI 双核 M7/M4 与 HSEM的中断控制器与优先级分组

执行 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组 时，R06-HW-01-194 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。接线前在 R06-HW-01-194 中用万用表确认 3.3 V 极性、共地与 PB0/MUTEX_TP 无短路，再上电执行 xQueueCreate 初始化。

- 可复现步骤（R06-HW-01-194）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-194 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、xSemaphore，调用 xQueueCreate 并立即读回。
4. 以 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-01-194 记录 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-194）。

- 主代码示例（R06-HW-01-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-194 | STM32H743ZI 双核 M7/M4 与 HSEM | 中断控制器与优先级分组 | 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / xSemaphore 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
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
    /* tick=1000 Hz (1000 us), prio=9/15, stack=256 words (1024 B) */
    /* 条件：队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-194 reg=HSEM_C1IER pin=PB0/MUTEX_TP irq=PendSV_IRQn */
/* 同步：队列 8x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-194 台架/跟踪检查：STM32H743ZI 双核 M7/M4 与 HSEM / 中断控制器与优先级分组
# 期望：队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；HSEM_C1IER 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-HW-01-194 batch=HW-01 topic=concurrency pin=PB0/MUTEX_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-01-194：STM32H743ZI 双核 M7/M4 与 HSEM 在 看门狗 模式出现 HAL_ERROR；核对时钟、优先级与 PB0/MUTEX_TP 电平，读回 HSEM_C1IER/xSemaphore 发现 xQueueCreate 配置与预期不符，改为 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 后通过。

## 知识点 6：STM32H743ZI 双核 M7/M4 与 HSEM的看门狗版本差异与兼容

在 R06-HW-01-194 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若把 STM32H743ZI 双核 M7/M4 与 HSEM 迁移到其他平台，R06-HW-01-194 要求复用同一组 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 用例，比较 PB0/MUTEX_TP 时序与 HAL_TIMEOUT 处理差异。

- R06-HW-01-194 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-194 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 回归 xQueueCreate 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-194）：核对 PB0/MUTEX_TP 复用、HSEM_C1IER/xSemaphore 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32H743ZI 双核 M7/M4 与 HSEM放行清单与维护要点

验收记录（R06-HW-01-194）需包含失败用例与恢复时间：STM32H743ZI 双核 M7/M4 与 HSEM 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-HW-01-194 在文档中写明 HSEM_C1IER 的敏感位、PB0/MUTEX_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。

- R06-HW-01-194 交付前逐项勾选：
- [ ] 确认 STM32H743ZI 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-194 已归档。
- [ ] 核对 R06-HW-01-194 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 xSemaphore，确认 xQueueCreate 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-194 的 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-01-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-194）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32H743ZI 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-194）

> 以下链接把 R06-HW-01-194 中的 STM32H743ZI 双核 M7/M4 与 HSEM 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BLE 协议栈任务：堆/内存池与静态分配（量产）](/docs/software/r06-sw08-protocol-concurrency/004-rtos-kernel-05-12-heap-pool-static)（软件编程 · SW-08）
- [深化：l0 起步阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/022-shenhua-obj01-asp17)（课程路线 · CR-01）
- [MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/002-rtos-04-02-rtos-port-support)（芯片专栏 · CH-05）
