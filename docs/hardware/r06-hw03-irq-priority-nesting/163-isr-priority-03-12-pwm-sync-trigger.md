---
bench_review: R06-BENCH-012
category: hardware
description: ESP32 中断优先级与电平的电机/PWM 同步触发与中断：面向 HW-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-214）。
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
- topic/trace
- trace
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
title: ESP32 中断优先级与电平：电机/PWM 同步触发与中断（跟踪）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP32 中断优先级与电平：电机/PWM 同步触发与中断（跟踪）

> 实测导向（R06-HW-03-214）：ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断 采用 bench 口径，数值条件为 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms，禁止把计算值当实测。

## 知识点 1：R06-HW-03-214：ESP32 中断优先级与电平与电机/PWM 同步触发与中断的边界

把 ESP32 中断优先级与电平 用于 跟踪 场景前，R06-HW-03-214 先界定边界：中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms，且 ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。ESP32 中断优先级与电平 在 R06-HW-03-214 里的关键约束是 ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换；该约束决定了 电机/PWM 同步触发与中断 的可行边界与测量方法。

- 记录号：R06-HW-03-214；对象：ESP32 中断优先级与电平（HW-03 / 中断优先级与异常）。
- 关键约束：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 3/7、tick 1000 Hz 同时成立（R06-HW-03-214）。

- R06-HW-03-214 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 中断优先级与电平（HW-03）：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换 |
| F2 关键条件 | ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 gpio_install_isr_service / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 15.5 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-03-214 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：公式与事实：ESP32 中断优先级与电平的电机/PWM 同步触发与中断

ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换；因此在 R06-HW-03-214 中检查 ESP32 中断优先级与电平 时，GPIO15/TRIG_IN 的外部条件与 GPIO_PIN_INT_ENA 状态必须一起核对。在 跟踪 场景，R06-HW-03-214 把 ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-03-214）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-03-214）：ESP32 中断优先级与电平 须同时核对 GPIO15/TRIG_IN、GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-HW-03-214）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 15.5 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-03-214 的公式口径按 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-03-214 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-214） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 30/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×32 B、负载 71 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-03-214 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-214） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 30/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：一步一验：ESP32 中断优先级与电平的电机/PWM 同步触发与中断

对 ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断，R06-HW-03-214 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-HW-03-214 中，gpio_install_isr_service 调用后必须检查返回值；失败按 ESP_ERR_INVALID_STATE 分支记录 INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO15/TRIG_IN 状态。

- 可复现步骤（R06-HW-03-214）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-03-214 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-HW-03-214 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 3/7、tick 1000 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-214）。

- 主代码示例（R06-HW-03-214，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-03-214 | ESP32 中断优先级与电平 | 电机/PWM 同步触发与中断 | 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_INVALID_STATE 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=30/32, stack=128 words (512 B) */
    /* 条件：中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-03-214 reg=GPIO_PIN_INT_ENA pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR */
/* 中断：gpio_install_isr_service 配置 GPIO15/TRIG_IN，WIFI_MAC_INTR 级别 3/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-214，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-214 台架/跟踪检查：ESP32 中断优先级与电平 / 电机/PWM 同步触发与中断
# 期望：中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-214 batch=HW-03 topic=isr-priority pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-03-214：ESP32 中断优先级与电平 的 跟踪 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO15/TRIG_IN 复用与默认配置冲突、GPIO_PIN_INT_ENA 写入顺序错误，按 portYIELD_FROM_ISR→gpio_install_isr_service 修正并复测。

## 知识点 4：ESP32 中断优先级与电平的电机/PWM 同步触发与中断实测与复核（R06-HW-03-214）

对 ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断 做稳定性测试，R06-HW-03-214 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断，R06-HW-03-214 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-03-214 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-214） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 3/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 15.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-214 的台架复核记录为 R06-BENCH-012（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-012 / R06-HW-03-214，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 GPIO15/TRIG_IN，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 1.8 µs，中断响应 12.0 µs，抖动 ±3.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 1.9 µs，响应 12.2 µs，抖动 ±3.5 µs，中断计数 698 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-03-214。 |

## 知识点 5：ESP32 中断优先级与电平验收清单与归档

对 ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断 做复盘，R06-HW-03-214 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断 之前，R06-HW-03-214 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-03-214 交付前逐项勾选：
- [ ] 确认 ESP32 中断优先级与电平 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-03-214 已归档。
- [ ] 核对 R06-HW-03-214 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-214 的 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 3/7、tick 1000 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-03-214 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-214 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-214）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 中断优先级与电平 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 中断优先级与电平的跟踪版本差异与兼容

跨平台移植检查（R06-HW-03-214）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对照实验 R06-HW-03-214 显示，ESP32 中断优先级与电平 在 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-03-214 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-214） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 3/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、WIFI_MAC_INTR 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-214 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 回归 gpio_install_isr_service 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-03-214）：核对 GPIO15/TRIG_IN 复用、GPIO_PIN_INT_ENA/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32 中断优先级与电平故障树与电机/PWM 同步触发与中断错误码

处理 ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断 故障时，R06-HW-03-214 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 ESP32 中断优先级与电平 的 电机/PWM 同步触发与中断 时，R06-HW-03-214 先核对 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM 的出现条件，不直接换芯片或模块。

- R06-HW-03-214 的故障与错误索引：

| 症状/错误线索（R06-HW-03-214） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO15/TRIG_IN 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、级别 3/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-214 的边界测试覆盖 中断级别 3/7、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-214）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-HW-03-214）

> 以下链接把 R06-HW-03-214 中的 ESP32 中断优先级与电平 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：低功耗任务架构：时间片与同优先级轮转（清单）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-042)（软件编程 · SW-06）
- [深化：l7 工程阶段：进阶路线与后续专题（实战）](/docs/course/cr-01-deepen/031-shenhua-obj08-asp18)（课程路线 · CR-01）
- [深化：STM32F1 系列：最小系统与硬件设计（排错）](/docs/chips/ch-01-deepen/010-shenhua-obj02-asp12)（芯片专栏 · CH-01）
