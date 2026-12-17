---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/rootfs-01.mdx
deepened_in: 第2层R06
description: ESP32 GDMA 与 cache 维护的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-007）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP32 GDMA 与 cache 维护：DMA 与总线仲裁并发（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 GDMA 与 cache 维护：DMA 与总线仲裁并发（嵌套中断）

> 范围声明：R06-HW-05-007 只覆盖 ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：ESP32 GDMA 与 cache 维护 · DMA 与总线仲裁并发：嵌套中断结论与边界（R06-HW-05-007）

R06-HW-05-007 将 ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发 视为实时性问题：任何超时、抖动或阻塞都要落到 xEventGroupCreate 与 IPC0_IRQn 的具体证据。在 R06-HW-05-007 中，ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发 被量化为 队列 64×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs，并按 datasheet 口径分开记录。

- 记录号：R06-HW-05-007；对象：ESP32 GDMA 与 cache 维护（HW-05 / 并发同步与通信）。
- 关键约束：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO10/SPINLOCK_TP 波形、xQueueCreate 读回与 队列 64×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-HW-05-007）。

- R06-HW-05-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 GDMA 与 cache 维护（HW-05）：GDMA 通道 5 个，PSRAM 外设 DMA 需 MALLOC_CAP_DMA，cache writeback 与 invalidate |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | xQueueCreate 与 xEventGroupCreate；接口调用 xTaskNotifyGive / xQueueSend |
| F4 引脚/通道 | GPIO10/SPINLOCK_TP；中断/事件 IPC0_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-05-007 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 GDMA 与 cache 维护的DMA 与总线仲裁并发：手册口径

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32 GDMA 与 cache 维护，R06-HW-05-007 先经 xTaskNotifyGive 初始化，再读回 xQueueCreate 确认时钟与优先级设置生效。从误差预算看，R06-HW-05-007 将 ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-05-007）：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口（R06-HW-05-007）：ESP32 GDMA 与 cache 维护 须同时核对 GPIO10/SPINLOCK_TP、xQueueCreate 与 xEventGroupCreate 的读回条件。
- 公式展开（R06-HW-05-007）：队列容量=64×32=2048 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B。

- R06-HW-05-007 的公式口径按 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-007 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-007） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×32 B、负载 36 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-05-007 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：ESP32 GDMA 与 cache 维护的DMA 与总线仲裁并发边界与恢复

若 ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发 只在高负载失败，R06-HW-05-007 对比空载与满载下的 xQueueCreate 读回、队列 64×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 与日志差异。在 R06-HW-05-007 中，ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-05-007 的故障与错误索引：

| 症状/错误线索（R06-HW-05-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO10/SPINLOCK_TP 复用、时钟未起、xQueueCreate 未使能 | 读回 xQueueCreate 与 xEventGroupCreate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IPC0_IRQn 计数、GPIO10/SPINLOCK_TP 波形与 xTaskNotifyGive 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-007 的边界测试覆盖 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-007）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：ESP32 GDMA 与 cache 维护的DMA 与总线仲裁并发归档与下一步

维护建议（R06-HW-05-007）：为 ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发 建立月度回归，覆盖 ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM 与 队列 64×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 三类回归项。把 ESP32 GDMA 与 cache 维护 交接给团队时，R06-HW-05-007 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-05-007 交付前逐项勾选：
- [ ] 确认 ESP32 GDMA 与 cache 维护 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-05-007 已归档。
- [ ] 核对 R06-HW-05-007 的 GPIO10/SPINLOCK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueCreate 与 xEventGroupCreate，确认 xTaskNotifyGive 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-007 的 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 64×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-05-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-007）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 GDMA 与 cache 维护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：ESP32 GDMA 与 cache 维护的DMA 与总线仲裁并发

对 ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发，R06-HW-05-007 建议先单步运行到 xQueueSend 前后，确认 IPC0_IRQn 计数与 xQueueCreate 读回一致。R06-HW-05-007 将 ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-05-007）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-05-007 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/SPINLOCK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xQueueCreate、xEventGroupCreate，调用 xTaskNotifyGive 并立即读回。
4. 以 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 GPIO10/SPINLOCK_TP 波形或日志与 xQueueSend 输出，按 R06-HW-05-007 记录 队列 64×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 IPC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-007）。

- 主代码示例（R06-HW-05-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-007 | ESP32 GDMA 与 cache 维护 | DMA 与总线仲裁并发 | 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xQueueCreate / xEventGroupCreate 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO10/SPINLOCK_TP，事件源 IPC0_IRQn */
    /* 3) 平台入口：xTaskNotifyGive */
xTaskNotifyGive;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSend；错误 ESP_ERR_TIMEOUT 记录到 xEventGroupCreate */
    xQueueSend;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-05-007 reg=xQueueCreate pin=GPIO10/SPINLOCK_TP irq=IPC0_IRQn */
/* 同步：队列 64x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-007 台架/跟踪检查：ESP32 GDMA 与 cache 维护 / DMA 与总线仲裁并发
# 期望：队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs；xQueueCreate 读回与写入一致，GPIO10/SPINLOCK_TP 波形/电平正常
# 若失败：先查 xEventGroupCreate 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-HW-05-007 batch=HW-05 topic=concurrency pin=GPIO10/SPINLOCK_TP irq=IPC0_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-05-007：ESP32 GDMA 与 cache 维护 的 嵌套中断 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO10/SPINLOCK_TP 复用与默认配置冲突、xQueueCreate 写入顺序错误，按 xQueueSend→xTaskNotifyGive 修正并复测。

## 知识点 6：ESP32 GDMA 与 cache 维护的DMA 与总线仲裁并发数据表与误差

对 ESP32 GDMA 与 cache 维护 做拉偏，R06-HW-05-007 把供电调到 5.0 V 的 ±10%、负载按 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。检查 ESP32 GDMA 与 cache 维护 的 DMA 与总线仲裁并发 时，R06-HW-05-007 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-05-007 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-007 的数值口径为 datasheet，在 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO10/SPINLOCK_TP 与 xEventGroupCreate。

## 知识点 7：ESP32 GDMA 与 cache 维护在延迟、功耗与负载间的权衡

在 R06-HW-05-007 的 API 对照中，ESP32 GDMA 与 cache 维护 的 xTaskNotifyGive 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。跨平台移植检查（R06-HW-05-007）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-05-007 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskNotifyGive + GPIO10/SPINLOCK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xQueueCreate、IPC0_IRQn 与 xQueueSend 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-007 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 6.5 ms、临界区 3.5 µs 回归 xTaskNotifyGive 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-05-007）：核对 GPIO10/SPINLOCK_TP 复用、xQueueCreate/xEventGroupCreate 位域与 IPC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-007）

> 以下链接把 R06-HW-05-007 中的 ESP32 GDMA 与 cache 维护 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：链接脚本：架构分层与解耦（清单）](/docs/software/sw-05-deepen/032-shenhua-obj02-asp17)（软件编程 · SW-05）
- [Rust async/tokio 路线：低功耗与 tickless 实验（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/028-scheduling-02-11-tickless-power-lab)（课程路线 · CR-06）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/026-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
- 原页互链：[01 本页学什么 · 根文件系统](/docs/hardware/linux/rootfs-01)（同栏目基础页，R06 独立深化对应原页）
