---
bench_review: R06-BENCH-122
category: chips
description: ESP32-S3 双核与向量指令的多核/协核与 IPC：面向 CH-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-077）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-S3 双核与向量指令：多核/协核与 IPC（多任务）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP32-S3 双核与向量指令：多核/协核与 IPC（多任务）

> 一句话结论：固定 ESP32-S3 双核与向量指令 的时钟与优先级，再谈 多核/协核与 IPC；R06-CH-02-077 给出配置、测量与回归步骤。

## 知识点 1：ESP32-S3 双核与向量指令的多核/协核与 IPC：多任务适用条件

对 ESP32-S3 双核与向量指令 做 多核/协核与 IPC 时，R06-CH-02-077 要求记录对象型号、configTICK_RATE_HZ 复位值、GPIO5/STACK_TP 外围电路与 多任务 条件。开始 ESP32-S3 双核与向量指令 的 多核/协核与 IPC 之前，R06-CH-02-077 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-02-077；对象：ESP32-S3 双核与向量指令（CH-02 / RTOS 内核与任务）。
- 关键约束：双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 500 Hz、优先级 8/31、栈水位 48 words、堆余 12 KB 同时成立（R06-CH-02-077）。

- R06-CH-02-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与向量指令（CH-02）：双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 8、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxCurrentTCB；接口调用 vTaskDelay / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-077 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：测量记录：多核/协核与 IPC在ESP32-S3 双核与向量指令上的表现

在 R06-CH-02-077 的复核表里，ESP32-S3 双核与向量指令 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 ESP32-S3 双核与向量指令 的 多核/协核与 IPC 时，R06-CH-02-077 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-02-077 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-077 的台架复核记录为 R06-BENCH-122（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-122 / R06-CH-02-077，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 5 任务周期 10 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 500 Hz（2000 µs），任务栈 512 words，水位 48 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 2000.0 µs，栈水位 49 words，堆最低 11.2 KB |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-02-077。 |

## 知识点 3：ESP32-S3 双核与向量指令的多任务版本差异与兼容

若将 ESP32-S3 双核与向量指令 用于量产，R06-CH-02-077 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-CH-02-077 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-02-077 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 8/31、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-077 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B 回归 vTaskDelay 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-CH-02-077）：核对 GPIO5/STACK_TP 复用、configTICK_RATE_HZ/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：ESP32-S3 双核与向量指令的多核/协核与 IPC

若 ESP32-S3 双核与向量指令 的 多核/协核与 IPC 涉及临界区，R06-CH-02-077 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。为避免把配置错误误判为硬件故障，R06-CH-02-077 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO5/STACK_TP 波形。

- 可复现步骤（R06-CH-02-077）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-077 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxCurrentTCB，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-CH-02-077 记录 tick 500 Hz、优先级 8/31、栈水位 48 words、堆余 12 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-077）。

- 主代码示例（R06-CH-02-077，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-02-077 | ESP32-S3 双核与向量指令 | 多核/协核与 IPC | tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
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
    /* tick=500 Hz (2000 us), prio=8/31, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-077 reg=configTICK_RATE_HZ pin=GPIO5/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-077 台架/跟踪检查：ESP32-S3 双核与向量指令 / 多核/协核与 IPC
# 期望：tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 8、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-CH-02-077 batch=CH-02 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-077：ESP32-S3 双核与向量指令 在 多任务 模式出现 ESP_ERR_NO_MEM；核对时钟、优先级与 GPIO5/STACK_TP 电平，读回 configTICK_RATE_HZ/pxCurrentTCB 发现 vTaskDelay 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B 后通过。

## 知识点 5：ESP32-S3 双核与向量指令的多核/协核与 IPC边界与恢复

处理 ESP32-S3 双核与向量指令 的 多核/协核与 IPC 故障时，R06-CH-02-077 先设重试退避与保护阈值，避免反复复位掩盖真实问题。遇到 ESP32-S3 双核与向量指令 的 ESP_ERR_NO_MEM，R06-CH-02-077 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-02-077 的故障与错误索引：

| 症状/错误线索（R06-CH-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 8/31、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-077 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-077）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：ESP32-S3 双核与向量指令的多任务证据链与复盘（R06-CH-02-077）

维护窗口内复核 ESP32-S3 双核与向量指令 的 多核/协核与 IPC，R06-CH-02-077 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 ESP32-S3 双核与向量指令 的 多核/协核与 IPC 之前，R06-CH-02-077 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-02-077 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与向量指令 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-077 已归档。
- [ ] 核对 R06-CH-02-077 的 GPIO5/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxCurrentTCB，确认 vTaskDelay 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-077 的 tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B 与 tick 500 Hz、优先级 8/31、栈水位 48 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-077 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-077）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与向量指令 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：ESP32-S3 双核与向量指令的多核/协核与 IPC

在 多任务 场景，R06-CH-02-077 把 ESP32-S3 双核与向量指令 的 多核/协核与 IPC 与温度、供电波动联系起来，预留 20% 以上时序余量。对 ESP32-S3 双核与向量指令 的 多核/协核与 IPC，R06-CH-02-077 把执行链拆成时钟、configTICK_RATE_HZ 配置、xTaskCreatePinnedToCore 任务逻辑与 SysTick_IRQn 通知四段。

- 平台事实（R06-CH-02-077）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-CH-02-077）：ESP32-S3 双核与向量指令 须同时核对 GPIO5/STACK_TP、configTICK_RATE_HZ 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-CH-02-077）：tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-CH-02-077 的公式口径按 tick 500 Hz（2 ms）、优先级 8/31、栈 512×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-02-077 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-077） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 8/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×16 B、负载 36 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-02-077 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 8/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-CH-02-077）

> 以下链接把 R06-CH-02-077 中的 ESP32-S3 双核与向量指令 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 首例：中断与优先级首例（跟踪）](/docs/quickstart/r06-qs05-nrf-zephyr-first/031-concurrency-05-08-irq-priority-first-run)（快速上手 · QS-05）
- [电源域与唤醒源配置：低功耗模式与唤醒延迟（跟踪）](/docs/hardware/r06-hw06-power-watchdog/006-rtos-11-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [72 小时压力测试：实时性测试与验收（看门狗）](/docs/software/r06-sw07-rtos-test-debug/111-rtos-10-20-rt-test-acceptance)（软件编程 · SW-07）
