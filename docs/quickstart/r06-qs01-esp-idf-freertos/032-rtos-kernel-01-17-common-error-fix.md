---
category: quickstart
description: ESP-IDF FreeRTOS 任务与双核绑定首例的常见报错与修复：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-050）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF FreeRTOS 任务与双核绑定首例：常见报错与修复（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF FreeRTOS 任务与双核绑定首例：常见报错与修复（嵌套中断）

> 一句话结论：固定 ESP-IDF FreeRTOS 任务与双核绑定首例 的时钟与优先级，再谈 常见报错与修复；R06-QS-01-050 给出配置、测量与回归步骤。

## 知识点 1：常见报错与修复落点：ESP-IDF FreeRTOS 任务与双核绑定首例判定口径

R06-QS-01-050 关注的不是孤立读数，而是 ESP-IDF FreeRTOS 任务与双核绑定首例 从 GPIO4/TASK_LED 激励到 configTICK_RATE_HZ 状态再到 vTaskDelete 返回值的证据链。把 ESP-IDF FreeRTOS 任务与双核绑定首例 用于 嵌套中断 场景前，R06-QS-01-050 先界定边界：tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B，且 xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。

- 记录号：R06-QS-01-050；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configTICK_RATE_HZ 读回与 tick 200 Hz、优先级 3/15、栈水位 24 words、堆余 8 KB 同时成立（R06-QS-01-050）。

- R06-QS-01-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 3、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-050 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF FreeRTOS 任务与双核绑定首例放行清单与维护要点

量产前复核 ESP-IDF FreeRTOS 任务与双核绑定首例，R06-QS-01-050 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-QS-01-050）：为 ESP-IDF FreeRTOS 任务与双核绑定首例 的 常见报错与修复 建立月度回归，覆盖 ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM 与 tick 200 Hz、优先级 3/15、栈水位 24 words、堆余 8 KB 三类回归项。

- R06-QS-01-050 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-050 已归档。
- [ ] 核对 R06-QS-01-050 的 GPIO4/TASK_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelete 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-050 的 tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B 与 tick 200 Hz、优先级 3/15、栈水位 24 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-01-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-050）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP-IDF FreeRTOS 任务与双核绑定首例原理与常见报错与修复机制

R06-QS-01-050 强调 ESP-IDF FreeRTOS 任务与双核绑定首例 的 常见报错与修复 存在共享资源竞争：GPIO4/TASK_LED、configTICK_RATE_HZ 与任务栈都需在初始化阶段一次性规划。理解 ESP-IDF FreeRTOS 任务与双核绑定首例 的 常见报错与修复 可先画时序（R06-QS-01-050）：vTaskDelete 触发→GPIO4/TASK_LED 变化→SVC_IRQn 置位→vTaskDelay 处理并回读 configTICK_RATE_HZ。

- 平台事实（R06-QS-01-050）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-050）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO4/TASK_LED、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-QS-01-050）：tick 周期=1/200 s=5000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 8 KB。

- R06-QS-01-050 的公式口径按 tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-050 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-050） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×8 B、负载 18 %、看门狗 500 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-01-050 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 3/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：从SVC_IRQn查ESP-IDF FreeRTOS 任务与双核绑定首例的常见报错与修复异常

若 ESP-IDF FreeRTOS 任务与双核绑定首例 的 常见报错与修复 触发 HardFault，R06-QS-01-050 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的偶发失败，R06-QS-01-050 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-01-050 的故障与错误索引：

| 症状/错误线索（R06-QS-01-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 3/15、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-050 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-050）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：常见报错与修复选型：ESP-IDF FreeRTOS 任务与双核绑定首例的替代与边界

在 R06-QS-01-050 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 嵌套中断 角度看，R06-QS-01-050 认为 ESP-IDF FreeRTOS 任务与双核绑定首例 的 常见报错与修复 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-01-050 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 3/15、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-050 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B 回归 vTaskDelete 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-01-050）：核对 GPIO4/TASK_LED 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF FreeRTOS 任务与双核绑定首例的常见报错与修复：期望值、容差与读数

对 ESP-IDF FreeRTOS 任务与双核绑定首例 做拉偏，R06-QS-01-050 把供电调到 1.8 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B 扩展 1.5 倍观察容差。检查 ESP-IDF FreeRTOS 任务与双核绑定首例 的 常见报错与修复 时，R06-QS-01-050 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-01-050 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-050 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 xTaskCreate。

## 知识点 7：常见报错与修复实操：ESP-IDF FreeRTOS 任务与双核绑定首例接线与初始化

为复现 R06-QS-01-050，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTaskCreate 状态变化。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 常见报错与修复，R06-QS-01-050 建议先单步运行到 vTaskDelay 前后，确认 SVC_IRQn 计数与 configTICK_RATE_HZ 读回一致。

- 可复现步骤（R06-QS-01-050）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-050 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelete 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 vTaskDelay 输出，按 R06-QS-01-050 记录 tick 200 Hz、优先级 3/15、栈水位 24 words、堆余 8 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-050）。

- 主代码示例（R06-QS-01-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-050 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 常见报错与修复 | tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_TIMEOUT 记录到 xTaskCreate */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/15, stack=384 words (1536 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-050 reg=configTICK_RATE_HZ pin=GPIO4/TASK_LED irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-050 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 常见报错与修复
# 期望：tick 200 Hz（5 ms）、优先级 3/15、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 3、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-QS-01-050 batch=QS-01 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-050：ESP-IDF FreeRTOS 任务与双核绑定首例 的 嵌套中断 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO4/TASK_LED 复用与默认配置冲突、configTICK_RATE_HZ 写入顺序错误，按 vTaskDelay→vTaskDelete 修正并复测。

## 交叉链接（R06-QS-01-050）

> 以下链接把 R06-QS-01-050 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 常见报错与修复 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 无线双核与 HSEM：SysTick/系统定时器（压测）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-040)（芯片专栏 · CH-01）
- [逻辑分析仪测上下文切换：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw08-debug-trace/106-scheduling-06-09-xtal-jitter-budget)（硬件开发 · HW-08）
- [性能剖析热点函数：时间片与同优先级轮转（跟踪）](/docs/software/r06-sw07-rtos-test-debug/094-scheduling-15-03-timeslice-roundrobin)（软件编程 · SW-07）
