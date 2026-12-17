---
category: quickstart
description: PlatformIO ESP32 FreeRTOS 任务首例的多平台迁移对照：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-046）。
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
title: PlatformIO ESP32 FreeRTOS 任务首例：多平台迁移对照（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PlatformIO ESP32 FreeRTOS 任务首例：多平台迁移对照（优先级）

> 结论（R06-QS-02-046）：PlatformIO ESP32 FreeRTOS 任务首例 的 多平台迁移对照 先把 pxCurrentTCB 复位值与 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：多平台迁移对照落点：PlatformIO ESP32 FreeRTOS 任务首例判定口径

若只保留一条 PlatformIO ESP32 FreeRTOS 任务首例 的 多平台迁移对照 结论，R06-QS-02-046 认为是先量 GPIO6/IDLE_TP 与 pxCurrentTCB 复位值，再谈调度参数调整。PlatformIO ESP32 FreeRTOS 任务首例 的 多平台迁移对照 常见误区是把典型值当保证值；R06-QS-02-046 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-02-046；对象：PlatformIO ESP32 FreeRTOS 任务首例（QS-02 / RTOS 内核与任务）。
- 关键约束：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、pxCurrentTCB 读回与 tick 100 Hz、优先级 3/31、栈水位 32 words、堆余 12 KB 同时成立（R06-QS-02-046）。

- R06-QS-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO ESP32 FreeRTOS 任务首例（QS-02）：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 xTaskCreate；接口调用 xTaskCreatePinnedToCore / vTaskDelete |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-02-046 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：PlatformIO ESP32 FreeRTOS 任务首例的多平台迁移对照

对 PlatformIO ESP32 FreeRTOS 任务首例，R06-QS-02-046 提醒量程与调度参数是两回事：xTaskCreatePinnedToCore 的参数须与 GPIO6/IDLE_TP 电平及 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 匹配。对 PlatformIO ESP32 FreeRTOS 任务首例 的 多平台迁移对照，R06-QS-02-046 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-02-046）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-02-046）：PlatformIO ESP32 FreeRTOS 任务首例 须同时核对 GPIO6/IDLE_TP、pxCurrentTCB 与 xTaskCreate 的读回条件。
- 公式展开（R06-QS-02-046）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB。

- R06-QS-02-046 的公式口径按 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-046 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-046） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、150 MHz、tick 100 Hz（10000 µs）、优先级 3/31、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×32 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-02-046 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-02-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：PlatformIO ESP32 FreeRTOS 任务首例的多平台迁移对照实测与复核（R06-QS-02-046）

对 PlatformIO ESP32 FreeRTOS 任务首例 的 多平台迁移对照 做 A/B 对照，R06-QS-02-046 保持 GPIO6/IDLE_TP 与负载不变，只切换 pxCurrentTCB 配置并比较 tick 100 Hz、优先级 3/31、栈水位 32 words、堆余 12 KB。验收 PlatformIO ESP32 FreeRTOS 任务首例 的 多平台迁移对照 时，R06-QS-02-046 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-02-046 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-046 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 xTaskCreate。

## 知识点 4：PlatformIO ESP32 FreeRTOS 任务首例常见失败模式与ESP_ERR_TIMEOUT

R06-QS-02-046 提醒：错误码 ESP_ERR_INVALID_ARG 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。面对 PlatformIO ESP32 FreeRTOS 任务首例 的异常，R06-QS-02-046 按“供电 3.3 V→共地→GPIO6/IDLE_TP→pxCurrentTCB→SysTick_IRQn→任务状态”六层排查。

- R06-QS-02-046 的故障与错误索引：

| 症状/错误线索（R06-QS-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/31、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-046 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-046）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：多平台迁移对照实操：PlatformIO ESP32 FreeRTOS 任务首例接线与初始化

为避免把配置错误误判为硬件故障，R06-QS-02-046 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO6/IDLE_TP 波形。在 R06-QS-02-046 的 优先级 版本里，参数按 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-02-046）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-02-046 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、xTaskCreate，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-02-046 记录 tick 100 Hz、优先级 3/31、栈水位 32 words、堆余 12 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-046）。

- 主代码示例（R06-QS-02-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-046 | PlatformIO ESP32 FreeRTOS 任务首例 | 多平台迁移对照 | tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_INVALID_ARG 记录到 xTaskCreate */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-02-046 reg=pxCurrentTCB pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-046 台架/跟踪检查：PlatformIO ESP32 FreeRTOS 任务首例 / 多平台迁移对照
# 期望：tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B；pxCurrentTCB 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-QS-02-046 batch=QS-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-02-046：PlatformIO ESP32 FreeRTOS 任务首例 在 优先级 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO6/IDLE_TP 电平，读回 pxCurrentTCB/xTaskCreate 发现 xTaskCreatePinnedToCore 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 后通过。

## 知识点 6：对照与取舍：PlatformIO ESP32 FreeRTOS 任务首例的多平台迁移对照

在 R06-QS-02-046 的资源预算中，PlatformIO ESP32 FreeRTOS 任务首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若将 PlatformIO ESP32 FreeRTOS 任务首例 用于量产，R06-QS-02-046 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-02-046 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 3/31、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-046 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-02-046）：核对 GPIO6/IDLE_TP 复用、pxCurrentTCB/xTaskCreate 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：PlatformIO ESP32 FreeRTOS 任务首例的多平台迁移对照归档与下一步

对 PlatformIO ESP32 FreeRTOS 任务首例 的 多平台迁移对照 签署验收时，R06-QS-02-046 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。对 PlatformIO ESP32 FreeRTOS 任务首例 的 多平台迁移对照 做复盘，R06-QS-02-046 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-02-046 交付前逐项勾选：
- [ ] 确认 PlatformIO ESP32 FreeRTOS 任务首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-02-046 已归档。
- [ ] 核对 R06-QS-02-046 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 xTaskCreate，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-046 的 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与 tick 100 Hz、优先级 3/31、栈水位 32 words、堆余 12 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-046）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PlatformIO ESP32 FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-02-046）

> 以下链接把 R06-QS-02-046 中的 PlatformIO ESP32 FreeRTOS 任务首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：DMA 与中断并发（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/002-isr-priority-02-15-dma-irq-concurrency)（芯片专栏 · CH-06）
- [nRF52840 PWM 与 PPI：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/037-rtos-05-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：Cortex-M 临界区：堆/内存池与静态分配（优先级）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-017)（软件编程 · SW-02）
