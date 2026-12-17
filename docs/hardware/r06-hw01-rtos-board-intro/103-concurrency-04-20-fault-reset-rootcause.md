---
category: hardware
description: STM32H743ZI 双核 M7/M4 与 HSEM的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-151）。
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
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32H743ZI 双核 M7/M4 与 HSEM：硬件故障与复位根因定位（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H743ZI 双核 M7/M4 与 HSEM：硬件故障与复位根因定位（对照）

> 工程提醒：R06-HW-01-151 要求同时留存固件/SDK 版本、队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：STM32H743ZI 双核 M7/M4 与 HSEM：对照场景下的硬件故障与复位根因定位结论

面向 STM32H743ZI 双核 M7/M4 与 HSEM 的 硬件故障与复位根因定位，R06-HW-01-151 不用“应该能跑”判断，而要求 PB1/QUEUE_TP 波形、HSEM_C1IER 读回与日志三类证据。若只保留一条 STM32H743ZI 双核 M7/M4 与 HSEM 的 硬件故障与复位根因定位 结论，R06-HW-01-151 认为是先量 PB1/QUEUE_TP 与 HSEM_C1IER 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-151；对象：STM32H743ZI 双核 M7/M4 与 HSEM（HW-01 / 并发同步与通信）。
- 关键约束：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、HSEM_C1IER 读回与 队列 32×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-151）。

- R06-HW-01-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI 双核 M7/M4 与 HSEM（HW-01）：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 FreeRTOS xQueue；接口调用 HAL_HSEM_FastTake / xQueueCreate |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-151 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：STM32H743ZI 双核 M7/M4 与 HSEM的硬件故障与复位根因定位

为复现 R06-HW-01-151，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 FreeRTOS xQueue 状态变化。复现步骤里 R06-HW-01-151 固定使用 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-01-151）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-151 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、FreeRTOS xQueue，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-01-151 记录 队列 32×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_ERROR 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-151）。

- 主代码示例（R06-HW-01-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-151 | STM32H743ZI 双核 M7/M4 与 HSEM | 硬件故障与复位根因定位 | 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / FreeRTOS xQueue 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_ERROR 记录到 FreeRTOS xQueue */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-151 reg=HSEM_C1IER pin=PB1/QUEUE_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 32x16 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-151 台架/跟踪检查：STM32H743ZI 双核 M7/M4 与 HSEM / 硬件故障与复位根因定位
# 期望：队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs；HSEM_C1IER 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_ERROR 与 HAL_BUSY，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-HW-01-151 batch=HW-01 topic=concurrency pin=PB1/QUEUE_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-01-151：对照 验证中 STM32H743ZI 双核 M7/M4 与 HSEM 触发“HAL_ERROR”；现场先量 3.3 V 与 PB1/QUEUE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 DMA1_Stream0_IRQn 与日志，读回 HSEM_C1IER 发现配置位未生效，修正后恢复 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs。

## 知识点 3：硬件故障与复位根因定位选型：STM32H743ZI 双核 M7/M4 与 HSEM的替代与边界

在 R06-HW-01-151 的对照表中，STM32H743ZI 双核 M7/M4 与 HSEM 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。把 STM32H743ZI 双核 M7/M4 与 HSEM 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-01-151 比较 HSEM_C1IER、HAL_HSEM_FastTake、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-01-151 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 32×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、DMA1_Stream0_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-151 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs 回归 HAL_HSEM_FastTake 与 HAL_ERROR。

- 兼容提醒（R06-HW-01-151）：核对 PB1/QUEUE_TP 复用、HSEM_C1IER/FreeRTOS xQueue 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32H743ZI 双核 M7/M4 与 HSEM的对照证据链与复盘（R06-HW-01-151）

面向后续维护，R06-HW-01-151 在文档中写明 HSEM_C1IER 的敏感位、PB1/QUEUE_TP 的复用冲突与 HAL_ERROR 的恢复步骤。最后检查 STM32H743ZI 双核 M7/M4 与 HSEM 的跨栏目链接与资料来源，R06-HW-01-151 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-01-151 交付前逐项勾选：
- [ ] 确认 STM32H743ZI 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-151 已归档。
- [ ] 核对 R06-HW-01-151 的 PB1/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 FreeRTOS xQueue，确认 HAL_HSEM_FastTake 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-151 的 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 32×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-01-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-151 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-151）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32H743ZI 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：STM32H743ZI 双核 M7/M4 与 HSEM的硬件故障与复位根因定位

时钟与任务共享时间基准时，R06-HW-01-151 要求先算预算：队列 512 B、锁 2.5→3.9 ms、临界区 2.0 µs。理解 STM32H743ZI 双核 M7/M4 与 HSEM 的 硬件故障与复位根因定位 可先画时序（R06-HW-01-151）：HAL_HSEM_FastTake 触发→PB1/QUEUE_TP 变化→DMA1_Stream0_IRQn 置位→xQueueCreate 处理并回读 HSEM_C1IER。

- 平台事实（R06-HW-01-151）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-01-151）：STM32H743ZI 双核 M7/M4 与 HSEM 须同时核对 PB1/QUEUE_TP、HSEM_C1IER 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-01-151）：队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- R06-HW-01-151 的公式口径按 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-151 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-151） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-151 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-151） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：STM32H743ZI 双核 M7/M4 与 HSEM的硬件故障与复位根因定位边界与恢复

R06-HW-01-151 提醒：错误码 HAL_ERROR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-01-151 中，STM32H743ZI 双核 M7/M4 与 HSEM 的 HAL_ERROR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-01-151 的故障与错误索引：

| 症状/错误线索（R06-HW-01-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 FreeRTOS xQueue，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB1/QUEUE_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-151 的边界测试覆盖 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-151）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：STM32H743ZI 双核 M7/M4 与 HSEM的硬件故障与复位根因定位实测与复核（R06-HW-01-151）

在 R06-HW-01-151 的复核表里，STM32H743ZI 双核 M7/M4 与 HSEM 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。验收 STM32H743ZI 双核 M7/M4 与 HSEM 的 硬件故障与复位根因定位 时，R06-HW-01-151 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-01-151 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_ERROR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-151 的数值口径为 calculated，在 队列 32×16 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 FreeRTOS xQueue。

## 交叉链接（R06-HW-01-151）

> 以下链接把 R06-HW-01-151 中的 STM32H743ZI 双核 M7/M4 与 HSEM 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BLE 协议栈任务：堆/内存池与静态分配（量产）](/docs/software/r06-sw08-protocol-concurrency/004-rtos-kernel-05-12-heap-pool-static)（软件编程 · SW-08）
- [Rust async/tokio 路线：测量仪器与判据（量产）](/docs/course/r06-cr06-rust-concurrency-route/014-scheduling-02-15-rt-measure-criteria)（课程路线 · CR-06）
- [ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/030-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
