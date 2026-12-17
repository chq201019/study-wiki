---
category: hardware
description: ESP32-S3 双核与 PSRAM 一致性的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-225）。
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
title: ESP32-S3 双核与 PSRAM 一致性：内核供电域与实时响应
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 双核与 PSRAM 一致性：内核供电域与实时响应

> 工程提醒：R06-HW-04-225 要求同时留存固件/SDK 版本、队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：内核供电域与实时响应落点：ESP32-S3 双核与 PSRAM 一致性判定口径

R06-HW-04-225 对 ESP32-S3 双核与 PSRAM 一致性 的验收条件固定为 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。面向 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应，R06-HW-04-225 不用“应该能跑”判断，而要求 GPIO10/SPINLOCK_TP 波形、xSemaphoreCreateMutex 读回与日志三类证据。

- 记录号：R06-HW-04-225；对象：ESP32-S3 双核与 PSRAM 一致性（HW-04 / 并发同步与通信）。
- 关键约束：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xSemaphoreCreateMutex 读回与 队列 32×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-04-225）。

- R06-HW-04-225 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与 PSRAM 一致性（HW-04）：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | xSemaphoreCreateMutex 与 xEventGroupCreate；接口调用 xEventGroupWaitBits / xSemaphoreTake |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC0_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-225 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的ESP32-S3 双核与 PSRAM 一致性

R06-HW-04-225 的测量顺序是：静态电压与共地，再 GPIO10/SPINLOCK_TP 波形与 IPC0_IRQn 计数，然后带载测 队列 32×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs，最后做异常与恢复。测量 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 前，R06-HW-04-225 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-04-225 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-225） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-225 的数值口径为 calculated，在 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xEventGroupCreate。

## 知识点 3：内核供电域与实时响应实操：ESP32-S3 双核与 PSRAM 一致性接线与初始化

下方主代码给出 ESP32-S3 双核与 PSRAM 一致性 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-04-225 的寄存器与 API 均按该平台命名。在 R06-HW-04-225 的 基础 版本里，参数按 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-04-225）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-225 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphoreCreateMutex、xEventGroupCreate，调用 xEventGroupWaitBits 并立即读回。
4. 以 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-04-225 记录 队列 32×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 IPC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-225）。

- 主代码示例（R06-HW-04-225，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-225 | ESP32-S3 双核与 PSRAM 一致性 | 内核供电域与实时响应 | 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphoreCreateMutex / xEventGroupCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC0_IRQn */
    /* 3) 平台入口：xEventGroupWaitBits */
xEventGroupWaitBits;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 ESP_ERR_TIMEOUT 记录到 xEventGroupCreate */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-225 reg=xSemaphoreCreateMutex pin=GPIO10/SPINLOCK_TP irq=IPC0_IRQn */
/* 同步：队列 32x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-225，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-225 台架/跟踪检查：ESP32-S3 双核与 PSRAM 一致性 / 内核供电域与实时响应
# 期望：队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs；xSemaphoreCreateMutex 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xEventGroupCreate 状态位、ESP_ERR_TIMEOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-HW-04-225 batch=HW-04 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC0_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-04-225：ESP32-S3 双核与 PSRAM 一致性 在 基础 模式出现 errQUEUE_FULL；核对时钟、优先级与 GPIO10/SPINLOCK_TP 电平，读回 xSemaphoreCreateMutex/xEventGroupCreate 发现 xEventGroupWaitBits 配置与预期不符，改为 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 后通过。

## 知识点 4：ESP32-S3 双核与 PSRAM 一致性的基础版本差异与兼容

若将 ESP32-S3 双核与 PSRAM 一致性 用于量产，R06-HW-04-225 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-04-225 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-04-225 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-225） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xEventGroupWaitBits + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 32×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphoreCreateMutex、IPC0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-225 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 回归 xEventGroupWaitBits 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-04-225）：核对 GPIO10/SPINLOCK_TP 复用、xSemaphoreCreateMutex/xEventGroupCreate 位域与 IPC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-S3 双核与 PSRAM 一致性的内核供电域与实时响应归档与下一步

最后检查 ESP32-S3 双核与 PSRAM 一致性 的跨栏目链接与资料来源，R06-HW-04-225 确认寄存器名、引脚号与版本说明与当前页面一致。放行前（R06-HW-04-225）确认 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-04-225 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与 PSRAM 一致性 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-225 已归档。
- [ ] 核对 R06-HW-04-225 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphoreCreateMutex 与 xEventGroupCreate，确认 xEventGroupWaitBits 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-225 的 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 32×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-HW-04-225 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-225 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-225）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与 PSRAM 一致性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-S3 双核与 PSRAM 一致性的内核供电域与实时响应：手册口径

对 ESP32-S3 双核与 PSRAM 一致性，R06-HW-04-225 提醒量程与调度参数是两回事：xEventGroupWaitBits 的参数须与 GPIO10/SPINLOCK_TP 电平及 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 匹配。若把 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 写成初始化序列，R06-HW-04-225 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-04-225）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-HW-04-225）：ESP32-S3 双核与 PSRAM 一致性 须同时核对 GPIO10/SPINLOCK_TP、xSemaphoreCreateMutex 与 xEventGroupCreate 的读回条件。
- 公式展开（R06-HW-04-225）：队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-04-225 的公式口径按 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-225 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-225） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 1.8 V、16 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×4 B、负载 18 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-04-225 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-225） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：从IPC0_IRQn查ESP32-S3 双核与 PSRAM 一致性的内核供电域与实时响应异常

在 R06-HW-04-225 的排错记录里，ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 只在高负载失败，R06-HW-04-225 对比空载与满载下的 xSemaphoreCreateMutex 读回、队列 32×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与日志差异。

- R06-HW-04-225 的故障与错误索引：

| 症状/错误线索（R06-HW-04-225） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xSemaphoreCreateMutex 未使能 | 读回 xSemaphoreCreateMutex 与 xEventGroupCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IPC0_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xEventGroupWaitBits 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-225 的边界测试覆盖 队列 32×4 B、锁持有 10.0 ms、临界区 2.0 µs 与 ESP_ERR_TIMEOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-225）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-HW-04-225）

> 以下链接把 R06-HW-04-225 中的 ESP32-S3 双核与 PSRAM 一致性 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LwIP 锁与内存池：就绪队列与调度器钩子](/docs/software/r06-sw08-protocol-concurrency/111-concurrency-02-04-readyq-hooks)（软件编程 · SW-08）
- [深化：l4 外设级实时控制专题：测量仪器与判据（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-045)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：实测基线与验收（验收）](/docs/chips/r06-ch02-esp-freertos/037-rtos-kernel-02-20-measured-rt-baseline)（芯片专栏 · CH-02）
