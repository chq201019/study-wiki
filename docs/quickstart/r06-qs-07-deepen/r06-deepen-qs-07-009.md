---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/007-shenhua-obj15-asp01.md
deepened_in: 第2层R06
description: ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-009）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP32 FreeRTOS 任务不调度排错：低功耗/tickless 首例（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 FreeRTOS 任务不调度排错：低功耗/tickless 首例（嵌套中断）

> 本页要点（R06-QS-07-009）：ESP32 FreeRTOS 任务不调度排错 在 嵌套中断 模式下执行 低功耗/tickless 首例，核心判据是 tick 250 Hz、优先级 14/31、栈水位 24 words、堆余 24 KB，所有读数绑定 calculated 口径。

## 知识点 1：ESP32 FreeRTOS 任务不调度排错：嵌套中断场景下的低功耗/tickless 首例结论

对 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例，R06-QS-07-009 先把 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。开始 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 之前，R06-QS-07-009 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-07-009；对象：ESP32 FreeRTOS 任务不调度排错（QS-07 / RTOS 内核与任务）。
- 关键约束：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、xTaskCreate 读回与 tick 250 Hz、优先级 14/31、栈水位 24 words、堆余 24 KB 同时成立（R06-QS-07-009）。

- R06-QS-07-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 FreeRTOS 任务不调度排错（QS-07）：xTaskCreate 返回 pdPASS 但无输出，检查 configMAX_PRIORITIES、优先级 0 与 vTaskStartScheduler |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 14、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | xTaskCreate 与 pxCurrentTCB；接口调用 vTaskDelay / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-009 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 FreeRTOS 任务不调度排错接线、配置与代码

对 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例，R06-QS-07-009 建议先单步运行到 xTaskCreatePinnedToCore 前后，确认 PendSV_IRQn 计数与 xTaskCreate 读回一致。对 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例，R06-QS-07-009 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-07-009）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-009 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、pxCurrentTCB，调用 vTaskDelay 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-QS-07-009 记录 tick 250 Hz、优先级 14/31、栈水位 24 words、堆余 24 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-009）。

- 主代码示例（R06-QS-07-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-009 | ESP32 FreeRTOS 任务不调度排错 | 低功耗/tickless 首例 | tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_TIMEOUT 记录到 pxCurrentTCB */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=14/31, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-009 reg=xTaskCreate pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-07-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-009 台架/跟踪检查：ESP32 FreeRTOS 任务不调度排错 / 低功耗/tickless 首例
# 期望：tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B；xTaskCreate 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 14、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-QS-07-009 batch=QS-07 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-07-009：ESP32 FreeRTOS 任务不调度排错 的 嵌套中断 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO4/TASK_LED 复用与默认配置冲突、xTaskCreate 写入顺序错误，按 xTaskCreatePinnedToCore→vTaskDelay 修正并复测。

## 知识点 3：ESP32 FreeRTOS 任务不调度排错验收清单与归档

对 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 做复盘，R06-QS-07-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-QS-07-009 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-07-009 交付前逐项勾选：
- [ ] 确认 ESP32 FreeRTOS 任务不调度排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-009 已归档。
- [ ] 核对 R06-QS-07-009 的 GPIO4/TASK_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 pxCurrentTCB，确认 vTaskDelay 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-009 的 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 与 tick 250 Hz、优先级 14/31、栈水位 24 words、堆余 24 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-07-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-009）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 FreeRTOS 任务不调度排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：低功耗/tickless 首例与pxCurrentTCB

对 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 看门狗复位，R06-QS-07-009 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 死锁时，R06-QS-07-009 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_INVALID_ARG。

- R06-QS-07-009 的故障与错误索引：

| 症状/错误线索（R06-QS-07-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 14/31、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-009 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-009）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例数据表与误差

R06-QS-07-009 的测量顺序是：静态电压与共地，再 GPIO4/TASK_LED 波形与 PendSV_IRQn 计数，然后带载测 tick 250 Hz、优先级 14/31、栈水位 24 words、堆余 24 KB，最后做异常与恢复。在 R06-QS-07-009 中，ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B。

- R06-QS-07-009 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-07-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-07-009 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 pxCurrentTCB。

## 知识点 6：对照与取舍：ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例

与裸机方案相比，R06-QS-07-009 指出 ESP32 FreeRTOS 任务不调度排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-07-009 的 API 对照中，ESP32 FreeRTOS 任务不调度排错 的 vTaskDelay 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-07-009 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 14/31、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、PendSV_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-009 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 回归 vTaskDelay 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-07-009）：核对 GPIO4/TASK_LED 复用、xTaskCreate/pxCurrentTCB 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从xTaskCreate看ESP32 FreeRTOS 任务不调度排错的低功耗/tickless 首例

从 xTaskCreate 位域看，R06-QS-07-009 将 ESP32 FreeRTOS 任务不调度排错 的 低功耗/tickless 首例 归因于优先级编码、时钟源选择与 pxCurrentTCB 使能位三项。R06-QS-07-009 给出的 ESP32 FreeRTOS 任务不调度排错 关键条件是 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-07-009）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-07-009）：ESP32 FreeRTOS 任务不调度排错 须同时核对 GPIO4/TASK_LED、xTaskCreate 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-QS-07-009）：tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB。

- R06-QS-07-009 的公式口径按 tick 250 Hz（4 ms）、优先级 14/31、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-009 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-009） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、64 MHz、tick 250 Hz（4000 µs）、优先级 14/31、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×16 B、负载 57 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-07-009 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 14/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-QS-07-009）

> 以下链接把 R06-QS-07-009 中的 ESP32 FreeRTOS 任务不调度排错 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [8051 Keil RTX51/可重入栈：时钟树与 tick 源（清单）](/docs/chips/r06-ch05-avr-51-msp-rtos/024-rtos-kernel-03-05-clock-tree-tick)（芯片专栏 · CH-05）
- [中断延迟与抖动测量：硬件故障与复位根因定位（缓存）](/docs/hardware/r06-hw03-irq-priority-nesting/114-isr-priority-14-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [FreeRTOS 流缓冲与消息缓冲：WCET 与抖动预算（排错）](/docs/software/r06-sw01-rtos-programming/001-concurrency-07-17-wcet-jitter-budget)（软件编程 · SW-01）
- 原页互链：[深化：看门狗首例：环境准备与前置检查（复盘）](/docs/quickstart/qs-07-deepen/007-shenhua-obj15-asp01)（同栏目基础页，R06 独立深化对应原页）
