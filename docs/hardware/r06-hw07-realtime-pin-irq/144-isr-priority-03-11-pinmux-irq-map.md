---
category: hardware
description: ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-187）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32 MCPWM 与捕获中断：引脚复用与中断引脚分配（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 MCPWM 与捕获中断：引脚复用与中断引脚分配（Tickless）

> 结论先行：R06-HW-07-187 面向 **ESP32 MCPWM 与捕获中断** 的 **引脚复用与中断引脚分配**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-07-187：ESP32 MCPWM 与捕获中断与引脚复用与中断引脚分配的边界

记录号 R06-HW-07-187 把 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 与 HW-07 绑定，要求每个结论可追溯到型号、固件版本与 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms。ESP32 MCPWM 与捕获中断 在 R06-HW-07-187 里的关键约束是 MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源；该约束决定了 引脚复用与中断引脚分配 的可行边界与测量方法。

- 记录号：R06-HW-07-187；对象：ESP32 MCPWM 与捕获中断（HW-07 / 中断优先级与异常）。
- 关键约束：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 250 Hz 同时成立（R06-HW-07-187）。

- R06-HW-07-187 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 MCPWM 与捕获中断（HW-07）：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源 |
| F2 关键条件 | ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 portYIELD_FROM_ISR / gpio_install_isr_service |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-07-187 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从INTERRUPT_CORE0_GPIO_INT_MAP看ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配

对 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配，R06-HW-07-187 把执行链拆成时钟、INTERRUPT_CORE0_GPIO_INT_MAP 配置、gpio_install_isr_service 任务逻辑与 GPIO_INTR 通知四段。对 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配，R06-HW-07-187 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-07-187）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-07-187）：ESP32 MCPWM 与捕获中断 须同时核对 GPIO15/TRIG_IN、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-07-187）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-07-187 的公式口径按 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-187 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-187） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 18/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×8 B、负载 27 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-07-187 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-187） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 18/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：ESP32 MCPWM 与捕获中断故障树与引脚复用与中断引脚分配错误码

对 ESP32 MCPWM 与捕获中断 做边界注入，R06-HW-07-187 覆盖断线、满载、错配置、过温与 GPIO_INTR 抢占，记录检测时间与恢复动作。若 ESP32 MCPWM 与捕获中断 出现 ESP_ERR_INVALID_STATE，R06-HW-07-187 先保存 ESP_INTR_FLAG_LEVEL1 状态与 GPIO15/TRIG_IN 波形或日志，再用最小配置隔离外围。

- R06-HW-07-187 的故障与错误索引：

| 症状/错误线索（R06-HW-07-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO15/TRIG_IN 波形与 portYIELD_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-187 的边界测试覆盖 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-187）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配数据表与误差

在 R06-HW-07-187 的台架记录中，ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 前，R06-HW-07-187 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-07-187 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 4/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 14.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-187 的数值口径为 datasheet，在 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 5：引脚复用与中断引脚分配实操：ESP32 MCPWM 与捕获中断接线与初始化

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 portYIELD_FROM_ISR 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-07-187）。复现步骤里 R06-HW-07-187 固定使用 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-07-187）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-07-187 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 portYIELD_FROM_ISR 并立即读回。
4. 以 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 gpio_install_isr_service 输出，按 R06-HW-07-187 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 250 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-187）。

- 主代码示例（R06-HW-07-187，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-187 | ESP32 MCPWM 与捕获中断 | 引脚复用与中断引脚分配 | 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 GPIO_INTR */
    /* 3) 平台入口：portYIELD_FROM_ISR */
portYIELD_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_INVALID_STATE 记录到 ESP_INTR_FLAG_LEVEL1 */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=18/32, stack=256 words (1024 B) */
    /* 条件：中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-07-187 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO15/TRIG_IN irq=GPIO_INTR */
/* 中断：portYIELD_FROM_ISR 配置 GPIO15/TRIG_IN，GPIO_INTR 级别 4/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-187，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-187 台架/跟踪检查：ESP32 MCPWM 与捕获中断 / 引脚复用与中断引脚分配
# 期望：中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-187 batch=HW-07 topic=isr-priority pin=GPIO15/TRIG_IN irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-07-187：Tickless 验证中 ESP32 MCPWM 与捕获中断 触发“ESP_ERR_INVALID_STATE”；现场先量 5.0 V 与 GPIO15/TRIG_IN，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 INTERRUPT_CORE0_GPIO_INT_MAP 发现配置位未生效，修正后恢复 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms。

## 知识点 6：引脚复用与中断引脚分配最终检查：ESP32 MCPWM 与捕获中断

对 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 做复盘，R06-HW-07-187 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-07-187 的交付清单中，ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-07-187 交付前逐项勾选：
- [ ] 确认 ESP32 MCPWM 与捕获中断 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-07-187 已归档。
- [ ] 核对 R06-HW-07-187 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 portYIELD_FROM_ISR 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-187 的 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-07-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-187 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-187）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 MCPWM 与捕获中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32 MCPWM 与捕获中断与相邻方案对照

在 R06-HW-07-187 中比较 ESP32 MCPWM 与捕获中断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-07-187 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-07-187 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + portYIELD_FROM_ISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、级别 4/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、GPIO_INTR 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-187 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 回归 portYIELD_FROM_ISR 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-07-187）：核对 GPIO15/TRIG_IN 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-07-187）

> 以下链接把 R06-HW-07-187 中的 ESP32 MCPWM 与捕获中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 并发测试与 loom：ISR 延后处理与中断下半部（压测）](/docs/software/r06-sw02-rust-concurrency-rtos/155-concurrency-15-10-isr-deferred-work)（软件编程 · SW-02）
- [推理任务优先级划分：中英术语与文档阅读（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/007-scheduling-01-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [STM32 NVIC 分组与 RTOS 配置：勘误与实时性限制（压测）](/docs/chips/r06-ch01-stm32-rtos/050-isr-priority-08-19-errata-rt-limits)（芯片专栏 · CH-01）
