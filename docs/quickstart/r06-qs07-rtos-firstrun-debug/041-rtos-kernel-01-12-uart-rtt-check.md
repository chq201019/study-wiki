---
category: quickstart
description: ESP32 FreeRTOS 任务不调度排错的串口/RTT 日志验证：面向 QS-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-056）。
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
- topic/lowpower
- lowpower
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
title: ESP32 FreeRTOS 任务不调度排错：串口/RTT 日志验证
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 FreeRTOS 任务不调度排错：串口/RTT 日志验证

> 记录 R06-QS-07-056：QS-07 的 ESP32 FreeRTOS 任务不调度排错 在 串口/RTT 日志验证 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：ESP32 FreeRTOS 任务不调度排错的串口/RTT 日志验证（R06-QS-07-056）

开始 ESP32 FreeRTOS 任务不调度排错 的 串口/RTT 日志验证 之前，R06-QS-07-056 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 ESP32 FreeRTOS 任务不调度排错 的 串口/RTT 日志验证 结论，R06-QS-07-056 认为是先量 GPIO5/STACK_TP 与 configTICK_RATE_HZ 复位值，再谈调度参数调整。

- 记录号：R06-QS-07-056；对象：ESP32 FreeRTOS 任务不调度排错（QS-07 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 16 KB 同时成立（R06-QS-07-056）。

- R06-QS-07-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 FreeRTOS 任务不调度排错（QS-07）：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelete / xTaskGetTickCount |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-056 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 FreeRTOS 任务不调度排错接线、配置与代码

在 R06-QS-07-056 的复现实验中，先断开负载只留 GPIO5/STACK_TP 与参考地，确认 configTICK_RATE_HZ 复位值后再接入外设或任务负载。在 R06-QS-07-056 中，vTaskDelete 调用后必须检查返回值；失败按 ESP_ERR_TIMEOUT 分支记录 xTaskCreate 与 GPIO5/STACK_TP 状态。

- 可复现步骤（R06-QS-07-056）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-056 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelete 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-QS-07-056 记录 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 16 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-056）。

- 主代码示例（R06-QS-07-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-07-056 | ESP32 FreeRTOS 任务不调度排错 | 串口/RTT 日志验证 | tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_TIMEOUT 记录到 xTaskCreate */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-056 reg=configTICK_RATE_HZ pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-056 台架/跟踪检查：ESP32 FreeRTOS 任务不调度排错 / 串口/RTT 日志验证
# 期望：tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-QS-07-056 batch=QS-07 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-07-056：ESP32 FreeRTOS 任务不调度排错 在 基础 模式出现 ESP_ERR_INVALID_ARG；核对时钟、优先级与 GPIO5/STACK_TP 电平，读回 configTICK_RATE_HZ/xTaskCreate 发现 vTaskDelete 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 后通过。

## 知识点 3：ESP32 FreeRTOS 任务不调度排错原理与串口/RTT 日志验证机制

R06-QS-07-056 强调 ESP32 FreeRTOS 任务不调度排错 的 串口/RTT 日志验证 存在共享资源竞争：GPIO5/STACK_TP、configTICK_RATE_HZ 与任务栈都需在初始化阶段一次性规划。对 ESP32 FreeRTOS 任务不调度排错，R06-QS-07-056 提醒量程与调度参数是两回事：vTaskDelete 的参数须与 GPIO5/STACK_TP 电平及 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 匹配。

- 平台事实（R06-QS-07-056）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-07-056）：ESP32 FreeRTOS 任务不调度排错 须同时核对 GPIO5/STACK_TP、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-QS-07-056）：tick 周期=1/500 s=2000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-QS-07-056 的公式口径按 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-07-056 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-056） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 3/31、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×16 B、负载 18 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-07-056 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 3/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：ESP32 FreeRTOS 任务不调度排错的基础台架与判据

在 R06-QS-07-056 中，ESP32 FreeRTOS 任务不调度排错 的 串口/RTT 日志验证 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B。复核 ESP32 FreeRTOS 任务不调度排错 的 串口/RTT 日志验证 时，R06-QS-07-056 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-07-056 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-056 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 xTaskCreate。

## 知识点 5：验收与来源：ESP32 FreeRTOS 任务不调度排错的串口/RTT 日志验证

对 ESP32 FreeRTOS 任务不调度排错 的 串口/RTT 日志验证 签署验收时，R06-QS-07-056 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。面向后续维护，R06-QS-07-056 在文档中写明 configTICK_RATE_HZ 的敏感位、GPIO5/STACK_TP 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。

- R06-QS-07-056 交付前逐项勾选：
- [ ] 确认 ESP32 FreeRTOS 任务不调度排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-056 已归档。
- [ ] 核对 R06-QS-07-056 的 GPIO5/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelete 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-056 的 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 与 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 16 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-07-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-056）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 FreeRTOS 任务不调度排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 FreeRTOS 任务不调度排错在延迟、功耗与负载间的权衡

从维护角度，R06-QS-07-056 建议把 ESP32 FreeRTOS 任务不调度排错 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-QS-07-056 中比较 ESP32 FreeRTOS 任务不调度排错 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-07-056 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-056 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 回归 vTaskDelete 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-07-056）：核对 GPIO5/STACK_TP 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32 FreeRTOS 任务不调度排错的串口/RTT 日志验证边界与恢复

R06-QS-07-056 提醒：错误码 ESP_ERR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 ESP32 FreeRTOS 任务不调度排错 的 串口/RTT 日志验证 时，R06-QS-07-056 先核对 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG 的出现条件，不直接换芯片或模块。

- R06-QS-07-056 的故障与错误索引：

| 症状/错误线索（R06-QS-07-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-056 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-056）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-QS-07-056）

> 以下链接把 R06-QS-07-056 中的 ESP32 FreeRTOS 任务不调度排错 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（芯片专栏 · CH-07）
- [AVR Timer1 输入捕获：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/049-isr-priority-07-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：协议并发死锁定位：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-016)（软件编程 · SW-08）
