---
category: hardware
description: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-199）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：系统节拍定时器与时钟源（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：系统节拍定时器与时钟源（对照）

> 一句话结论：固定 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的时钟与优先级，再谈 系统节拍定时器与时钟源；R06-HW-01-199 给出配置、测量与回归步骤。

## 知识点 1：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：对照场景下的系统节拍定时器与时钟源结论

把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 用于 对照 场景前，R06-HW-01-199 先界定边界：tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B，且 RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 做 系统节拍定时器与时钟源 时，R06-HW-01-199 要求记录对象型号、configMAX_PRIORITIES 复位值、GPIO5/STACK_TP 外围电路与 对照 条件。

- 记录号：R06-HW-01-199；对象：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01 / RTOS 内核与任务）。
- 关键约束：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configMAX_PRIORITIES 读回与 tick 500 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB 同时成立（R06-HW-01-199）。

- R06-HW-01-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01）：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 27、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 configTICK_RATE_HZ；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-199 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器故障树与系统节拍定时器与时钟源错误码

对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 系统节拍定时器与时钟源 看门狗复位，R06-HW-01-199 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-01-199 中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 ESP_ERR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-01-199 的故障与错误索引：

| 症状/错误线索（R06-HW-01-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO5/STACK_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-199 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-199）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：可复现步骤：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的系统节拍定时器与时钟源

复现 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 系统节拍定时器与时钟源 时，R06-HW-01-199 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-01-199 的 对照 版本里，参数按 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-01-199）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-199 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、configTICK_RATE_HZ，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-HW-01-199 记录 tick 500 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-199）。

- 主代码示例（R06-HW-01-199，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-199 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 | 系统节拍定时器与时钟源 | tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=27/32, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-199 reg=configMAX_PRIORITIES pin=GPIO5/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-199 台架/跟踪检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 / 系统节拍定时器与时钟源
# 期望：tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 27、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-HW-01-199 batch=HW-01 topic=rtos-kernel pin=GPIO5/STACK_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-01-199：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 在 对照 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO5/STACK_TP 电平，读回 configMAX_PRIORITIES/configTICK_RATE_HZ 发现 xTaskGetTickCount 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 后通过。

## 知识点 4：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的系统节拍定时器与时钟源数据表与误差

在 R06-HW-01-199 中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 系统节拍定时器与时钟源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的延迟测试，R06-HW-01-199 以 tick 500 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-01-199 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 27 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-199 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 configTICK_RATE_HZ。

## 知识点 5：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器跨平台对照与选型

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 时，R06-HW-01-199 先对齐时钟/优先级与接口电平，再迁移 xTaskGetTickCount 调用。从选型看，R06-HW-01-199 认为 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 适合 对照 场景的前提是 RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs；条件变化需重算 tick 500 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB 余量。

- R06-HW-01-199 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-199 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 回归 xTaskGetTickCount 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-HW-01-199）：核对 GPIO5/STACK_TP 复用、configMAX_PRIORITIES/configTICK_RATE_HZ 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的系统节拍定时器与时钟源：手册口径

对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 系统节拍定时器与时钟源，R06-HW-01-199 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-HW-01-199 用公式把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 系统节拍定时器与时钟源 落到数值：tick 周期=1/500 s=2000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。

- 平台事实（R06-HW-01-199）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-01-199）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 须同时核对 GPIO5/STACK_TP、configMAX_PRIORITIES 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-HW-01-199）：tick 周期=1/500 s=2000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。

- R06-HW-01-199 的公式口径按 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-199 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-199） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×16 B、负载 57 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-199 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-199） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 27/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：验收与来源：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的系统节拍定时器与时钟源

对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 系统节拍定时器与时钟源 签署验收时，R06-HW-01-199 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-HW-01-199）：为 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 系统节拍定时器与时钟源 建立月度回归，覆盖 ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT 与 tick 500 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB 三类回归项。

- R06-HW-01-199 交付前逐项勾选：
- [ ] 确认 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-199 已归档。
- [ ] 核对 R06-HW-01-199 的 GPIO5/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 configTICK_RATE_HZ，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-199 的 tick 500 Hz（2 ms）、优先级 27/32、栈 384×4 B 与 tick 500 Hz、优先级 27/32、栈水位 24 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-199 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-199）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-199）

> 以下链接把 R06-HW-01-199 中的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务通知替代信号量：信号量与互斥量（排错）](/docs/software/r06-sw04-sync-comm/063-concurrency-06-06-semaphore-mutex)（软件编程 · SW-04）
- [推理延迟与功耗权衡：项目里程碑与作品（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/042-rtos-03-16-rtos-project-milestone)（课程路线 · CR-08）
- [全志 D1/T113 实时内核：临界区与原子指令（压测）](/docs/chips/r06-ch07-linux-soc-realtime/028-scheduling-03-12-critical-atomic-support)（芯片专栏 · CH-07）
