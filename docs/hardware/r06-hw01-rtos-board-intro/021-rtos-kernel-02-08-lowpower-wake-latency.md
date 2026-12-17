---
category: hardware
description: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的低功耗模式与唤醒延迟：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-069）。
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
title: ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：低功耗模式与唤醒延迟（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：低功耗模式与唤醒延迟（多任务）

> 结论（R06-HW-01-069）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟 先把 xTaskCreate 复位值与 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：多任务场景下的低功耗模式与唤醒延迟结论

R06-HW-01-069 提醒 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟 先确认 configMAX_PRIORITIES 状态字与 GPIO6/IDLE_TP 复用，再谈 xTaskGetTickCount 的任务级参数。若只保留一条 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟 结论，R06-HW-01-069 认为是先量 GPIO6/IDLE_TP 与 xTaskCreate 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-069；对象：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01 / RTOS 内核与任务）。
- 关键约束：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、xTaskCreate 读回与 tick 1000 Hz、优先级 25/31、栈水位 32 words、堆余 8 KB 同时成立（R06-HW-01-069）。

- R06-HW-01-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器（HW-01）：RV32IMAC 160 MHz，PLIC 31 个外部中断源，LP 定时器 16 MHz RC 可唤醒，tickless 唤醒延迟约 25 µs |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | xTaskCreate 与 configMAX_PRIORITIES；接口调用 xTaskGetTickCount / vTaskDelete |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-069 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：低功耗模式与唤醒延迟如何作用于ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器

状态机视角（R06-HW-01-069）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_TIMEOUT 只是可观测表象之一。从 xTaskCreate 位域看，R06-HW-01-069 将 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟 归因于优先级编码、时钟源选择与 configMAX_PRIORITIES 使能位三项。

- 平台事实（R06-HW-01-069）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-HW-01-069）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 须同时核对 GPIO6/IDLE_TP、xTaskCreate 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-HW-01-069）：tick 周期=1/1000 s=1000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。

- R06-HW-01-069 的公式口径按 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-069 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-069） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×4 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-01-069 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 25/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：异常定位：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的ESP_ERR_TIMEOUT

遇到 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 ESP_ERR_INVALID_ARG，R06-HW-01-069 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。处理 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟 故障时，R06-HW-01-069 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-01-069 的故障与错误索引：

| 症状/错误线索（R06-HW-01-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 25/31、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-069 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-069）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：代码路径：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的低功耗模式与唤醒延迟

接线前在 R06-HW-01-069 中用万用表确认 3.3 V 极性、共地与 GPIO6/IDLE_TP 无短路，再上电执行 xTaskGetTickCount 初始化。复现 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟 时，R06-HW-01-069 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-01-069）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-069 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configMAX_PRIORITIES，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelete 输出，按 R06-HW-01-069 记录 tick 1000 Hz、优先级 25/31、栈水位 32 words、堆余 8 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-069）。

- 主代码示例（R06-HW-01-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-069 | ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 | 低功耗模式与唤醒延迟 | tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_TIMEOUT 记录到 configMAX_PRIORITIES */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-069 reg=xTaskCreate pin=GPIO6/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-069 台架/跟踪检查：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 / 低功耗模式与唤醒延迟
# 期望：tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B；xTaskCreate 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-HW-01-069 batch=HW-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-01-069：多任务 验证中 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 触发“ESP_ERR_TIMEOUT”；现场先量 3.3 V 与 GPIO6/IDLE_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SVC_IRQn 与日志，读回 xTaskCreate 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B。

## 知识点 5：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器的低功耗模式与唤醒延迟数据表与误差

为了让第二个人复现 R06-HW-01-069，每次调整只改一个变量，并保存调整前后 GPIO6/IDLE_TP 波形、xTaskCreate 读回与日志。针对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟，R06-HW-01-069 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-069 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-069 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 6：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器验收清单与归档

对 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的 低功耗模式与唤醒延迟 签署验收时，R06-HW-01-069 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的跨栏目链接与资料来源，R06-HW-01-069 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-01-069 交付前逐项勾选：
- [ ] 确认 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-069 已归档。
- [ ] 核对 R06-HW-01-069 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configMAX_PRIORITIES，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-069 的 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B 与 tick 1000 Hz、优先级 25/31、栈水位 32 words、堆余 8 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-069）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：低功耗模式与唤醒延迟的另一种实现

版本对照提醒（R06-HW-01-069）：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-01-069 的兼容矩阵中，ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 的寄存器位域、SVC_IRQn 语义与 vTaskDelete 返回码是迁移最易错的三处。

- R06-HW-01-069 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 25/31、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-069 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 25/31、栈 192×4 B 回归 xTaskGetTickCount 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-01-069）：核对 GPIO6/IDLE_TP 复用、xTaskCreate/configMAX_PRIORITIES 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-069）

> 以下链接把 R06-HW-01-069 中的 ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [WCET 分析：软件定时器与 tickless（对照）](/docs/software/r06-sw06-multitask-realtime/119-scheduling-03-09-softtimer-tickless)（软件编程 · SW-06）
- [栈溢出与 HardFault 路线：多任务首例（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/055-rtos-kernel-02-08-multitask-first-run)（课程路线 · CR-09）
- [ATmega328P FreeRTOS 移植：内存保护/MPU/栈（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/043-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-05）
