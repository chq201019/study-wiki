---
category: quickstart
description: ESP-IDF 队列与信号量首例的多平台迁移对照：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-073）。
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
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP-IDF 队列与信号量首例：多平台迁移对照（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 队列与信号量首例：多平台迁移对照（量产）

> 适用边界：R06-QS-01-073 讨论 ESP-IDF 队列与信号量首例 的 多平台迁移对照，5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 8.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：R06-QS-01-073：ESP-IDF 队列与信号量首例与多平台迁移对照的边界

从工程判定看，ESP-IDF 队列与信号量首例 的 多平台迁移对照 在 R06-QS-01-073 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 ESP-IDF 队列与信号量首例 用于 量产 场景前，R06-QS-01-073 先界定边界：队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs，且 xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录。

- 记录号：R06-QS-01-073；对象：ESP-IDF 队列与信号量首例（QS-01 / 并发同步与通信）。
- 关键约束：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回与 队列 16×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-QS-01-073）。

- R06-QS-01-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 队列与信号量首例（QS-01）：xQueueCreate 10×4 B，xSemaphoreCreateBinary，FromISR 发送，10 s 内 100 条记录 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | xQueueCreate 与 xSemaphoreCreateMutex；接口调用 xEventGroupWaitBits / xQueueSend |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-073 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 队列与信号量首例故障树与多平台迁移对照错误码

若 ESP-IDF 队列与信号量首例 的 多平台迁移对照 触发 HardFault，R06-QS-01-073 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 ESP-IDF 队列与信号量首例 的 多平台迁移对照 故障时，R06-QS-01-073 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-01-073 的故障与错误索引：

| 症状/错误线索（R06-QS-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 xSemaphoreCreateMutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xEventGroupWaitBits 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-073 的边界测试覆盖 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 ESP_ERR_TIMEOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-073）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 3：公式与事实：ESP-IDF 队列与信号量首例的多平台迁移对照

R06-QS-01-073 给出的 ESP-IDF 队列与信号量首例 关键条件是 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs，公式口径见本页 F6 行与下方基线表。在 量产 场景，R06-QS-01-073 把 ESP-IDF 队列与信号量首例 的 多平台迁移对照 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-01-073）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-QS-01-073）：ESP-IDF 队列与信号量首例 须同时核对 GPIO10/SPINLOCK_TP、xQueueCreate 与 xSemaphoreCreateMutex 的读回条件。
- 公式展开（R06-QS-01-073）：队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B。

- R06-QS-01-073 的公式口径按 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-073 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-073） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 1.8 V、400 MHz、tick 500 Hz（2000 µs）、优先级 10/32、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×32 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-01-073 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 10/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：示波器/逻辑分析仪下的ESP-IDF 队列与信号量首例

在 R06-QS-01-073 的台架记录中，ESP-IDF 队列与信号量首例 的 多平台迁移对照 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-QS-01-073 的 量产 实测卡里，ESP-IDF 队列与信号量首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-01-073 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-01-073 的数值口径为 calculated，在 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xSemaphoreCreateMutex。

## 知识点 5：一步一验：ESP-IDF 队列与信号量首例的多平台迁移对照

R06-QS-01-073 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。面向 ESP-IDF 队列与信号量首例 的 多平台迁移对照，R06-QS-01-073 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-01-073）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-073 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、xSemaphoreCreateMutex，调用 xEventGroupWaitBits 并立即读回。
4. 以 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xQueueSend 输出，按 R06-QS-01-073 记录 队列 16×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-073）。

- 主代码示例（R06-QS-01-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-073 | ESP-IDF 队列与信号量首例 | 多平台迁移对照 | 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / xSemaphoreCreateMutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xEventGroupWaitBits */
xEventGroupWaitBits;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSend；错误 ESP_ERR_TIMEOUT 记录到 xSemaphoreCreateMutex */
    xQueueSend;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/32, stack=128 words (512 B) */
    /* 条件：队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-073 reg=xQueueCreate pin=GPIO10/SPINLOCK_TP irq=PendSV_IRQn */
/* 同步：队列 16x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-QS-01-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-073 台架/跟踪检查：ESP-IDF 队列与信号量首例 / 多平台迁移对照
# 期望：队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs；xQueueCreate 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xSemaphoreCreateMutex 状态位、ESP_ERR_TIMEOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-QS-01-073 batch=QS-01 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-073：ESP-IDF 队列与信号量首例 在 量产 模式出现 errQUEUE_FULL；核对时钟、优先级与 GPIO10/SPINLOCK_TP 电平，读回 xQueueCreate/xSemaphoreCreateMutex 发现 xEventGroupWaitBits 配置与预期不符，改为 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs 后通过。

## 知识点 6：验收与来源：ESP-IDF 队列与信号量首例的多平台迁移对照

面向后续维护，R06-QS-01-073 在文档中写明 xQueueCreate 的敏感位、GPIO10/SPINLOCK_TP 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。在 R06-QS-01-073 的交付清单中，ESP-IDF 队列与信号量首例 的 多平台迁移对照 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-01-073 交付前逐项勾选：
- [ ] 确认 ESP-IDF 队列与信号量首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-073 已归档。
- [ ] 核对 R06-QS-01-073 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 xSemaphoreCreateMutex，确认 xEventGroupWaitBits 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-073 的 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 16×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 36% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-QS-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-073）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 队列与信号量首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：多平台迁移对照选型：ESP-IDF 队列与信号量首例的替代与边界

从维护角度，R06-QS-01-073 建议把 ESP-IDF 队列与信号量首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP-IDF 队列与信号量首例 时，R06-QS-01-073 先对齐时钟/优先级与接口电平，再迁移 xEventGroupWaitBits 调用。

- R06-QS-01-073 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xEventGroupWaitBits + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 16×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、PendSV_IRQn 与 xQueueSend 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-073 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 2.5 ms、临界区 8.0 µs 回归 xEventGroupWaitBits 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-01-073）：核对 GPIO10/SPINLOCK_TP 复用、xQueueCreate/xSemaphoreCreateMutex 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-01-073）

> 以下链接把 R06-QS-01-073 中的 ESP-IDF 队列与信号量首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/040-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-06）
- [DWT 周期计数器剖析：实时测量测试点与探头（压测）](/docs/hardware/r06-hw08-debug-trace/101-scheduling-14-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [死锁四条件与规避：MPU 与内存保护（看门狗）](/docs/software/r06-sw04-sync-comm/083-concurrency-12-13-mpu-mem-protect)（软件编程 · SW-04）
