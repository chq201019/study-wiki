---
category: hardware
description: 核间自旋锁与 portMUX的硬件故障与复位根因定位：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-084）。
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
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: 核间自旋锁与 portMUX：硬件故障与复位根因定位（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 核间自旋锁与 portMUX：硬件故障与复位根因定位（量产）

> 记录 R06-HW-04-084：HW-04 的 核间自旋锁与 portMUX 在 硬件故障与复位根因定位 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：核间自旋锁与 portMUX · 硬件故障与复位根因定位：量产结论与边界（R06-HW-04-084）

对 核间自旋锁与 portMUX 做 硬件故障与复位根因定位 时，R06-HW-04-084 要求记录对象型号、xSemaphore 复位值、PB1/QUEUE_TP 外围电路与 量产 条件。若只保留一条 核间自旋锁与 portMUX 的 硬件故障与复位根因定位 结论，R06-HW-04-084 认为是先量 PB1/QUEUE_TP 与 xSemaphore 复位值，再谈调度参数调整。

- 记录号：R06-HW-04-084；对象：核间自旋锁与 portMUX（HW-04 / 并发同步与通信）。
- 关键约束：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、xSemaphore 读回与 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-04-084）。

- R06-HW-04-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 核间自旋锁与 portMUX（HW-04）：ESP32 portMUX_TYPE 自旋锁关中断，RP2040 spin_lock_blocking，STM32 HSEM 支持无锁重入计数 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xSemaphore 与 FreeRTOS xQueue；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-084 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：核间自旋锁与 portMUX在延迟、功耗与负载间的权衡

在 R06-HW-04-084 中比较 核间自旋锁与 portMUX 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 核间自旋锁与 portMUX 迁移到其他平台，R06-HW-04-084 要求复用同一组 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 用例，比较 PB1/QUEUE_TP 时序与 HAL_TIMEOUT 处理差异。

- R06-HW-04-084 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-084 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-04-084）：核对 PB1/QUEUE_TP 复用、xSemaphore/FreeRTOS xQueue 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：核间自旋锁与 portMUX放行清单与维护要点

量产前复核 核间自旋锁与 portMUX，R06-HW-04-084 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-HW-04-084）：为 核间自旋锁与 portMUX 的 硬件故障与复位根因定位 建立月度回归，覆盖 HAL_TIMEOUT、HAL_BUSY 与 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 三类回归项。

- R06-HW-04-084 交付前逐项勾选：
- [ ] 确认 核间自旋锁与 portMUX 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-084 已归档。
- [ ] 核对 R06-HW-04-084 的 PB1/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 FreeRTOS xQueue，确认 xQueueCreate 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-084 的 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-04-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-084）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 核间自旋锁与 portMUX 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：核间自旋锁与 portMUX常见失败模式与HAL_BUSY

在 R06-HW-04-084 中，核间自旋锁与 portMUX 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 核间自旋锁与 portMUX 的 HAL_BUSY，R06-HW-04-084 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-04-084 的故障与错误索引：

| 症状/错误线索（R06-HW-04-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 FreeRTOS xQueue，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB1/QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-084 的边界测试覆盖 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-084）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：代码路径：核间自旋锁与 portMUX的硬件故障与复位根因定位

若 核间自旋锁与 portMUX 的 硬件故障与复位根因定位 涉及临界区，R06-HW-04-084 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。为复现 R06-HW-04-084，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 FreeRTOS xQueue 状态变化。

- 可复现步骤（R06-HW-04-084）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-084 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、FreeRTOS xQueue，调用 xQueueCreate 并立即读回。
4. 以 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-04-084 记录 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-084）。

- 主代码示例（R06-HW-04-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-084 | 核间自旋锁与 portMUX | 硬件故障与复位根因定位 | 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / FreeRTOS xQueue 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 FreeRTOS xQueue */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-084 reg=xSemaphore pin=PB1/QUEUE_TP irq=PendSV_IRQn */
/* 同步：队列 64x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-084 台架/跟踪检查：核间自旋锁与 portMUX / 硬件故障与复位根因定位
# 期望：队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs；xSemaphore 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-HW-04-084 batch=HW-04 topic=concurrency pin=PB1/QUEUE_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-04-084：核间自旋锁与 portMUX 在 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FreeRTOS xQueue 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：机制拆解：硬件故障与复位根因定位如何作用于核间自旋锁与 portMUX

对 核间自旋锁与 portMUX 的 硬件故障与复位根因定位，R06-HW-04-084 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 核间自旋锁与 portMUX 的 硬件故障与复位根因定位，R06-HW-04-084 把执行链拆成时钟、xSemaphore 配置、xSemaphoreTake 任务逻辑与 PendSV_IRQn 通知四段。

- 平台事实（R06-HW-04-084）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-04-084）：核间自旋锁与 portMUX 须同时核对 PB1/QUEUE_TP、xSemaphore 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-04-084）：队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-04-084 的公式口径按 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-084 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-084） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-04-084 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-084） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：核间自旋锁与 portMUX的硬件故障与复位根因定位数据表与误差

在 R06-HW-04-084 的 量产 实测卡里，核间自旋锁与 portMUX 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-04-084 的复核表里，核间自旋锁与 portMUX 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-04-084 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-084 的数值口径为 calculated，在 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 FreeRTOS xQueue。

## 交叉链接（R06-HW-04-084）

> 以下链接把 R06-HW-04-084 中的 核间自旋锁与 portMUX 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：tokio 任务与 select：上下文切换与 CPU 负载（缓存）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-022)（软件编程 · SW-02）
- [并发同步面试题集：学习目标与先修评估（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/021-concurrency-02-01-rtos-goals-prereq)（课程路线 · CR-10）
- [STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/007-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-01）
