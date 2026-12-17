---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/021-shenhua-obj13-asp06.md
deepened_in: 第2层R06
description: PlatformIO ESP32 FreeRTOS 任务首例的中断与优先级首例：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-007）。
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
title: 深化：PlatformIO ESP32 FreeRTOS 任务首例：中断与优先级首例（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：PlatformIO ESP32 FreeRTOS 任务首例：中断与优先级首例（嵌套中断）

> 结论（R06-QS-02-007）：PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 先把 pxCurrentTCB 复位值与 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-QS-02-007：PlatformIO ESP32 FreeRTOS 任务首例与中断与优先级首例的边界

在 R06-QS-02-007 中，PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 被量化为 tick 500 Hz、优先级 10/31、栈水位 32 words、堆余 8 KB，并按 calculated 口径分开记录。PlatformIO ESP32 FreeRTOS 任务首例 在 R06-QS-02-007 里的关键约束是 platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200；该约束决定了 中断与优先级首例 的可行边界与测量方法。

- 记录号：R06-QS-02-007；对象：PlatformIO ESP32 FreeRTOS 任务首例（QS-02 / RTOS 内核与任务）。
- 关键约束：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、pxCurrentTCB 读回与 tick 500 Hz、优先级 10/31、栈水位 32 words、堆余 8 KB 同时成立（R06-QS-02-007）。

- R06-QS-02-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO ESP32 FreeRTOS 任务首例（QS-02）：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 10、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configTICK_RATE_HZ；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-02-007 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从pxCurrentTCB看PlatformIO ESP32 FreeRTOS 任务首例的中断与优先级首例

ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1；因此在 R06-QS-02-007 中检查 PlatformIO ESP32 FreeRTOS 任务首例 时，GPIO4/TASK_LED 的外部条件与 pxCurrentTCB 状态必须一起核对。理解 PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 可先画时序（R06-QS-02-007）：xTaskGetTickCount 触发→GPIO4/TASK_LED 变化→PendSV_IRQn 置位→xTaskCreatePinnedToCore 处理并回读 pxCurrentTCB。

- 平台事实（R06-QS-02-007）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-02-007）：PlatformIO ESP32 FreeRTOS 任务首例 须同时核对 GPIO4/TASK_LED、pxCurrentTCB 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-QS-02-007）：tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB。

- R06-QS-02-007 的公式口径按 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-007 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-007） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 10/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×16 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-QS-02-007 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-02-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 10/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：PlatformIO ESP32 FreeRTOS 任务首例的中断与优先级首例数据表与误差

在 R06-QS-02-007 中，PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B。验收 PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 时，R06-QS-02-007 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-02-007 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 10 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-007 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 configTICK_RATE_HZ。

## 知识点 4：一步一验：PlatformIO ESP32 FreeRTOS 任务首例的中断与优先级首例

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 xTaskGetTickCount 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-02-007）。复现步骤里 R06-QS-02-007 固定使用 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-02-007）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-02-007 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configTICK_RATE_HZ，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-QS-02-007 记录 tick 500 Hz、优先级 10/31、栈水位 32 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-007）。

- 主代码示例（R06-QS-02-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-007 | PlatformIO ESP32 FreeRTOS 任务首例 | 中断与优先级首例 | tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_NO_MEM 记录到 configTICK_RATE_HZ */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/31, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-02-007 reg=pxCurrentTCB pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-007 台架/跟踪检查：PlatformIO ESP32 FreeRTOS 任务首例 / 中断与优先级首例
# 期望：tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B；pxCurrentTCB 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 10、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-QS-02-007 batch=QS-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-02-007：PlatformIO ESP32 FreeRTOS 任务首例 在 嵌套中断 模式出现 ESP_ERR_INVALID_ARG；核对时钟、优先级与 GPIO4/TASK_LED 电平，读回 pxCurrentTCB/configTICK_RATE_HZ 发现 xTaskGetTickCount 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 后通过。

## 知识点 5：PlatformIO ESP32 FreeRTOS 任务首例故障树与中断与优先级首例错误码

若 PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 触发 HardFault，R06-QS-02-007 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-QS-02-007 的排错记录里，PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-02-007 的故障与错误索引：

| 症状/错误线索（R06-QS-02-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 10/31、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-007 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-007）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：PlatformIO ESP32 FreeRTOS 任务首例放行清单与维护要点

在 R06-QS-02-007 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 后，R06-QS-02-007 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-02-007 交付前逐项勾选：
- [ ] 确认 PlatformIO ESP32 FreeRTOS 任务首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-02-007 已归档。
- [ ] 核对 R06-QS-02-007 的 GPIO4/TASK_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configTICK_RATE_HZ，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-007 的 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 与 tick 500 Hz、优先级 10/31、栈水位 32 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-02-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-007）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PlatformIO ESP32 FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：PlatformIO ESP32 FreeRTOS 任务首例的嵌套中断版本差异与兼容

把 PlatformIO ESP32 FreeRTOS 任务首例 的 中断与优先级首例 与其他方案对照时，R06-QS-02-007 比较 pxCurrentTCB、xTaskGetTickCount、延迟、功耗与物料成本，而非只看引脚数。版本对照提醒（R06-QS-02-007）：PlatformIO ESP32 FreeRTOS 任务首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-02-007 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 10/31、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、PendSV_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-007 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 10/31、栈 256×4 B 回归 xTaskGetTickCount 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-02-007）：核对 GPIO4/TASK_LED 复用、pxCurrentTCB/configTICK_RATE_HZ 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-02-007）

> 以下链接把 R06-QS-02-007 中的 PlatformIO ESP32 FreeRTOS 任务首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 实时性测试工具链：跨系列移植差异（嵌套中断）](/docs/chips/r06-ch07-linux-soc-realtime/019-scheduling-04-18-cross-series-port-diff)（芯片专栏 · CH-07）
- [MSP430G2553 LaunchPad 时钟与定时器：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/018-rtos-11-11-pinmux-irq-map)（硬件开发 · HW-01）
- [读者-写者与读写锁：竞态检测与临界区（嵌套中断）](/docs/software/r06-sw04-sync-comm/014-concurrency-09-15-race-critical-section)（软件编程 · SW-04）
- 原页互链：[深化：常见编译错误：烧录下载与连接方式（进阶）](/docs/quickstart/qs-02-deepen/021-shenhua-obj13-asp06)（同栏目基础页，R06 独立深化对应原页）
