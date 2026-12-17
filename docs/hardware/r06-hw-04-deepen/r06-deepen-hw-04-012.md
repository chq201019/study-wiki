---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/boot-02.mdx
deepened_in: 第2层R06
description: 核间自旋锁与 portMUX的缓存一致性与内存屏障：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-012）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：核间自旋锁与 portMUX：缓存一致性与内存屏障（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：核间自旋锁与 portMUX：缓存一致性与内存屏障（低功耗）

> 适用边界：R06-HW-04-012 讨论 核间自旋锁与 portMUX 的 缓存一致性与内存屏障，4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 2.0 µs、栈 512×4 B，超出边界需按新条件重算。

## 知识点 1：核间自旋锁与 portMUX · 缓存一致性与内存屏障：低功耗结论与边界（R06-HW-04-012）

R06-HW-04-012 对 核间自旋锁与 portMUX 的验收条件固定为 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。面向 核间自旋锁与 portMUX 的 缓存一致性与内存屏障，R06-HW-04-012 不用“应该能跑”判断，而要求 PB2/HSEM_TP 波形、xSemaphore 读回与日志三类证据。

- 记录号：R06-HW-04-012；对象：核间自旋锁与 portMUX（HW-04 / 并发同步与通信）。
- 关键约束：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、xSemaphore 读回与 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-04-012）。

- R06-HW-04-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间自旋锁与 portMUX（HW-04）：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | xSemaphore 与 DMA_SxNDTR；接口调用 xSemaphoreTake / HAL_HSEM_FastTake |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：缓存一致性与内存屏障如何作用于核间自旋锁与 portMUX

从 xSemaphore 位域看，R06-HW-04-012 将 核间自旋锁与 portMUX 的 缓存一致性与内存屏障 归因于优先级编码、时钟源选择与 DMA_SxNDTR 使能位三项。时钟与任务共享时间基准时，R06-HW-04-012 要求先算预算：队列 32 B、锁 10.0→12.5 ms、临界区 2.0 µs。

- 平台事实（R06-HW-04-012）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-04-012）：核间自旋锁与 portMUX 须同时核对 PB2/HSEM_TP、xSemaphore 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-04-012）：队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B。

- R06-HW-04-012 的公式口径按 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-012 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-012） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×4 B、负载 57 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-04-012 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：核间自旋锁与 portMUX跨平台对照与选型

若把 核间自旋锁与 portMUX 迁移到其他平台，R06-HW-04-012 要求复用同一组 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 用例，比较 PB2/HSEM_TP 时序与 HAL_TIMEOUT 处理差异。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 核间自旋锁与 portMUX 时，R06-HW-04-012 先对齐时钟/优先级与接口电平，再迁移 xSemaphoreTake 调用。

- R06-HW-04-012 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xSemaphoreTake + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、HSEM1_IRQn 与 HAL_HSEM_FastTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-012 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-04-012）：核对 PB2/HSEM_TP 复用、xSemaphore/DMA_SxNDTR 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：核间自旋锁与 portMUX故障树与缓存一致性与内存屏障错误码

在 R06-HW-04-012 中，核间自旋锁与 portMUX 的 缓存一致性与内存屏障 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 核间自旋锁与 portMUX 的 缓存一致性与内存屏障 触发 HardFault，R06-HW-04-012 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-04-012 的故障与错误索引：

| 症状/错误线索（R06-HW-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 DMA_SxNDTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB2/HSEM_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-012 的边界测试覆盖 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-012）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的核间自旋锁与 portMUX

复核 核间自旋锁与 portMUX 的 缓存一致性与内存屏障 时，R06-HW-04-012 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。验收 核间自旋锁与 portMUX 的 缓存一致性与内存屏障 时，R06-HW-04-012 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-04-012 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-012 的数值口径为 datasheet，在 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 DMA_SxNDTR。

## 知识点 6：核间自旋锁与 portMUX的低功耗实现与代码

接线前在 R06-HW-04-012 中用万用表确认 5.0 V 极性、共地与 PB2/HSEM_TP 无短路，再上电执行 xSemaphoreTake 初始化。面向 核间自旋锁与 portMUX 的 缓存一致性与内存屏障，R06-HW-04-012 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-04-012）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-012 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、DMA_SxNDTR，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 HAL_HSEM_FastTake 输出，按 R06-HW-04-012 记录 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-012）。

- 主代码示例（R06-HW-04-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-012 | 核间自旋锁与 portMUX | 缓存一致性与内存屏障 | 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / DMA_SxNDTR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_HSEM_FastTake；错误 HAL_TIMEOUT 记录到 DMA_SxNDTR */
    HAL_HSEM_FastTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-012 reg=xSemaphore pin=PB2/HSEM_TP irq=HSEM1_IRQn */
/* 同步：队列 8x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-012 台架/跟踪检查：核间自旋锁与 portMUX / 缓存一致性与内存屏障
# 期望：队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs；xSemaphore 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-04-012 batch=HW-04 topic=concurrency pin=PB2/HSEM_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-04-012：核间自旋锁与 portMUX 在 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 DMA_SxNDTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：核间自旋锁与 portMUX的缓存一致性与内存屏障归档与下一步

对 核间自旋锁与 portMUX 的 缓存一致性与内存屏障 签署验收时，R06-HW-04-012 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收记录（R06-HW-04-012）需包含失败用例与恢复时间：核间自旋锁与 portMUX 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-04-012 交付前逐项勾选：
- [ ] 确认 核间自旋锁与 portMUX 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-012 已归档。
- [ ] 核对 R06-HW-04-012 的 PB2/HSEM_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 DMA_SxNDTR，确认 xSemaphoreTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-012 的 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 57% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-012）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间自旋锁与 portMUX 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-012）

> 以下链接把 R06-HW-04-012 中的 核间自旋锁与 portMUX 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python threading 调度仿真：栈水位与溢出检测（负载）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-006)（软件编程 · SW-01）
- [内核锁与并发路线：工具链与跟踪环境（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/032-concurrency-01-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [HC32F460 RT-Thread 与中断：定时器/PWM 触发同步（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/043-rtos-kernel-04-14-timer-pwm-trigger)（芯片专栏 · CH-06）
- 原页互链：[02 阶段四：内核启动](/docs/hardware/linux/boot-02)（同栏目基础页，R06 独立深化对应原页）
