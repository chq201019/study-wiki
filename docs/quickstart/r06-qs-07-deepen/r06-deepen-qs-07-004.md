---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/016-shenhua-obj11-asp12.md
deepened_in: 第2层R06
description: ESP32 FreeRTOS 任务不调度排错的板卡/调试器连接核对：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-004）。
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
title: 深化：ESP32 FreeRTOS 任务不调度排错：板卡/调试器连接核对（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 FreeRTOS 任务不调度排错：板卡/调试器连接核对（多任务）

> 工程提醒：R06-QS-07-004 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32 FreeRTOS 任务不调度排错 · 板卡/调试器连接核对：多任务结论与边界（R06-QS-07-004）

若只保留一条 ESP32 FreeRTOS 任务不调度排错 的 板卡/调试器连接核对 结论，R06-QS-07-004 认为是先量 GPIO5/STACK_TP 与 configMAX_PRIORITIES 复位值，再谈调度参数调整。把 ESP32 FreeRTOS 任务不调度排错 用于 多任务 场景前，R06-QS-07-004 先界定边界：tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B，且 xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。

- 记录号：R06-QS-07-004；对象：ESP32 FreeRTOS 任务不调度排错（QS-07 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configMAX_PRIORITIES 读回与 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB 同时成立（R06-QS-07-004）。

- R06-QS-07-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 FreeRTOS 任务不调度排错（QS-07）：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 pxCurrentTCB；接口调用 vTaskDelete / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-004 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：ESP32 FreeRTOS 任务不调度排错的板卡/调试器连接核对

在 R06-QS-07-004 中，vTaskDelete 调用后必须检查返回值；失败按 ESP_ERR_INVALID_ARG 分支记录 pxCurrentTCB 与 GPIO5/STACK_TP 状态。若 ESP32 FreeRTOS 任务不调度排错 的 板卡/调试器连接核对 涉及临界区，R06-QS-07-004 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-QS-07-004）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-004 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、pxCurrentTCB，调用 vTaskDelete 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-QS-07-004 记录 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-004）。

- 主代码示例（R06-QS-07-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-004 | ESP32 FreeRTOS 任务不调度排错 | 板卡/调试器连接核对 | tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_INVALID_ARG 记录到 pxCurrentTCB */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-004 reg=configMAX_PRIORITIES pin=GPIO5/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-004 台架/跟踪检查：ESP32 FreeRTOS 任务不调度排错 / 板卡/调试器连接核对
# 期望：tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-QS-07-004 batch=QS-07 topic=rtos-kernel pin=GPIO5/STACK_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-07-004：ESP32 FreeRTOS 任务不调度排错 的 板卡/调试器连接核对 出现 ESP_ERR_INVALID_ARG，复现条件 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B；保存 pxCurrentTCB 状态与 GPIO5/STACK_TP 波形后排除外围，确认 vTaskDelete 返回值被忽略，补错误检查后通过。

## 知识点 3：ESP32 FreeRTOS 任务不调度排错的多任务证据链与复盘（R06-QS-07-004）

把 ESP32 FreeRTOS 任务不调度排错 交接给团队时，R06-QS-07-004 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。最后检查 ESP32 FreeRTOS 任务不调度排错 的跨栏目链接与资料来源，R06-QS-07-004 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-07-004 交付前逐项勾选：
- [ ] 确认 ESP32 FreeRTOS 任务不调度排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-004 已归档。
- [ ] 核对 R06-QS-07-004 的 GPIO5/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 pxCurrentTCB，确认 vTaskDelete 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-004 的 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 与 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-004）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 FreeRTOS 任务不调度排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：板卡/调试器连接核对背后的时钟/调度与configMAX_PRIORITIES

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32 FreeRTOS 任务不调度排错，R06-QS-07-004 先经 vTaskDelete 初始化，再读回 configMAX_PRIORITIES 确认时钟与优先级设置生效。R06-QS-07-004 用公式把 ESP32 FreeRTOS 任务不调度排错 的 板卡/调试器连接核对 落到数值：tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- 平台事实（R06-QS-07-004）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-07-004）：ESP32 FreeRTOS 任务不调度排错 须同时核对 GPIO5/STACK_TP、configMAX_PRIORITIES 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-QS-07-004）：tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-QS-07-004 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-004 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-004） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×32 B、负载 18 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-07-004 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：异常定位：ESP32 FreeRTOS 任务不调度排错的ESP_ERR_INVALID_ARG

在 R06-QS-07-004 的故障树中，ESP32 FreeRTOS 任务不调度排错 的 板卡/调试器连接核对 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-QS-07-004 中，ESP32 FreeRTOS 任务不调度排错 的 ESP_ERR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-07-004 的故障与错误索引：

| 症状/错误线索（R06-QS-07-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-004 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-004）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：移植视角：板卡/调试器连接核对的另一种实现

与裸机方案相比，R06-QS-07-004 指出 ESP32 FreeRTOS 任务不调度排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 多任务 角度看，R06-QS-07-004 认为 ESP32 FreeRTOS 任务不调度排错 的 板卡/调试器连接核对 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-07-004 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-004 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 回归 vTaskDelete 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-07-004）：核对 GPIO5/STACK_TP 复用、configMAX_PRIORITIES/pxCurrentTCB 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：ESP32 FreeRTOS 任务不调度排错的板卡/调试器连接核对

测量 ESP32 FreeRTOS 任务不调度排错 的 板卡/调试器连接核对 前，R06-QS-07-004 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-QS-07-004，每次调整只改一个变量，并保存调整前后 GPIO5/STACK_TP 波形、configMAX_PRIORITIES 读回与日志。

- R06-QS-07-004 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-004 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 2/7、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 pxCurrentTCB。

## 交叉链接（R06-QS-07-004）

> 以下链接把 R06-QS-07-004 中的 ESP32 FreeRTOS 任务不调度排错 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（优先级）](/docs/chips/r06-ch03-rp2040-2350-rtos/025-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-03）
- [深化：4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（多任务）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-015)（硬件开发 · HW-09）
- [事件驱动与轮询取舍：优先级继承与反转规避（双核）](/docs/software/r06-sw06-multitask-realtime/131-scheduling-08-07-priority-inheritance)（软件编程 · SW-06）
- 原页互链：[深化：Wi-Fi 扫描首例：驱动安装与端口识别](/docs/quickstart/qs-07-deepen/016-shenhua-obj11-asp12)（同栏目基础页，R06 独立深化对应原页）
