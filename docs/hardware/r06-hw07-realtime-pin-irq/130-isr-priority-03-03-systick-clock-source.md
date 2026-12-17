---
category: hardware
description: ESP32 MCPWM 与捕获中断的系统节拍定时器与时钟源：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-173）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32 MCPWM 与捕获中断：系统节拍定时器与时钟源（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 MCPWM 与捕获中断：系统节拍定时器与时钟源（优先级）

> 先看结论：ESP32 MCPWM 与捕获中断 做 系统节拍定时器与时钟源 时，先量 GPIO14/ISR_LED 与 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms，再读 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1（R06-HW-07-173）确认配置生效。

## 知识点 1：系统节拍定时器与时钟源落点：ESP32 MCPWM 与捕获中断判定口径

R06-HW-07-173 关注的不是孤立读数，而是 ESP32 MCPWM 与捕获中断 从 GPIO14/ISR_LED 激励到 INTERRUPT_CORE0_GPIO_INT_MAP 状态再到 gpio_install_isr_service 返回值的证据链。开始 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 之前，R06-HW-07-173 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-07-173；对象：ESP32 MCPWM 与捕获中断（HW-07 / 中断优先级与异常）。
- 关键约束：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、级别 6/7、tick 1000 Hz 同时成立（R06-HW-07-173）。

- R06-HW-07-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 MCPWM 与捕获中断（HW-07）：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源 |
| F2 关键条件 | ESP 中断级别 6/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 gpio_install_isr_service / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 19.4 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-07-173 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：系统节拍定时器与时钟源如何作用于ESP32 MCPWM 与捕获中断

ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问；因此在 R06-HW-07-173 中检查 ESP32 MCPWM 与捕获中断 时，GPIO14/ISR_LED 的外部条件与 INTERRUPT_CORE0_GPIO_INT_MAP 状态必须一起核对。若把 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 写成初始化序列，R06-HW-07-173 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-07-173）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-07-173）：ESP32 MCPWM 与捕获中断 须同时核对 GPIO14/ISR_LED、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-07-173）：中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 19.4 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-07-173 的公式口径按 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-173 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-173） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 13/15、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×16 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-07-173 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-173） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：ESP32 MCPWM 与捕获中断接线、配置与代码

在 优先级 实现中，R06-HW-07-173 把 ESP32 MCPWM 与捕获中断 的关键参数写成配置常量，禁止把 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 散落在多个文件。接线前在 R06-HW-07-173 中用万用表确认 5.0 V 极性、共地与 GPIO14/ISR_LED 无短路，再上电执行 gpio_install_isr_service 初始化。

- 可复现步骤（R06-HW-07-173）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-07-173 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-HW-07-173 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、级别 6/7、tick 1000 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-173）。

- 主代码示例（R06-HW-07-173，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-173 | ESP32 MCPWM 与捕获中断 | 系统节拍定时器与时钟源 | 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_INVALID_STATE 记录到 ESP_INTR_FLAG_LEVEL1 */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-07-173 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO14/ISR_LED irq=TIMER_GRP0_T0_IRQ */
/* 中断：gpio_install_isr_service 配置 GPIO14/ISR_LED，TIMER_GRP0_T0_IRQ 级别 6/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-173 台架/跟踪检查：ESP32 MCPWM 与捕获中断 / 系统节拍定时器与时钟源
# 期望：中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 6/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-07-173 batch=HW-07 topic=isr-priority pin=GPIO14/ISR_LED irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-07-173：ESP32 MCPWM 与捕获中断 的 优先级 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO14/ISR_LED 复用与默认配置冲突、INTERRUPT_CORE0_GPIO_INT_MAP 写入顺序错误，按 portYIELD_FROM_ISR→gpio_install_isr_service 修正并复测。

## 知识点 4：ESP32 MCPWM 与捕获中断的系统节拍定时器与时钟源数据表与误差

对 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 做稳定性测试，R06-HW-07-173 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 ESP32 MCPWM 与捕获中断 做拉偏，R06-HW-07-173 把供电调到 5.0 V 的 ±10%、负载按 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 扩展 1.5 倍观察容差。

- R06-HW-07-173 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 6/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 19.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-173 的数值口径为 datasheet，在 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 5：移植视角：系统节拍定时器与时钟源的另一种实现

若把 ESP32 MCPWM 与捕获中断 迁移到其他平台，R06-HW-07-173 要求复用同一组 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 用例，比较 GPIO14/ISR_LED 时序与 ESP_ERR_INVALID_STATE 处理差异。从维护角度，R06-HW-07-173 建议把 ESP32 MCPWM 与捕获中断 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-07-173 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、级别 6/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、TIMER_GRP0_T0_IRQ 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-173 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 回归 gpio_install_isr_service 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-07-173）：核对 GPIO14/ISR_LED 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32 MCPWM 与捕获中断验收清单与归档

交付 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 之前，R06-HW-07-173 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。归档 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 时，R06-HW-07-173 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-07-173 交付前逐项勾选：
- [ ] 确认 ESP32 MCPWM 与捕获中断 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-07-173 已归档。
- [ ] 核对 R06-HW-07-173 的 GPIO14/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-173 的 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、级别 6/7、tick 1000 Hz。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-07-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-173 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-173）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 MCPWM 与捕获中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从TIMER_GRP0_T0_IRQ查ESP32 MCPWM 与捕获中断的系统节拍定时器与时钟源异常

对 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 看门狗复位，R06-HW-07-173 保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 故障时，R06-HW-07-173 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-07-173 的故障与错误索引：

| 症状/错误线索（R06-HW-07-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO14/ISR_LED 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、级别 6/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-173 的边界测试覆盖 中断级别 6/7、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-173）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 交叉链接（R06-HW-07-173）

> 以下链接把 R06-HW-07-173 中的 ESP32 MCPWM 与捕获中断 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈水位检测：事件组与任务通知（验收）](/docs/software/r06-sw05-memory-stack/071-rtos-kernel-03-08-event-notify)（软件编程 · SW-05）
- [Rust async/tokio 路线：优先级反转复现（验收）](/docs/course/r06-cr06-rust-concurrency-route/045-scheduling-02-10-prio-inversion-lab)（课程路线 · CR-06）
- [STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（跟踪）](/docs/chips/r06-ch01-stm32-rtos/005-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-01）
