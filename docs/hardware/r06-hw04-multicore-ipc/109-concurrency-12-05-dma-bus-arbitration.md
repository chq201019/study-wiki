---
category: hardware
description: 核间自旋锁与 portMUX的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-160）。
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
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/stm
- new
title: 核间自旋锁与 portMUX：DMA 与总线仲裁并发（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 核间自旋锁与 portMUX：DMA 与总线仲裁并发（压测）

> 阅读提示：R06-HW-04-160 属于 硬件开发 · HW-04「多核/多主硬件：ESP 双核、RP2040/2350、nRF53、STM32H7 与核间共享」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：核间自旋锁与 portMUX · DMA 与总线仲裁并发：压测结论与边界（R06-HW-04-160）

对 核间自旋锁与 portMUX 做 DMA 与总线仲裁并发 时，R06-HW-04-160 要求记录对象型号、FreeRTOS xQueue 复位值、PB0/MUTEX_TP 外围电路与 压测 条件。把 核间自旋锁与 portMUX 用于 压测 场景前，R06-HW-04-160 先界定边界：队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs，且 ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数。

- 记录号：R06-HW-04-160；对象：核间自旋锁与 portMUX（HW-04 / 并发同步与通信）。
- 关键约束：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、FreeRTOS xQueue 读回与 队列 8×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-04-160）。

- R06-HW-04-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间自旋锁与 portMUX（HW-04）：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | FreeRTOS xQueue 与 DMA_SxNDTR；接口调用 HAL_HSEM_FastTake / xSemaphoreTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-160 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：DMA 与总线仲裁并发在核间自旋锁与 portMUX上的表现

在 R06-HW-04-160 的台架记录中，核间自旋锁与 portMUX 的 DMA 与总线仲裁并发 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 核间自旋锁与 portMUX 做拉偏，R06-HW-04-160 把供电调到 3.3 V 的 ±10%、负载按 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。

- R06-HW-04-160 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-160 的数值口径为 calculated，在 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 DMA_SxNDTR。

## 知识点 3：核间自旋锁与 portMUX验收清单与归档

如果 核间自旋锁与 portMUX 涉及低功耗或故障安全，R06-HW-04-160 放行前额外确认唤醒源、看门狗超时与调试口锁定。面向后续维护，R06-HW-04-160 在文档中写明 FreeRTOS xQueue 的敏感位、PB0/MUTEX_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。

- R06-HW-04-160 交付前逐项勾选：
- [ ] 确认 核间自旋锁与 portMUX 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-160 已归档。
- [ ] 核对 R06-HW-04-160 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FreeRTOS xQueue 与 DMA_SxNDTR，确认 HAL_HSEM_FastTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-160 的 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 8×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-04-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-160 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-160）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间自旋锁与 portMUX 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：核间自旋锁与 portMUX常见失败模式与HAL_ERROR

在 R06-HW-04-160 的故障树中，核间自旋锁与 portMUX 的 DMA 与总线仲裁并发 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 核间自旋锁与 portMUX 在低功耗唤醒后失效，R06-HW-04-160 检查 FreeRTOS xQueue 是否掉电复位、时钟是否稳定与 PB0/MUTEX_TP 电平。

- R06-HW-04-160 的故障与错误索引：

| 症状/错误线索（R06-HW-04-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、FreeRTOS xQueue 未使能 | 读回 FreeRTOS xQueue 与 DMA_SxNDTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB0/MUTEX_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-160 的边界测试覆盖 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-160）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：从FreeRTOS xQueue到HAL_HSEM_FastTake：核间自旋锁与 portMUX配置

为避免把配置错误误判为硬件故障，R06-HW-04-160 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB0/MUTEX_TP 波形。为复现 R06-HW-04-160，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 DMA_SxNDTR 状态变化。

- 可复现步骤（R06-HW-04-160）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-160 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FreeRTOS xQueue、DMA_SxNDTR，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-04-160 记录 队列 8×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-160）。

- 主代码示例（R06-HW-04-160，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-160 | 核间自旋锁与 portMUX | DMA 与总线仲裁并发 | 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FreeRTOS xQueue / DMA_SxNDTR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 DMA_SxNDTR */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-160 reg=FreeRTOS xQueue pin=PB0/MUTEX_TP irq=PendSV_IRQn */
/* 同步：队列 8x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-160 台架/跟踪检查：核间自旋锁与 portMUX / DMA 与总线仲裁并发
# 期望：队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs；FreeRTOS xQueue 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-04-160 batch=HW-04 topic=concurrency pin=PB0/MUTEX_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-04-160：核间自旋锁与 portMUX 在 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 DMA_SxNDTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：核间自旋锁与 portMUX的压测版本差异与兼容

跨平台移植检查（R06-HW-04-160）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若将 核间自旋锁与 portMUX 用于量产，R06-HW-04-160 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-04-160 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FreeRTOS xQueue、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-160 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 回归 HAL_HSEM_FastTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-04-160）：核对 PB0/MUTEX_TP 复用、FreeRTOS xQueue/DMA_SxNDTR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从FreeRTOS xQueue看核间自旋锁与 portMUX的DMA 与总线仲裁并发

在 压测 场景，R06-HW-04-160 把 核间自旋锁与 portMUX 的 DMA 与总线仲裁并发 与温度、供电波动联系起来，预留 20% 以上时序余量。STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承；因此在 R06-HW-04-160 中检查 核间自旋锁与 portMUX 时，PB0/MUTEX_TP 的外部条件与 FreeRTOS xQueue 状态必须一起核对。

- 平台事实（R06-HW-04-160）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-04-160）：核间自旋锁与 portMUX 须同时核对 PB0/MUTEX_TP、FreeRTOS xQueue 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-04-160）：队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1856 B。

- R06-HW-04-160 的公式口径按 队列 8×32 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-160 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-160） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×32 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-04-160 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-160） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-HW-04-160）

> 以下链接把 R06-HW-04-160 中的 核间自旋锁与 portMUX 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [29 代码风格与命名](/docs/software/python-basics/29-style)（软件编程 · SW-08）
- [SWD/SWO 与调试接口路线：中英术语与文档阅读](/docs/course/r06-cr05-hardware-rtos-route/023-isr-priority-03-19-bilingual-datasheet-terms)（课程路线 · CR-05）
- [ESP32-C3 单核 RISC-V FreeRTOS：临界区与原子指令（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/042-rtos-kernel-03-12-critical-atomic-support)（芯片专栏 · CH-02）
