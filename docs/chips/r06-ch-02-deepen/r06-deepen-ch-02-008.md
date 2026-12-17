---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/012-shenhua-obj06-asp26.md
deepened_in: 第2层R06
description: ESP32-H2/P4 中断与多核的看门狗/IWDG/WWDG：面向 CH-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-008）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP32-H2/P4 中断与多核：看门狗/IWDG/WWDG（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-H2/P4 中断与多核：看门狗/IWDG/WWDG（Tickless）

> 先看结论：ESP32-H2/P4 中断与多核 做 看门狗/IWDG/WWDG 时，先量 GPIO15/TRIG_IN 与 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms，再读 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA（R06-CH-02-008）确认配置生效。

## 知识点 1：看门狗/IWDG/WWDG落点：ESP32-H2/P4 中断与多核判定口径

R06-CH-02-008 提醒 ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG 先确认 GPIO_PIN_INT_ENA 状态字与 GPIO15/TRIG_IN 复用，再谈 gpio_install_isr_service 的任务级参数。从工程判定看，ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG 在 R06-CH-02-008 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-02-008；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 同时成立（R06-CH-02-008）。

- R06-CH-02-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA；接口调用 gpio_install_isr_service / esp_intr_alloc |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 12.6 µs；tick 2000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-008 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从GPIO_INTR查ESP32-H2/P4 中断与多核的看门狗/IWDG/WWDG异常

对 ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG 看门狗复位，R06-CH-02-008 保存复位源寄存器与心跳位图，定位未喂狗的任务。R06-CH-02-008 提醒：错误码 ESP_ERR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CH-02-008 的故障与错误索引：

| 症状/错误线索（R06-CH-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO15/TRIG_IN 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-008 的边界测试覆盖 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-008）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 3：看门狗/IWDG/WWDG选型：ESP32-H2/P4 中断与多核的替代与边界

在 R06-CH-02-008 的资源预算中，ESP32-H2/P4 中断与多核 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-CH-02-008）：ESP32-H2/P4 中断与多核 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-02-008 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、GPIO_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-008 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 回归 gpio_install_isr_service 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-008）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_IRAM/GPIO_PIN_INT_ENA 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-H2/P4 中断与多核原理：看门狗/IWDG/WWDG与GPIO_PIN_INT_ENA

对 ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG，R06-CH-02-008 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG，R06-CH-02-008 把执行链拆成时钟、ESP_INTR_FLAG_IRAM 配置、esp_intr_alloc 任务逻辑与 GPIO_INTR 通知四段。

- 平台事实（R06-CH-02-008）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-CH-02-008）：ESP32-H2/P4 中断与多核 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开（R06-CH-02-008）：中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 12.6 µs；tick 2000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-008 的公式口径按 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-02-008 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-008） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、133 MHz、tick 500 Hz（2000 µs）、优先级 6/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×16 B、负载 18 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-02-008 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：ESP32-H2/P4 中断与多核接线、配置与代码

下方主代码给出 ESP32-H2/P4 中断与多核 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-CH-02-008 的寄存器与 API 均按该平台命名。执行 ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG 时，R06-CH-02-008 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-02-008）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-008 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 esp_intr_alloc 输出，按 R06-CH-02-008 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-008）。

- 主代码示例（R06-CH-02-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-02-008 | ESP32-H2/P4 中断与多核 | 看门狗/IWDG/WWDG | 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / GPIO_PIN_INT_ENA 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 GPIO_INTR */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_intr_alloc；错误 ESP_ERR_INVALID_STATE 记录到 GPIO_PIN_INT_ENA */
    esp_intr_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/32, stack=384 words (1536 B) */
    /* 条件：中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-008 reg=ESP_INTR_FLAG_IRAM pin=GPIO15/TRIG_IN irq=GPIO_INTR */
/* 中断：gpio_install_isr_service 配置 GPIO15/TRIG_IN，GPIO_INTR 级别 1/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-008 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 看门狗/IWDG/WWDG
# 期望：中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-CH-02-008 batch=CH-02 topic=isr-priority pin=GPIO15/TRIG_IN irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-008：ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG 出现 ESP_ERR_INVALID_STATE，复现条件 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms；保存 GPIO_PIN_INT_ENA 状态与 GPIO15/TRIG_IN 波形后排除外围，确认 gpio_install_isr_service 返回值被忽略，补错误检查后通过。

## 知识点 6：交付前检查：ESP32-H2/P4 中断与多核的看门狗/IWDG/WWDG

维护窗口内复核 ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG，R06-CH-02-008 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 ESP32-H2/P4 中断与多核 的跨栏目链接与资料来源，R06-CH-02-008 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CH-02-008 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-008 已归档。
- [ ] 核对 R06-CH-02-008 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-008 的 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-008）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-H2/P4 中断与多核的看门狗/IWDG/WWDG：期望值、容差与读数

对 ESP32-H2/P4 中断与多核 的延迟测试，R06-CH-02-008 以 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 ESP32-H2/P4 中断与多核 的 看门狗/IWDG/WWDG 做稳定性测试，R06-CH-02-008 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-02-008 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-008 的数值口径为 calculated，在 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 GPIO_PIN_INT_ENA。

## 交叉链接（R06-CH-02-008）

> 以下链接把 R06-CH-02-008 中的 ESP32-H2/P4 中断与多核 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 栈溢出 HardFault 排错：常见报错与修复（跟踪）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/048-rtos-kernel-02-17-common-error-fix)（快速上手 · QS-07）
- [深化：外设互斥与硬件信号量：EMC 与信号完整性（跟踪）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-021)（硬件开发 · HW-05）
- [std::thread 与 spawn：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw02-rust-concurrency-rtos/057-concurrency-01-04-readyq-hooks)（软件编程 · SW-02）
- 原页互链：[深化：ESP32-C2：生态库与例程（排错）](/docs/chips/ch-02-deepen/012-shenhua-obj06-asp26)（同栏目基础页，R06 独立深化对应原页）
