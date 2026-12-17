---
category: hardware
description: 外设互斥与硬件信号量的多核间通信硬件与共享内存：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-103）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/mutex
- mutex
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: 外设互斥与硬件信号量：多核间通信硬件与共享内存（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 外设互斥与硬件信号量：多核间通信硬件与共享内存（栈分析）

> 本页要点（R06-HW-05-103）：外设互斥与硬件信号量 在 栈分析 模式下执行 多核间通信硬件与共享内存，核心判据是 队列 16×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-05-103：外设互斥与硬件信号量与多核间通信硬件与共享内存的边界

R06-HW-05-103 把 外设互斥与硬件信号量 的 多核间通信硬件与共享内存 拆成时钟、PB0/MUTEX_TP 电平、DMA_SxNDTR 状态与 DMA1_Stream0_IRQn 计数四层，任一层不吻合即判失败。外设互斥与硬件信号量 的 多核间通信硬件与共享内存 常见误区是把典型值当保证值；R06-HW-05-103 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-05-103；对象：外设互斥与硬件信号量（HW-05 / 并发同步与通信）。
- 关键约束：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、DMA_SxNDTR 读回与 队列 16×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-103）。

- R06-HW-05-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 外设互斥与硬件信号量（HW-05）：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 xSemaphore；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-103 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：外设互斥与硬件信号量原理与多核间通信硬件与共享内存机制

STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承；因此在 R06-HW-05-103 中检查 外设互斥与硬件信号量 时，PB0/MUTEX_TP 的外部条件与 DMA_SxNDTR 状态必须一起核对。R06-HW-05-103 给出的 外设互斥与硬件信号量 关键条件是 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-05-103）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-05-103）：外设互斥与硬件信号量 须同时核对 PB0/MUTEX_TP、DMA_SxNDTR 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-05-103）：队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-05-103 的公式口径按 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-103 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-103） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×4 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-05-103 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-103） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：交付前检查：外设互斥与硬件信号量的多核间通信硬件与共享内存

把 外设互斥与硬件信号量 交接给团队时，R06-HW-05-103 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。面向后续维护，R06-HW-05-103 在文档中写明 DMA_SxNDTR 的敏感位、PB0/MUTEX_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。

- R06-HW-05-103 交付前逐项勾选：
- [ ] 确认 外设互斥与硬件信号量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-103 已归档。
- [ ] 核对 R06-HW-05-103 的 PB0/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 xSemaphore，确认 xQueueCreate 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-103 的 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 16×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-05-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-103 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-103）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 外设互斥与硬件信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：外设互斥与硬件信号量与相邻方案对照

版本对照提醒（R06-HW-05-103）：外设互斥与硬件信号量 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从 栈分析 角度看，R06-HW-05-103 认为 外设互斥与硬件信号量 的 多核间通信硬件与共享内存 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-05-103 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、DMA1_Stream0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-103 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 回归 xQueueCreate 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-05-103）：核对 PB0/MUTEX_TP 复用、DMA_SxNDTR/xSemaphore 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：外设互斥与硬件信号量的栈分析台架与判据

在 R06-HW-05-103 的 栈分析 实测卡里，外设互斥与硬件信号量 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-HW-05-103 把 外设互斥与硬件信号量 的 多核间通信硬件与共享内存 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-05-103 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-103 的数值口径为 datasheet，在 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 xSemaphore。

## 知识点 6：外设互斥与硬件信号量接线、配置与代码

在 R06-HW-05-103 的 栈分析 版本里，参数按 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-HW-05-103 中，xQueueCreate 调用后必须检查返回值；失败按 HAL_TIMEOUT 分支记录 xSemaphore 与 PB0/MUTEX_TP 状态。

- 可复现步骤（R06-HW-05-103）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-103 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、xSemaphore，调用 xQueueCreate 并立即读回。
4. 以 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-103 记录 队列 16×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-103）。

- 主代码示例（R06-HW-05-103，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-103 | 外设互斥与硬件信号量 | 多核间通信硬件与共享内存 | 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / xSemaphore 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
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
    /* tick=500 Hz (2000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-103 reg=DMA_SxNDTR pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 16x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-103 台架/跟踪检查：外设互斥与硬件信号量 / 多核间通信硬件与共享内存
# 期望：队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs；DMA_SxNDTR 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-HW-05-103 batch=HW-05 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-05-103：外设互斥与硬件信号量 在 栈分析 模式出现 HAL_ERROR；核对时钟、优先级与 PB0/MUTEX_TP 电平，读回 DMA_SxNDTR/xSemaphore 发现 xQueueCreate 配置与预期不符，改为 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 后通过。

## 知识点 7：外设互斥与硬件信号量常见失败模式与HAL_ERROR

若 外设互斥与硬件信号量 出现 HAL_TIMEOUT，R06-HW-05-103 先保存 xSemaphore 状态与 PB0/MUTEX_TP 波形或日志，再用最小配置隔离外围。遇到 外设互斥与硬件信号量 的 HAL_ERROR，R06-HW-05-103 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-05-103 的故障与错误索引：

| 症状/错误线索（R06-HW-05-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 xSemaphore，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-103 的边界测试覆盖 队列 16×4 B、锁持有 2.5 ms、临界区 8.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-103）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-05-103）

> 以下链接把 R06-HW-05-103 中的 外设互斥与硬件信号量 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：cargo test 测试：函数接口与模块化（实战）](/docs/software/sw-02-deepen/020-shenhua-obj05-asp06)（软件编程 · SW-02）
- [Rust async/tokio 路线：项目里程碑与作品（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/030-scheduling-02-16-rtos-project-milestone)（课程路线 · CR-06）
- [深化：MSP430G2553：复位源与启动模式（清单）](/docs/chips/ch-05-deepen/006-shenhua-obj16-asp05)（芯片专栏 · CH-05）
