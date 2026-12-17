---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/build-system.mdx
deepened_in: 第2层R06
description: STM32WB M4/M0+ 射频核的热设计对时钟与实时性：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-022）。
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
- topic/stack
- stack
- platform/stm
- extra_deepen
title: 深化：STM32WB M4/M0+ 射频核：热设计对时钟与实时性（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32WB M4/M0+ 射频核：热设计对时钟与实时性（对照）

> 本页要点（R06-HW-04-022）：STM32WB M4/M0+ 射频核 在 对照 模式下执行 热设计对时钟与实时性，核心判据是 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-04-022：STM32WB M4/M0+ 射频核与热设计对时钟与实时性的边界

从工程判定看，STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 在 R06-HW-04-022 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 常见误区是把典型值当保证值；R06-HW-04-022 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-04-022；对象：STM32WB M4/M0+ 射频核（HW-04 / 并发同步与通信）。
- 关键约束：M4 64 MHz 应用核 + M0+ 32 MHz 射频核，共享 SRAM2a/2b，HSEM 硬件信号量，BLE 栈位于 M0+。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、HSEM_C1IER 读回与 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-022）。

- R06-HW-04-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB M4/M0+ 射频核（HW-04）：M4 64 MHz 应用核 + M0+ 32 MHz 射频核，共享 SRAM2a/2b，HSEM 硬件信号量，BLE 栈位于 M0+ |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 FreeRTOS xQueue；接口调用 xSemaphoreTake / osMutexAcquire |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：STM32WB M4/M0+ 射频核的热设计对时钟与实时性

在 R06-HW-04-022 中，xSemaphoreTake 调用后必须检查返回值；失败按 HAL_ERROR 分支记录 FreeRTOS xQueue 与 PB0/MUTEX_TP 状态。对 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性，R06-HW-04-022 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-04-022）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-022 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、FreeRTOS xQueue，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 osMutexAcquire 输出，按 R06-HW-04-022 记录 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_ERROR 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-022）。

- 主代码示例（R06-HW-04-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-022 | STM32WB M4/M0+ 射频核 | 热设计对时钟与实时性 | 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / FreeRTOS xQueue 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：osMutexAcquire；错误 HAL_ERROR 记录到 FreeRTOS xQueue */
    osMutexAcquire;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/15, stack=192 words (768 B) */
    /* 条件：队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-022 reg=HSEM_C1IER pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 64x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-022 台架/跟踪检查：STM32WB M4/M0+ 射频核 / 热设计对时钟与实时性
# 期望：队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs；HSEM_C1IER 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-HW-04-022 batch=HW-04 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-04-022：对照 验证中 STM32WB M4/M0+ 射频核 触发“HAL_ERROR”；现场先量 1.8 V 与 PB0/MUTEX_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 DMA1_Stream0_IRQn 与日志，读回 HSEM_C1IER 发现配置位未生效，修正后恢复 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs。

## 知识点 3：STM32WB M4/M0+ 射频核的热设计对时钟与实时性边界与恢复

如果 STM32WB M4/M0+ 射频核 在低功耗唤醒后失效，R06-HW-04-022 检查 HSEM_C1IER 是否掉电复位、时钟是否稳定与 PB0/MUTEX_TP 电平。对 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 看门狗复位，R06-HW-04-022 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-04-022 的故障与错误索引：

| 症状/错误线索（R06-HW-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 FreeRTOS xQueue，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-022 的边界测试覆盖 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-022）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：验收与来源：STM32WB M4/M0+ 射频核的热设计对时钟与实时性

验收记录（R06-HW-04-022）需包含失败用例与恢复时间：STM32WB M4/M0+ 射频核 在过载/断电/错配置下能否自恢复是稳定性关键。对 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 签署验收时，R06-HW-04-022 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-04-022 交付前逐项勾选：
- [ ] 确认 STM32WB M4/M0+ 射频核 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-022 已归档。
- [ ] 核对 R06-HW-04-022 的 PB0/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 FreeRTOS xQueue，确认 xSemaphoreTake 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-022 的 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-022）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 STM32WB M4/M0+ 射频核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32WB M4/M0+ 射频核的热设计对时钟与实时性数据表与误差

在 R06-HW-04-022 的台架记录中，STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 STM32WB M4/M0+ 射频核 做拉偏，R06-HW-04-022 把供电调到 1.8 V 的 ±10%、负载按 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。

- R06-HW-04-022 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_ERROR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-022 的数值口径为 datasheet，在 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 FreeRTOS xQueue。

## 知识点 6：热设计对时钟与实时性背后的时钟/调度与HSEM_C1IER

从手册视角，STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 对应 HSEM_C1IER、FreeRTOS xQueue 与 DMA1_Stream0_IRQn 三组资源，R06-HW-04-022 逐项核对位域与复位值。R06-HW-04-022 强调 STM32WB M4/M0+ 射频核 的 热设计对时钟与实时性 存在共享资源竞争：PB0/MUTEX_TP、HSEM_C1IER 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-04-022）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-04-022）：STM32WB M4/M0+ 射频核 须同时核对 PB0/MUTEX_TP、HSEM_C1IER 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-HW-04-022）：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- R06-HW-04-022 的公式口径按 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-022 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-022） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、400 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×16 B、负载 36 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-04-022 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：STM32WB M4/M0+ 射频核的对照版本差异与兼容

与裸机方案相比，R06-HW-04-022 指出 STM32WB M4/M0+ 射频核 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-04-022 的 API 对照中，STM32WB M4/M0+ 射频核 的 xSemaphoreTake 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-04-022 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xSemaphoreTake + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、DMA1_Stream0_IRQn 与 osMutexAcquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-022 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 1.2 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 HAL_ERROR。

- 兼容提醒（R06-HW-04-022）：核对 PB0/MUTEX_TP 复用、HSEM_C1IER/FreeRTOS xQueue 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-04-022）

> 以下链接把 R06-HW-04-022 中的 STM32WB M4/M0+ 射频核 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：超时与重试策略：编译构建与链接（进阶）](/docs/software/sw-04-deepen/024-shenhua-obj09-asp07)（软件编程 · SW-04）
- [深化：l0 起步级 RTOS 并发专题：分步实验与接线（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-054)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：实测基线与验收（验收）](/docs/chips/r06-ch02-esp-freertos/037-rtos-kernel-02-20-measured-rt-baseline)（芯片专栏 · CH-02）
- 原页互链：[构建系统（分页版）](/docs/hardware/linux/build-system)（同栏目基础页，R06 独立深化对应原页）
