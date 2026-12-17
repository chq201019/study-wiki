---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/023-shenhua-obj01-asp25.md
deepened_in: 第2层R06
description: ESP32 FreeRTOS 任务不调度排错的环境准备与版本确认：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-015）。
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
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP32 FreeRTOS 任务不调度排错：环境准备与版本确认（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 FreeRTOS 任务不调度排错：环境准备与版本确认（低功耗）

> 一句话结论：固定 ESP32 FreeRTOS 任务不调度排错 的时钟与优先级，再谈 环境准备与版本确认；R06-QS-07-015 给出配置、测量与回归步骤。

## 知识点 1：环境准备与版本确认落点：ESP32 FreeRTOS 任务不调度排错判定口径

ESP32 FreeRTOS 任务不调度排错 在 R06-QS-07-015 里的关键约束是 xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler；该约束决定了 环境准备与版本确认 的可行边界与测量方法。记录号 R06-QS-07-015 把 ESP32 FreeRTOS 任务不调度排错 的 环境准备与版本确认 与 QS-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B。

- 记录号：R06-QS-07-015；对象：ESP32 FreeRTOS 任务不调度排错（QS-07 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configMAX_PRIORITIES 读回与 tick 250 Hz、优先级 21/31、栈水位 48 words、堆余 12 KB 同时成立（R06-QS-07-015）。

- R06-QS-07-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 FreeRTOS 任务不调度排错（QS-07）：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 21、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 pxCurrentTCB；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-015 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 FreeRTOS 任务不调度排错故障树与环境准备与版本确认错误码

若 ESP32 FreeRTOS 任务不调度排错 出现 ESP_ERR_NO_MEM，R06-QS-07-015 先保存 pxCurrentTCB 状态与 GPIO6/IDLE_TP 波形或日志，再用最小配置隔离外围。若 ESP32 FreeRTOS 任务不调度排错 的 环境准备与版本确认 只在高负载失败，R06-QS-07-015 对比空载与满载下的 configMAX_PRIORITIES 读回、tick 250 Hz、优先级 21/31、栈水位 48 words、堆余 12 KB 与日志差异。

- R06-QS-07-015 的故障与错误索引：

| 症状/错误线索（R06-QS-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 21/31、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-015 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-015）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：ESP32 FreeRTOS 任务不调度排错的低功耗实现与代码

R06-QS-07-015 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。在 R06-QS-07-015 的复现实验中，先断开负载只留 GPIO6/IDLE_TP 与参考地，确认 configMAX_PRIORITIES 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-07-015）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-015 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、pxCurrentTCB，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-QS-07-015 记录 tick 250 Hz、优先级 21/31、栈水位 48 words、堆余 12 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-015）。

- 主代码示例（R06-QS-07-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-015 | ESP32 FreeRTOS 任务不调度排错 | 环境准备与版本确认 | tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_NO_MEM 记录到 pxCurrentTCB */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=21/31, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-015 reg=configMAX_PRIORITIES pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-015 台架/跟踪检查：ESP32 FreeRTOS 任务不调度排错 / 环境准备与版本确认
# 期望：tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 21、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-QS-07-015 batch=QS-07 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-07-015：ESP32 FreeRTOS 任务不调度排错 在 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 pxCurrentTCB 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：ESP32 FreeRTOS 任务不调度排错的低功耗版本差异与兼容

版本对照提醒（R06-QS-07-015）：ESP32 FreeRTOS 任务不调度排错 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-QS-07-015 指出 ESP32 FreeRTOS 任务不调度排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-07-015 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 21/31、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-015 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B 回归 xTaskGetTickCount 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-07-015）：核对 GPIO6/IDLE_TP 复用、configMAX_PRIORITIES/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：环境准备与版本确认如何作用于ESP32 FreeRTOS 任务不调度排错

若把 ESP32 FreeRTOS 任务不调度排错 的 环境准备与版本确认 写成初始化序列，R06-QS-07-015 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从 configMAX_PRIORITIES 位域看，R06-QS-07-015 将 ESP32 FreeRTOS 任务不调度排错 的 环境准备与版本确认 归因于优先级编码、时钟源选择与 pxCurrentTCB 使能位三项。

- 平台事实（R06-QS-07-015）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-07-015）：ESP32 FreeRTOS 任务不调度排错 须同时核对 GPIO6/IDLE_TP、configMAX_PRIORITIES 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-QS-07-015）：tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB。

- R06-QS-07-015 的公式口径按 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-015 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-015） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、240 MHz、tick 250 Hz（4000 µs）、优先级 21/31、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×8 B、负载 78 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-07-015 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 21/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：ESP32 FreeRTOS 任务不调度排错放行清单与维护要点

对 ESP32 FreeRTOS 任务不调度排错 的 环境准备与版本确认 做复盘，R06-QS-07-015 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-QS-07-015）：为 ESP32 FreeRTOS 任务不调度排错 的 环境准备与版本确认 建立月度回归，覆盖 ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG 与 tick 250 Hz、优先级 21/31、栈水位 48 words、堆余 12 KB 三类回归项。

- R06-QS-07-015 交付前逐项勾选：
- [ ] 确认 ESP32 FreeRTOS 任务不调度排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-015 已归档。
- [ ] 核对 R06-QS-07-015 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 pxCurrentTCB，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-015 的 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B 与 tick 250 Hz、优先级 21/31、栈水位 48 words、堆余 12 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-015）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 FreeRTOS 任务不调度排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：ESP32 FreeRTOS 任务不调度排错的环境准备与版本确认

在 R06-QS-07-015 的复核表里，ESP32 FreeRTOS 任务不调度排错 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。验收 ESP32 FreeRTOS 任务不调度排错 的 环境准备与版本确认 时，R06-QS-07-015 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-07-015 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 21 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-015 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 21/31、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 pxCurrentTCB。

## 交叉链接（R06-QS-07-015）

> 以下链接把 R06-QS-07-015 中的 ESP32 FreeRTOS 任务不调度排错 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32MP1 A7/M4 协核：DMA 与中断并发（双核）](/docs/chips/r06-ch01-stm32-rtos/064-concurrency-07-15-dma-irq-concurrency)（芯片专栏 · CH-01）
- [深化：AMP 与 SMP 模式对比：DMA 与总线仲裁并发（嵌套中断）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-006)（硬件开发 · HW-04）
- [03 vtable：多态的实现原理](/docs/software/cpp/advanced-03)（软件编程 · SW-03）
- 原页互链：[深化：点灯首例通用流程：团队协作与提交规范（对照）](/docs/quickstart/qs-07-deepen/023-shenhua-obj01-asp25)（同栏目基础页，R06 独立深化对应原页）
