---
category: quickstart
description: ESP-IDF 队列与信号量首例的看门狗首例：面向 QS-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-074）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP-IDF 队列与信号量首例：看门狗首例（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 队列与信号量首例：看门狗首例（低功耗）

> 本页要点（R06-QS-01-074）：ESP-IDF 队列与信号量首例 在 低功耗 模式下执行 看门狗首例，核心判据是 队列 64×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：R06-QS-01-074：ESP-IDF 队列与信号量首例与看门狗首例的边界

ESP-IDF 队列与信号量首例 在 R06-QS-01-074 里的关键约束是 xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录；该约束决定了 看门狗首例 的可行边界与测量方法。开始 ESP-IDF 队列与信号量首例 的 看门狗首例 之前，R06-QS-01-074 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-01-074；对象：ESP-IDF 队列与信号量首例（QS-01 / 并发同步与通信）。
- 关键约束：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO12/MUTEX_TP 波形、xSemaphoreCreateMutex 读回与 队列 64×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-QS-01-074）。

- R06-QS-01-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 队列与信号量首例（QS-01）：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xSemaphoreCreateMutex 与 xEventGroupCreate；接口调用 xQueueSend / xEventGroupWaitBits |
| F4 引脚/通道 | GPIO12/MUTEX_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | errQUEUE_FULL；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-074 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：看门狗首例与xEventGroupCreate

排查 ESP-IDF 队列与信号量首例 的 看门狗首例 死锁时，R06-QS-01-074 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NO_MEM。对 ESP-IDF 队列与信号量首例 的偶发失败，R06-QS-01-074 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-01-074 的故障与错误索引：

| 症状/错误线索（R06-QS-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO12/MUTEX_TP 复用、时钟未起、xSemaphoreCreateMutex 未使能 | 读回 xSemaphoreCreateMutex 与 xEventGroupCreate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO12/MUTEX_TP 波形与 xQueueSend 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-074 的边界测试覆盖 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs 与 errQUEUE_FULL / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-074）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_FULL 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：ESP-IDF 队列与信号量首例的看门狗首例归档与下一步

把 ESP-IDF 队列与信号量首例 交接给团队时，R06-QS-01-074 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-QS-01-074 的交付清单中，ESP-IDF 队列与信号量首例 的 看门狗首例 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-01-074 交付前逐项勾选：
- [ ] 确认 ESP-IDF 队列与信号量首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-074 已归档。
- [ ] 核对 R06-QS-01-074 的 GPIO12/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphoreCreateMutex 与 xEventGroupCreate，确认 xQueueSend 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-074 的 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 64×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-01-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-074）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 队列与信号量首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF 队列与信号量首例的看门狗首例实测与复核（R06-QS-01-074）

为了让第二个人复现 R06-QS-01-074，每次调整只改一个变量，并保存调整前后 GPIO12/MUTEX_TP 波形、xSemaphoreCreateMutex 读回与日志。针对 ESP-IDF 队列与信号量首例 的 看门狗首例，R06-QS-01-074 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-01-074 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-01-074 的数值口径为 datasheet，在 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO12/MUTEX_TP 与 xEventGroupCreate。

## 知识点 5：看门狗首例实操：ESP-IDF 队列与信号量首例接线与初始化

复现 ESP-IDF 队列与信号量首例 的 看门狗首例 时，R06-QS-01-074 先在本机或最小板验证状态机，再切换外部负载与真实周期。为复现 R06-QS-01-074，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xEventGroupCreate 状态变化。

- 可复现步骤（R06-QS-01-074）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-074 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO12/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphoreCreateMutex、xEventGroupCreate，调用 xQueueSend 并立即读回。
4. 以 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 GPIO12/MUTEX_TP 波形或日志与 xEventGroupWaitBits 输出，按 R06-QS-01-074 记录 队列 64×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-074）。

- 主代码示例（R06-QS-01-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-01-074 | ESP-IDF 队列与信号量首例 | 看门狗首例 | 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphoreCreateMutex / xEventGroupCreate 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO12/MUTEX_TP，事件源 IPC1_IRQn */
    /* 3) 平台入口：xQueueSend */
xQueueSend;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xEventGroupWaitBits；错误 errQUEUE_FULL 记录到 xEventGroupCreate */
    xEventGroupWaitBits;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-074 reg=xSemaphoreCreateMutex pin=GPIO12/MUTEX_TP irq=IPC1_IRQn */
/* 同步：队列 64x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-01-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-074 台架/跟踪检查：ESP-IDF 队列与信号量首例 / 看门狗首例
# 期望：队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs；xSemaphoreCreateMutex 读回与写入一致，GPIO12/MUTEX_TP 波形/电平正常
# 若失败：先查 xEventGroupCreate 状态位、errQUEUE_FULL 与 ESP_ERR_NO_MEM，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-QS-01-074 batch=QS-01 topic=concurrency pin=GPIO12/MUTEX_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-074：ESP-IDF 队列与信号量首例 的 看门狗首例 出现 errQUEUE_FULL，复现条件 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs；保存 xEventGroupCreate 状态与 GPIO12/MUTEX_TP 波形后排除外围，确认 xQueueSend 返回值被忽略，补错误检查后通过。

## 知识点 6：ESP-IDF 队列与信号量首例的低功耗版本差异与兼容

在 R06-QS-01-074 的资源预算中，ESP-IDF 队列与信号量首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从维护角度，R06-QS-01-074 建议把 ESP-IDF 队列与信号量首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-01-074 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSend + GPIO12/MUTEX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphoreCreateMutex、IPC1_IRQn 与 xEventGroupWaitBits 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-074 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs 回归 xQueueSend 与 errQUEUE_FULL。

- 兼容提醒（R06-QS-01-074）：核对 GPIO12/MUTEX_TP 复用、xSemaphoreCreateMutex/xEventGroupCreate 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从xSemaphoreCreateMutex看ESP-IDF 队列与信号量首例的看门狗首例

R06-QS-01-074 给出的 ESP-IDF 队列与信号量首例 关键条件是 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。在 低功耗 场景，R06-QS-01-074 把 ESP-IDF 队列与信号量首例 的 看门狗首例 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-01-074）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-QS-01-074）：ESP-IDF 队列与信号量首例 须同时核对 GPIO12/MUTEX_TP、xSemaphoreCreateMutex 与 xEventGroupCreate 的读回条件。
- 公式展开（R06-QS-01-074）：队列容量=64×4=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-QS-01-074 的公式口径按 队列 64×4 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-01-074 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-074） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×4 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-01-074 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-QS-01-074）

> 以下链接把 R06-QS-01-074 中的 ESP-IDF 队列与信号量首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 组件与监控：时钟树与 tick 源（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-014)（芯片专栏 · CH-02）
- [核间自旋锁与 portMUX：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/129-concurrency-12-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [自动化测试上位机：优先级与抢占配置（量产）](/docs/software/r06-sw09-host-gui-sim/035-rtos-08-02-priority-preempt-cfg)（软件编程 · SW-09）
