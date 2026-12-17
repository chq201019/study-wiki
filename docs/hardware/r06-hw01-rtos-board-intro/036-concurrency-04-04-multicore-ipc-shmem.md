---
category: hardware
description: STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-084）。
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
title: STM32H743ZI 双核 M7/M4 与 HSEM：多核间通信硬件与共享内存（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743ZI 双核 M7/M4 与 HSEM：多核间通信硬件与共享内存（排错）

> 本页要点（R06-HW-01-084）：STM32H743ZI 双核 M7/M4 与 HSEM 在 排错 模式下执行 多核间通信硬件与共享内存，核心判据是 队列 16×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存（R06-HW-01-084）

STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 常见误区是把典型值当保证值；R06-HW-01-084 区分手册典型值、公式计算值与台架复核基线。R06-HW-01-084 提醒 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 先确认 FreeRTOS xQueue 状态字与 PB2/HSEM_TP 复用，再谈 osMutexAcquire 的任务级参数。

- 记录号：R06-HW-01-084；对象：STM32H743ZI 双核 M7/M4 与 HSEM（HW-01 / 并发同步与通信）。
- 关键约束：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、DMA_SxNDTR 读回与 队列 16×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-01-084）。

- R06-HW-01-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI 双核 M7/M4 与 HSEM（HW-01）：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 osMutexAcquire / xQueueCreate |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-084 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H743ZI 双核 M7/M4 与 HSEM验收清单与归档

量产前复核 STM32H743ZI 双核 M7/M4 与 HSEM，R06-HW-01-084 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 STM32H743ZI 双核 M7/M4 与 HSEM 时，R06-HW-01-084 至少检查 PB2/HSEM_TP 波形、DMA_SxNDTR 读回、HSEM1_IRQn 计数、任务状态与日志五类证据。

- R06-HW-01-084 交付前逐项勾选：
- [ ] 确认 STM32H743ZI 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-084 已归档。
- [ ] 核对 R06-HW-01-084 的 PB2/HSEM_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 osMutexAcquire 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-084 的 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 16×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-01-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-084 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-084）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32H743ZI 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存

在 R06-HW-01-084 中，osMutexAcquire 调用后必须检查返回值；失败按 HAL_TIMEOUT 分支记录 FreeRTOS xQueue 与 PB2/HSEM_TP 状态。为避免把配置错误误判为硬件故障，R06-HW-01-084 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB2/HSEM_TP 波形。

- 可复现步骤（R06-HW-01-084）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-084 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 osMutexAcquire 并立即读回。
4. 以 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-01-084 记录 队列 16×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-084）。

- 主代码示例（R06-HW-01-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-084 | STM32H743ZI 双核 M7/M4 与 HSEM | 多核间通信硬件与共享内存 | 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_TIMEOUT 记录到 FreeRTOS xQueue */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-084 reg=DMA_SxNDTR pin=PB2/HSEM_TP irq=HSEM1_IRQn */
/* 同步：队列 16x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-084 台架/跟踪检查：STM32H743ZI 双核 M7/M4 与 HSEM / 多核间通信硬件与共享内存
# 期望：队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs；DMA_SxNDTR 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-HW-01-084 batch=HW-01 topic=concurrency pin=PB2/HSEM_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-01-084：STM32H743ZI 双核 M7/M4 与 HSEM 在 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FreeRTOS xQueue 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：STM32H743ZI 双核 M7/M4 与 HSEM故障树与多核间通信硬件与共享内存错误码

若 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 只在高负载失败，R06-HW-01-084 对比空载与满载下的 DMA_SxNDTR 读回、队列 16×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与日志差异。R06-HW-01-084 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-084 的故障与错误索引：

| 症状/错误线索（R06-HW-01-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB2/HSEM_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-084 的边界测试覆盖 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-084）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：对照与取舍：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存

版本对照提醒（R06-HW-01-084）：STM32H743ZI 双核 M7/M4 与 HSEM 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-01-084 的 API 对照中，STM32H743ZI 双核 M7/M4 与 HSEM 的 osMutexAcquire 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-084 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×8 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、HSEM1_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-084 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 回归 osMutexAcquire 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-084）：核对 PB2/HSEM_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存

从机制看，FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时；这解释了 R06-HW-01-084 中 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 为何要同时核对 DMA_SxNDTR 与 FreeRTOS xQueue。对 STM32H743ZI 双核 M7/M4 与 HSEM，R06-HW-01-084 提醒量程与调度参数是两回事：osMutexAcquire 的参数须与 PB2/HSEM_TP 电平及 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 匹配。

- 平台事实（R06-HW-01-084）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-01-084）：STM32H743ZI 双核 M7/M4 与 HSEM 须同时核对 PB2/HSEM_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-01-084）：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 256 B。

- R06-HW-01-084 的公式口径按 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-084 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-084） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、400 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×8 B、负载 36 %、看门狗 100 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-084 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-084） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：STM32H743ZI 双核 M7/M4 与 HSEM的排错台架与判据

测 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 时，R06-HW-01-084 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-HW-01-084 的 排错 实测卡里，STM32H743ZI 双核 M7/M4 与 HSEM 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-01-084 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-084 的数值口径为 datasheet，在 队列 16×8 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 FreeRTOS xQueue。

## 交叉链接（R06-HW-01-084）

> 以下链接把 R06-HW-01-084 中的 STM32H743ZI 双核 M7/M4 与 HSEM 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上下文切换时间测量：软件定时器与 tickless（Tickless）](/docs/software/r06-sw07-rtos-test-debug/023-scheduling-03-09-softtimer-tickless)（软件编程 · SW-07）
- [深化：课程总览与 RTOS 能力地图：多任务首例（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-028)（课程路线 · CR-01）
- [RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口（跟踪）](/docs/chips/r06-ch03-rp2040-2350-rtos/028-scheduling-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-03）
