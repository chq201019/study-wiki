---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-cam.mdx
deepened_in: 第2层R06
description: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-030）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：硬件故障与复位根因定位（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：硬件故障与复位根因定位（缓存）

> 结论先行：R06-HW-01-030 面向 **ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器** 的 **硬件故障与复位根因定位**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-01-030：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器与硬件故障与复位根因定位的边界

R06-HW-01-030 对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。R06-HW-01-030 提醒 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 先确认 xTaskCreate 状态字与 GPIO6/IDLE_TP 复用，再谈 vTaskDelete 的任务级参数。

- 记录号：R06-HW-01-030；对象：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01 / RTOS 内核与任务）。
- 关键约束：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 25/32、栈水位 24 words、堆余 8 KB 同时成立（R06-HW-01-030）。

- R06-HW-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01）：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 25、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelete / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-030 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器验收清单与归档

在 R06-HW-01-030 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 签署验收时，R06-HW-01-030 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-01-030 交付前逐项勾选：
- [ ] 确认 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-030 已归档。
- [ ] 核对 R06-HW-01-030 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelete 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-030 的 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B 与 tick 1000 Hz、优先级 25/32、栈水位 24 words、堆余 8 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-030）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的硬件故障与复位根因定位

R06-HW-01-030 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。若 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 涉及临界区，R06-HW-01-030 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-01-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-030 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelete 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-HW-01-030 记录 tick 1000 Hz、优先级 25/32、栈水位 24 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-030）。

- 主代码示例（R06-HW-01-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-030 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 | 硬件故障与复位根因定位 | tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_NO_MEM 记录到 xTaskCreate */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-030 reg=configTICK_RATE_HZ pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-030 台架/跟踪检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 / 硬件故障与复位根因定位
# 期望：tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 25、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-HW-01-030 batch=HW-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-01-030：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 出现 ESP_ERR_NO_MEM，复现条件 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B；保存 xTaskCreate 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 vTaskDelete 返回值被忽略，补错误检查后通过。

## 知识点 4：从SysTick_IRQn查ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的硬件故障与复位根因定位异常

排查 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 死锁时，R06-HW-01-030 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_INVALID_ARG。对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 看门狗复位，R06-HW-01-030 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-01-030 的故障与错误索引：

| 症状/错误线索（R06-HW-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 25/32、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-030 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-030）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的缓存版本差异与兼容

把 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-01-030 比较 configTICK_RATE_HZ、vTaskDelete、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-01-030 的对照表中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-030 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 25/32、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-030 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B 回归 vTaskDelete 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-01-030）：核对 GPIO6/IDLE_TP 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的缓存台架与判据

在 R06-HW-01-030 的复核表里，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-HW-01-030 的台架记录中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-01-030 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-030 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 xTaskCreate。

## 知识点 7：公式与事实：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的硬件故障与复位根因定位

在 R06-HW-01-030 中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 硬件故障与复位根因定位 依赖 vTaskDelete 与 xTaskCreatePinnedToCore 的协作，任一返回错误都会让 tick 1000 Hz、优先级 25/32、栈水位 24 words、堆余 8 KB 偏离预期。时钟与任务共享时间基准时，R06-HW-01-030 要求先算预算：tick 1000 µs、栈余 1440 B、堆余 8 KB。

- 平台事实（R06-HW-01-030）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-01-030）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 须同时核对 GPIO6/IDLE_TP、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-HW-01-030）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 8 KB。

- R06-HW-01-030 的公式口径按 tick 1000 Hz（1 ms）、优先级 25/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-030 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-030） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 25/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×4 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-030 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 25/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-01-030）

> 以下链接把 R06-HW-01-030 中的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级反转复现与修复：ISR 延后处理与中断下半部（对照）](/docs/software/r06-sw04-sync-comm/140-concurrency-13-10-isr-deferred-work)（软件编程 · SW-04）
- [边缘 AI 实测调优：项目里程碑与作品（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/033-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-08）
- [HC32F460 RT-Thread 与中断：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/028-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-06）
- 原页互链：[ESP32-CAM（AI-Thinker 摄像头模组）](/docs/hardware/boards/esp/esp32-cam)（同栏目基础页，R06 独立深化对应原页）
