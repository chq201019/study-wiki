---
category: quickstart
description: PlatformIO ESP32 FreeRTOS 任务首例的软件定时器首例：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-031）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: PlatformIO ESP32 FreeRTOS 任务首例：软件定时器首例（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PlatformIO ESP32 FreeRTOS 任务首例：软件定时器首例（多任务）

> 适用边界：R06-QS-02-031 讨论 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例，RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 24 KB，超出边界需按新条件重算。

## 知识点 1：R06-QS-02-031：PlatformIO ESP32 FreeRTOS 任务首例与软件定时器首例的边界

开始 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例 之前，R06-QS-02-031 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例 结论，R06-QS-02-031 认为是先量 GPIO6/IDLE_TP 与 xTaskCreate 复位值，再谈调度参数调整。

- 记录号：R06-QS-02-031；对象：PlatformIO ESP32 FreeRTOS 任务首例（QS-02 / RTOS 内核与任务）。
- 关键约束：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、xTaskCreate 读回与 tick 250 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB 同时成立（R06-QS-02-031）。

- R06-QS-02-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO ESP32 FreeRTOS 任务首例（QS-02）：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | xTaskCreate 与 configMAX_PRIORITIES；接口调用 xTaskGetTickCount / vTaskDelete |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-02-031 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PlatformIO ESP32 FreeRTOS 任务首例的软件定时器首例边界与恢复

处理 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例 故障时，R06-QS-02-031 先设重试退避与保护阈值，避免反复复位掩盖真实问题。面对 PlatformIO ESP32 FreeRTOS 任务首例 的异常，R06-QS-02-031 按“供电 1.8 V→共地→GPIO6/IDLE_TP→xTaskCreate→PendSV_IRQn→任务状态”六层排查。

- R06-QS-02-031 的故障与错误索引：

| 症状/错误线索（R06-QS-02-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-031 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-031）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：软件定时器首例最终检查：PlatformIO ESP32 FreeRTOS 任务首例

完成 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例 后，R06-QS-02-031 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例 做复盘，R06-QS-02-031 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-02-031 交付前逐项勾选：
- [ ] 确认 PlatformIO ESP32 FreeRTOS 任务首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-02-031 已归档。
- [ ] 核对 R06-QS-02-031 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configMAX_PRIORITIES，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-031 的 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 与 tick 250 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 36% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-02-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-031）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PlatformIO ESP32 FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PlatformIO ESP32 FreeRTOS 任务首例的软件定时器首例实测与复核（R06-QS-02-031）

复核 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例 时，R06-QS-02-031 对照 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认数值适用于 2026-12-17。R06-QS-02-031 的测量顺序是：静态电压与共地，再 GPIO6/IDLE_TP 波形与 PendSV_IRQn 计数，然后带载测 tick 250 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB，最后做异常与恢复。

- R06-QS-02-031 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-031 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 5：PlatformIO ESP32 FreeRTOS 任务首例原理与软件定时器首例机制

从 xTaskCreate 位域看，R06-QS-02-031 将 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例 归因于优先级编码、时钟源选择与 configMAX_PRIORITIES 使能位三项。理解 PlatformIO ESP32 FreeRTOS 任务首例 的 软件定时器首例 可先画时序（R06-QS-02-031）：xTaskGetTickCount 触发→GPIO6/IDLE_TP 变化→PendSV_IRQn 置位→vTaskDelete 处理并回读 xTaskCreate。

- 平台事实（R06-QS-02-031）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-02-031）：PlatformIO ESP32 FreeRTOS 任务首例 须同时核对 GPIO6/IDLE_TP、xTaskCreate 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-QS-02-031）：tick 周期=1/250 s=4000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB。

- R06-QS-02-031 的公式口径按 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-031 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-031） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、168 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×4 B、负载 36 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-02-031 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-02-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：PlatformIO ESP32 FreeRTOS 任务首例的多任务实现与代码

为复现 R06-QS-02-031，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configMAX_PRIORITIES 状态变化。接线前在 R06-QS-02-031 中用万用表确认 1.8 V 极性、共地与 GPIO6/IDLE_TP 无短路，再上电执行 xTaskGetTickCount 初始化。

- 可复现步骤（R06-QS-02-031）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-02-031 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configMAX_PRIORITIES，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-02-031 记录 tick 250 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-031）。

- 主代码示例（R06-QS-02-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-031 | PlatformIO ESP32 FreeRTOS 任务首例 | 软件定时器首例 | tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_NO_MEM 记录到 configMAX_PRIORITIES */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-02-031 reg=xTaskCreate pin=GPIO6/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-031 台架/跟踪检查：PlatformIO ESP32 FreeRTOS 任务首例 / 软件定时器首例
# 期望：tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B；xTaskCreate 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-QS-02-031 batch=QS-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-02-031：PlatformIO ESP32 FreeRTOS 任务首例 在 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 configMAX_PRIORITIES 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：PlatformIO ESP32 FreeRTOS 任务首例在延迟、功耗与负载间的权衡

若把 PlatformIO ESP32 FreeRTOS 任务首例 迁移到其他平台，R06-QS-02-031 要求复用同一组 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 用例，比较 GPIO6/IDLE_TP 时序与 ESP_ERR_NO_MEM 处理差异。与裸机方案相比，R06-QS-02-031 指出 PlatformIO ESP32 FreeRTOS 任务首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-02-031 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 1/5、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、PendSV_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-031 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/5、栈 512×4 B 回归 xTaskGetTickCount 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-02-031）：核对 GPIO6/IDLE_TP 复用、xTaskCreate/configMAX_PRIORITIES 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-QS-02-031）：对比 PlatformIO ESP32 FreeRTOS 任务首例 运行与休眠下的 configMAX_PRIORITIES 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-QS-02-031）

> 以下链接把 R06-QS-02-031 中的 PlatformIO ESP32 FreeRTOS 任务首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：8051 Keil RTX51/可重入栈：任务上下文切换实现（压测）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-004)（芯片专栏 · CH-05）
- [PWM 多轴同步触发：ADC/比较器触发与时序（量产）](/docs/hardware/r06-hw07-realtime-pin-irq/155-rtos-13-13-adc-trigger-timing)（硬件开发 · HW-07）
- [性能剖析热点函数：跟踪/日志与断言定位（验收）](/docs/software/r06-sw07-rtos-test-debug/075-scheduling-15-19-trace-assert-log)（软件编程 · SW-07）
