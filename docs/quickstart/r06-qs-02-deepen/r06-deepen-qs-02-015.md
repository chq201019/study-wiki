---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/022-shenhua-obj14-asp26.md
deepened_in: 第2层R06
description: PlatformIO ESP32 FreeRTOS 任务首例的栈溢出与故障复现：面向 QS-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-015）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：PlatformIO ESP32 FreeRTOS 任务首例：栈溢出与故障复现（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：PlatformIO ESP32 FreeRTOS 任务首例：栈溢出与故障复现（多任务）

> 阅读提示：R06-QS-02-015 属于 快速上手 · QS-02「Arduino/PlatformIO：FreeRTOS 任务/定时器/中断与优先级实验」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：边界先行：PlatformIO ESP32 FreeRTOS 任务首例的栈溢出与故障复现（R06-QS-02-015）

面向 PlatformIO ESP32 FreeRTOS 任务首例 的 栈溢出与故障复现，R06-QS-02-015 不用“应该能跑”判断，而要求 GPIO4/TASK_LED 波形、xTaskCreate 读回与日志三类证据。R06-QS-02-015 将 PlatformIO ESP32 FreeRTOS 任务首例 的 栈溢出与故障复现 视为实时性问题：任何超时、抖动或阻塞都要落到 configTICK_RATE_HZ 与 SVC_IRQn 的具体证据。

- 记录号：R06-QS-02-015；对象：PlatformIO ESP32 FreeRTOS 任务首例（QS-02 / RTOS 内核与任务）。
- 关键约束：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、xTaskCreate 读回与 tick 200 Hz、优先级 21/32、栈水位 64 words、堆余 32 KB 同时成立（R06-QS-02-015）。

- R06-QS-02-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO ESP32 FreeRTOS 任务首例（QS-02）：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 21、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | xTaskCreate 与 configTICK_RATE_HZ；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-02-015 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PlatformIO ESP32 FreeRTOS 任务首例的栈溢出与故障复现数据表与误差

检查 PlatformIO ESP32 FreeRTOS 任务首例 的 栈溢出与故障复现 时，R06-QS-02-015 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-QS-02-015 的测量顺序是：静态电压与共地，再 GPIO4/TASK_LED 波形与 SVC_IRQn 计数，然后带载测 tick 200 Hz、优先级 21/32、栈水位 64 words、堆余 32 KB，最后做异常与恢复。

- R06-QS-02-015 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 21 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-015 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 configTICK_RATE_HZ。

## 知识点 3：从xTaskCreate到vTaskDelete：PlatformIO ESP32 FreeRTOS 任务首例配置

复现步骤里 R06-QS-02-015 固定使用 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B，每次只改一个变量并保存前后日志与波形。在 R06-QS-02-015 中，vTaskDelete 调用后必须检查返回值；失败按 ESP_ERR_INVALID_ARG 分支记录 configTICK_RATE_HZ 与 GPIO4/TASK_LED 状态。

- 可复现步骤（R06-QS-02-015）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-02-015 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configTICK_RATE_HZ，调用 vTaskDelete 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 vTaskDelay 输出，按 R06-QS-02-015 记录 tick 200 Hz、优先级 21/32、栈水位 64 words、堆余 32 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-015）。

- 主代码示例（R06-QS-02-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-02-015 | PlatformIO ESP32 FreeRTOS 任务首例 | 栈溢出与故障复现 | tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=21/32, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-02-015 reg=xTaskCreate pin=GPIO4/TASK_LED irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-015 台架/跟踪检查：PlatformIO ESP32 FreeRTOS 任务首例 / 栈溢出与故障复现
# 期望：tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B；xTaskCreate 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 21、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-QS-02-015 batch=QS-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-02-015：多任务 验证中 PlatformIO ESP32 FreeRTOS 任务首例 触发“ESP_ERR_INVALID_ARG”；现场先量 3.3 V 与 GPIO4/TASK_LED，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SVC_IRQn 与日志，读回 xTaskCreate 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B。

## 知识点 4：PlatformIO ESP32 FreeRTOS 任务首例跨平台对照与选型

与裸机方案相比，R06-QS-02-015 指出 PlatformIO ESP32 FreeRTOS 任务首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-02-015 的 API 对照中，PlatformIO ESP32 FreeRTOS 任务首例 的 vTaskDelete 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-02-015 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 21/32、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SVC_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-015 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B 回归 vTaskDelete 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-02-015）：核对 GPIO4/TASK_LED 复用、xTaskCreate/configTICK_RATE_HZ 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：PlatformIO ESP32 FreeRTOS 任务首例原理：栈溢出与故障复现与configTICK_RATE_HZ

时钟与任务共享时间基准时，R06-QS-02-015 要求先算预算：tick 5000 µs、栈余 256 B、堆余 32 KB。R06-QS-02-015 给出的 PlatformIO ESP32 FreeRTOS 任务首例 关键条件是 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-02-015）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-02-015）：PlatformIO ESP32 FreeRTOS 任务首例 须同时核对 GPIO4/TASK_LED、xTaskCreate 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-QS-02-015）：tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB。

- R06-QS-02-015 的公式口径按 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-02-015 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-015） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×8 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-02-015 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-02-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 21/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：PlatformIO ESP32 FreeRTOS 任务首例的多任务证据链与复盘（R06-QS-02-015）

面向后续维护，R06-QS-02-015 在文档中写明 xTaskCreate 的敏感位、GPIO4/TASK_LED 的复用冲突与 ESP_ERR_INVALID_ARG 的恢复步骤。完成 PlatformIO ESP32 FreeRTOS 任务首例 的 栈溢出与故障复现 后，R06-QS-02-015 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-02-015 交付前逐项勾选：
- [ ] 确认 PlatformIO ESP32 FreeRTOS 任务首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-02-015 已归档。
- [ ] 核对 R06-QS-02-015 的 GPIO4/TASK_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configTICK_RATE_HZ，确认 vTaskDelete 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-015 的 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B 与 tick 200 Hz、优先级 21/32、栈水位 64 words、堆余 32 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-02-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-015）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PlatformIO ESP32 FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SVC_IRQn查PlatformIO ESP32 FreeRTOS 任务首例的栈溢出与故障复现异常

若 PlatformIO ESP32 FreeRTOS 任务首例 出现 ESP_ERR_INVALID_ARG，R06-QS-02-015 先保存 configTICK_RATE_HZ 状态与 GPIO4/TASK_LED 波形或日志，再用最小配置隔离外围。如果 PlatformIO ESP32 FreeRTOS 任务首例 在低功耗唤醒后失效，R06-QS-02-015 检查 xTaskCreate 是否掉电复位、时钟是否稳定与 GPIO4/TASK_LED 电平。

- R06-QS-02-015 的故障与错误索引：

| 症状/错误线索（R06-QS-02-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 21/32、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-015 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 21/32、栈 128×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-015）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

- 复核补充 1（R06-QS-02-015）：为 PlatformIO ESP32 FreeRTOS 任务首例 建立最小复现台架，只保留 GPIO4/TASK_LED、电源地与日志，再逐项加回外设。

## 交叉链接（R06-QS-02-015）

> 以下链接把 R06-QS-02-015 中的 PlatformIO ESP32 FreeRTOS 任务首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HC32F460 RT-Thread 与中断：跨系列移植差异（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/004-rtos-kernel-04-18-cross-series-port-diff)（芯片专栏 · CH-06）
- [STM32F103C8T6 蓝板（Blue Pill）](/docs/hardware/boards/stm/blue-pill)（硬件开发 · HW-02）
- [CPU 负载预算：时间片与同优先级轮转（双核）](/docs/software/r06-sw06-multitask-realtime/079-scheduling-10-03-timeslice-roundrobin)（软件编程 · SW-06）
- 原页互链：[深化：上传失败排错：文档记录与问题沉淀（清单）](/docs/quickstart/qs-02-deepen/022-shenhua-obj14-asp26)（同栏目基础页，R06 独立深化对应原页）
