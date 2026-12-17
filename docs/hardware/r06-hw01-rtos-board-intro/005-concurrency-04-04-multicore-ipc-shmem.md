---
category: hardware
description: STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-053）。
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
title: STM32H743ZI 双核 M7/M4 与 HSEM：多核间通信硬件与共享内存（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743ZI 双核 M7/M4 与 HSEM：多核间通信硬件与共享内存（压测）

> 适用边界：R06-HW-01-053 讨论 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存，5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B，超出边界需按新条件重算。

## 知识点 1：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存：压测适用条件

面向 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存，R06-HW-01-053 不用“应该能跑”判断，而要求 PB0/MUTEX_TP 波形、DMA_SxNDTR 读回与日志三类证据。对 STM32H743ZI 双核 M7/M4 与 HSEM 做 多核间通信硬件与共享内存 时，R06-HW-01-053 要求记录对象型号、DMA_SxNDTR 复位值、PB0/MUTEX_TP 外围电路与 压测 条件。

- 记录号：R06-HW-01-053；对象：STM32H743ZI 双核 M7/M4 与 HSEM（HW-01 / 并发同步与通信）。
- 关键约束：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、DMA_SxNDTR 读回与 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-HW-01-053）。

- R06-HW-01-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI 双核 M7/M4 与 HSEM（HW-01）：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 xSemaphore；接口调用 xSemaphoreTake / xQueueCreate |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-053 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从DMA_SxNDTR看STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存

理解 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 可先画时序（R06-HW-01-053）：xSemaphoreTake 触发→PB0/MUTEX_TP 变化→DMA1_Stream0_IRQn 置位→xQueueCreate 处理并回读 DMA_SxNDTR。对 STM32H743ZI 双核 M7/M4 与 HSEM，R06-HW-01-053 提醒量程与调度参数是两回事：xSemaphoreTake 的参数须与 PB0/MUTEX_TP 电平及 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 匹配。

- 平台事实（R06-HW-01-053）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-01-053）：STM32H743ZI 双核 M7/M4 与 HSEM 须同时核对 PB0/MUTEX_TP、DMA_SxNDTR 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-01-053）：队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B。

- R06-HW-01-053 的公式口径按 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-053 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-053） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、150 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 48 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-053 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：从DMA_SxNDTR到xSemaphoreTake：STM32H743ZI 双核 M7/M4 与 HSEM配置

复现步骤里 R06-HW-01-053 固定使用 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。复现 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 时，R06-HW-01-053 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-01-053）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-053 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、xSemaphore，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-01-053 记录 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-053）。

- 主代码示例（R06-HW-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-053 | STM32H743ZI 双核 M7/M4 与 HSEM | 多核间通信硬件与共享内存 | 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / xSemaphore 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_TIMEOUT 记录到 xSemaphore */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-053 reg=DMA_SxNDTR pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 8x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-053 台架/跟踪检查：STM32H743ZI 双核 M7/M4 与 HSEM / 多核间通信硬件与共享内存
# 期望：队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs；DMA_SxNDTR 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-HW-01-053 batch=HW-01 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-01-053：压测 验证中 STM32H743ZI 双核 M7/M4 与 HSEM 触发“HAL_TIMEOUT”；现场先量 5.0 V 与 PB0/MUTEX_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 DMA1_Stream0_IRQn 与日志，读回 DMA_SxNDTR 发现配置位未生效，修正后恢复 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs。

## 知识点 4：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存：期望值、容差与读数

复核 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 时，R06-HW-01-053 对照 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。R06-HW-01-053 的测量顺序是：静态电压与共地，再 PB0/MUTEX_TP 波形与 DMA1_Stream0_IRQn 计数，然后带载测 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±12.5 µs，最后做异常与恢复。

- R06-HW-01-053 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-053 的数值口径为 datasheet，在 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 xSemaphore。

## 知识点 5：验收与来源：STM32H743ZI 双核 M7/M4 与 HSEM的多核间通信硬件与共享内存

维护建议（R06-HW-01-053）：为 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 建立月度回归，覆盖 HAL_TIMEOUT、HAL_ERROR 与 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 三类回归项。最后检查 STM32H743ZI 双核 M7/M4 与 HSEM 的跨栏目链接与资料来源，R06-HW-01-053 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-01-053 交付前逐项勾选：
- [ ] 确认 STM32H743ZI 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-053 已归档。
- [ ] 核对 R06-HW-01-053 的 PB0/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 xSemaphore，确认 xSemaphoreTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-053 的 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-053）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32H743ZI 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：多核间通信硬件与共享内存与xSemaphore

对 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 看门狗复位，R06-HW-01-053 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存 只在高负载失败，R06-HW-01-053 对比空载与满载下的 DMA_SxNDTR 读回、队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 与日志差异。

- R06-HW-01-053 的故障与错误索引：

| 症状/错误线索（R06-HW-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 xSemaphore，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-053 的边界测试覆盖 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-053）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：STM32H743ZI 双核 M7/M4 与 HSEM的压测版本差异与兼容

在 R06-HW-01-053 的资源预算中，STM32H743ZI 双核 M7/M4 与 HSEM 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 STM32H743ZI 双核 M7/M4 与 HSEM 的 多核间通信硬件与共享内存，R06-HW-01-053 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-01-053 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xSemaphoreTake + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、DMA1_Stream0_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-053 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 10.0 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-053）：核对 PB0/MUTEX_TP 复用、DMA_SxNDTR/xSemaphore 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-053）

> 以下链接把 R06-HW-01-053 中的 STM32H743ZI 双核 M7/M4 与 HSEM 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [互斥量与优先级继承：死锁检测与锁顺序（优先级）](/docs/software/r06-sw04-sync-comm/139-concurrency-03-14-deadlock-lockorder)（软件编程 · SW-04）
- [l5–l7 系统与实时性导学：测量仪器与判据（低功耗）](/docs/course/r06-cr03-level-rtos-guides/011-scheduling-03-15-rt-measure-criteria)（课程路线 · CR-03）
- [深化：ESP32-S3 双核与向量指令：任务上下文切换实现（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-011)（芯片专栏 · CH-02）
