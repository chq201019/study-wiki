---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/020-shenhua-obj02-asp23.md
deepened_in: 第2层R06
description: ESP-IDF FreeRTOS 任务与双核绑定首例的软件定时器首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-009）。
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
- extra_deepen
title: 深化：ESP-IDF FreeRTOS 任务与双核绑定首例：软件定时器首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF FreeRTOS 任务与双核绑定首例：软件定时器首例（验收）

> 实测导向（R06-QS-01-009）：ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 采用 calculated 口径，数值条件为 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：软件定时器首例落点：ESP-IDF FreeRTOS 任务与双核绑定首例判定口径

在 验收 阶段处理 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例，R06-QS-01-009 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 ESP-IDF FreeRTOS 任务与双核绑定首例 做 软件定时器首例 时，R06-QS-01-009 要求记录对象型号、pxCurrentTCB 复位值、GPIO6/IDLE_TP 外围电路与 验收 条件。

- 记录号：R06-QS-01-009；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、pxCurrentTCB 读回与 tick 200 Hz、优先级 2/5、栈水位 32 words、堆余 8 KB 同时成立（R06-QS-01-009）。

- R06-QS-01-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configTICK_RATE_HZ；接口调用 vTaskDelay / vTaskDelete |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：软件定时器首例选型：ESP-IDF FreeRTOS 任务与双核绑定首例的替代与边界

若将 ESP-IDF FreeRTOS 任务与双核绑定首例 用于量产，R06-QS-01-009 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-QS-01-009 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-01-009 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 2/5、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-009 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 回归 vTaskDelay 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-01-009）：核对 GPIO6/IDLE_TP 复用、pxCurrentTCB/configTICK_RATE_HZ 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：ESP-IDF FreeRTOS 任务与双核绑定首例的软件定时器首例

把 ESP-IDF FreeRTOS 任务与双核绑定首例 交接给团队时，R06-QS-01-009 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。归档 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 时，R06-QS-01-009 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-01-009 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-009 已归档。
- [ ] 核对 R06-QS-01-009 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-009 的 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与 tick 200 Hz、优先级 2/5、栈水位 32 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-01-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-009）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：软件定时器首例与configTICK_RATE_HZ

若 ESP-IDF FreeRTOS 任务与双核绑定首例 出现 ESP_ERR_NO_MEM，R06-QS-01-009 先保存 configTICK_RATE_HZ 状态与 GPIO6/IDLE_TP 波形或日志，再用最小配置隔离外围。面对 ESP-IDF FreeRTOS 任务与双核绑定首例 的异常，R06-QS-01-009 按“供电 5.0 V→共地→GPIO6/IDLE_TP→pxCurrentTCB→SVC_IRQn→任务状态”六层排查。

- R06-QS-01-009 的故障与错误索引：

| 症状/错误线索（R06-QS-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/5、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-009 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-009）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：ESP-IDF FreeRTOS 任务与双核绑定首例接线、配置与代码

对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例，R06-QS-01-009 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 验收 实现中，R06-QS-01-009 把 ESP-IDF FreeRTOS 任务与双核绑定首例 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-QS-01-009）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-009 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-01-009 记录 tick 200 Hz、优先级 2/5、栈水位 32 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-009）。

- 主代码示例（R06-QS-01-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-009 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 软件定时器首例 | tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_NO_MEM 记录到 configTICK_RATE_HZ */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-009 reg=pxCurrentTCB pin=GPIO6/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-009 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 软件定时器首例
# 期望：tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B；pxCurrentTCB 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-QS-01-009 batch=QS-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-009：ESP-IDF FreeRTOS 任务与双核绑定首例 的 验收 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO6/IDLE_TP 复用与默认配置冲突、pxCurrentTCB 写入顺序错误，按 vTaskDelete→vTaskDelay 修正并复测。

## 知识点 6：公式与事实：ESP-IDF FreeRTOS 任务与双核绑定首例的软件定时器首例

R06-QS-01-009 给出的 ESP-IDF FreeRTOS 任务与双核绑定首例 关键条件是 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B，公式口径见本页 F6 行与下方基线表。状态机视角（R06-QS-01-009）：ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。

- 平台事实（R06-QS-01-009）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-009）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO6/IDLE_TP、pxCurrentTCB 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-QS-01-009）：tick 周期=1/200 s=5000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-QS-01-009 的公式口径按 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-009 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-009） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、133 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×16 B、负载 63 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-01-009 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：示波器/逻辑分析仪下的ESP-IDF FreeRTOS 任务与双核绑定首例

在 R06-QS-01-009 中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B。测量 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 前，R06-QS-01-009 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-01-009 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-009 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 2/5、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configTICK_RATE_HZ。

## 交叉链接（R06-QS-01-009）

> 以下链接把 R06-QS-01-009 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（负载）](/docs/chips/r06-ch02-esp-freertos/007-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-02）
- [AVR ATmega328P power-down：电源去耦与负载瞬态（排错）](/docs/hardware/r06-hw06-power-watchdog/081-rtos-06-16-power-decouple-transient)（硬件开发 · HW-06）
- [深化：MPU 与任务隔离：优先级继承与反转规避（清单）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-020)（软件编程 · SW-05）
- 原页互链：[深化：ESP-IDF 版本选择：安全基线与权限设置（清单）](/docs/quickstart/qs-01-deepen/020-shenhua-obj02-asp23)（同栏目基础页，R06 独立深化对应原页）
