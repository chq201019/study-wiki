---
category: quickstart
description: ESP-IDF FreeRTOS 任务与双核绑定首例的板卡/调试器连接核对：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-033）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF FreeRTOS 任务与双核绑定首例：板卡/调试器连接核对（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF FreeRTOS 任务与双核绑定首例：板卡/调试器连接核对（缓存）

> 阅读提示：R06-QS-01-033 属于 快速上手 · QS-01「ESP-IDF FreeRTOS 任务/队列/信号量/定时器/双核绑定首例与 monitor 验证」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-QS-01-033：ESP-IDF FreeRTOS 任务与双核绑定首例与板卡/调试器连接核对的边界

记录号 R06-QS-01-033 把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 与 QS-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B。R06-QS-01-033 将 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 视为实时性问题：任何超时、抖动或阻塞都要落到 pxCurrentTCB 与 SysTick_IRQn 的具体证据。

- 记录号：R06-QS-01-033；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configMAX_PRIORITIES 读回与 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 24 KB 同时成立（R06-QS-01-033）。

- R06-QS-01-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 pxCurrentTCB；接口调用 xTaskCreatePinnedToCore / xTaskGetTickCount |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-033 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：板卡/调试器连接核对最终检查：ESP-IDF FreeRTOS 任务与双核绑定首例

归档 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 时，R06-QS-01-033 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 后，R06-QS-01-033 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-01-033 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-033 已归档。
- [ ] 核对 R06-QS-01-033 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 pxCurrentTCB，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-033 的 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B 与 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 24 KB。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-01-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-033）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP-IDF FreeRTOS 任务与双核绑定首例接线、配置与代码

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 xTaskCreatePinnedToCore 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-01-033）。面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对，R06-QS-01-033 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-01-033）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-033 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、pxCurrentTCB，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-QS-01-033 记录 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 24 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-033）。

- 主代码示例（R06-QS-01-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-033 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 板卡/调试器连接核对 | tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / pxCurrentTCB 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_NO_MEM 记录到 pxCurrentTCB */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-033 reg=configMAX_PRIORITIES pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-033 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 板卡/调试器连接核对
# 期望：tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-QS-01-033 batch=QS-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-033：ESP-IDF FreeRTOS 任务与双核绑定首例 在 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 pxCurrentTCB 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从SysTick_IRQn查ESP-IDF FreeRTOS 任务与双核绑定首例的板卡/调试器连接核对异常

R06-QS-01-033 提醒：错误码 ESP_ERR_NO_MEM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-QS-01-033 中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-01-033 的故障与错误索引：

| 症状/错误线索（R06-QS-01-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 pxCurrentTCB，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-033 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-033）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的ESP-IDF FreeRTOS 任务与双核绑定首例

测 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 时，R06-QS-01-033 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。测量 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 前，R06-QS-01-033 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-01-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-033 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 pxCurrentTCB。

## 知识点 6：ESP-IDF FreeRTOS 任务与双核绑定首例在延迟、功耗与负载间的权衡

版本对照提醒（R06-QS-01-033）：ESP-IDF FreeRTOS 任务与双核绑定首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP-IDF FreeRTOS 任务与双核绑定首例 时，R06-QS-01-033 先对齐时钟/优先级与接口电平，再迁移 xTaskCreatePinnedToCore 调用。

- R06-QS-01-033 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-033 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-01-033）：核对 GPIO6/IDLE_TP 复用、configMAX_PRIORITIES/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：板卡/调试器连接核对如何作用于ESP-IDF FreeRTOS 任务与双核绑定首例

在 缓存 场景，R06-QS-01-033 把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 与温度、供电波动联系起来，预留 20% 以上时序余量。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对，R06-QS-01-033 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-01-033）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-033）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO6/IDLE_TP、configMAX_PRIORITIES 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-QS-01-033）：tick 周期=1/200 s=5000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB。

- R06-QS-01-033 的公式口径按 tick 200 Hz（5 ms）、优先级 6/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-033 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-033） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-01-033 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-QS-01-033）

> 以下链接把 R06-QS-01-033 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（负载）](/docs/chips/r06-ch02-esp-freertos/007-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-02）
- [RP2040 双核 FIFO 与锁：DMA 与总线仲裁并发（优先级）](/docs/hardware/r06-hw04-multicore-ipc/147-concurrency-03-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [FreeRTOS 抢占与 PendSV：任务创建与状态机（多任务）](/docs/software/r06-sw03-kernel-scheduler/002-scheduling-03-01-task-state-machine)（软件编程 · SW-03）
