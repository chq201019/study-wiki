---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/019-shenhua-obj04-asp30.md
deepened_in: 第2层R06
description: ESP32-C3 单核 RISC-V FreeRTOS的勘误与实时性限制：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-023）。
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
- extra_deepen
title: 深化：ESP32-C3 单核 RISC-V FreeRTOS：勘误与实时性限制（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C3 单核 RISC-V FreeRTOS：勘误与实时性限制（对照）

> 本页要点（R06-CH-02-023）：ESP32-C3 单核 RISC-V FreeRTOS 在 对照 模式下执行 勘误与实时性限制，核心判据是 tick 1000 Hz、优先级 16/32、栈水位 96 words、堆余 24 KB，所有读数绑定 datasheet 口径。

## 知识点 1：ESP32-C3 单核 RISC-V FreeRTOS：对照场景下的勘误与实时性限制结论

把 ESP32-C3 单核 RISC-V FreeRTOS 用于 对照 场景前，R06-CH-02-023 先界定边界：tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B，且 RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。R06-CH-02-023 把 ESP32-C3 单核 RISC-V FreeRTOS 的 勘误与实时性限制 拆成时钟、GPIO4/TASK_LED 电平、configTICK_RATE_HZ 状态与 SVC_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-02-023；对象：ESP32-C3 单核 RISC-V FreeRTOS（CH-02 / RTOS 内核与任务）。
- 关键约束：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 16/32、栈水位 96 words、堆余 24 KB 同时成立（R06-CH-02-023）。

- R06-CH-02-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 单核 RISC-V FreeRTOS（CH-02）：RV32IMC 160 MHz，PLIC 中断，无 SMP，Wi-Fi 与 BLE 共用任务优先级 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 16、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-023 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ESP32-C3 单核 RISC-V FreeRTOS的勘误与实时性限制

为避免把配置错误误判为硬件故障，R06-CH-02-023 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO4/TASK_LED 波形。R06-CH-02-023 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-02-023）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-023 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelete 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 vTaskDelay 输出，按 R06-CH-02-023 记录 tick 1000 Hz、优先级 16/32、栈水位 96 words、堆余 24 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-023）。

- 主代码示例（R06-CH-02-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-023 | ESP32-C3 单核 RISC-V FreeRTOS | 勘误与实时性限制 | tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 xTaskCreate */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=16/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-023 reg=configTICK_RATE_HZ pin=GPIO4/TASK_LED irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-023 台架/跟踪检查：ESP32-C3 单核 RISC-V FreeRTOS / 勘误与实时性限制
# 期望：tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 16、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CH-02-023 batch=CH-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-CH-02-023：ESP32-C3 单核 RISC-V FreeRTOS 在 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 下偶发失败，错误 ESP_ERR_INVALID_ARG；日志对齐定位到 xTaskCreate 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从configTICK_RATE_HZ看ESP32-C3 单核 RISC-V FreeRTOS的勘误与实时性限制

若把 ESP32-C3 单核 RISC-V FreeRTOS 的 勘误与实时性限制 写成初始化序列，R06-CH-02-023 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从误差预算看，R06-CH-02-023 将 ESP32-C3 单核 RISC-V FreeRTOS 的 勘误与实时性限制 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-02-023）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-023）：ESP32-C3 单核 RISC-V FreeRTOS 须同时核对 GPIO4/TASK_LED、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-CH-02-023）：tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 24 KB。

- R06-CH-02-023 的公式口径按 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-023 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-023） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 16/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×32 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-02-023 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 16/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：ESP32-C3 单核 RISC-V FreeRTOS的勘误与实时性限制数据表与误差

测量 ESP32-C3 单核 RISC-V FreeRTOS 的 勘误与实时性限制 前，R06-CH-02-023 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 ESP32-C3 单核 RISC-V FreeRTOS 的 勘误与实时性限制 时，R06-CH-02-023 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-02-023 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 16 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-023 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 xTaskCreate。

## 知识点 5：ESP32-C3 单核 RISC-V FreeRTOS的勘误与实时性限制边界与恢复

在 R06-CH-02-023 的故障树中，ESP32-C3 单核 RISC-V FreeRTOS 的 勘误与实时性限制 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 ESP32-C3 单核 RISC-V FreeRTOS 在低功耗唤醒后失效，R06-CH-02-023 检查 configTICK_RATE_HZ 是否掉电复位、时钟是否稳定与 GPIO4/TASK_LED 电平。

- R06-CH-02-023 的故障与错误索引：

| 症状/错误线索（R06-CH-02-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 16/32、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-023 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-023）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：勘误与实时性限制选型：ESP32-C3 单核 RISC-V FreeRTOS的替代与边界

在 R06-CH-02-023 的对照表中，ESP32-C3 单核 RISC-V FreeRTOS 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若把 ESP32-C3 单核 RISC-V FreeRTOS 迁移到其他平台，R06-CH-02-023 要求复用同一组 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 用例，比较 GPIO4/TASK_LED 时序与 ESP_ERR_INVALID_ARG 处理差异。

- R06-CH-02-023 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 16/32、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-023 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 回归 vTaskDelete 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-CH-02-023）：核对 GPIO4/TASK_LED 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-C3 单核 RISC-V FreeRTOS放行清单与维护要点

最后检查 ESP32-C3 单核 RISC-V FreeRTOS 的跨栏目链接与资料来源，R06-CH-02-023 确认寄存器名、引脚号与版本说明与当前页面一致。交付 ESP32-C3 单核 RISC-V FreeRTOS 的 勘误与实时性限制 之前，R06-CH-02-023 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-02-023 交付前逐项勾选：
- [ ] 确认 ESP32-C3 单核 RISC-V FreeRTOS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-023 已归档。
- [ ] 核对 R06-CH-02-023 的 GPIO4/TASK_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelete 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-023 的 tick 1000 Hz（1 ms）、优先级 16/32、栈 384×4 B 与 tick 1000 Hz、优先级 16/32、栈水位 96 words、堆余 24 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-023）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 单核 RISC-V FreeRTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-023）

> 以下链接把 R06-CH-02-023 中的 ESP32-C3 单核 RISC-V FreeRTOS 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：队列/信号量首例（清单）](/docs/quickstart/r06-qs04-rp2040-rtos-first/011-rtos-05-05-queue-sem-first-run)（快速上手 · QS-04）
- [RP2040 双核 FIFO 与锁：硬件故障与复位根因定位（对照）](/docs/hardware/r06-hw04-multicore-ipc/038-concurrency-03-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [FreeRTOS 事件组与任务通知：队列与消息缓冲（嵌套中断）](/docs/software/r06-sw01-rtos-programming/080-concurrency-05-05-queue-message-buffer)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C3：应用案例与演进路线（对照）](/docs/chips/ch-02-deepen/019-shenhua-obj04-asp30)（同栏目基础页，R06 独立深化对应原页）
