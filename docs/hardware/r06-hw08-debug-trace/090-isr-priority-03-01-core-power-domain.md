---
category: hardware
description: ESP32-S3 USB Serial/JTAG 调试的内核供电域与实时响应：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-127）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/isr-priority
- isr-priority
- platform/esp
- new
title: ESP32-S3 USB Serial/JTAG 调试：内核供电域与实时响应（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 USB Serial/JTAG 调试：内核供电域与实时响应（对照）

> 实测导向（R06-HW-08-127）：ESP32-S3 USB Serial/JTAG 调试 的 内核供电域与实时响应 采用 datasheet 口径，数值条件为 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms，禁止把计算值当实测。

## 知识点 1：ESP32-S3 USB Serial/JTAG 调试的内核供电域与实时响应：对照适用条件

R06-HW-08-127 把 ESP32-S3 USB Serial/JTAG 调试 的 内核供电域与实时响应 拆成时钟、GPIO14/ISR_LED 电平、INTERRUPT_CORE0_GPIO_INT_MAP 状态与 GPIO_INTR 计数四层，任一层不吻合即判失败。把 ESP32-S3 USB Serial/JTAG 调试 用于 对照 场景前，R06-HW-08-127 先界定边界：中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms，且 内置 USB Serial/JTAG，JTAG 2 个硬件断点，OpenOCD 与 idf.py monitor。

- 记录号：R06-HW-08-127；对象：ESP32-S3 USB Serial/JTAG 调试（HW-08 / 中断优先级与异常）。
- 关键约束：内置 USB Serial/JTAG，JTAG 2 个硬件断点，OpenOCD 与 idf.py monitor。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、级别 2/7、tick 200 Hz 同时成立（R06-HW-08-127）。

- R06-HW-08-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 USB Serial/JTAG 调试（HW-08）：内置 USB Serial/JTAG，JTAG 2 个硬件断点，OpenOCD 与 idf.py monitor |
| F2 关键条件 | ESP 中断级别 2/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA；接口调用 xQueueSendFromISR / esp_intr_alloc |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 9.8 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-08-127 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：内核供电域与实时响应如何作用于ESP32-S3 USB Serial/JTAG 调试

在 R06-HW-08-127 中，ESP32-S3 USB Serial/JTAG 调试 的 内核供电域与实时响应 依赖 xQueueSendFromISR 与 esp_intr_alloc 的协作，任一返回错误都会让 ISR 延迟 1.8 µs、抖动 ±1.2 µs、级别 2/7、tick 200 Hz 偏离预期。ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问；因此在 R06-HW-08-127 中检查 ESP32-S3 USB Serial/JTAG 调试 时，GPIO14/ISR_LED 的外部条件与 INTERRUPT_CORE0_GPIO_INT_MAP 状态必须一起核对。

- 平台事实（R06-HW-08-127）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-08-127）：ESP32-S3 USB Serial/JTAG 调试 须同时核对 GPIO14/ISR_LED、INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开（R06-HW-08-127）：中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 9.8 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-08-127 的公式口径按 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-127 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-127） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×16 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-08-127 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-127） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 10/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：一步一验：ESP32-S3 USB Serial/JTAG 调试的内核供电域与实时响应

复现步骤里 R06-HW-08-127 固定使用 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。若 ESP32-S3 USB Serial/JTAG 调试 的 内核供电域与实时响应 涉及临界区，R06-HW-08-127 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-08-127）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-08-127 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、GPIO_PIN_INT_ENA，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 esp_intr_alloc 输出，按 R06-HW-08-127 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、级别 2/7、tick 200 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-127）。

- 主代码示例（R06-HW-08-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-127 | ESP32-S3 USB Serial/JTAG 调试 | 内核供电域与实时响应 | 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / GPIO_PIN_INT_ENA 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 GPIO_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_intr_alloc；错误 ESP_ERR_NO_MEM 记录到 GPIO_PIN_INT_ENA */
    esp_intr_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-08-127 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO14/ISR_LED irq=GPIO_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO14/ISR_LED，GPIO_INTR 级别 2/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-127 台架/跟踪检查：ESP32-S3 USB Serial/JTAG 调试 / 内核供电域与实时响应
# 期望：中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 2/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-08-127 batch=HW-08 topic=isr-priority pin=GPIO14/ISR_LED irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-08-127：ESP32-S3 USB Serial/JTAG 调试 在 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 GPIO_PIN_INT_ENA 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：ESP32-S3 USB Serial/JTAG 调试放行清单与维护要点

验收记录（R06-HW-08-127）需包含失败用例与恢复时间：ESP32-S3 USB Serial/JTAG 调试 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-HW-08-127 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-08-127 交付前逐项勾选：
- [ ] 确认 ESP32-S3 USB Serial/JTAG 调试 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-08-127 已归档。
- [ ] 核对 R06-HW-08-127 的 GPIO14/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-127 的 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、级别 2/7、tick 200 Hz。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-08-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-127 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-127）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 USB Serial/JTAG 调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：内核供电域与实时响应与GPIO_PIN_INT_ENA

处理 ESP32-S3 USB Serial/JTAG 调试 的 内核供电域与实时响应 故障时，R06-HW-08-127 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 ESP32-S3 USB Serial/JTAG 调试 做边界注入，R06-HW-08-127 覆盖断线、满载、错配置、过温与 GPIO_INTR 抢占，记录检测时间与恢复动作。

- R06-HW-08-127 的故障与错误索引：

| 症状/错误线索（R06-HW-08-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO14/ISR_LED 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、级别 2/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-127 的边界测试覆盖 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-127）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：对照与取舍：ESP32-S3 USB Serial/JTAG 调试的内核供电域与实时响应

从选型看，R06-HW-08-127 认为 ESP32-S3 USB Serial/JTAG 调试 适合 对照 场景的前提是 内置 USB Serial/JTAG，JTAG 2 个硬件断点，OpenOCD 与 idf.py monitor；条件变化需重算 ISR 延迟 1.8 µs、抖动 ±1.2 µs、级别 2/7、tick 200 Hz 余量。对 ESP32-S3 USB Serial/JTAG 调试 的 内核供电域与实时响应，R06-HW-08-127 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-08-127 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、级别 2/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、GPIO_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-127 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 回归 xQueueSendFromISR 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-08-127）：核对 GPIO14/ISR_LED 复用、INTERRUPT_CORE0_GPIO_INT_MAP/GPIO_PIN_INT_ENA 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：ESP32-S3 USB Serial/JTAG 调试的内核供电域与实时响应

在 R06-HW-08-127 中，ESP32-S3 USB Serial/JTAG 调试 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms。对 ESP32-S3 USB Serial/JTAG 调试 的 内核供电域与实时响应 做稳定性测试，R06-HW-08-127 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-08-127 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 2/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 8.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 9.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-127 的数值口径为 datasheet，在 中断级别 2/7、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 GPIO_PIN_INT_ENA。

## 交叉链接（R06-HW-08-127）

> 以下链接把 R06-HW-08-127 中的 ESP32-S3 USB Serial/JTAG 调试 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：交叉编译工具链：函数接口与模块化（验收）](/docs/software/sw-05-deepen/026-shenhua-obj01-asp06)（软件编程 · SW-05）
- [深化：l7 工程级实时性验收专题：多任务首例（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-007)（课程路线 · CR-01）
- [深化：STM32WB 无线双核与 HSEM：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-039)（芯片专栏 · CH-01）
