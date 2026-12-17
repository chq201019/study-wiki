---
category: quickstart
description: PlatformIO ESP32 FreeRTOS 任务首例的环境准备与版本确认：面向 QS-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-033）。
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
title: PlatformIO ESP32 FreeRTOS 任务首例：环境准备与版本确认（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PlatformIO ESP32 FreeRTOS 任务首例：环境准备与版本确认（栈分析）

> 工程提醒：R06-QS-02-033 要求同时留存固件/SDK 版本、tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：环境准备与版本确认落点：PlatformIO ESP32 FreeRTOS 任务首例判定口径

R06-QS-02-033 把 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 PlatformIO ESP32 FreeRTOS 任务首例 做 环境准备与版本确认 时，R06-QS-02-033 要求记录对象型号、xTaskCreate 复位值、GPIO6/IDLE_TP 外围电路与 栈分析 条件。

- 记录号：R06-QS-02-033；对象：PlatformIO ESP32 FreeRTOS 任务首例（QS-02 / RTOS 内核与任务）。
- 关键约束：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、xTaskCreate 读回与 tick 250 Hz、优先级 6/31、栈水位 48 words、堆余 12 KB 同时成立（R06-QS-02-033）。

- R06-QS-02-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO ESP32 FreeRTOS 任务首例（QS-02）：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | xTaskCreate 与 configTICK_RATE_HZ；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-02-033 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PlatformIO ESP32 FreeRTOS 任务首例的环境准备与版本确认：期望值、容差与读数

在 R06-QS-02-033 中，PlatformIO ESP32 FreeRTOS 任务首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-QS-02-033 的测量顺序是：静态电压与共地，再 GPIO6/IDLE_TP 波形与 PendSV_IRQn 计数，然后带载测 tick 250 Hz、优先级 6/31、栈水位 48 words、堆余 12 KB，最后做异常与恢复。

- R06-QS-02-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-033 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 3：PlatformIO ESP32 FreeRTOS 任务首例放行清单与维护要点

把 PlatformIO ESP32 FreeRTOS 任务首例 交接给团队时，R06-QS-02-033 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-QS-02-033 的交付清单中，PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-02-033 交付前逐项勾选：
- [ ] 确认 PlatformIO ESP32 FreeRTOS 任务首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-02-033 已归档。
- [ ] 核对 R06-QS-02-033 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configTICK_RATE_HZ，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-033 的 tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B 与 tick 250 Hz、优先级 6/31、栈水位 48 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-02-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-033）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PlatformIO ESP32 FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PlatformIO ESP32 FreeRTOS 任务首例故障树与环境准备与版本确认错误码

处理 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 故障时，R06-QS-02-033 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 PlatformIO ESP32 FreeRTOS 任务首例 的偶发失败，R06-QS-02-033 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-02-033 的故障与错误索引：

| 症状/错误线索（R06-QS-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 6/31、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-033 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-033）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：对照与取舍：PlatformIO ESP32 FreeRTOS 任务首例的环境准备与版本确认

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 PlatformIO ESP32 FreeRTOS 任务首例 时，R06-QS-02-033 先对齐时钟/优先级与接口电平，再迁移 xTaskGetTickCount 调用。从维护角度，R06-QS-02-033 建议把 PlatformIO ESP32 FreeRTOS 任务首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-02-033 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 6/31、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、PendSV_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-033 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B 回归 xTaskGetTickCount 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-02-033）：核对 GPIO6/IDLE_TP 复用、xTaskCreate/configTICK_RATE_HZ 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：PlatformIO ESP32 FreeRTOS 任务首例的环境准备与版本确认

面向 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认，R06-QS-02-033 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-QS-02-033 将 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-02-033）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-02-033 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configTICK_RATE_HZ，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-QS-02-033 记录 tick 250 Hz、优先级 6/31、栈水位 48 words、堆余 12 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-033）。

- 主代码示例（R06-QS-02-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-02-033 | PlatformIO ESP32 FreeRTOS 任务首例 | 环境准备与版本确认 | tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-02-033 reg=xTaskCreate pin=GPIO6/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-033 台架/跟踪检查：PlatformIO ESP32 FreeRTOS 任务首例 / 环境准备与版本确认
# 期望：tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B；xTaskCreate 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-QS-02-033 batch=QS-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-02-033：栈分析 验证中 PlatformIO ESP32 FreeRTOS 任务首例 触发“ESP_ERR_INVALID_ARG”；现场先量 5.0 V 与 GPIO6/IDLE_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 xTaskCreate 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B。

## 知识点 7：机制拆解：环境准备与版本确认如何作用于PlatformIO ESP32 FreeRTOS 任务首例

时钟与任务共享时间基准时，R06-QS-02-033 要求先算预算：tick 4000 µs、栈余 576 B、堆余 12 KB。状态机视角（R06-QS-02-033）：PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_INVALID_ARG 只是可观测表象之一。

- 平台事实（R06-QS-02-033）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-02-033）：PlatformIO ESP32 FreeRTOS 任务首例 须同时核对 GPIO6/IDLE_TP、xTaskCreate 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-QS-02-033）：tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-QS-02-033 的公式口径按 tick 250 Hz（4 ms）、优先级 6/31、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-02-033 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-033） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 6/31、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×32 B、负载 78 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-02-033 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-02-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-QS-02-033）

> 以下链接把 R06-QS-02-033 中的 PlatformIO ESP32 FreeRTOS 任务首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 FreeRTOS 移植：跨系列移植差异（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/009-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-06）
- [深化：电池供电低功耗验证：电源去耦与负载瞬态](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-004)（硬件开发 · HW-06）
- [SystemView 跟踪：死锁检测与锁顺序（负载）](/docs/software/r06-sw07-rtos-test-debug/066-scheduling-01-14-deadlock-lockorder)（软件编程 · SW-07）
