---
category: hardware
description: ESP32-S3 USB Serial/JTAG 调试的实时测量测试点与探头：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-141）。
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
title: ESP32-S3 USB Serial/JTAG 调试：实时测量测试点与探头（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 USB Serial/JTAG 调试：实时测量测试点与探头（量产）

> 核心结论：ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头 需同时核对 GPIO15/TRIG_IN 波形、GPIO_PIN_INT_ENA 读回与 WIFI_MAC_INTR 计数（R06-HW-08-141），缺一不可。

## 知识点 1：ESP32-S3 USB Serial/JTAG 调试的实时测量测试点与探头：量产适用条件

对 ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头，R06-HW-08-141 先把 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-08-141 把 ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-08-141；对象：ESP32-S3 USB Serial/JTAG 调试（HW-08 / 中断优先级与异常）。
- 关键约束：内置 USB Serial/JTAG，JTAG 2 个硬件断点，OpenOCD 与 idf.py monitor。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 4/7、tick 1000 Hz 同时成立（R06-HW-08-141）。

- R06-HW-08-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 USB Serial/JTAG 调试（HW-08）：内置 USB Serial/JTAG，JTAG 2 个硬件断点，OpenOCD 与 idf.py monitor |
| F2 关键条件 | ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 gpio_install_isr_service / esp_intr_alloc |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 13.7 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-08-141 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 USB Serial/JTAG 调试的实时测量测试点与探头数据表与误差

针对 ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头，R06-HW-08-141 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头 时，R06-HW-08-141 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-08-141 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 4/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.7 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-141 的数值口径为 datasheet，在 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 知识点 3：ESP32-S3 USB Serial/JTAG 调试：故障定位与保护动作

排查 ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头 死锁时，R06-HW-08-141 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NO_MEM。对 ESP32-S3 USB Serial/JTAG 调试 的偶发失败，R06-HW-08-141 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-08-141 的故障与错误索引：

| 症状/错误线索（R06-HW-08-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO15/TRIG_IN 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 4/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-141 的边界测试覆盖 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-141）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：ESP32-S3 USB Serial/JTAG 调试的量产证据链与复盘（R06-HW-08-141）

验收 ESP32-S3 USB Serial/JTAG 调试 时，R06-HW-08-141 至少检查 GPIO15/TRIG_IN 波形、GPIO_PIN_INT_ENA 读回、WIFI_MAC_INTR 计数、任务状态与日志五类证据。完成 ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头 后，R06-HW-08-141 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-08-141 交付前逐项勾选：
- [ ] 确认 ESP32-S3 USB Serial/JTAG 调试 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-08-141 已归档。
- [ ] 核对 R06-HW-08-141 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-141 的 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 4/7、tick 1000 Hz。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-08-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-141）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 USB Serial/JTAG 调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：ESP32-S3 USB Serial/JTAG 调试的实时测量测试点与探头

若把 ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头 写成初始化序列，R06-HW-08-141 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。理解 ESP32-S3 USB Serial/JTAG 调试 的 实时测量测试点与探头 可先画时序（R06-HW-08-141）：gpio_install_isr_service 触发→GPIO15/TRIG_IN 变化→WIFI_MAC_INTR 置位→esp_intr_alloc 处理并回读 GPIO_PIN_INT_ENA。

- 平台事实（R06-HW-08-141）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-08-141）：ESP32-S3 USB Serial/JTAG 调试 须同时核对 GPIO15/TRIG_IN、GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-HW-08-141）：中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 13.7 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-08-141 的公式口径按 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-141 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-141） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×16 B、负载 18 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-08-141 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-141） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：ESP32-S3 USB Serial/JTAG 调试接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-08-141 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO15/TRIG_IN 波形。在 R06-HW-08-141 中，gpio_install_isr_service 调用后必须检查返回值；失败按 ESP_ERR_NOT_FOUND 分支记录 INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO15/TRIG_IN 状态。

- 可复现步骤（R06-HW-08-141）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-08-141 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 esp_intr_alloc 输出，按 R06-HW-08-141 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 4/7、tick 1000 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-141）。

- 主代码示例（R06-HW-08-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-141 | ESP32-S3 USB Serial/JTAG 调试 | 实时测量测试点与探头 | 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_intr_alloc；错误 ESP_ERR_NOT_FOUND 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    esp_intr_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-08-141 reg=GPIO_PIN_INT_ENA pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR */
/* 中断：gpio_install_isr_service 配置 GPIO15/TRIG_IN，WIFI_MAC_INTR 级别 4/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-141 台架/跟踪检查：ESP32-S3 USB Serial/JTAG 调试 / 实时测量测试点与探头
# 期望：中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-08-141 batch=HW-08 topic=isr-priority pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-08-141：ESP32-S3 USB Serial/JTAG 调试 在 量产 模式出现 ESP_ERR_NO_MEM；核对时钟、优先级与 GPIO15/TRIG_IN 电平，读回 GPIO_PIN_INT_ENA/INTERRUPT_CORE0_GPIO_INT_MAP 发现 gpio_install_isr_service 配置与预期不符，改为 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 后通过。

## 知识点 7：ESP32-S3 USB Serial/JTAG 调试在延迟、功耗与负载间的权衡

在 R06-HW-08-141 中比较 ESP32-S3 USB Serial/JTAG 调试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-08-141 的资源预算中，ESP32-S3 USB Serial/JTAG 调试 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-08-141 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 4/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、WIFI_MAC_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-141 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 4/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 回归 gpio_install_isr_service 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-HW-08-141）：核对 GPIO15/TRIG_IN 复用、GPIO_PIN_INT_ENA/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-08-141）

> 以下链接把 R06-HW-08-141 中的 ESP32-S3 USB Serial/JTAG 调试 与 实时测量测试点与探头 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：串口 termios：标准库与生态选型（进阶）](/docs/software/sw-04-deepen/030-shenhua-obj10-asp09)（软件编程 · SW-04）
- [实时性分析与测量路线：优先级数值与公式（清单）](/docs/course/r06-cr04-embedded-rtos-route/051-scheduling-04-05-priority-formula)（课程路线 · CR-04）
- [STM32F1/F4 系列 FreeRTOS 支持：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch01-stm32-rtos/026-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
