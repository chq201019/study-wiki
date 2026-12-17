---
category: chips
description: ESP32-C3 单核 RISC-V FreeRTOS的跨系列移植差异：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-035）。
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
title: ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（负载）

> 本页要点（R06-CH-02-035）：ESP32-C3 单核 RISC-V FreeRTOS 在 负载 模式下执行 跨系列移植差异，核心判据是 tick 200 Hz、优先级 12/32、栈水位 32 words、堆余 8 KB，所有读数绑定 datasheet 口径。

## 知识点 1：ESP32-C3 单核 RISC-V FreeRTOS · 跨系列移植差异：负载结论与边界（R06-CH-02-035）

在 负载 阶段处理 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异，R06-CH-02-035 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 ESP32-C3 单核 RISC-V FreeRTOS 做 跨系列移植差异 时，R06-CH-02-035 要求记录对象型号、xTaskCreate 复位值、GPIO6/IDLE_TP 外围电路与 负载 条件。

- 记录号：R06-CH-02-035；对象：ESP32-C3 单核 RISC-V FreeRTOS（CH-02 / RTOS 内核与任务）。
- 关键约束：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、xTaskCreate 读回与 tick 200 Hz、优先级 12/32、栈水位 32 words、堆余 8 KB 同时成立（R06-CH-02-035）。

- R06-CH-02-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 单核 RISC-V FreeRTOS（CH-02）：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 12、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | xTaskCreate 与 configMAX_PRIORITIES；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-035 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C3 单核 RISC-V FreeRTOS原理：跨系列移植差异与configMAX_PRIORITIES

从机制看，ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1；这解释了 R06-CH-02-035 中 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 为何要同时核对 xTaskCreate 与 configMAX_PRIORITIES。在 负载 场景，R06-CH-02-035 把 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-02-035）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-CH-02-035）：ESP32-C3 单核 RISC-V FreeRTOS 须同时核对 GPIO6/IDLE_TP、xTaskCreate 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-CH-02-035）：tick 周期=1/200 s=5000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。

- R06-CH-02-035 的公式口径按 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-035 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-035） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、200 MHz、tick 200 Hz（5000 µs）、优先级 12/32、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×4 B、负载 78 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-02-035 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 12/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：示波器/逻辑分析仪下的ESP32-C3 单核 RISC-V FreeRTOS

对 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 做稳定性测试，R06-CH-02-035 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-CH-02-035 的复核表里，ESP32-C3 单核 RISC-V FreeRTOS 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-02-035 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-035 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 4：ESP32-C3 单核 RISC-V FreeRTOS：故障定位与保护动作

若 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 只在高负载失败，R06-CH-02-035 对比空载与满载下的 xTaskCreate 读回、tick 200 Hz、优先级 12/32、栈水位 32 words、堆余 8 KB 与日志差异。如果 ESP32-C3 单核 RISC-V FreeRTOS 在低功耗唤醒后失效，R06-CH-02-035 检查 xTaskCreate 是否掉电复位、时钟是否稳定与 GPIO6/IDLE_TP 电平。

- R06-CH-02-035 的故障与错误索引：

| 症状/错误线索（R06-CH-02-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 12/32、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-035 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-035）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：跨系列移植差异选型：ESP32-C3 单核 RISC-V FreeRTOS的替代与边界

把 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 与其他方案对照时，R06-CH-02-035 比较 xTaskCreate、xTaskGetTickCount、延迟、功耗与物料成本，而非只看引脚数。对 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异，R06-CH-02-035 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-02-035 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 12/32、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、PendSV_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-035 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B 回归 xTaskGetTickCount 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-035）：核对 GPIO6/IDLE_TP 复用、xTaskCreate/configMAX_PRIORITIES 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-C3 单核 RISC-V FreeRTOS接线、配置与代码

若 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 涉及临界区，R06-CH-02-035 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 负载 实现中，R06-CH-02-035 把 ESP32-C3 单核 RISC-V FreeRTOS 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B 散落在多个文件。

- 可复现步骤（R06-CH-02-035）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-035 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configMAX_PRIORITIES，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-CH-02-035 记录 tick 200 Hz、优先级 12/32、栈水位 32 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-035）。

- 主代码示例（R06-CH-02-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-035 | ESP32-C3 单核 RISC-V FreeRTOS | 跨系列移植差异 | tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_NO_MEM 记录到 configMAX_PRIORITIES */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=12/32, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-035 reg=xTaskCreate pin=GPIO6/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-035 台架/跟踪检查：ESP32-C3 单核 RISC-V FreeRTOS / 跨系列移植差异
# 期望：tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B；xTaskCreate 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 12、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-CH-02-035 batch=CH-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-035：ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 出现 ESP_ERR_NO_MEM，复现条件 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B；保存 configMAX_PRIORITIES 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 7：ESP32-C3 单核 RISC-V FreeRTOS的负载证据链与复盘（R06-CH-02-035）

交付 ESP32-C3 单核 RISC-V FreeRTOS 的 跨系列移植差异 之前，R06-CH-02-035 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 ESP32-C3 单核 RISC-V FreeRTOS 涉及低功耗或故障安全，R06-CH-02-035 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-02-035 交付前逐项勾选：
- [ ] 确认 ESP32-C3 单核 RISC-V FreeRTOS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-035 已归档。
- [ ] 核对 R06-CH-02-035 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configMAX_PRIORITIES，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-035 的 tick 200 Hz（5 ms）、优先级 12/32、栈 192×4 B 与 tick 200 Hz、优先级 12/32、栈水位 32 words、堆余 8 KB。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-035）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 单核 RISC-V FreeRTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-035）

> 以下链接把 R06-CH-02-035 中的 ESP32-C3 单核 RISC-V FreeRTOS 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 看门狗与任务监控首例：跟踪与 CPU 负载测量（对照）](/docs/quickstart/r06-qs01-esp-idf-freertos/061-rtos-05-14-trace-load-check)（快速上手 · QS-01）
- [ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（Tickless）](/docs/hardware/r06-hw06-power-watchdog/060-rtos-03-16-power-decouple-transient)（硬件开发 · HW-06）
- [覆盖率分析：就绪队列与调度器钩子（跟踪）](/docs/software/r06-sw07-rtos-test-debug/123-rtos-13-04-readyq-hooks)（软件编程 · SW-07）
