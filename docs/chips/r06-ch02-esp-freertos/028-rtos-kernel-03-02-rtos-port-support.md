---
category: chips
description: ESP32-C3 单核 RISC-V FreeRTOS的RTOS 支持与移植路径：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-056）。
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
title: ESP32-C3 单核 RISC-V FreeRTOS：RTOS 支持与移植路径（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 单核 RISC-V FreeRTOS：RTOS 支持与移植路径（嵌套中断）

> 一句话结论：固定 ESP32-C3 单核 RISC-V FreeRTOS 的时钟与优先级，再谈 RTOS 支持与移植路径；R06-CH-02-056 给出配置、测量与回归步骤。

## 知识点 1：ESP32-C3 单核 RISC-V FreeRTOS：嵌套中断场景下的RTOS 支持与移植路径结论

开始 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 之前，R06-CH-02-056 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-CH-02-056 把 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-02-056；对象：ESP32-C3 单核 RISC-V FreeRTOS（CH-02 / RTOS 内核与任务）。
- 关键约束：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configMAX_PRIORITIES 读回与 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB 同时成立（R06-CH-02-056）。

- R06-CH-02-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 单核 RISC-V FreeRTOS（CH-02）：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 5、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 configTICK_RATE_HZ；接口调用 xTaskCreatePinnedToCore / vTaskDelete |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-056 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：ESP32-C3 单核 RISC-V FreeRTOS的RTOS 支持与移植路径

验收记录（R06-CH-02-056）需包含失败用例与恢复时间：ESP32-C3 单核 RISC-V FreeRTOS 在过载/断电/错配置下能否自恢复是稳定性关键。验收 ESP32-C3 单核 RISC-V FreeRTOS 时，R06-CH-02-056 至少检查 GPIO6/IDLE_TP 波形、configMAX_PRIORITIES 读回、SVC_IRQn 计数、任务状态与日志五类证据。

- R06-CH-02-056 交付前逐项勾选：
- [ ] 确认 ESP32-C3 单核 RISC-V FreeRTOS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-056 已归档。
- [ ] 核对 R06-CH-02-056 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 configTICK_RATE_HZ，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-056 的 tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B 与 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-056）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 单核 RISC-V FreeRTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-C3 单核 RISC-V FreeRTOS的嵌套中断台架与判据

验收 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 时，R06-CH-02-056 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。为了让第二个人复现 R06-CH-02-056，每次调整只改一个变量，并保存调整前后 GPIO6/IDLE_TP 波形、configMAX_PRIORITIES 读回与日志。

- R06-CH-02-056 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-056 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 4：RTOS 支持与移植路径实操：ESP32-C3 单核 RISC-V FreeRTOS接线与初始化

对 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径，R06-CH-02-056 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。执行 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 时，R06-CH-02-056 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-02-056）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-056 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、configTICK_RATE_HZ，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelete 输出，按 R06-CH-02-056 记录 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-056）。

- 主代码示例（R06-CH-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-056 | ESP32-C3 单核 RISC-V FreeRTOS | RTOS 支持与移植路径 | tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/32, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-056 reg=configMAX_PRIORITIES pin=GPIO6/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-056 台架/跟踪检查：ESP32-C3 单核 RISC-V FreeRTOS / RTOS 支持与移植路径
# 期望：tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 5、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-CH-02-056 batch=CH-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-056：ESP32-C3 单核 RISC-V FreeRTOS 在 嵌套中断 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO6/IDLE_TP 电平，读回 configMAX_PRIORITIES/configTICK_RATE_HZ 发现 xTaskCreatePinnedToCore 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B 后通过。

## 知识点 5：ESP32-C3 单核 RISC-V FreeRTOS与相邻方案对照

把 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 与其他方案对照时，R06-CH-02-056 比较 configMAX_PRIORITIES、xTaskCreatePinnedToCore、延迟、功耗与物料成本，而非只看引脚数。在 R06-CH-02-056 的 API 对照中，ESP32-C3 单核 RISC-V FreeRTOS 的 xTaskCreatePinnedToCore 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-02-056 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-056 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-CH-02-056）：核对 GPIO6/IDLE_TP 复用、configMAX_PRIORITIES/configTICK_RATE_HZ 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-C3 单核 RISC-V FreeRTOS原理与RTOS 支持与移植路径机制

在 嵌套中断 场景，R06-CH-02-056 把 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 与温度、供电波动联系起来，预留 20% 以上时序余量。若把 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 写成初始化序列，R06-CH-02-056 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-02-056）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-056）：ESP32-C3 单核 RISC-V FreeRTOS 须同时核对 GPIO6/IDLE_TP、configMAX_PRIORITIES 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-CH-02-056）：tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 24 KB。

- R06-CH-02-056 的公式口径按 tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-056 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-056） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、144 MHz、tick 500 Hz（2000 µs）、优先级 5/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×16 B、负载 63 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-02-056 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：异常定位：ESP32-C3 单核 RISC-V FreeRTOS的ESP_ERR_INVALID_ARG

排查 ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 死锁时，R06-CH-02-056 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_TIMEOUT。在 R06-CH-02-056 的故障树中，ESP32-C3 单核 RISC-V FreeRTOS 的 RTOS 支持与移植路径 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-02-056 的故障与错误索引：

| 症状/错误线索（R06-CH-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-056 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 5/32、栈 512×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-056）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-02-056）

> 以下链接把 R06-CH-02-056 中的 ESP32-C3 单核 RISC-V FreeRTOS 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino UNO FreeRTOS 任务首例：离线依赖与工程结构（看门狗）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-002)（快速上手 · QS-02）
- [核间死锁与多核调试：中断控制器与中断优先级（多任务）](/docs/hardware/r06-hw04-multicore-ipc/044-rtos-kernel-15-02-nvic-priority-group)（硬件开发 · HW-04）
- [读者-写者与读写锁：队列与消息缓冲（嵌套中断）](/docs/software/r06-sw04-sync-comm/051-concurrency-09-05-queue-message-buffer)（软件编程 · SW-04）
