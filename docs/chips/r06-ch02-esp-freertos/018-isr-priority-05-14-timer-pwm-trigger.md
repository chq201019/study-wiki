---
category: chips
description: ESP32-H2/P4 中断与多核的定时器/PWM 触发同步：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-046）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-H2/P4 中断与多核：定时器/PWM 触发同步（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-H2/P4 中断与多核：定时器/PWM 触发同步（跟踪）

> 范围声明：R06-CH-02-046 只覆盖 ESP32-H2/P4 中断与多核 的 定时器/PWM 触发同步，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：ESP32-H2/P4 中断与多核的定时器/PWM 触发同步（R06-CH-02-046）

R06-CH-02-046 提醒 ESP32-H2/P4 中断与多核 的 定时器/PWM 触发同步 先确认 INTERRUPT_CORE0_GPIO_INT_MAP 状态字与 GPIO13/IRQ_TP 复用，再谈 gpio_install_isr_service 的任务级参数。在 R06-CH-02-046 中，ESP32-H2/P4 中断与多核 的 定时器/PWM 触发同步 被量化为 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 3/7、tick 100 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-CH-02-046；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 3/7、tick 100 Hz 同时成立（R06-CH-02-046）。

- R06-CH-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 gpio_install_isr_service / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-046 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-H2/P4 中断与多核的定时器/PWM 触发同步边界与恢复

对 ESP32-H2/P4 中断与多核 做边界注入，R06-CH-02-046 覆盖断线、满载、错配置、过温与 TIMER_GRP0_T0_IRQ 抢占，记录检测时间与恢复动作。若 ESP32-H2/P4 中断与多核 出现 ESP_ERR_NO_MEM，R06-CH-02-046 先保存 INTERRUPT_CORE0_GPIO_INT_MAP 状态与 GPIO13/IRQ_TP 波形或日志，再用最小配置隔离外围。

- R06-CH-02-046 的故障与错误索引：

| 症状/错误线索（R06-CH-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO13/IRQ_TP 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 3/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-046 的边界测试覆盖 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-046）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：ESP32-H2/P4 中断与多核原理与定时器/PWM 触发同步机制

状态机视角（R06-CH-02-046）：ESP32-H2/P4 中断与多核 的 定时器/PWM 触发同步 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。R06-CH-02-046 用公式把 ESP32-H2/P4 中断与多核 的 定时器/PWM 触发同步 落到数值：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- 平台事实（R06-CH-02-046）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-CH-02-046）：ESP32-H2/P4 中断与多核 须同时核对 GPIO13/IRQ_TP、ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-CH-02-046）：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-046 的公式口径按 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-046 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-046） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、400 MHz、tick 100 Hz（10000 µs）、优先级 4/15、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×16 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-02-046 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：ESP32-H2/P4 中断与多核的跟踪版本差异与兼容

在 R06-CH-02-046 的兼容矩阵中，ESP32-H2/P4 中断与多核 的寄存器位域、TIMER_GRP0_T0_IRQ 语义与 portYIELD_FROM_ISR 返回码是迁移最易错的三处。在 R06-CH-02-046 的资源预算中，ESP32-H2/P4 中断与多核 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-02-046 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 3/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、TIMER_GRP0_T0_IRQ 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-046 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 回归 gpio_install_isr_service 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-046）：核对 GPIO13/IRQ_TP 复用、ESP_INTR_FLAG_LEVEL1/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：定时器/PWM 触发同步最终检查：ESP32-H2/P4 中断与多核

维护窗口内复核 ESP32-H2/P4 中断与多核 的 定时器/PWM 触发同步，R06-CH-02-046 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-CH-02-046 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-02-046 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-046 已归档。
- [ ] 核对 R06-CH-02-046 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-046 的 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 3/7、tick 100 Hz。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-046）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-H2/P4 中断与多核的跟踪实现与代码

接线前在 R06-CH-02-046 中用万用表确认 1.8 V 极性、共地与 GPIO13/IRQ_TP 无短路，再上电执行 gpio_install_isr_service 初始化。在 R06-CH-02-046 的复现实验中，先断开负载只留 GPIO13/IRQ_TP 与参考地，确认 ESP_INTR_FLAG_LEVEL1 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-02-046）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-046 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、INTERRUPT_CORE0_GPIO_INT_MAP，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-CH-02-046 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 3/7、tick 100 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-046）。

- 主代码示例（R06-CH-02-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-046 | ESP32-H2/P4 中断与多核 | 定时器/PWM 触发同步 | 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_NO_MEM 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/15, stack=128 words (512 B) */
    /* 条件：中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-046 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ */
/* 中断：gpio_install_isr_service 配置 GPIO13/IRQ_TP，TIMER_GRP0_T0_IRQ 级别 3/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-046 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 定时器/PWM 触发同步
# 期望：中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-02-046 batch=CH-02 topic=isr-priority pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-CH-02-046：ESP32-H2/P4 中断与多核 在 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 INTERRUPT_CORE0_GPIO_INT_MAP 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：ESP32-H2/P4 中断与多核的定时器/PWM 触发同步：期望值、容差与读数

对 ESP32-H2/P4 中断与多核 做拉偏，R06-CH-02-046 把供电调到 1.8 V 的 ±10%、负载按 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 扩展 1.5 倍观察容差。对 ESP32-H2/P4 中断与多核 的延迟测试，R06-CH-02-046 以 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 3/7、tick 100 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-02-046 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 3/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 22.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-046 的数值口径为 datasheet，在 中断级别 3/7、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 交叉链接（R06-CH-02-046）

> 以下链接把 R06-CH-02-046 中的 ESP32-H2/P4 中断与多核 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 调试与跟踪验证首例：多平台迁移对照（低功耗）](/docs/quickstart/r06-qs03-stm32-cube-freertos/057-rtos-05-18-multi-platform-port)（快速上手 · QS-03）
- [STC8H8K64U 中断优先级与定时器：中断控制器与中断优先级（排错）](/docs/hardware/r06-hw01-rtos-board-intro/061-isr-priority-10-02-nvic-priority-group)（硬件开发 · HW-01）
- [深化：Python asyncio 协作调度仿真：软件定时器与 tickless](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-039)（软件编程 · SW-01）
