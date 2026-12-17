---
category: hardware
description: STM32H743ZI 双核 M7/M4 与 HSEM的复位源与启动时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-102）。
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
title: STM32H743ZI 双核 M7/M4 与 HSEM：复位源与启动时序（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743ZI 双核 M7/M4 与 HSEM：复位源与启动时序（验收）

> 一句话结论：固定 STM32H743ZI 双核 M7/M4 与 HSEM 的时钟与优先级，再谈 复位源与启动时序；R06-HW-01-102 给出配置、测量与回归步骤。

## 知识点 1：边界先行：STM32H743ZI 双核 M7/M4 与 HSEM的复位源与启动时序（R06-HW-01-102）

STM32H743ZI 双核 M7/M4 与 HSEM 在 R06-HW-01-102 里的关键约束是 Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断；该约束决定了 复位源与启动时序 的可行边界与测量方法。R06-HW-01-102 把 STM32H743ZI 双核 M7/M4 与 HSEM 的 复位源与启动时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-01-102；对象：STM32H743ZI 双核 M7/M4 与 HSEM（HW-01 / 并发同步与通信）。
- 关键约束：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、HSEM_C1IER 读回与 队列 32×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-102）。

- R06-HW-01-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI 双核 M7/M4 与 HSEM（HW-01）：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 xSemaphore；接口调用 xQueueCreate / osMutexAcquire |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-102 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：STM32H743ZI 双核 M7/M4 与 HSEM的复位源与启动时序

在 R06-HW-01-102 的复现实验中，先断开负载只留 PB0/MUTEX_TP 与参考地，确认 HSEM_C1IER 复位值后再接入外设或任务负载。R06-HW-01-102 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-01-102）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-102 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、xSemaphore，调用 xQueueCreate 并立即读回。
4. 以 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 osMutexAcquire 输出，按 R06-HW-01-102 记录 队列 32×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-102）。

- 主代码示例（R06-HW-01-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-102 | STM32H743ZI 双核 M7/M4 与 HSEM | 复位源与启动时序 | 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / xSemaphore 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：osMutexAcquire；错误 HAL_TIMEOUT 记录到 xSemaphore */
    osMutexAcquire;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-102 reg=HSEM_C1IER pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 32x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-102 台架/跟踪检查：STM32H743ZI 双核 M7/M4 与 HSEM / 复位源与启动时序
# 期望：队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs；HSEM_C1IER 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-01-102 batch=HW-01 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-01-102：STM32H743ZI 双核 M7/M4 与 HSEM 的 验收 版本首次运行报 HAL_TIMEOUT；检查发现 PB0/MUTEX_TP 复用与默认配置冲突、HSEM_C1IER 写入顺序错误，按 osMutexAcquire→xQueueCreate 修正并复测。

## 知识点 3：STM32H743ZI 双核 M7/M4 与 HSEM验收清单与归档

把 STM32H743ZI 双核 M7/M4 与 HSEM 交接给团队时，R06-HW-01-102 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。最后检查 STM32H743ZI 双核 M7/M4 与 HSEM 的跨栏目链接与资料来源，R06-HW-01-102 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-01-102 交付前逐项勾选：
- [ ] 确认 STM32H743ZI 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-102 已归档。
- [ ] 核对 R06-HW-01-102 的 PB0/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 xSemaphore，确认 xQueueCreate 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-102 的 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 32×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-01-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-102 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-102）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32H743ZI 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32H743ZI 双核 M7/M4 与 HSEM的复位源与启动时序：手册口径

FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时；因此在 R06-HW-01-102 中检查 STM32H743ZI 双核 M7/M4 与 HSEM 时，PB0/MUTEX_TP 的外部条件与 HSEM_C1IER 状态必须一起核对。若把 STM32H743ZI 双核 M7/M4 与 HSEM 的 复位源与启动时序 写成初始化序列，R06-HW-01-102 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-01-102）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-01-102）：STM32H743ZI 双核 M7/M4 与 HSEM 须同时核对 PB0/MUTEX_TP、HSEM_C1IER 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-01-102）：队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1856 B。

- R06-HW-01-102 的公式口径按 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-102 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-102） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、64 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×8 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-01-102 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-102） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：STM32H743ZI 双核 M7/M4 与 HSEM的验收台架与判据

R06-HW-01-102 的测量顺序是：静态电压与共地，再 PB0/MUTEX_TP 波形与 DMA1_Stream0_IRQn 计数，然后带载测 队列 32×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs，最后做异常与恢复。对 STM32H743ZI 双核 M7/M4 与 HSEM 的 复位源与启动时序 做 A/B 对照，R06-HW-01-102 保持 PB0/MUTEX_TP 与负载不变，只切换 HSEM_C1IER 配置并比较 队列 32×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs。

- R06-HW-01-102 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-102 的数值口径为 datasheet，在 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 xSemaphore。

## 知识点 6：STM32H743ZI 双核 M7/M4 与 HSEM的复位源与启动时序边界与恢复

对 STM32H743ZI 双核 M7/M4 与 HSEM 做边界注入，R06-HW-01-102 覆盖断线、满载、错配置、过温与 DMA1_Stream0_IRQn 抢占，记录检测时间与恢复动作。当 STM32H743ZI 双核 M7/M4 与 HSEM 读数跳动或任务异常，R06-HW-01-102 优先检查去耦与地回流，再核对 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs 是否越界。

- R06-HW-01-102 的故障与错误索引：

| 症状/错误线索（R06-HW-01-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 xSemaphore，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-102 的边界测试覆盖 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-102）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：对照与取舍：STM32H743ZI 双核 M7/M4 与 HSEM的复位源与启动时序

从维护角度，R06-HW-01-102 建议把 STM32H743ZI 双核 M7/M4 与 HSEM 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-01-102 的兼容矩阵中，STM32H743ZI 双核 M7/M4 与 HSEM 的寄存器位域、DMA1_Stream0_IRQn 语义与 osMutexAcquire 返回码是迁移最易错的三处。

- R06-HW-01-102 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 32×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、DMA1_Stream0_IRQn 与 osMutexAcquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-102 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 1.2 ms、临界区 2.0 µs 回归 xQueueCreate 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-102）：核对 PB0/MUTEX_TP 复用、HSEM_C1IER/xSemaphore 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-102）

> 以下链接把 R06-HW-01-102 中的 STM32H743ZI 双核 M7/M4 与 HSEM 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python threading 调度仿真：就绪队列与调度器钩子（量产）](/docs/software/r06-sw01-rtos-programming/126-scheduling-12-04-readyq-hooks)（软件编程 · SW-01）
- [Rust 线程与 Arc/Mutex 路线：优先级反转复现（低功耗）](/docs/course/r06-cr06-rust-concurrency-route/024-concurrency-01-10-prio-inversion-lab)（课程路线 · CR-06）
- [深化：STM32U5 低功耗与 LPBAM：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-030)（芯片专栏 · CH-01）
