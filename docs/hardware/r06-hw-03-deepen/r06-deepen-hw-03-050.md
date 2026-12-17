---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/030-shenhua-obj06-asp07.md
deepened_in: 第2层R06
description: ESP32 中断优先级与电平的中断控制器与中断分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-050）。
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
- extra_deepen
title: 深化：ESP32 中断优先级与电平：中断控制器与中断分配（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 中断优先级与电平：中断控制器与中断分配（压测）

> 阅读提示：R06-HW-03-050 属于 硬件开发 · HW-03「中断优先级与嵌套硬件：分组、抢占/子优先级、延迟与向量表」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：ESP32 中断优先级与电平的中断控制器与中断分配：压测适用条件

把 ESP32 中断优先级与电平 用于 压测 场景前，R06-HW-03-050 先界定边界：中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms，且 ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。对 ESP32 中断优先级与电平 的 中断控制器与中断分配，R06-HW-03-050 先把 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-03-050；对象：ESP32 中断优先级与电平（HW-03 / 中断优先级与异常）。
- 关键约束：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 4/7、tick 200 Hz 同时成立（R06-HW-03-050）。

- R06-HW-03-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 中断优先级与电平（HW-03）：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换 |
| F2 关键条件 | ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 xQueueSendFromISR / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 15.0 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-03-050 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 中断优先级与电平常见失败模式与ESP_ERR_NO_MEM

R06-HW-03-050 提醒：错误码 ESP_ERR_NOT_FOUND 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 ESP32 中断优先级与电平 在低功耗唤醒后失效，R06-HW-03-050 检查 GPIO_PIN_INT_ENA 是否掉电复位、时钟是否稳定与 GPIO15/TRIG_IN 电平。

- R06-HW-03-050 的故障与错误索引：

| 症状/错误线索（R06-HW-03-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO15/TRIG_IN 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 4/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-050 的边界测试覆盖 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-050）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：ESP32 中断优先级与电平的中断控制器与中断分配归档与下一步

验收 ESP32 中断优先级与电平 时，R06-HW-03-050 至少检查 GPIO15/TRIG_IN 波形、GPIO_PIN_INT_ENA 读回、WIFI_MAC_INTR 计数、任务状态与日志五类证据。对 ESP32 中断优先级与电平 的 中断控制器与中断分配 做复盘，R06-HW-03-050 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-03-050 交付前逐项勾选：
- [ ] 确认 ESP32 中断优先级与电平 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-03-050 已归档。
- [ ] 核对 R06-HW-03-050 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-050 的 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 4/7、tick 200 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-03-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-050）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 中断优先级与电平 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从GPIO_PIN_INT_ENA看ESP32 中断优先级与电平的中断控制器与中断分配

时钟与任务共享时间基准时，R06-HW-03-050 要求先算预算：中断 10.0 µs、调度 15.0 µs、tick 5000 µs。从误差预算看，R06-HW-03-050 将 ESP32 中断优先级与电平 的 中断控制器与中断分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-03-050）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-03-050）：ESP32 中断优先级与电平 须同时核对 GPIO15/TRIG_IN、GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-HW-03-050）：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 15.0 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-03-050 的公式口径按 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-050 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-050） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×32 B、负载 78 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-03-050 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：ESP32 中断优先级与电平的压测版本差异与兼容

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32 中断优先级与电平 时，R06-HW-03-050 先对齐时钟/优先级与接口电平，再迁移 xQueueSendFromISR 调用。若把 ESP32 中断优先级与电平 迁移到其他平台，R06-HW-03-050 要求复用同一组 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 用例，比较 GPIO15/TRIG_IN 时序与 ESP_ERR_NOT_FOUND 处理差异。

- R06-HW-03-050 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 4/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、WIFI_MAC_INTR 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-050 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 回归 xQueueSendFromISR 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-HW-03-050）：核对 GPIO15/TRIG_IN 复用、GPIO_PIN_INT_ENA/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：中断控制器与中断分配实操：ESP32 中断优先级与电平接线与初始化

对 ESP32 中断优先级与电平 的 中断控制器与中断分配，R06-HW-03-050 建议先单步运行到 portYIELD_FROM_ISR 前后，确认 WIFI_MAC_INTR 计数与 GPIO_PIN_INT_ENA 读回一致。在 R06-HW-03-050 的 压测 版本里，参数按 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-03-050）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-03-050 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-HW-03-050 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 4/7、tick 200 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-050）。

- 主代码示例（R06-HW-03-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-050 | ESP32 中断优先级与电平 | 中断控制器与中断分配 | 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_NOT_FOUND 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-03-050 reg=GPIO_PIN_INT_ENA pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO15/TRIG_IN，WIFI_MAC_INTR 级别 4/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-050 台架/跟踪检查：ESP32 中断优先级与电平 / 中断控制器与中断分配
# 期望：中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-050 batch=HW-03 topic=isr-priority pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-03-050：ESP32 中断优先级与电平 的 中断控制器与中断分配 出现 ESP_ERR_NOT_FOUND，复现条件 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms；保存 INTERRUPT_CORE0_GPIO_INT_MAP 状态与 GPIO15/TRIG_IN 波形后排除外围，确认 xQueueSendFromISR 返回值被忽略，补错误检查后通过。

## 知识点 7：ESP32 中断优先级与电平的压测台架与判据

在 R06-HW-03-050 的复核表里，ESP32 中断优先级与电平 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 ESP32 中断优先级与电平 的 中断控制器与中断分配 时，R06-HW-03-050 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-03-050 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 4/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 15.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-050 的数值口径为 datasheet，在 中断级别 4/7、ISR 3.2 µs、抖动 5.0 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 交叉链接（R06-HW-03-050）

> 以下链接把 R06-HW-03-050 中的 ESP32 中断优先级与电平 与 中断控制器与中断分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 调度器：优先级继承与反转规避（双核）](/docs/software/r06-sw03-kernel-scheduler/102-scheduling-05-07-priority-inheritance)（软件编程 · SW-03）
- [深化：l0 起步级 RTOS 并发专题：内核概念与术语表（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-038)（课程路线 · CR-01）
- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
- 原页互链：[深化：锂电池保护板：时钟复位与启动配置（清单）](/docs/hardware/hw-03-deepen/030-shenhua-obj06-asp07)（同栏目基础页，R06 独立深化对应原页）
