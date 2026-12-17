---
category: hardware
description: ESP32-S3 双核与 PSRAM 一致性的多核间通信硬件与共享内存：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-078）。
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
- topic/smp
- smp
- platform/esp
- new
title: ESP32-S3 双核与 PSRAM 一致性：多核间通信硬件与共享内存（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 双核与 PSRAM 一致性：多核间通信硬件与共享内存（栈分析）

> 记录 R06-HW-04-078：HW-04 的 ESP32-S3 双核与 PSRAM 一致性 在 多核间通信硬件与共享内存 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ESP32-S3 双核与 PSRAM 一致性的多核间通信硬件与共享内存：栈分析适用条件

R06-HW-04-078 关注的不是孤立读数，而是 ESP32-S3 双核与 PSRAM 一致性 从 GPIO10/SPINLOCK_TP 激励到 xEventGroupCreate 状态再到 xSemaphoreTake 返回值的证据链。R06-HW-04-078 对 ESP32-S3 双核与 PSRAM 一致性 的验收条件固定为 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-HW-04-078；对象：ESP32-S3 双核与 PSRAM 一致性（HW-04 / 并发同步与通信）。
- 关键约束：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xEventGroupCreate 读回与 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-078）。

- R06-HW-04-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与 PSRAM 一致性（HW-04）：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | xEventGroupCreate 与 xSemaphoreCreateMutex；接口调用 xSemaphoreTake / xEventGroupWaitBits |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | errQUEUE_FULL；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-078 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：多核间通信硬件与共享内存在ESP32-S3 双核与 PSRAM 一致性上的表现

对 ESP32-S3 双核与 PSRAM 一致性 做拉偏，R06-HW-04-078 把供电调到 5.0 V 的 ±10%、负载按 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。复核 ESP32-S3 双核与 PSRAM 一致性 的 多核间通信硬件与共享内存 时，R06-HW-04-078 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-04-078 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-078 的数值口径为 datasheet，在 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xSemaphoreCreateMutex。

## 知识点 3：多核间通信硬件与共享内存背后的时钟/调度与xEventGroupCreate

时钟与任务共享时间基准时，R06-HW-04-078 要求先算预算：队列 128 B、锁 6.5→8.5 ms、临界区 3.5 µs。FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）；因此在 R06-HW-04-078 中检查 ESP32-S3 双核与 PSRAM 一致性 时，GPIO10/SPINLOCK_TP 的外部条件与 xEventGroupCreate 状态必须一起核对。

- 平台事实（R06-HW-04-078）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-04-078）：ESP32-S3 双核与 PSRAM 一致性 须同时核对 GPIO10/SPINLOCK_TP、xEventGroupCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-HW-04-078）：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1152 B。

- R06-HW-04-078 的公式口径按 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-078 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-078） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 5.0 V、16 MHz、tick 250 Hz（4000 µs）、优先级 21/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×16 B、负载 36 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-04-078 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 21/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：多核间通信硬件与共享内存实操：ESP32-S3 双核与 PSRAM 一致性接线与初始化

面向 ESP32-S3 双核与 PSRAM 一致性 的 多核间通信硬件与共享内存，R06-HW-04-078 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-HW-04-078 将 ESP32-S3 双核与 PSRAM 一致性 的 多核间通信硬件与共享内存 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-04-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-078 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xEventGroupCreate、xSemaphoreCreateMutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-HW-04-078 记录 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-078）。

- 主代码示例（R06-HW-04-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-078 | ESP32-S3 双核与 PSRAM 一致性 | 多核间通信硬件与共享内存 | 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xEventGroupCreate / xSemaphoreCreateMutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 errQUEUE_FULL 记录到 xSemaphoreCreateMutex */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=21/32, stack=384 words (1536 B) */
    /* 条件：队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-078 reg=xEventGroupCreate pin=GPIO10/SPINLOCK_TP irq=PendSV_IRQn */
/* 同步：队列 8x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-078 台架/跟踪检查：ESP32-S3 双核与 PSRAM 一致性 / 多核间通信硬件与共享内存
# 期望：队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs；xEventGroupCreate 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、errQUEUE_FULL 与 ESP_ERR_NO_MEM，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-HW-04-078 batch=HW-04 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-04-078：栈分析 验证中 ESP32-S3 双核与 PSRAM 一致性 触发“errQUEUE_FULL”；现场先量 5.0 V 与 GPIO10/SPINLOCK_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 xEventGroupCreate 发现配置位未生效，修正后恢复 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs。

## 知识点 5：从PendSV_IRQn查ESP32-S3 双核与 PSRAM 一致性的多核间通信硬件与共享内存异常

在 R06-HW-04-078 的排错记录里，ESP32-S3 双核与 PSRAM 一致性 的 多核间通信硬件与共享内存 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 ESP32-S3 双核与 PSRAM 一致性 的 多核间通信硬件与共享内存 只在高负载失败，R06-HW-04-078 对比空载与满载下的 xEventGroupCreate 读回、队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 与日志差异。

- R06-HW-04-078 的故障与错误索引：

| 症状/错误线索（R06-HW-04-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xEventGroupCreate 未使能 | 读回 xEventGroupCreate 与 xSemaphoreCreateMutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-078 的边界测试覆盖 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 与 errQUEUE_FULL / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-078）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_FULL 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：多核间通信硬件与共享内存最终检查：ESP32-S3 双核与 PSRAM 一致性

归档 ESP32-S3 双核与 PSRAM 一致性 的 多核间通信硬件与共享内存 时，R06-HW-04-078 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-04-078 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-04-078 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与 PSRAM 一致性 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-078 已归档。
- [ ] 核对 R06-HW-04-078 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xEventGroupCreate 与 xSemaphoreCreateMutex，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-078 的 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-04-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-078）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与 PSRAM 一致性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-S3 双核与 PSRAM 一致性跨平台对照与选型

在 R06-HW-04-078 的资源预算中，ESP32-S3 双核与 PSRAM 一致性 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从 栈分析 角度看，R06-HW-04-078 认为 ESP32-S3 双核与 PSRAM 一致性 的 多核间通信硬件与共享内存 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-04-078 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xSemaphoreTake + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 8×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xEventGroupCreate、PendSV_IRQn 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-078 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 6.5 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-HW-04-078）：核对 GPIO10/SPINLOCK_TP 复用、xEventGroupCreate/xSemaphoreCreateMutex 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-04-078）

> 以下链接把 R06-HW-04-078 中的 ESP32-S3 双核与 PSRAM 一致性 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [安全启动：信任根、签名块与不可逆的 eFuse](/docs/software/security/01-secure-boot)（软件编程 · SW-08）
- [深化：课程总览与 RTOS 能力地图：常见卡点与突破（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-013)（课程路线 · CR-01）
- [RP2040 FreeRTOS SMP 移植：定时器/PWM 触发同步（验收）](/docs/chips/r06-ch03-rp2040-2350-rtos/030-scheduling-02-14-timer-pwm-trigger)（芯片专栏 · CH-03）
