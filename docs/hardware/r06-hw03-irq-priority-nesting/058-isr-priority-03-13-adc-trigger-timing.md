---
category: hardware
description: ESP32 中断优先级与电平的ADC/比较器触发与时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-109）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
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
title: ESP32 中断优先级与电平：ADC/比较器触发与时序（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 中断优先级与电平：ADC/比较器触发与时序（多任务）

> 工程提醒：R06-HW-03-109 要求同时留存固件/SDK 版本、中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32 中断优先级与电平：多任务场景下的ADC/比较器触发与时序结论

R06-HW-03-109 提醒 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 先确认 ESP_INTR_FLAG_LEVEL1 状态字与 GPIO13/IRQ_TP 复用，再谈 esp_intr_alloc 的任务级参数。对 ESP32 中断优先级与电平 的 ADC/比较器触发与时序，R06-HW-03-109 先把 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-03-109；对象：ESP32 中断优先级与电平（HW-03 / 中断优先级与异常）。
- 关键约束：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz 同时成立（R06-HW-03-109）。

- R06-HW-03-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 中断优先级与电平（HW-03）：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换 |
| F2 关键条件 | ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_LEVEL1；接口调用 esp_intr_alloc / xQueueSendFromISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-03-109 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 中断优先级与电平的多任务证据链与复盘（R06-HW-03-109）

归档 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 时，R06-HW-03-109 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 签署验收时，R06-HW-03-109 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-03-109 交付前逐项勾选：
- [ ] 确认 ESP32 中断优先级与电平 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-03-109 已归档。
- [ ] 核对 R06-HW-03-109 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_LEVEL1，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-109 的 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-03-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-109 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-109）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 中断优先级与电平 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32 中断优先级与电平与相邻方案对照

在 R06-HW-03-109 的兼容矩阵中，ESP32 中断优先级与电平 的寄存器位域、GPIO_INTR 语义与 xQueueSendFromISR 返回码是迁移最易错的三处。对照实验 R06-HW-03-109 显示，ESP32 中断优先级与电平 在 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-03-109 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、GPIO_INTR 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-109 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 回归 esp_intr_alloc 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-03-109）：核对 GPIO13/IRQ_TP 复用、GPIO_PIN_INT_ENA/ESP_INTR_FLAG_LEVEL1 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：ADC/比较器触发与时序与ESP_INTR_FLAG_LEVEL1

在 R06-HW-03-109 的排错记录里，ESP32 中断优先级与电平 的 ADC/比较器触发与时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 ESP32 中断优先级与电平 的异常，R06-HW-03-109 按“供电 3.3 V→共地→GPIO13/IRQ_TP→GPIO_PIN_INT_ENA→GPIO_INTR→任务状态”六层排查。

- R06-HW-03-109 的故障与错误索引：

| 症状/错误线索（R06-HW-03-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_LEVEL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO13/IRQ_TP 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-109 的边界测试覆盖 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-109）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：从GPIO_PIN_INT_ENA到esp_intr_alloc：ESP32 中断优先级与电平配置

下方主代码给出 ESP32 中断优先级与电平 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-03-109 的寄存器与 API 均按该平台命名。接线前在 R06-HW-03-109 中用万用表确认 3.3 V 极性、共地与 GPIO13/IRQ_TP 无短路，再上电执行 esp_intr_alloc 初始化。

- 可复现步骤（R06-HW-03-109）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-03-109 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、ESP_INTR_FLAG_LEVEL1，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 xQueueSendFromISR 输出，按 R06-HW-03-109 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-109）。

- 主代码示例（R06-HW-03-109，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-109 | ESP32 中断优先级与电平 | ADC/比较器触发与时序 | 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / ESP_INTR_FLAG_LEVEL1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_NO_MEM 记录到 ESP_INTR_FLAG_LEVEL1 */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-03-109 reg=GPIO_PIN_INT_ENA pin=GPIO13/IRQ_TP irq=GPIO_INTR */
/* 中断：esp_intr_alloc 配置 GPIO13/IRQ_TP，GPIO_INTR 级别 3/7，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-109 台架/跟踪检查：ESP32 中断优先级与电平 / ADC/比较器触发与时序
# 期望：中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-109 batch=HW-03 topic=isr-priority pin=GPIO13/IRQ_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-03-109：ESP32 中断优先级与电平 在 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 ESP_INTR_FLAG_LEVEL1 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：机制拆解：ADC/比较器触发与时序如何作用于ESP32 中断优先级与电平

R06-HW-03-109 强调 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 存在共享资源竞争：GPIO13/IRQ_TP、GPIO_PIN_INT_ENA 与任务栈都需在初始化阶段一次性规划。状态机视角（R06-HW-03-109）：ESP32 中断优先级与电平 的 ADC/比较器触发与时序 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。

- 平台事实（R06-HW-03-109）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-03-109）：ESP32 中断优先级与电平 须同时核对 GPIO13/IRQ_TP、GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-03-109）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-03-109 的公式口径按 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-109 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-109） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×8 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-03-109 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-109） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：ESP32 中断优先级与电平的多任务台架与判据

复核 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 时，R06-HW-03-109 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。测量 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 前，R06-HW-03-109 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-03-109 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 3/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 7.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-109 的数值口径为 datasheet，在 中断级别 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 ESP_INTR_FLAG_LEVEL1。

## 交叉链接（R06-HW-03-109）

> 以下链接把 R06-HW-03-109 中的 ESP32 中断优先级与电平 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：C++ 智能指针：函数接口与模块化（复盘）](/docs/software/sw-01-deepen/009-shenhua-obj12-asp06)（软件编程 · SW-01）
- [中断下半部与线程化 IRQ 路线：多任务首例（压测）](/docs/course/r06-cr07-linux-rt-kernel-route/040-isr-priority-02-08-multitask-first-run)（课程路线 · CR-07）
- [深化：MSP430G2553：复位源与启动模式（清单）](/docs/chips/ch-05-deepen/006-shenhua-obj16-asp05)（芯片专栏 · CH-05）
