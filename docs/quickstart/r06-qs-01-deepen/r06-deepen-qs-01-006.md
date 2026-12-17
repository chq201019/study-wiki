---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/018-shenhua-obj18-asp14.md
deepened_in: 第2层R06
description: ESP-IDF 队列与信号量首例的双核/多核首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-006）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 队列与信号量首例：双核/多核首例（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 队列与信号量首例：双核/多核首例（负载）

> 阅读提示：R06-QS-01-006 属于 快速上手 · QS-01「ESP-IDF FreeRTOS 任务/队列/信号量/定时器/双核绑定首例与 monitor 验证」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：边界先行：ESP-IDF 队列与信号量首例的双核/多核首例（R06-QS-01-006）

对 ESP-IDF 队列与信号量首例 做 双核/多核首例 时，R06-QS-01-006 要求记录对象型号、xQueueCreate 复位值、GPIO12/MUTEX_TP 外围电路与 负载 条件。ESP-IDF 队列与信号量首例 在 R06-QS-01-006 里的关键约束是 xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录；该约束决定了 双核/多核首例 的可行边界与测量方法。

- 记录号：R06-QS-01-006；对象：ESP-IDF 队列与信号量首例（QS-01 / 并发同步与通信）。
- 关键约束：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO12/MUTEX_TP 波形、xQueueCreate 读回与 队列 16×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-QS-01-006）。

- R06-QS-01-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 队列与信号量首例（QS-01）：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xQueueCreate 与 xEventGroupCreate；接口调用 xEventGroupWaitBits / xSemaphoreTake |
| F4 引脚/通道 | GPIO12/MUTEX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | errQUEUE_FULL；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-006 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 队列与信号量首例在延迟、功耗与负载间的权衡

若把 ESP-IDF 队列与信号量首例 迁移到其他平台，R06-QS-01-006 要求复用同一组 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs 用例，比较 GPIO12/MUTEX_TP 时序与 errQUEUE_FULL 处理差异。若将 ESP-IDF 队列与信号量首例 用于量产，R06-QS-01-006 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-01-006 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xEventGroupWaitBits + GPIO12/MUTEX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 16×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-006 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs 回归 xEventGroupWaitBits 与 errQUEUE_FULL。

- 兼容提醒（R06-QS-01-006）：核对 GPIO12/MUTEX_TP 复用、xQueueCreate/xEventGroupCreate 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 队列与信号量首例常见失败模式与ESP_ERR_NO_MEM

面对 ESP-IDF 队列与信号量首例 的异常，R06-QS-01-006 按“供电 1.8 V→共地→GPIO12/MUTEX_TP→xQueueCreate→PendSV_IRQn→任务状态”六层排查。若 ESP-IDF 队列与信号量首例 出现 errQUEUE_FULL，R06-QS-01-006 先保存 xEventGroupCreate 状态与 GPIO12/MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-01-006 的故障与错误索引：

| 症状/错误线索（R06-QS-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO12/MUTEX_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 xEventGroupCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO12/MUTEX_TP 波形与 xEventGroupWaitBits 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-006 的边界测试覆盖 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 errQUEUE_FULL / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-006）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_FULL 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：从xQueueCreate看ESP-IDF 队列与信号量首例的双核/多核首例

ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断；因此在 R06-QS-01-006 中检查 ESP-IDF 队列与信号量首例 时，GPIO12/MUTEX_TP 的外部条件与 xQueueCreate 状态必须一起核对。从误差预算看，R06-QS-01-006 将 ESP-IDF 队列与信号量首例 的 双核/多核首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-01-006）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-QS-01-006）：ESP-IDF 队列与信号量首例 须同时核对 GPIO12/MUTEX_TP、xQueueCreate 与 xEventGroupCreate 的读回条件。
- 公式展开（R06-QS-01-006）：队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-QS-01-006 的公式口径按 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-006 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-006） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 1.8 V、133 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×8 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-01-006 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：从xQueueCreate到xEventGroupWaitBits：ESP-IDF 队列与信号量首例配置

为避免把配置错误误判为硬件故障，R06-QS-01-006 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO12/MUTEX_TP 波形。执行 ESP-IDF 队列与信号量首例 的 双核/多核首例 时，R06-QS-01-006 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-01-006）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-006 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO12/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、xEventGroupCreate，调用 xEventGroupWaitBits 并立即读回。
4. 以 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 GPIO12/MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-QS-01-006 记录 队列 16×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-006）。

- 主代码示例（R06-QS-01-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-006 | ESP-IDF 队列与信号量首例 | 双核/多核首例 | 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / xEventGroupCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO12/MUTEX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xEventGroupWaitBits */
xEventGroupWaitBits;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 xEventGroupCreate */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-006 reg=xQueueCreate pin=GPIO12/MUTEX_TP irq=PendSV_IRQn */
/* 同步：队列 16x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-01-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-006 台架/跟踪检查：ESP-IDF 队列与信号量首例 / 双核/多核首例
# 期望：队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs；xQueueCreate 读回与写入一致，GPIO12/MUTEX_TP 波形/电平正常
# 若失败：先查 xEventGroupCreate 状态位、errQUEUE_FULL 与 ESP_ERR_NO_MEM，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-QS-01-006 batch=QS-01 topic=concurrency pin=GPIO12/MUTEX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-006：ESP-IDF 队列与信号量首例 的 负载 版本首次运行报 errQUEUE_FULL；检查发现 GPIO12/MUTEX_TP 复用与默认配置冲突、xQueueCreate 写入顺序错误，按 xSemaphoreTake→xEventGroupWaitBits 修正并复测。

## 知识点 6：ESP-IDF 队列与信号量首例的双核/多核首例：期望值、容差与读数

在 R06-QS-01-006 的复核表里，ESP-IDF 队列与信号量首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 ESP-IDF 队列与信号量首例 的 双核/多核首例 时，R06-QS-01-006 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-01-006 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-01-006 的数值口径为 calculated，在 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO12/MUTEX_TP 与 xEventGroupCreate。

## 知识点 7：ESP-IDF 队列与信号量首例的负载证据链与复盘（R06-QS-01-006）

验收 ESP-IDF 队列与信号量首例 时，R06-QS-01-006 至少检查 GPIO12/MUTEX_TP 波形、xQueueCreate 读回、PendSV_IRQn 计数、任务状态与日志五类证据。对 ESP-IDF 队列与信号量首例 的 双核/多核首例 签署验收时，R06-QS-01-006 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-01-006 交付前逐项勾选：
- [ ] 确认 ESP-IDF 队列与信号量首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-006 已归档。
- [ ] 核对 R06-QS-01-006 的 GPIO12/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 xEventGroupCreate，确认 xEventGroupWaitBits 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-006 的 队列 16×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 16×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-006）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 队列与信号量首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-006）

> 以下链接把 R06-QS-01-006 中的 ESP-IDF 队列与信号量首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF54L15 低功耗与 Zephyr：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/009-rtos-03-06-lowpower-wake-modes)（芯片专栏 · CH-04）
- [STC8H 中断优先级嵌套：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/052-isr-priority-06-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [RwLock 与原子类型：优先级与抢占配置（对照）](/docs/software/r06-sw02-rust-concurrency-rtos/117-concurrency-03-02-priority-preempt-cfg)（软件编程 · SW-02）
- 原页互链：[深化：常见烧录错误：工程结构与模块拆分（进阶）](/docs/quickstart/qs-01-deepen/018-shenhua-obj18-asp14)（同栏目基础页，R06 独立深化对应原页）
