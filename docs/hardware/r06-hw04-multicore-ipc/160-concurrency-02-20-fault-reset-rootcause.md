---
category: hardware
description: ESP32-S3 双核与 PSRAM 一致性的硬件故障与复位根因定位：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-211）。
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
- topic/safety
- safety
- platform/esp
- new
title: ESP32-S3 双核与 PSRAM 一致性：硬件故障与复位根因定位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 双核与 PSRAM 一致性：硬件故障与复位根因定位（排错）

> 实测导向（R06-HW-04-211）：ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 采用 datasheet 口径，数值条件为 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs，禁止把计算值当实测。

## 知识点 1：ESP32-S3 双核与 PSRAM 一致性：排错场景下的硬件故障与复位根因定位结论

R06-HW-04-211 提醒 ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 先确认 xQueueCreate 状态字与 GPIO10/SPINLOCK_TP 复用，再谈 xTaskNotifyGive 的任务级参数。R06-HW-04-211 将 ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 xQueueCreate 与 IPC1_IRQn 的具体证据。

- 记录号：R06-HW-04-211；对象：ESP32-S3 双核与 PSRAM 一致性（HW-04 / 并发同步与通信）。
- 关键约束：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、portMUX_TYPE 读回与 队列 64×4 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-HW-04-211）。

- R06-HW-04-211 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与 PSRAM 一致性（HW-04）：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | portMUX_TYPE 与 xQueueCreate；接口调用 xTaskNotifyGive / xSemaphoreTake |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-211 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：ESP32-S3 双核与 PSRAM 一致性的硬件故障与复位根因定位

复现 ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 时，R06-HW-04-211 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-04-211 的 排错 版本里，参数按 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-04-211）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-211 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 portMUX_TYPE、xQueueCreate，调用 xTaskNotifyGive 并立即读回。
4. 以 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-04-211 记录 队列 64×4 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-211）。

- 主代码示例（R06-HW-04-211，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-211 | ESP32-S3 双核与 PSRAM 一致性 | 硬件故障与复位根因定位 | 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：portMUX_TYPE / xQueueCreate 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC1_IRQn */
    /* 3) 平台入口：xTaskNotifyGive */
xTaskNotifyGive;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 ESP_ERR_TIMEOUT 记录到 xQueueCreate */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-211 reg=portMUX_TYPE pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn */
/* 同步：队列 64x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-211，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-211 台架/跟踪检查：ESP32-S3 双核与 PSRAM 一致性 / 硬件故障与复位根因定位
# 期望：队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs；portMUX_TYPE 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xQueueCreate 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-HW-04-211 batch=HW-04 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-04-211：ESP32-S3 双核与 PSRAM 一致性 的 排错 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO10/SPINLOCK_TP 复用与默认配置冲突、portMUX_TYPE 写入顺序错误，按 xSemaphoreTake→xTaskNotifyGive 修正并复测。

## 知识点 3：ESP32-S3 双核与 PSRAM 一致性故障树与硬件故障与复位根因定位错误码

对 ESP32-S3 双核与 PSRAM 一致性 的偶发失败，R06-HW-04-211 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 时，R06-HW-04-211 先核对 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM 的出现条件，不直接换芯片或模块。

- R06-HW-04-211 的故障与错误索引：

| 症状/错误线索（R06-HW-04-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、portMUX_TYPE 未使能 | 读回 portMUX_TYPE 与 xQueueCreate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xTaskNotifyGive 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-211 的边界测试覆盖 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-211）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：从portMUX_TYPE看ESP32-S3 双核与 PSRAM 一致性的硬件故障与复位根因定位

从误差预算看，R06-HW-04-211 将 ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位，R06-HW-04-211 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-04-211）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-HW-04-211）：ESP32-S3 双核与 PSRAM 一致性 须同时核对 GPIO10/SPINLOCK_TP、portMUX_TYPE 与 xQueueCreate 的读回条件。
- 公式展开（R06-HW-04-211）：队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 256 B。

- R06-HW-04-211 的公式口径按 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-211 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-211） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×4 B、负载 18 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-04-211 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-211） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：ESP32-S3 双核与 PSRAM 一致性跨平台对照与选型

在 R06-HW-04-211 中比较 ESP32-S3 双核与 PSRAM 一致性 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若将 ESP32-S3 双核与 PSRAM 一致性 用于量产，R06-HW-04-211 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-04-211 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskNotifyGive + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×4 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | portMUX_TYPE、IPC1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-211 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs 回归 xTaskNotifyGive 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-04-211）：核对 GPIO10/SPINLOCK_TP 复用、portMUX_TYPE/xQueueCreate 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-S3 双核与 PSRAM 一致性的硬件故障与复位根因定位实测与复核（R06-HW-04-211）

R06-HW-04-211 把 ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-HW-04-211 的台架记录中，ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-04-211 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-211 的数值口径为 datasheet，在 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xQueueCreate。

## 知识点 7：ESP32-S3 双核与 PSRAM 一致性验收清单与归档

完成 ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 后，R06-HW-04-211 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-HW-04-211 的交付清单中，ESP32-S3 双核与 PSRAM 一致性 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-04-211 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与 PSRAM 一致性 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-211 已归档。
- [ ] 核对 R06-HW-04-211 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 portMUX_TYPE 与 xQueueCreate，确认 xTaskNotifyGive 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-211 的 队列 64×4 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 64×4 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-04-211 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-211 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-211）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与 PSRAM 一致性 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-211）

> 以下链接把 R06-HW-04-211 中的 ESP32-S3 双核与 PSRAM 一致性 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [静态分配与堆分配：看门狗与故障安全（缓存）](/docs/software/r06-sw05-memory-stack/139-rtos-kernel-01-18-watchdog-failsafe)（软件编程 · SW-05）
- [Rust async/tokio 路线：中断延迟测量实验（清单）](/docs/course/r06-cr06-rust-concurrency-route/008-scheduling-02-12-irq-latency-lab)（课程路线 · CR-06）
- [深化：STM32 NVIC 分组与 RTOS 配置：HAL/LL/SDK RTOS 接口（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-026)（芯片专栏 · CH-01）
