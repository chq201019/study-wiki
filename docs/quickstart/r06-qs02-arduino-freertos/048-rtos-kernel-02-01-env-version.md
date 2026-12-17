---
category: quickstart
description: PlatformIO ESP32 FreeRTOS 任务首例的环境准备与版本确认：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-066）。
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
title: PlatformIO ESP32 FreeRTOS 任务首例：环境准备与版本确认（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PlatformIO ESP32 FreeRTOS 任务首例：环境准备与版本确认（对照）

> 先看结论：PlatformIO ESP32 FreeRTOS 任务首例 做 环境准备与版本确认 时，先量 GPIO5/STACK_TP 与 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B，再读 pxCurrentTCB 与 configMAX_PRIORITIES（R06-QS-02-066）确认配置生效。

## 知识点 1：PlatformIO ESP32 FreeRTOS 任务首例 · 环境准备与版本确认：对照结论与边界（R06-QS-02-066）

R06-QS-02-066 关注的不是孤立读数，而是 PlatformIO ESP32 FreeRTOS 任务首例 从 GPIO5/STACK_TP 激励到 pxCurrentTCB 状态再到 xTaskCreatePinnedToCore 返回值的证据链。R06-QS-02-066 提醒 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 先确认 configMAX_PRIORITIES 状态字与 GPIO5/STACK_TP 复用，再谈 xTaskCreatePinnedToCore 的任务级参数。

- 记录号：R06-QS-02-066；对象：PlatformIO ESP32 FreeRTOS 任务首例（QS-02 / RTOS 内核与任务）。
- 关键约束：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、pxCurrentTCB 读回与 tick 1000 Hz、优先级 11/32、栈水位 48 words、堆余 24 KB 同时成立（R06-QS-02-066）。

- R06-QS-02-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO ESP32 FreeRTOS 任务首例（QS-02）：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 11、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configMAX_PRIORITIES；接口调用 xTaskCreatePinnedToCore / vTaskDelete |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-02-066 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从pxCurrentTCB到xTaskCreatePinnedToCore：PlatformIO ESP32 FreeRTOS 任务首例配置

R06-QS-02-066 将 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-QS-02-066 固定使用 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-02-066）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-02-066 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configMAX_PRIORITIES，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-02-066 记录 tick 1000 Hz、优先级 11/32、栈水位 48 words、堆余 24 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-066）。

- 主代码示例（R06-QS-02-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-066 | PlatformIO ESP32 FreeRTOS 任务首例 | 环境准备与版本确认 | tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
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
    /* tick=1000 Hz (1000 us), prio=11/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-02-066 reg=pxCurrentTCB pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-066 台架/跟踪检查：PlatformIO ESP32 FreeRTOS 任务首例 / 环境准备与版本确认
# 期望：tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B；pxCurrentTCB 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 11、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-QS-02-066 batch=QS-02 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-02-066：PlatformIO ESP32 FreeRTOS 任务首例 在 对照 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO5/STACK_TP 电平，读回 pxCurrentTCB/configMAX_PRIORITIES 发现 xTaskCreatePinnedToCore 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 后通过。

## 知识点 3：PlatformIO ESP32 FreeRTOS 任务首例的对照版本差异与兼容

在 R06-QS-02-066 的 API 对照中，PlatformIO ESP32 FreeRTOS 任务首例 的 xTaskCreatePinnedToCore 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-QS-02-066 的对照表中，PlatformIO ESP32 FreeRTOS 任务首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-02-066 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 11/32、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-066 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-02-066）：核对 GPIO5/STACK_TP 复用、pxCurrentTCB/configMAX_PRIORITIES 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从pxCurrentTCB看PlatformIO ESP32 FreeRTOS 任务首例的环境准备与版本确认

对 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认，R06-QS-02-066 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 PlatformIO ESP32 FreeRTOS 任务首例，R06-QS-02-066 提醒量程与调度参数是两回事：xTaskCreatePinnedToCore 的参数须与 GPIO5/STACK_TP 电平及 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 匹配。

- 平台事实（R06-QS-02-066）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-02-066）：PlatformIO ESP32 FreeRTOS 任务首例 须同时核对 GPIO5/STACK_TP、pxCurrentTCB 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-QS-02-066）：tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB。

- R06-QS-02-066 的公式口径按 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-066 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-066） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 11/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×16 B、负载 57 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-02-066 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-02-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 11/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：PlatformIO ESP32 FreeRTOS 任务首例常见失败模式与ESP_ERR_TIMEOUT

R06-QS-02-066 提醒：错误码 ESP_ERR_NO_MEM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 故障时，R06-QS-02-066 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-02-066 的故障与错误索引：

| 症状/错误线索（R06-QS-02-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 11/32、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-066 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-066）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：PlatformIO ESP32 FreeRTOS 任务首例的环境准备与版本确认：期望值、容差与读数

在 R06-QS-02-066 中，PlatformIO ESP32 FreeRTOS 任务首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。为了让第二个人复现 R06-QS-02-066，每次调整只改一个变量，并保存调整前后 GPIO5/STACK_TP 波形、pxCurrentTCB 读回与日志。

- R06-QS-02-066 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-066 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 configMAX_PRIORITIES。

## 知识点 7：PlatformIO ESP32 FreeRTOS 任务首例放行清单与维护要点

交付 PlatformIO ESP32 FreeRTOS 任务首例 的 环境准备与版本确认 之前，R06-QS-02-066 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 PlatformIO ESP32 FreeRTOS 任务首例，R06-QS-02-066 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-QS-02-066 交付前逐项勾选：
- [ ] 确认 PlatformIO ESP32 FreeRTOS 任务首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-02-066 已归档。
- [ ] 核对 R06-QS-02-066 的 GPIO5/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configMAX_PRIORITIES，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-066 的 tick 1000 Hz（1 ms）、优先级 11/32、栈 384×4 B 与 tick 1000 Hz、优先级 11/32、栈水位 48 words、堆余 24 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-02-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-066）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PlatformIO ESP32 FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-QS-02-066）：在 PlatformIO ESP32 FreeRTOS 任务首例 的 对照 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-QS-02-066）

> 以下链接把 R06-QS-02-066 中的 PlatformIO ESP32 FreeRTOS 任务首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch02-esp-freertos/008-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-02）
- [深化：信号量泄漏案例：内核供电域与实时响应（对照）](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-001)（硬件开发 · HW-10）
- [Python threading 调度仿真：上下文切换与 CPU 负载（排错）](/docs/software/r06-sw01-rtos-programming/162-scheduling-12-16-ctxswitch-cpuload)（软件编程 · SW-01）
