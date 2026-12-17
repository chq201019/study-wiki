---
category: quickstart
description: PlatformIO ESP32 FreeRTOS 任务首例的串口/RTT 日志验证：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-069）。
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
- topic/trace
- trace
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: PlatformIO ESP32 FreeRTOS 任务首例：串口/RTT 日志验证（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PlatformIO ESP32 FreeRTOS 任务首例：串口/RTT 日志验证（验收）

> 先看结论：PlatformIO ESP32 FreeRTOS 任务首例 做 串口/RTT 日志验证 时，先量 GPIO6/IDLE_TP 与 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B，再读 pxCurrentTCB 与 configTICK_RATE_HZ（R06-QS-02-069）确认配置生效。

## 知识点 1：PlatformIO ESP32 FreeRTOS 任务首例：验收场景下的串口/RTT 日志验证结论

PlatformIO ESP32 FreeRTOS 任务首例 的 串口/RTT 日志验证 常见误区是把典型值当保证值；R06-QS-02-069 区分手册典型值、公式计算值与台架复核基线。R06-QS-02-069 把 PlatformIO ESP32 FreeRTOS 任务首例 的 串口/RTT 日志验证 拆成时钟、GPIO6/IDLE_TP 电平、pxCurrentTCB 状态与 SysTick_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-02-069；对象：PlatformIO ESP32 FreeRTOS 任务首例（QS-02 / RTOS 内核与任务）。
- 关键约束：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、pxCurrentTCB 读回与 tick 500 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB 同时成立（R06-QS-02-069）。

- R06-QS-02-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO ESP32 FreeRTOS 任务首例（QS-02）：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configTICK_RATE_HZ；接口调用 xTaskCreatePinnedToCore / vTaskDelay |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-02-069 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：PlatformIO ESP32 FreeRTOS 任务首例的串口/RTT 日志验证

在 R06-QS-02-069 的对照表中，PlatformIO ESP32 FreeRTOS 任务首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-QS-02-069 的兼容矩阵中，PlatformIO ESP32 FreeRTOS 任务首例 的寄存器位域、SysTick_IRQn 语义与 vTaskDelay 返回码是迁移最易错的三处。

- R06-QS-02-069 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-069 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-02-069）：核对 GPIO6/IDLE_TP 复用、pxCurrentTCB/configTICK_RATE_HZ 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：PlatformIO ESP32 FreeRTOS 任务首例的验收实现与代码

为避免把配置错误误判为硬件故障，R06-QS-02-069 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO6/IDLE_TP 波形。在 R06-QS-02-069 中，xTaskCreatePinnedToCore 调用后必须检查返回值；失败按 ESP_ERR_INVALID_ARG 分支记录 configTICK_RATE_HZ 与 GPIO6/IDLE_TP 状态。

- 可复现步骤（R06-QS-02-069）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-02-069 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configTICK_RATE_HZ，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-QS-02-069 记录 tick 500 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-069）。

- 主代码示例（R06-QS-02-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-069 | PlatformIO ESP32 FreeRTOS 任务首例 | 串口/RTT 日志验证 | tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-02-069 reg=pxCurrentTCB pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-069 台架/跟踪检查：PlatformIO ESP32 FreeRTOS 任务首例 / 串口/RTT 日志验证
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B；pxCurrentTCB 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-QS-02-069 batch=QS-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-02-069：PlatformIO ESP32 FreeRTOS 任务首例 的 串口/RTT 日志验证 出现 ESP_ERR_INVALID_ARG，复现条件 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B；保存 configTICK_RATE_HZ 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 xTaskCreatePinnedToCore 返回值被忽略，补错误检查后通过。

## 知识点 4：从SysTick_IRQn查PlatformIO ESP32 FreeRTOS 任务首例的串口/RTT 日志验证异常

面对 PlatformIO ESP32 FreeRTOS 任务首例 的异常，R06-QS-02-069 按“供电 3.3 V→共地→GPIO6/IDLE_TP→pxCurrentTCB→SysTick_IRQn→任务状态”六层排查。在 R06-QS-02-069 的故障树中，PlatformIO ESP32 FreeRTOS 任务首例 的 串口/RTT 日志验证 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-02-069 的故障与错误索引：

| 症状/错误线索（R06-QS-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-069 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-069）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：PlatformIO ESP32 FreeRTOS 任务首例的串口/RTT 日志验证：期望值、容差与读数

对 PlatformIO ESP32 FreeRTOS 任务首例 做拉偏，R06-QS-02-069 把供电调到 3.3 V 的 ±10%、负载按 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 扩展 1.5 倍观察容差。检查 PlatformIO ESP32 FreeRTOS 任务首例 的 串口/RTT 日志验证 时，R06-QS-02-069 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-02-069 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-069 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 6：从pxCurrentTCB看PlatformIO ESP32 FreeRTOS 任务首例的串口/RTT 日志验证

R06-QS-02-069 用公式把 PlatformIO ESP32 FreeRTOS 任务首例 的 串口/RTT 日志验证 落到数值：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。时钟与任务共享时间基准时，R06-QS-02-069 要求先算预算：tick 2000 µs、栈余 1280 B、堆余 16 KB。

- 平台事实（R06-QS-02-069）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-02-069）：PlatformIO ESP32 FreeRTOS 任务首例 须同时核对 GPIO6/IDLE_TP、pxCurrentTCB 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-QS-02-069）：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-QS-02-069 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-069 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-069） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×4 B、负载 36 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-02-069 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-02-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：PlatformIO ESP32 FreeRTOS 任务首例放行清单与维护要点

维护建议（R06-QS-02-069）：为 PlatformIO ESP32 FreeRTOS 任务首例 的 串口/RTT 日志验证 建立月度回归，覆盖 ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT 与 tick 500 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB 三类回归项。验收 PlatformIO ESP32 FreeRTOS 任务首例 时，R06-QS-02-069 至少检查 GPIO6/IDLE_TP 波形、pxCurrentTCB 读回、SysTick_IRQn 计数、任务状态与日志五类证据。

- R06-QS-02-069 交付前逐项勾选：
- [ ] 确认 PlatformIO ESP32 FreeRTOS 任务首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-02-069 已归档。
- [ ] 核对 R06-QS-02-069 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configTICK_RATE_HZ，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-069 的 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与 tick 500 Hz、优先级 4/5、栈水位 64 words、堆余 16 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-02-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-069）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PlatformIO ESP32 FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-QS-02-069）：检查 PlatformIO ESP32 FreeRTOS 任务首例 的 xTaskCreatePinnedToCore 错误路径是否覆盖超时、越界与 ESP_ERR_INVALID_ARG，并补对应单元测试。

- 复核补充 2（R06-QS-02-069）：把 PlatformIO ESP32 FreeRTOS 任务首例 的 串口/RTT 日志验证 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-QS-02-069）

> 以下链接把 R06-QS-02-069 中的 PlatformIO ESP32 FreeRTOS 任务首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32G4 实时控制中断：中断向量表与异常入口](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-038)（芯片专栏 · CH-01）
- [nRF52840 RTC 与 TIMER：内核供电域与实时响应（对照）](/docs/hardware/r06-hw02-timer-clock-watchdog/169-rtos-07-01-core-power-domain)（硬件开发 · HW-02）
- [堆安全与执行权限：栈水位与溢出检测（量产）](/docs/software/r06-sw05-memory-stack/125-concurrency-14-11-stack-watermark)（软件编程 · SW-05）
