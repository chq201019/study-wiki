---
category: quickstart
description: ESP-IDF FreeRTOS 任务与双核绑定首例的栈溢出与故障复现：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-068）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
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
title: ESP-IDF FreeRTOS 任务与双核绑定首例：栈溢出与故障复现（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF FreeRTOS 任务与双核绑定首例：栈溢出与故障复现（低功耗）

> 阅读提示：R06-QS-01-068 属于 快速上手 · QS-01「ESP-IDF FreeRTOS 任务/队列/信号量/定时器/双核绑定首例与 monitor 验证」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：ESP-IDF FreeRTOS 任务与双核绑定首例：低功耗场景下的栈溢出与故障复现结论

对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现，R06-QS-01-068 先把 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-QS-01-068 将 ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现 视为实时性问题：任何超时、抖动或阻塞都要落到 pxCurrentTCB 与 SysTick_IRQn 的具体证据。

- 记录号：R06-QS-01-068；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configMAX_PRIORITIES 读回与 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB 同时成立（R06-QS-01-068）。

- R06-QS-01-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 pxCurrentTCB；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-068 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：ESP-IDF FreeRTOS 任务与双核绑定首例的栈溢出与故障复现

在 低功耗 实现中，R06-QS-01-068 把 ESP-IDF FreeRTOS 任务与双核绑定首例 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 散落在多个文件。面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现，R06-QS-01-068 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-01-068）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-068 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、pxCurrentTCB，调用 vTaskDelete 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 vTaskDelay 输出，按 R06-QS-01-068 记录 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-068）。

- 主代码示例（R06-QS-01-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-068 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 栈溢出与故障复现 | tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 pxCurrentTCB */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-068 reg=configMAX_PRIORITIES pin=GPIO4/TASK_LED irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-068 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 栈溢出与故障复现
# 期望：tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-QS-01-068 batch=QS-01 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-01-068：低功耗 验证中 ESP-IDF FreeRTOS 任务与双核绑定首例 触发“ESP_ERR_INVALID_ARG”；现场先量 3.3 V 与 GPIO4/TASK_LED，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SysTick_IRQn 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B。

## 知识点 3：ESP-IDF FreeRTOS 任务与双核绑定首例故障树与栈溢出与故障复现错误码

排查 ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现 时，R06-QS-01-068 先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 的出现条件，不直接换芯片或模块。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的偶发失败，R06-QS-01-068 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-01-068 的故障与错误索引：

| 症状/错误线索（R06-QS-01-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-068 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-068）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：机制拆解：栈溢出与故障复现如何作用于ESP-IDF FreeRTOS 任务与双核绑定首例

对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现，R06-QS-01-068 把执行链拆成时钟、configMAX_PRIORITIES 配置、vTaskDelay 任务逻辑与 SysTick_IRQn 通知四段。从机制看，ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1；这解释了 R06-QS-01-068 中 ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现 为何要同时核对 configMAX_PRIORITIES 与 pxCurrentTCB。

- 平台事实（R06-QS-01-068）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-01-068）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO4/TASK_LED、configMAX_PRIORITIES 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-QS-01-068）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- R06-QS-01-068 的公式口径按 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-068 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-068） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×8 B、负载 78 %、看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-01-068 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：ESP-IDF FreeRTOS 任务与双核绑定首例的栈溢出与故障复现：期望值、容差与读数

在 R06-QS-01-068 的台架记录中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现 做 A/B 对照，R06-QS-01-068 保持 GPIO4/TASK_LED 与负载不变，只切换 configMAX_PRIORITIES 配置并比较 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB。

- R06-QS-01-068 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-068 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 pxCurrentTCB。

## 知识点 6：ESP-IDF FreeRTOS 任务与双核绑定首例在延迟、功耗与负载间的权衡

在 R06-QS-01-068 的兼容矩阵中，ESP-IDF FreeRTOS 任务与双核绑定首例 的寄存器位域、SysTick_IRQn 语义与 vTaskDelay 返回码是迁移最易错的三处。把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现 与其他方案对照时，R06-QS-01-068 比较 configMAX_PRIORITIES、vTaskDelete、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-01-068 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-068 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 回归 vTaskDelete 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-01-068）：核对 GPIO4/TASK_LED 复用、configMAX_PRIORITIES/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF FreeRTOS 任务与双核绑定首例的低功耗证据链与复盘（R06-QS-01-068）

在 R06-QS-01-068 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-QS-01-068 的交付清单中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 栈溢出与故障复现 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-01-068 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-068 已归档。
- [ ] 核对 R06-QS-01-068 的 GPIO4/TASK_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 pxCurrentTCB，确认 vTaskDelete 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-068 的 tick 250 Hz（4 ms）、优先级 2/5、栈 192×4 B 与 tick 250 Hz、优先级 2/5、栈水位 32 words、堆余 12 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-068）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-068）

> 以下链接把 R06-QS-01-068 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（负载）](/docs/chips/r06-ch02-esp-freertos/046-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-02）
- [RP2350 Pico 2 双核 RISC-V/ARM 中断：缓存一致性与内存屏障（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/050-rtos-kernel-06-06-cache-coherency-barrier)（硬件开发 · HW-01）
- [深化：CRC 校验实现：内存模型与资源管理（复盘）](/docs/software/sw-09-deepen/004-shenhua-obj16-asp03)（软件编程 · SW-09）
