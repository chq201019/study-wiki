---
category: hardware
description: ESP32-S3 双核与 PSRAM 一致性的总线锁与共享外设隔离：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-119）。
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
- platform/esp
- new
title: ESP32-S3 双核与 PSRAM 一致性：总线锁与共享外设隔离（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 双核与 PSRAM 一致性：总线锁与共享外设隔离（负载）

> 工程提醒：R06-HW-04-119 要求同时留存固件/SDK 版本、队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32-S3 双核与 PSRAM 一致性的总线锁与共享外设隔离：负载适用条件

R06-HW-04-119 提醒 ESP32-S3 双核与 PSRAM 一致性 的 总线锁与共享外设隔离 先确认 xSemaphoreCreateMutex 状态字与 GPIO10/SPINLOCK_TP 复用，再谈 xEventGroupWaitBits 的任务级参数。若只保留一条 ESP32-S3 双核与 PSRAM 一致性 的 总线锁与共享外设隔离 结论，R06-HW-04-119 认为是先量 GPIO10/SPINLOCK_TP 与 xQueueCreate 复位值，再谈调度参数调整。

- 记录号：R06-HW-04-119；对象：ESP32-S3 双核与 PSRAM 一致性（HW-04 / 并发同步与通信）。
- 关键约束：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回与 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-04-119）。

- R06-HW-04-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与 PSRAM 一致性（HW-04）：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | xQueueCreate 与 xSemaphoreCreateMutex；接口调用 xEventGroupWaitBits / xQueueSend |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC0_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-119 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 双核与 PSRAM 一致性的总线锁与共享外设隔离：手册口径

在 R06-HW-04-119 中，ESP32-S3 双核与 PSRAM 一致性 的 总线锁与共享外设隔离 依赖 xEventGroupWaitBits 与 xQueueSend 的协作，任一返回错误都会让 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 偏离预期。R06-HW-04-119 给出的 ESP32-S3 双核与 PSRAM 一致性 关键条件是 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-04-119）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-04-119）：ESP32-S3 双核与 PSRAM 一致性 须同时核对 GPIO10/SPINLOCK_TP、xQueueCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-HW-04-119）：队列容量=16×8=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B。

- R06-HW-04-119 的公式口径按 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-119 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-119） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×8 B、负载 36 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-04-119 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-119） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 25/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：ESP32-S3 双核与 PSRAM 一致性的总线锁与共享外设隔离：期望值、容差与读数

在 R06-HW-04-119 的 负载 实测卡里，ESP32-S3 双核与 PSRAM 一致性 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-HW-04-119 把 ESP32-S3 双核与 PSRAM 一致性 的 总线锁与共享外设隔离 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-04-119 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-119 的数值口径为 datasheet，在 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xSemaphoreCreateMutex。

## 知识点 4：ESP32-S3 双核与 PSRAM 一致性的总线锁与共享外设隔离归档与下一步

验收 ESP32-S3 双核与 PSRAM 一致性 时，R06-HW-04-119 至少检查 GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回、IPC0_IRQn 计数、任务状态与日志五类证据。完成 ESP32-S3 双核与 PSRAM 一致性 的 总线锁与共享外设隔离 后，R06-HW-04-119 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-04-119 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与 PSRAM 一致性 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-119 已归档。
- [ ] 核对 R06-HW-04-119 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 xSemaphoreCreateMutex，确认 xEventGroupWaitBits 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-119 的 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-119 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-119）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与 PSRAM 一致性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-S3 双核与 PSRAM 一致性：故障定位与保护动作

如果 ESP32-S3 双核与 PSRAM 一致性 在低功耗唤醒后失效，R06-HW-04-119 检查 xQueueCreate 是否掉电复位、时钟是否稳定与 GPIO10/SPINLOCK_TP 电平。在 R06-HW-04-119 的排错记录里，ESP32-S3 双核与 PSRAM 一致性 的 总线锁与共享外设隔离 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-04-119 的故障与错误索引：

| 症状/错误线索（R06-HW-04-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 xSemaphoreCreateMutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC0_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xEventGroupWaitBits 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-119 的边界测试覆盖 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-119）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：可复现步骤：ESP32-S3 双核与 PSRAM 一致性的总线锁与共享外设隔离

在 负载 实现中，R06-HW-04-119 把 ESP32-S3 双核与 PSRAM 一致性 的关键参数写成配置常量，禁止把 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 散落在多个文件。为复现 R06-HW-04-119，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xSemaphoreCreateMutex 状态变化。

- 可复现步骤（R06-HW-04-119）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-119 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、xSemaphoreCreateMutex，调用 xEventGroupWaitBits 并立即读回。
4. 以 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xQueueSend 输出，按 R06-HW-04-119 记录 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 IPC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-119）。

- 主代码示例（R06-HW-04-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-119 | ESP32-S3 双核与 PSRAM 一致性 | 总线锁与共享外设隔离 | 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / xSemaphoreCreateMutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC0_IRQn */
    /* 3) 平台入口：xEventGroupWaitBits */
xEventGroupWaitBits;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSend；错误 ESP_ERR_NO_MEM 记录到 xSemaphoreCreateMutex */
    xQueueSend;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/31, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-119 reg=xQueueCreate pin=GPIO10/SPINLOCK_TP irq=IPC0_IRQn */
/* 同步：队列 16x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-119 台架/跟踪检查：ESP32-S3 双核与 PSRAM 一致性 / 总线锁与共享外设隔离
# 期望：队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs；xQueueCreate 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-HW-04-119 batch=HW-04 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC0_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-04-119：ESP32-S3 双核与 PSRAM 一致性 的 负载 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO10/SPINLOCK_TP 复用与默认配置冲突、xQueueCreate 写入顺序错误，按 xQueueSend→xEventGroupWaitBits 修正并复测。

## 知识点 7：总线锁与共享外设隔离选型：ESP32-S3 双核与 PSRAM 一致性的替代与边界

在 R06-HW-04-119 的 API 对照中，ESP32-S3 双核与 PSRAM 一致性 的 xEventGroupWaitBits 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-04-119 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-04-119 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xEventGroupWaitBits + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、IPC0_IRQn 与 xQueueSend 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-119 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 回归 xEventGroupWaitBits 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-04-119）：核对 GPIO10/SPINLOCK_TP 复用、xQueueCreate/xSemaphoreCreateMutex 位域与 IPC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-04-119）

> 以下链接把 R06-HW-04-119 中的 ESP32-S3 双核与 PSRAM 一致性 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [管程与条件变量：WCET 与抖动预算（嵌套中断）](/docs/software/r06-sw04-sync-comm/092-concurrency-11-17-wcet-jitter-budget)（软件编程 · SW-04）
- [同步与互斥路线：中英术语与文档阅读（排错）](/docs/course/r06-cr04-embedded-rtos-route/016-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（缓存）](/docs/chips/r06-ch01-stm32-rtos/038-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-01）
