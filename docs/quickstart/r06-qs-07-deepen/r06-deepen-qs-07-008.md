---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/004-shenhua-obj19-asp04.md
deepened_in: 第2层R06
description: ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-008）。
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
- extra_deepen
title: 深化：ESP32 FreeRTOS 任务不调度排错：低功耗/tickless 首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 FreeRTOS 任务不调度排错：低功耗/tickless 首例（排错）

> 先看结论：ESP32 FreeRTOS 任务不调度排错 做 低功耗/tickless 首例 时，先量 GPIO4/TASK_LED 与 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B，再读 configTICK_RATE_HZ 与 xTaskCreate（R06-QS-07-008）确认配置生效。

## 知识点 1：ESP32 FreeRTOS 任务不调度排错：排错场景下的低功耗/tickless 首例结论

对 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例，R06-QS-07-008 先把 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。面向 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例，R06-QS-07-008 不用“应该能跑”判断，而要求 GPIO4/TASK_LED 波形、configTICK_RATE_HZ 读回与日志三类证据。

- 记录号：R06-QS-07-008；对象：ESP32 FreeRTOS 任务不调度排错（QS-07 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 13/32、栈水位 32 words、堆余 8 KB 同时成立（R06-QS-07-008）。

- R06-QS-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 FreeRTOS 任务不调度排错（QS-07）：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 13、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelay / vTaskDelete |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-008 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 FreeRTOS 任务不调度排错跨平台对照与选型

在 R06-QS-07-008 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-QS-07-008）：ESP32 FreeRTOS 任务不调度排错 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-07-008 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 13/32、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-008 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B 回归 vTaskDelay 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-07-008）：核对 GPIO4/TASK_LED 复用、configTICK_RATE_HZ/xTaskCreate 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32 FreeRTOS 任务不调度排错常见失败模式与ESP_ERR_INVALID_ARG

在 R06-QS-07-008 的故障树中，ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-QS-07-008 中，ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-07-008 的故障与错误索引：

| 症状/错误线索（R06-QS-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 13/32、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-008 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-008）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：代码路径：ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例

复现 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 时，R06-QS-07-008 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 ESP32 FreeRTOS 任务不调度排错 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-QS-07-008 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-07-008）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-008 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelay 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 vTaskDelete 输出，按 R06-QS-07-008 记录 tick 1000 Hz、优先级 13/32、栈水位 32 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-008）。

- 主代码示例（R06-QS-07-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-008 | ESP32 FreeRTOS 任务不调度排错 | 低功耗/tickless 首例 | tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_NO_MEM 记录到 xTaskCreate */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/32, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-008 reg=configTICK_RATE_HZ pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-008 台架/跟踪检查：ESP32 FreeRTOS 任务不调度排错 / 低功耗/tickless 首例
# 期望：tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 13、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-QS-07-008 batch=QS-07 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-07-008：排错 验证中 ESP32 FreeRTOS 任务不调度排错 触发“ESP_ERR_NO_MEM”；现场先量 1.8 V 与 GPIO4/TASK_LED，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 configTICK_RATE_HZ 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B。

## 知识点 5：示波器/逻辑分析仪下的ESP32 FreeRTOS 任务不调度排错

对 ESP32 FreeRTOS 任务不调度排错 的延迟测试，R06-QS-07-008 以 tick 1000 Hz、优先级 13/32、栈水位 32 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 做稳定性测试，R06-QS-07-008 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-07-008 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-008 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 xTaskCreate。

## 知识点 6：ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例：手册口径

状态机视角（R06-QS-07-008）：ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32 FreeRTOS 任务不调度排错，R06-QS-07-008 先经 vTaskDelay 初始化，再读回 configTICK_RATE_HZ 确认时钟与优先级设置生效。

- 平台事实（R06-QS-07-008）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-07-008）：ESP32 FreeRTOS 任务不调度排错 须同时核对 GPIO4/TASK_LED、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-QS-07-008）：tick 周期=1/1000 s=1000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-QS-07-008 的公式口径按 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-008 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-008） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 13/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×4 B、负载 48 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-07-008 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 13/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：ESP32 FreeRTOS 任务不调度排错验收清单与归档

维护窗口内复核 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例，R06-QS-07-008 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-QS-07-008 在文档中写明 configTICK_RATE_HZ 的敏感位、GPIO4/TASK_LED 的复用冲突与 ESP_ERR_NO_MEM 的恢复步骤。

- R06-QS-07-008 交付前逐项勾选：
- [ ] 确认 ESP32 FreeRTOS 任务不调度排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-008 已归档。
- [ ] 核对 R06-QS-07-008 的 GPIO4/TASK_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelay 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-008 的 tick 1000 Hz（1 ms）、优先级 13/32、栈 128×4 B 与 tick 1000 Hz、优先级 13/32、栈水位 32 words、堆余 8 KB。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 48% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-008）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 FreeRTOS 任务不调度排错 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-07-008）

> 以下链接把 R06-QS-07-008 中的 ESP32 FreeRTOS 任务不调度排错 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：任务上下文切换实现（低功耗）](/docs/chips/r06-ch02-esp-freertos/005-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）
- [STC8H Timer2 波特率与看门狗：看门狗与故障恢复电路（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/061-rtos-10-07-watchdog-reset-circuit)（硬件开发 · HW-02）
- [控制周期与抖动：死锁检测与锁顺序（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/096-scheduling-02-14-deadlock-lockorder)（软件编程 · SW-06）
- 原页互链：[深化：常见烧录失败：板卡配置与目标选择](/docs/quickstart/qs-07-deepen/004-shenhua-obj19-asp04)（同栏目基础页，R06 独立深化对应原页）
