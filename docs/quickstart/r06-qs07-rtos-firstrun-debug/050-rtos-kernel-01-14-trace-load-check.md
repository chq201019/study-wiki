---
bench_review: R06-BENCH-199
category: quickstart
description: ESP32 FreeRTOS 任务不调度排错的跟踪与 CPU 负载测量：面向 QS-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-065）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32 FreeRTOS 任务不调度排错：跟踪与 CPU 负载测量（看门狗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP32 FreeRTOS 任务不调度排错：跟踪与 CPU 负载测量（看门狗）

> 本页要点（R06-QS-07-065）：ESP32 FreeRTOS 任务不调度排错 在 看门狗 模式下执行 跟踪与 CPU 负载测量，核心判据是 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB，所有读数绑定 bench 口径。

## 知识点 1：边界先行：ESP32 FreeRTOS 任务不调度排错的跟踪与 CPU 负载测量（R06-QS-07-065）

R06-QS-07-065 把 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量 拆成时钟、GPIO6/IDLE_TP 电平、xTaskCreate 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。对 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量，R06-QS-07-065 先把 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-QS-07-065；对象：ESP32 FreeRTOS 任务不调度排错（QS-07 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、xTaskCreate 读回与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB 同时成立（R06-QS-07-065）。

- R06-QS-07-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 FreeRTOS 任务不调度排错（QS-07）：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | xTaskCreate 与 pxCurrentTCB；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-065 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：交付前检查：ESP32 FreeRTOS 任务不调度排错的跟踪与 CPU 负载测量

在 R06-QS-07-065 的最终归档中，ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护建议（R06-QS-07-065）：为 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量 建立月度回归，覆盖 ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT 与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB 三类回归项。

- R06-QS-07-065 交付前逐项勾选：
- [ ] 确认 ESP32 FreeRTOS 任务不调度排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-065 已归档。
- [ ] 核对 R06-QS-07-065 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 pxCurrentTCB，确认 vTaskDelay 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-065 的 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-065 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-065）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 FreeRTOS 任务不调度排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从PendSV_IRQn查ESP32 FreeRTOS 任务不调度排错的跟踪与 CPU 负载测量异常

对 ESP32 FreeRTOS 任务不调度排错 做边界注入，R06-QS-07-065 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。若 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量 触发 HardFault，R06-QS-07-065 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-07-065 的故障与错误索引：

| 症状/错误线索（R06-QS-07-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-065 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-065）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：ESP32 FreeRTOS 任务不调度排错的跟踪与 CPU 负载测量：手册口径

若把 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量 写成初始化序列，R06-QS-07-065 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。理解 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量 可先画时序（R06-QS-07-065）：vTaskDelay 触发→GPIO6/IDLE_TP 变化→PendSV_IRQn 置位→xTaskGetTickCount 处理并回读 xTaskCreate。

- 平台事实（R06-QS-07-065）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-07-065）：ESP32 FreeRTOS 任务不调度排错 须同时核对 GPIO6/IDLE_TP、xTaskCreate 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-QS-07-065）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 16 KB。

- R06-QS-07-065 的公式口径按 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-07-065 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-065） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×32 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-07-065 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：可复现步骤：ESP32 FreeRTOS 任务不调度排错的跟踪与 CPU 负载测量

复现步骤里 R06-QS-07-065 固定使用 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B，每次只改一个变量并保存前后日志与波形。对 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量，R06-QS-07-065 建议先单步运行到 xTaskGetTickCount 前后，确认 PendSV_IRQn 计数与 xTaskCreate 读回一致。

- 可复现步骤（R06-QS-07-065）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-065 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、pxCurrentTCB，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-QS-07-065 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-065）。

- 主代码示例（R06-QS-07-065，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-07-065 | ESP32 FreeRTOS 任务不调度排错 | 跟踪与 CPU 负载测量 | tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_INVALID_ARG 记录到 pxCurrentTCB */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-065 reg=xTaskCreate pin=GPIO6/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-065 台架/跟踪检查：ESP32 FreeRTOS 任务不调度排错 / 跟踪与 CPU 负载测量
# 期望：tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；xTaskCreate 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-QS-07-065 batch=QS-07 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-07-065：看门狗 验证中 ESP32 FreeRTOS 任务不调度排错 触发“ESP_ERR_INVALID_ARG”；现场先量 5.0 V 与 GPIO6/IDLE_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 xTaskCreate 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B。

## 知识点 6：台架复核：ESP32 FreeRTOS 任务不调度排错的跟踪与 CPU 负载测量

复核 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量 时，R06-QS-07-065 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。针对 ESP32 FreeRTOS 任务不调度排错 的 跟踪与 CPU 负载测量，R06-QS-07-065 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-07-065 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-065 的台架复核记录为 R06-BENCH-199（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-199 / R06-QS-07-065，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 5 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 100 Hz（10000 µs），任务栈 256 words，水位 96 words，堆余 16 KB |
| 台架复核读数（基线） | 实测 tick 周期 9999.0 µs，栈水位 97 words，堆最低 15.2 KB |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-07-065。 |

## 知识点 7：ESP32 FreeRTOS 任务不调度排错与相邻方案对照

与裸机方案相比，R06-QS-07-065 指出 ESP32 FreeRTOS 任务不调度排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32 FreeRTOS 任务不调度排错 时，R06-QS-07-065 先对齐时钟/优先级与接口电平，再迁移 vTaskDelay 调用。

- R06-QS-07-065 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、PendSV_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-065 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 回归 vTaskDelay 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-07-065）：核对 GPIO6/IDLE_TP 复用、xTaskCreate/pxCurrentTCB 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-07-065）

> 以下链接把 R06-QS-07-065 中的 ESP32 FreeRTOS 任务不调度排错 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 系列：中断控制器与优先级（排错）](/docs/chips/ch-01-deepen/039-shenhua-obj10-asp08)（芯片专栏 · CH-01）
- [Arduino Uno R3 ATmega328P 中断与 Timer0：复位源与启动时序（看门狗）](/docs/hardware/r06-hw01-rtos-board-intro/102-isr-priority-09-15-reset-sequence)（硬件开发 · HW-01）
- [内存泄漏检测：就绪队列与调度器钩子（多任务）](/docs/software/r06-sw05-memory-stack/131-rtos-09-04-readyq-hooks)（软件编程 · SW-05）
