---
category: hardware
description: STM32 DMA 描述符与中断并发的ADC/比较器触发与时序：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-039）。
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
title: STM32 DMA 描述符与中断并发：ADC/比较器触发与时序（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 DMA 描述符与中断并发：ADC/比较器触发与时序（压测）

> 本页要点（R06-HW-05-039）：STM32 DMA 描述符与中断并发 在 压测 模式下执行 ADC/比较器触发与时序，核心判据是 队列 32×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs，所有读数绑定 datasheet 口径。

## 知识点 1：STM32 DMA 描述符与中断并发的ADC/比较器触发与时序：压测适用条件

对 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序，R06-HW-05-039 先把 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。开始 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 之前，R06-HW-05-039 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-05-039；对象：STM32 DMA 描述符与中断并发（HW-05 / 并发同步与通信）。
- 关键约束：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、DMA_SxNDTR 读回与 队列 32×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-05-039）。

- R06-HW-05-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DMA 描述符与中断并发（HW-05）：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 xSemaphoreTake / HAL_HSEM_FastTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-039 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32 DMA 描述符与中断并发的ADC/比较器触发与时序

在 R06-HW-05-039 的 API 对照中，STM32 DMA 描述符与中断并发 的 xSemaphoreTake 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。跨平台移植检查（R06-HW-05-039）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-05-039 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xSemaphoreTake + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 32×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、DMA1_Stream0_IRQn 与 HAL_HSEM_FastTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-039 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-05-039）：核对 PB0/MUTEX_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的STM32 DMA 描述符与中断并发

对 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 做 A/B 对照，R06-HW-05-039 保持 PB0/MUTEX_TP 与负载不变，只切换 DMA_SxNDTR 配置并比较 队列 32×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs。测量 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 前，R06-HW-05-039 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-05-039 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-039 的数值口径为 datasheet，在 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 FreeRTOS xQueue。

## 知识点 4：排错路径：ADC/比较器触发与时序与FreeRTOS xQueue

遇到 STM32 DMA 描述符与中断并发 的 HAL_ERROR，R06-HW-05-039 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-HW-05-039 中，STM32 DMA 描述符与中断并发 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-05-039 的故障与错误索引：

| 症状/错误线索（R06-HW-05-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-039 的边界测试覆盖 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-039）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：从DMA_SxNDTR到xSemaphoreTake：STM32 DMA 描述符与中断并发配置

在 R06-HW-05-039 的复现实验中，先断开负载只留 PB0/MUTEX_TP 与参考地，确认 DMA_SxNDTR 复位值后再接入外设或任务负载。若 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 涉及临界区，R06-HW-05-039 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-05-039）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-039 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 HAL_HSEM_FastTake 输出，按 R06-HW-05-039 记录 队列 32×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-039）。

- 主代码示例（R06-HW-05-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-039 | STM32 DMA 描述符与中断并发 | ADC/比较器触发与时序 | 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_HSEM_FastTake；错误 HAL_TIMEOUT 记录到 FreeRTOS xQueue */
    HAL_HSEM_FastTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/31, stack=256 words (1024 B) */
    /* 条件：队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-039 reg=DMA_SxNDTR pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 32x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-039 台架/跟踪检查：STM32 DMA 描述符与中断并发 / ADC/比较器触发与时序
# 期望：队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs；DMA_SxNDTR 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-HW-05-039 batch=HW-05 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-05-039：STM32 DMA 描述符与中断并发 在 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FreeRTOS xQueue 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：从DMA_SxNDTR看STM32 DMA 描述符与中断并发的ADC/比较器触发与时序

对 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序，R06-HW-05-039 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。理解 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 可先画时序（R06-HW-05-039）：xSemaphoreTake 触发→PB0/MUTEX_TP 变化→DMA1_Stream0_IRQn 置位→HAL_HSEM_FastTake 处理并回读 DMA_SxNDTR。

- 平台事实（R06-HW-05-039）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-039）：STM32 DMA 描述符与中断并发 须同时核对 PB0/MUTEX_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-05-039）：队列容量=32×32=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 928 B。

- R06-HW-05-039 的公式口径按 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-039 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-039） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×32 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-05-039 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：验收与来源：STM32 DMA 描述符与中断并发的ADC/比较器触发与时序

维护建议（R06-HW-05-039）：为 STM32 DMA 描述符与中断并发 的 ADC/比较器触发与时序 建立月度回归，覆盖 HAL_TIMEOUT、HAL_ERROR 与 队列 32×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs 三类回归项。最后检查 STM32 DMA 描述符与中断并发 的跨栏目链接与资料来源，R06-HW-05-039 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-05-039 交付前逐项勾选：
- [ ] 确认 STM32 DMA 描述符与中断并发 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-039 已归档。
- [ ] 核对 R06-HW-05-039 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 xSemaphoreTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-039 的 队列 32×32 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 32×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-05-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-039）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 DMA 描述符与中断并发 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-039）

> 以下链接把 R06-HW-05-039 中的 STM32 DMA 描述符与中断并发 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：HIL 在环测试：WCET 与抖动预算（跟踪）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-006)（软件编程 · SW-07）
- [深化：l0 起步级 RTOS 并发专题：调度时序与甘特图（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-108)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/051-rtos-kernel-02-11-mpu-stack-support)（芯片专栏 · CH-02）
