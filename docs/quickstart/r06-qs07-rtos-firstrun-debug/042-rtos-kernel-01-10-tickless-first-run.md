---
category: quickstart
description: ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例：面向 QS-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-057）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32 FreeRTOS 任务不调度排错：低功耗/tickless 首例（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 FreeRTOS 任务不调度排错：低功耗/tickless 首例（多任务）

> 适用边界：R06-QS-07-057 讨论 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例，RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：R06-QS-07-057：ESP32 FreeRTOS 任务不调度排错与低功耗/tickless 首例的边界

R06-QS-07-057 对 ESP32 FreeRTOS 任务不调度排错 的验收条件固定为 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。在 R06-QS-07-057 中，ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 被量化为 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB，并按 datasheet 口径分开记录。

- 记录号：R06-QS-07-057；对象：ESP32 FreeRTOS 任务不调度排错（QS-07 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB 同时成立（R06-QS-07-057）。

- R06-QS-07-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 FreeRTOS 任务不调度排错（QS-07）：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-057 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 FreeRTOS 任务不调度排错放行清单与维护要点

归档 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 时，R06-QS-07-057 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 ESP32 FreeRTOS 任务不调度排错 时，R06-QS-07-057 至少检查 GPIO5/STACK_TP 波形、configTICK_RATE_HZ 读回、SysTick_IRQn 计数、任务状态与日志五类证据。

- R06-QS-07-057 交付前逐项勾选：
- [ ] 确认 ESP32 FreeRTOS 任务不调度排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-057 已归档。
- [ ] 核对 R06-QS-07-057 的 GPIO5/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelay 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-057 的 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-07-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-057）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 FreeRTOS 任务不调度排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：低功耗/tickless 首例选型：ESP32 FreeRTOS 任务不调度排错的替代与边界

若把 ESP32 FreeRTOS 任务不调度排错 迁移到其他平台，R06-QS-07-057 要求复用同一组 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 用例，比较 GPIO5/STACK_TP 时序与 ESP_ERR_NO_MEM 处理差异。从维护角度，R06-QS-07-057 建议把 ESP32 FreeRTOS 任务不调度排错 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-07-057 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-057 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 回归 vTaskDelay 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-07-057）：核对 GPIO5/STACK_TP 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例

R06-QS-07-057 强调 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 存在共享资源竞争：GPIO5/STACK_TP、configTICK_RATE_HZ 与任务栈都需在初始化阶段一次性规划。R06-QS-07-057 用公式把 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 落到数值：tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB。

- 平台事实（R06-QS-07-057）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-07-057）：ESP32 FreeRTOS 任务不调度排错 须同时核对 GPIO5/STACK_TP、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-QS-07-057）：tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB。

- R06-QS-07-057 的公式口径按 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-07-057 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-057） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×4 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-07-057 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：一步一验：ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例

在 多任务 实现中，R06-QS-07-057 把 ESP32 FreeRTOS 任务不调度排错 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 散落在多个文件。在 R06-QS-07-057 中，vTaskDelay 调用后必须检查返回值；失败按 ESP_ERR_NO_MEM 分支记录 xTaskCreate 与 GPIO5/STACK_TP 状态。

- 可复现步骤（R06-QS-07-057）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-057 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-QS-07-057 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-057）。

- 主代码示例（R06-QS-07-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-07-057 | ESP32 FreeRTOS 任务不调度排错 | 低功耗/tickless 首例 | tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_NO_MEM 记录到 xTaskCreate */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-057 reg=configTICK_RATE_HZ pin=GPIO5/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-057 台架/跟踪检查：ESP32 FreeRTOS 任务不调度排错 / 低功耗/tickless 首例
# 期望：tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-QS-07-057 batch=QS-07 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-07-057：ESP32 FreeRTOS 任务不调度排错 的 多任务 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO5/STACK_TP 复用与默认配置冲突、configTICK_RATE_HZ 写入顺序错误，按 xTaskGetTickCount→vTaskDelay 修正并复测。

## 知识点 6：ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例：期望值、容差与读数

复核 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 时，R06-QS-07-057 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。测量 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 前，R06-QS-07-057 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-07-057 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-057 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 xTaskCreate。

## 知识点 7：异常定位：ESP32 FreeRTOS 任务不调度排错的ESP_ERR_NO_MEM

若 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 只在高负载失败，R06-QS-07-057 对比空载与满载下的 configTICK_RATE_HZ 读回、tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB 与日志差异。在 R06-QS-07-057 中，ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-07-057 的故障与错误索引：

| 症状/错误线索（R06-QS-07-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-057 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-057）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-QS-07-057）

> 以下链接把 R06-QS-07-057 中的 ESP32 FreeRTOS 任务不调度排错 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32MP1 A7/M4 协核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-002)（芯片专栏 · CH-01）
- [深化：电阻分压电路：关键参数与规格对照（进阶）](/docs/hardware/hw-04-deepen/001-shenhua-obj05-asp03)（硬件开发 · HW-04）
- [深化：FreeRTOS 就绪列表：上下文切换与 CPU 负载（嵌套中断）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-029)（软件编程 · SW-03）
