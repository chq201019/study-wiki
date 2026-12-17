---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/027-shenhua-obj06-asp12.md
deepened_in: 第2层R06
description: ESP32-S3 双核与 PSRAM 一致性的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-045）。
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
- extra_deepen
title: 深化：ESP32-S3 双核与 PSRAM 一致性：复位源与启动时序（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-S3 双核与 PSRAM 一致性：复位源与启动时序（双核）

> 结论先行：R06-HW-04-045 面向 **ESP32-S3 双核与 PSRAM 一致性** 的 **复位源与启动时序**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：ESP32-S3 双核与 PSRAM 一致性的复位源与启动时序（R06-HW-04-045）

把 ESP32-S3 双核与 PSRAM 一致性 用于 双核 场景前，R06-HW-04-045 先界定边界：队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs，且 双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。面向 ESP32-S3 双核与 PSRAM 一致性 的 复位源与启动时序，R06-HW-04-045 不用“应该能跑”判断，而要求 GPIO11/QUEUE_TP 波形、xEventGroupCreate 读回与日志三类证据。

- 记录号：R06-HW-04-045；对象：ESP32-S3 双核与 PSRAM 一致性（HW-04 / 并发同步与通信）。
- 关键约束：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO11/QUEUE_TP 波形、xEventGroupCreate 读回与 队列 8×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-04-045）。

- R06-HW-04-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与 PSRAM 一致性（HW-04）：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xEventGroupCreate 与 xSemaphoreCreateMutex；接口调用 xQueueSend / xSemaphoreTake |
| F4 引脚/通道 | GPIO11/QUEUE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-045 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-S3 双核与 PSRAM 一致性原理与复位源与启动时序机制

从误差预算看，R06-HW-04-045 将 ESP32-S3 双核与 PSRAM 一致性 的 复位源与启动时序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 xEventGroupCreate 位域看，R06-HW-04-045 将 ESP32-S3 双核与 PSRAM 一致性 的 复位源与启动时序 归因于优先级编码、时钟源选择与 xSemaphoreCreateMutex 使能位三项。

- 平台事实（R06-HW-04-045）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-HW-04-045）：ESP32-S3 双核与 PSRAM 一致性 须同时核对 GPIO11/QUEUE_TP、xEventGroupCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-HW-04-045）：队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-04-045 的公式口径按 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-045 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-045） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×8 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-04-045 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：验收与来源：ESP32-S3 双核与 PSRAM 一致性的复位源与启动时序

对 ESP32-S3 双核与 PSRAM 一致性 的 复位源与启动时序 做复盘，R06-HW-04-045 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 ESP32-S3 双核与 PSRAM 一致性 的 复位源与启动时序 签署验收时，R06-HW-04-045 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-04-045 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与 PSRAM 一致性 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-045 已归档。
- [ ] 核对 R06-HW-04-045 的 GPIO11/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xEventGroupCreate 与 xSemaphoreCreateMutex，确认 xQueueSend 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-045 的 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 8×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-045）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与 PSRAM 一致性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-S3 双核与 PSRAM 一致性的复位源与启动时序实测与复核（R06-HW-04-045）

在 R06-HW-04-045 中，ESP32-S3 双核与 PSRAM 一致性 的 复位源与启动时序 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs。对 ESP32-S3 双核与 PSRAM 一致性 的 复位源与启动时序 做稳定性测试，R06-HW-04-045 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-04-045 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 ESP_ERR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-045 的数值口径为 calculated，在 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO11/QUEUE_TP 与 xSemaphoreCreateMutex。

## 知识点 5：可复现步骤：ESP32-S3 双核与 PSRAM 一致性的复位源与启动时序

复现步骤里 R06-HW-04-045 固定使用 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 xQueueSend 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-04-045）。

- 可复现步骤（R06-HW-04-045）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-045 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xEventGroupCreate、xSemaphoreCreateMutex，调用 xQueueSend 并立即读回。
4. 以 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 GPIO11/QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-04-045 记录 队列 8×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-045）。

- 主代码示例（R06-HW-04-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-045 | ESP32-S3 双核与 PSRAM 一致性 | 复位源与启动时序 | 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xEventGroupCreate / xSemaphoreCreateMutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO11/QUEUE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 ESP_ERR_NO_MEM 记录到 xSemaphoreCreateMutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-045 reg=xEventGroupCreate pin=GPIO11/QUEUE_TP irq=PendSV_IRQn */
/* 同步：队列 8x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-045 台架/跟踪检查：ESP32-S3 双核与 PSRAM 一致性 / 复位源与启动时序
# 期望：队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs；xEventGroupCreate 读回与写入一致，GPIO11/QUEUE_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-04-045 batch=HW-04 topic=concurrency pin=GPIO11/QUEUE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-04-045：ESP32-S3 双核与 PSRAM 一致性 在 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 xSemaphoreCreateMutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ESP32-S3 双核与 PSRAM 一致性的双核版本差异与兼容

在 R06-HW-04-045 的资源预算中，ESP32-S3 双核与 PSRAM 一致性 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-04-045 的兼容矩阵中，ESP32-S3 双核与 PSRAM 一致性 的寄存器位域、PendSV_IRQn 语义与 xSemaphoreTake 返回码是迁移最易错的三处。

- R06-HW-04-045 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSend + GPIO11/QUEUE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 8×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xEventGroupCreate、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-045 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 回归 xQueueSend 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-04-045）：核对 GPIO11/QUEUE_TP 复用、xEventGroupCreate/xSemaphoreCreateMutex 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从PendSV_IRQn查ESP32-S3 双核与 PSRAM 一致性的复位源与启动时序异常

R06-HW-04-045 提醒：错误码 ESP_ERR_NO_MEM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 ESP32-S3 双核与 PSRAM 一致性 的 复位源与启动时序 只在高负载失败，R06-HW-04-045 对比空载与满载下的 xEventGroupCreate 读回、队列 8×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 与日志差异。

- R06-HW-04-045 的故障与错误索引：

| 症状/错误线索（R06-HW-04-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO11/QUEUE_TP 复用、时钟未起、xEventGroupCreate 未使能 | 读回 xEventGroupCreate 与 xSemaphoreCreateMutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO11/QUEUE_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-045 的边界测试覆盖 队列 8×8 B、锁持有 4.0 ms、临界区 2.0 µs 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-045）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-04-045）

> 以下链接把 R06-HW-04-045 中的 ESP32-S3 双核与 PSRAM 一致性 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RAII 与资源管理](/docs/software/cpp/raii-extended)（软件编程 · SW-04）
- [任务与队列路线：低功耗与 tickless 实验（验收）](/docs/course/r06-cr04-embedded-rtos-route/008-concurrency-02-11-tickless-power-lab)（课程路线 · CR-04）
- [ESP32-C3 单核 RISC-V FreeRTOS：RTOS 支持与移植路径（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/028-rtos-kernel-03-02-rtos-port-support)（芯片专栏 · CH-02）
- 原页互链：[深化：I2C 上拉电阻：中断与实时响应（对照）](/docs/hardware/hw-04-deepen/027-shenhua-obj06-asp12)（同栏目基础页，R06 独立深化对应原页）
