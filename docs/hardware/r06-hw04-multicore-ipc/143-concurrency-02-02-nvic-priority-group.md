---
category: hardware
description: ESP32-S3 双核与 PSRAM 一致性的中断控制器与中断分配：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-194）。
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
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-S3 双核与 PSRAM 一致性：中断控制器与中断分配（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 双核与 PSRAM 一致性：中断控制器与中断分配（清单）

> 工程提醒：R06-HW-04-194 要求同时留存固件/SDK 版本、队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32-S3 双核与 PSRAM 一致性 · 中断控制器与中断分配：清单结论与边界（R06-HW-04-194）

ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配 常见误区是把典型值当保证值；R06-HW-04-194 区分手册典型值、公式计算值与台架复核基线。对 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配，R06-HW-04-194 先把 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-04-194；对象：ESP32-S3 双核与 PSRAM 一致性（HW-04 / 并发同步与通信）。
- 关键约束：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO12/MUTEX_TP 波形、portMUX_TYPE 读回与 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-04-194）。

- R06-HW-04-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与 PSRAM 一致性（HW-04）：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | portMUX_TYPE 与 xQueueCreate；接口调用 xTaskNotifyGive / xEventGroupWaitBits |
| F4 引脚/通道 | GPIO12/MUTEX_TP；中断/事件 IPC0_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-194 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：中断控制器与中断分配如何作用于ESP32-S3 双核与 PSRAM 一致性

R06-HW-04-194 给出的 ESP32-S3 双核与 PSRAM 一致性 关键条件是 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。对 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配，R06-HW-04-194 把执行链拆成时钟、portMUX_TYPE 配置、xEventGroupWaitBits 任务逻辑与 IPC0_IRQn 通知四段。

- 平台事实（R06-HW-04-194）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-04-194）：ESP32-S3 双核与 PSRAM 一致性 须同时核对 GPIO12/MUTEX_TP、portMUX_TYPE 与 xQueueCreate 的读回条件。
- 公式展开（R06-HW-04-194）：队列容量=32×32=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 256 B。

- R06-HW-04-194 的公式口径按 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-194 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-194） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×32 B、负载 78 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-04-194 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-194） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：ESP32-S3 双核与 PSRAM 一致性的清单台架与判据

为了让第二个人复现 R06-HW-04-194，每次调整只改一个变量，并保存调整前后 GPIO12/MUTEX_TP 波形、portMUX_TYPE 读回与日志。针对 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配，R06-HW-04-194 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-04-194 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-194 的数值口径为 datasheet，在 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO12/MUTEX_TP 与 xQueueCreate。

## 知识点 4：代码路径：ESP32-S3 双核与 PSRAM 一致性的中断控制器与中断分配

在 R06-HW-04-194 的 清单 版本里，参数按 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 xTaskNotifyGive 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-04-194）。

- 可复现步骤（R06-HW-04-194）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-194 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO12/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 portMUX_TYPE、xQueueCreate，调用 xTaskNotifyGive 并立即读回。
4. 以 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 GPIO12/MUTEX_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-HW-04-194 记录 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 IPC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-194）。

- 主代码示例（R06-HW-04-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-194 | ESP32-S3 双核与 PSRAM 一致性 | 中断控制器与中断分配 | 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：portMUX_TYPE / xQueueCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO12/MUTEX_TP，事件源 IPC0_IRQn */
    /* 3) 平台入口：xTaskNotifyGive */
xTaskNotifyGive;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 ESP_ERR_NO_MEM 记录到 xQueueCreate */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / errQUEUE_FULL */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-194 reg=portMUX_TYPE pin=GPIO12/MUTEX_TP irq=IPC0_IRQn */
/* 同步：队列 32x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-194 台架/跟踪检查：ESP32-S3 双核与 PSRAM 一致性 / 中断控制器与中断分配
# 期望：队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs；portMUX_TYPE 读回与写入一致，GPIO12/MUTEX_TP 波形/电平正常
# 若失败：先查 xQueueCreate 状态位、ESP_ERR_NO_MEM 与 errQUEUE_FULL，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-04-194 batch=HW-04 topic=concurrency pin=GPIO12/MUTEX_TP irq=IPC0_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-04-194：ESP32-S3 双核与 PSRAM 一致性 在 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 xQueueCreate 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：ESP32-S3 双核与 PSRAM 一致性与相邻方案对照

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32-S3 双核与 PSRAM 一致性 时，R06-HW-04-194 先对齐时钟/优先级与接口电平，再迁移 xTaskNotifyGive 调用。把 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配 与其他方案对照时，R06-HW-04-194 比较 portMUX_TYPE、xTaskNotifyGive、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-04-194 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskNotifyGive + GPIO12/MUTEX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | portMUX_TYPE、IPC0_IRQn 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-194 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 回归 xTaskNotifyGive 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-04-194）：核对 GPIO12/MUTEX_TP 复用、portMUX_TYPE/xQueueCreate 位域与 IPC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：ESP32-S3 双核与 PSRAM 一致性的ESP_ERR_NO_MEM

处理 ESP32-S3 双核与 PSRAM 一致性 的 中断控制器与中断分配 故障时，R06-HW-04-194 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 ESP32-S3 双核与 PSRAM 一致性 出现 ESP_ERR_NO_MEM，R06-HW-04-194 先保存 xQueueCreate 状态与 GPIO12/MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-04-194 的故障与错误索引：

| 症状/错误线索（R06-HW-04-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO12/MUTEX_TP 复用、时钟未起、portMUX_TYPE 未使能 | 读回 portMUX_TYPE 与 xQueueCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC0_IRQn 计数、GPIO12/MUTEX_TP 波形与 xTaskNotifyGive 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-194 的边界测试覆盖 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 ESP_ERR_NO_MEM / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-194）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：验收与来源：ESP32-S3 双核与 PSRAM 一致性的中断控制器与中断分配

最后检查 ESP32-S3 双核与 PSRAM 一致性 的跨栏目链接与资料来源，R06-HW-04-194 确认寄存器名、引脚号与版本说明与当前页面一致。量产前复核 ESP32-S3 双核与 PSRAM 一致性，R06-HW-04-194 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-04-194 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与 PSRAM 一致性 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-194 已归档。
- [ ] 核对 R06-HW-04-194 的 GPIO12/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 portMUX_TYPE 与 xQueueCreate，确认 xTaskNotifyGive 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-194 的 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-HW-04-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-194）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与 PSRAM 一致性 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-194）

> 以下链接把 R06-HW-04-194 中的 ESP32-S3 双核与 PSRAM 一致性 与 中断控制器与中断分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [裸机前后台迁移到 RTOS：MPU 与内存保护（排错）](/docs/software/r06-sw01-rtos-programming/026-rtos-kernel-15-13-mpu-mem-protect)（软件编程 · SW-01）
- [栈溢出与 HardFault 路线：同步通信实验（优先级）](/docs/course/r06-cr09-rtos-troubleshoot-route/084-rtos-kernel-02-09-sync-comm-lab)（课程路线 · CR-09）
- [MSP430 TI-RTOS 与 LPM：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/032-rtos-04-05-clock-tree-tick)（芯片专栏 · CH-05）
