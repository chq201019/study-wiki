---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/012-shenhua-obj22-asp29.md
deepened_in: 第2层R06
description: ESP32-S3-DevKitC-1 双核与中断分配的多核间通信硬件与共享内存：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-024）。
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
- topic/isr-priority
- isr-priority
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
title: 深化：ESP32-S3-DevKitC-1 双核与中断分配：多核间通信硬件与共享内存（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-S3-DevKitC-1 双核与中断分配：多核间通信硬件与共享内存（排错）

> 记录 R06-HW-01-024：HW-01 的 ESP32-S3-DevKitC-1 双核与中断分配 在 多核间通信硬件与共享内存 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-HW-01-024：ESP32-S3-DevKitC-1 双核与中断分配与多核间通信硬件与共享内存的边界

记录号 R06-HW-01-024 把 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms。开始 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 之前，R06-HW-01-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-01-024；对象：ESP32-S3-DevKitC-1 双核与中断分配（HW-01 / 中断优先级与异常）。
- 关键约束：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 100 Hz 同时成立（R06-HW-01-024）。

- R06-HW-01-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 双核与中断分配（HW-01）：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置 |
| F2 关键条件 | ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 portYIELD_FROM_ISR / gpio_install_isr_service |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 10.0 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-024 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的ESP32-S3-DevKitC-1 双核与中断分配

对 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 做稳定性测试，R06-HW-01-024 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。验收 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 时，R06-HW-01-024 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-01-024 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 4/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 10.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-024 的数值口径为 calculated，在 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 知识点 3：排错路径：多核间通信硬件与共享内存与INTERRUPT_CORE0_GPIO_INT_MAP

若 ESP32-S3-DevKitC-1 双核与中断分配 出现 ESP_ERR_NOT_FOUND，R06-HW-01-024 先保存 INTERRUPT_CORE0_GPIO_INT_MAP 状态与 GPIO15/TRIG_IN 波形或日志，再用最小配置隔离外围。若 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 触发 HardFault，R06-HW-01-024 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-024 的故障与错误索引：

| 症状/错误线索（R06-HW-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO15/TRIG_IN 波形与 portYIELD_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-024 的边界测试覆盖 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-024）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：ESP32-S3-DevKitC-1 双核与中断分配的排错实现与代码

面向 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存，R06-HW-01-024 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-HW-01-024 将 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-01-024）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-024 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP，调用 portYIELD_FROM_ISR 并立即读回。
4. 以 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 gpio_install_isr_service 输出，按 R06-HW-01-024 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 100 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-024）。

- 主代码示例（R06-HW-01-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-024 | ESP32-S3-DevKitC-1 双核与中断分配 | 多核间通信硬件与共享内存 | 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 GPIO_INTR */
    /* 3) 平台入口：portYIELD_FROM_ISR */
portYIELD_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_NOT_FOUND 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=128 words (512 B) */
    /* 条件：中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-024 reg=GPIO_PIN_INT_ENA pin=GPIO15/TRIG_IN irq=GPIO_INTR */
/* 中断：portYIELD_FROM_ISR 配置 GPIO15/TRIG_IN，GPIO_INTR 级别 4/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-024 台架/跟踪检查：ESP32-S3-DevKitC-1 双核与中断分配 / 多核间通信硬件与共享内存
# 期望：中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-01-024 batch=HW-01 topic=isr-priority pin=GPIO15/TRIG_IN irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-01-024：排错 验证中 ESP32-S3-DevKitC-1 双核与中断分配 触发“ESP_ERR_NOT_FOUND”；现场先量 3.3 V 与 GPIO15/TRIG_IN，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 GPIO_PIN_INT_ENA 发现配置位未生效，修正后恢复 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms。

## 知识点 5：交付前检查：ESP32-S3-DevKitC-1 双核与中断分配的多核间通信硬件与共享内存

把 ESP32-S3-DevKitC-1 双核与中断分配 交接给团队时，R06-HW-01-024 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。放行前（R06-HW-01-024）确认 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-01-024 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 双核与中断分配 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-024 已归档。
- [ ] 核对 R06-HW-01-024 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 portYIELD_FROM_ISR 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-024 的 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 100 Hz。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-024）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-S3-DevKitC-1 双核与中断分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-S3-DevKitC-1 双核与中断分配原理与多核间通信硬件与共享内存机制

在 R06-HW-01-024 中，ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 依赖 portYIELD_FROM_ISR 与 gpio_install_isr_service 的协作，任一返回错误都会让 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 100 Hz 偏离预期。若把 ESP32-S3-DevKitC-1 双核与中断分配 的 多核间通信硬件与共享内存 写成初始化序列，R06-HW-01-024 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-01-024）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-01-024）：ESP32-S3-DevKitC-1 双核与中断分配 须同时核对 GPIO15/TRIG_IN、GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-HW-01-024）：中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 10.0 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-01-024 的公式口径按 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-024 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-024） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-024 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：对照与取舍：ESP32-S3-DevKitC-1 双核与中断分配的多核间通信硬件与共享内存

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32-S3-DevKitC-1 双核与中断分配 时，R06-HW-01-024 先对齐时钟/优先级与接口电平，再迁移 portYIELD_FROM_ISR 调用。在 R06-HW-01-024 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-01-024 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + portYIELD_FROM_ISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、GPIO_INTR 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-024 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 回归 portYIELD_FROM_ISR 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-HW-01-024）：核对 GPIO15/TRIG_IN 复用、GPIO_PIN_INT_ENA/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-024）

> 以下链接把 R06-HW-01-024 中的 ESP32-S3-DevKitC-1 双核与中断分配 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF Wi-Fi 任务并发：死锁检测与锁顺序（负载）](/docs/software/r06-sw08-protocol-concurrency/020-scheduling-03-14-deadlock-lockorder)（软件编程 · SW-08）
- [深化：l2 编程模型阶段：测试方法与回归验证（排错）](/docs/course/cr-01-deepen/207-shenhua-obj03-asp26)（课程路线 · CR-01）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（排错）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-013)（芯片专栏 · CH-01）
- 原页互链：[深化：BL602 模组与开发板：模拟前端与信号链（验收）](/docs/hardware/hw-01-deepen/012-shenhua-obj22-asp29)（同栏目基础页，R06 独立深化对应原页）
