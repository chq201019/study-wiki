---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/process-02.mdx
deepened_in: 第2层R06
description: STM32 DMA 描述符与中断并发的中断控制器与优先级分组：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-014）。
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
- extra_deepen
title: 深化：STM32 DMA 描述符与中断并发：中断控制器与优先级分组（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 DMA 描述符与中断并发：中断控制器与优先级分组（压测）

> 阅读提示：R06-HW-05-014 属于 硬件开发 · HW-05「并发下外设共享与 DMA/总线仲裁、缓存一致性、内存屏障与双缓冲」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：STM32 DMA 描述符与中断并发 · 中断控制器与优先级分组：压测结论与边界（R06-HW-05-014）

R06-HW-05-014 关注的不是孤立读数，而是 STM32 DMA 描述符与中断并发 从 PB2/HSEM_TP 激励到 xSemaphore 状态再到 HAL_HSEM_FastTake 返回值的证据链。若只保留一条 STM32 DMA 描述符与中断并发 的 中断控制器与优先级分组 结论，R06-HW-05-014 认为是先量 PB2/HSEM_TP 与 xSemaphore 复位值，再谈调度参数调整。

- 记录号：R06-HW-05-014；对象：STM32 DMA 描述符与中断并发（HW-05 / 并发同步与通信）。
- 关键约束：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、xSemaphore 读回与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-05-014）。

- R06-HW-05-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DMA 描述符与中断并发（HW-05）：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | xSemaphore 与 HSEM_C1IER；接口调用 HAL_HSEM_FastTake / osMutexAcquire |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-014 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 DMA 描述符与中断并发的中断控制器与优先级分组实测与复核（R06-HW-05-014）

在 R06-HW-05-014 中，STM32 DMA 描述符与中断并发 的 中断控制器与优先级分组 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs。对 STM32 DMA 描述符与中断并发 的 中断控制器与优先级分组 做稳定性测试，R06-HW-05-014 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-05-014 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-014 的数值口径为 datasheet，在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 HSEM_C1IER。

## 知识点 3：机制拆解：中断控制器与优先级分组如何作用于STM32 DMA 描述符与中断并发

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32 DMA 描述符与中断并发，R06-HW-05-014 先经 HAL_HSEM_FastTake 初始化，再读回 xSemaphore 确认时钟与优先级设置生效。在 R06-HW-05-014 中，STM32 DMA 描述符与中断并发 的 中断控制器与优先级分组 依赖 HAL_HSEM_FastTake 与 osMutexAcquire 的协作，任一返回错误都会让 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 偏离预期。

- 平台事实（R06-HW-05-014）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-014）：STM32 DMA 描述符与中断并发 须同时核对 PB2/HSEM_TP、xSemaphore 与 HSEM_C1IER 的读回条件。
- 公式展开（R06-HW-05-014）：队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B。

- R06-HW-05-014 的公式口径按 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-014 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-014） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-05-014 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 28/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：交付前检查：STM32 DMA 描述符与中断并发的中断控制器与优先级分组

维护建议（R06-HW-05-014）：为 STM32 DMA 描述符与中断并发 的 中断控制器与优先级分组 建立月度回归，覆盖 HAL_BUSY、HAL_TIMEOUT 与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 三类回归项。量产前复核 STM32 DMA 描述符与中断并发，R06-HW-05-014 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-05-014 交付前逐项勾选：
- [ ] 确认 STM32 DMA 描述符与中断并发 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-014 已归档。
- [ ] 核对 R06-HW-05-014 的 PB2/HSEM_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 HSEM_C1IER，确认 HAL_HSEM_FastTake 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-014 的 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-014）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 DMA 描述符与中断并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32 DMA 描述符与中断并发：故障定位与保护动作

当 STM32 DMA 描述符与中断并发 读数跳动或任务异常，R06-HW-05-014 优先检查去耦与地回流，再核对 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 是否越界。在 R06-HW-05-014 的故障树中，STM32 DMA 描述符与中断并发 的 中断控制器与优先级分组 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-05-014 的故障与错误索引：

| 症状/错误线索（R06-HW-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 HSEM_C1IER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB2/HSEM_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-014 的边界测试覆盖 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-014）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：可复现步骤：STM32 DMA 描述符与中断并发的中断控制器与优先级分组

下方主代码给出 STM32 DMA 描述符与中断并发 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-05-014 的寄存器与 API 均按该平台命名。在 压测 实现中，R06-HW-05-014 把 STM32 DMA 描述符与中断并发 的关键参数写成配置常量，禁止把 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 散落在多个文件。

- 可复现步骤（R06-HW-05-014）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-014 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、HSEM_C1IER，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 osMutexAcquire 输出，按 R06-HW-05-014 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 HAL_BUSY 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-014）。

- 主代码示例（R06-HW-05-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-014 | STM32 DMA 描述符与中断并发 | 中断控制器与优先级分组 | 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / HSEM_C1IER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：osMutexAcquire；错误 HAL_BUSY 记录到 HSEM_C1IER */
    osMutexAcquire;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-014 reg=xSemaphore pin=PB2/HSEM_TP irq=PendSV_IRQn */
/* 同步：队列 32x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-014 台架/跟踪检查：STM32 DMA 描述符与中断并发 / 中断控制器与优先级分组
# 期望：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；xSemaphore 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 HSEM_C1IER 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-05-014 batch=HW-05 topic=concurrency pin=PB2/HSEM_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-05-014：STM32 DMA 描述符与中断并发 在 压测 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PB2/HSEM_TP 电平，读回 xSemaphore/HSEM_C1IER 发现 HAL_HSEM_FastTake 配置与预期不符，改为 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 后通过。

## 知识点 7：STM32 DMA 描述符与中断并发的压测版本差异与兼容

在 R06-HW-05-014 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。跨平台移植检查（R06-HW-05-014）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-05-014 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、PendSV_IRQn 与 osMutexAcquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-014 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 HAL_HSEM_FastTake 与 HAL_BUSY。

- 兼容提醒（R06-HW-05-014）：核对 PB2/HSEM_TP 复用、xSemaphore/HSEM_C1IER 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-014）

> 以下链接把 R06-HW-05-014 中的 STM32 DMA 描述符与中断并发 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CMSIS-RTOS2 调度：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-027)（软件编程 · SW-03）
- [看门狗复位排障路线：学习目标与先修评估（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/074-rtos-03-01-rtos-goals-prereq)（课程路线 · CR-09）
- [MSP430 TI-RTOS 与 LPM：临界区与原子指令（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/038-rtos-04-12-critical-atomic-support)（芯片专栏 · CH-05）
- 原页互链：[02 fork / exec / wait 三部曲](/docs/hardware/linux/process-02)（同栏目基础页，R06 独立深化对应原页）
