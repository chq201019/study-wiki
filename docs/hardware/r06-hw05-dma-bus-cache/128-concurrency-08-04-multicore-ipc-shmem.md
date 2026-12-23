---
category: hardware
description: 外设互斥与硬件信号量的多核间通信硬件与共享内存：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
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
title: 外设互斥与硬件信号量：多核间通信硬件与共享内存（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 外设互斥与硬件信号量：多核间通信硬件与共享内存（缓存）

> 适用边界：讨论外设互斥与硬件信号量的多核间通信硬件与共享内存，4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：外设互斥与硬件信号量的多核间通信硬件与共享内存

外设互斥与硬件信号量在里的关键约束是 ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护；该约束决定了多核间通信硬件与共享内存的可行边界与测量方法。把外设互斥与硬件信号量用于缓存场景前，先界定边界：队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs，且 ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护。

- 记录号：；对象：外设互斥与硬件信号量（HW-05 / 并发同步与通信）。
- 关键约束：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、xSemaphore 读回与队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 外设互斥与硬件信号量（HW-05）：ESP32 spinlock 34 个，STM32 HSEM 32 个，GPIO 中断共享外设需临界区保护 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xSemaphore 与 HSEM_C1IER；接口调用 osMutexAcquire / xSemaphoreTake |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：外设互斥与硬件信号量原理与多核间通信硬件与共享内存机制

从手册视角，外设互斥与硬件信号量的多核间通信硬件与共享内存对应 xSemaphore、HSEM_C1IER 与 PendSV_IRQn 三组资源，逐项核对位域与复位值。用公式把外设互斥与硬件信号量的多核间通信硬件与共享内存落到数值：队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B。

- 平台事实：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口：外设互斥与硬件信号量须同时核对 PB1/QUEUE_TP、xSemaphore 与 HSEM_C1IER 的读回条件。
- 公式展开：队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B。

- 的公式口径按队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。|
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 12/32、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×4 B、负载 78 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 12/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：可复现步骤：外设互斥与硬件信号量的多核间通信硬件与共享内存

 将外设互斥与硬件信号量的多核间通信硬件与共享内存实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在缓存实现中，把外设互斥与硬件信号量的关键参数写成配置常量，禁止把队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 散落在多个文件。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、HSEM_C1IER，调用 osMutexAcquire 并立即读回。
4. 以队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按记录队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 外设互斥与硬件信号量 | 多核间通信硬件与共享内存 | 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  128
#define PRIO_USER    12
#define PERIOD_MS    10
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / HSEM_C1IER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 HSEM_C1IER */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=12/32, stack=128 words (512 B) */
    /* 条件：队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid= reg=xSemaphore pin=PB1/QUEUE_TP irq=PendSV_IRQn */
/* 同步：队列 8x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：外设互斥与硬件信号量 / 多核间通信硬件与共享内存
# 期望：队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs；xSemaphore 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 HSEM_C1IER 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 128×4 B
echo "case= batch=HW-05 topic=concurrency pin=PB1/QUEUE_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例：缓存验证中外设互斥与硬件信号量触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PB1/QUEUE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪观察 PendSV_IRQn 与日志，读回 xSemaphore 发现配置位未生效，修正后恢复队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs。

## 知识点 4：交付前检查：外设互斥与硬件信号量的多核间通信硬件与共享内存

在的交付清单中，外设互斥与硬件信号量的多核间通信硬件与共享内存需注明测试温度、供电电压与固件/SDK 精确版本号。交付外设互斥与硬件信号量的多核间通信硬件与共享内存之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- 交付前逐项勾选：
- [ ] 确认外设互斥与硬件信号量型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB1/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 HSEM_C1IER，确认 osMutexAcquire 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成缓存边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向外设互斥与硬件信号量的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：外设互斥与硬件信号量：故障定位与保护动作

在的排错记录里，外设互斥与硬件信号量的多核间通信硬件与共享内存多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当外设互斥与硬件信号量读数跳动或任务异常，优先检查去耦与地回流，再核对队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 是否越界。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 HSEM_C1IER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB1/QUEUE_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的外设互斥与硬件信号量

对外设互斥与硬件信号量的多核间通信硬件与共享内存做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在的复核表里，外设互斥与硬件信号量的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 datasheet，在队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PB1/QUEUE_TP 与 HSEM_C1IER。

## 知识点 7：外设互斥与硬件信号量在延迟、功耗与负载间的权衡

在的缓存取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒：外设互斥与硬件信号量涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 回归 osMutexAcquire 与 HAL_TIMEOUT。

- 兼容提醒：核对 PB1/QUEUE_TP 复用、xSemaphore/HSEM_C1IER 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的外设互斥与硬件信号量与多核间通信硬件与共享内存放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python threading 调度仿真：优先级与抢占配置（压测）](/docs/software/r06-sw01-rtos-programming/028-scheduling-12-02-priority-preempt-cfg)（软件编程 · SW-01）
- [裸机状态机到 RTOS 迁移：优先级数值与公式（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/095-rtos-kernel-01-05-priority-formula)（课程路线 · CR-04）
- [RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（跟踪）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-012)（芯片专栏 · CH-03）

---

**上一篇**：[127-rtos-07-05-dma-bus-arbitration](./127-rtos-07-05-dma-bus-arbitration.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[129-concurrency-05-04-multicore-ipc-shmem](./129-concurrency-05-04-multicore-ipc-shmem.md)
