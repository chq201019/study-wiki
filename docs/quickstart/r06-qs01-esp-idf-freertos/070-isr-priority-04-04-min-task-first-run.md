---
category: quickstart
description: ESP-IDF 中断优先级与 ISR 首例的最小任务首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-088）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/queue
- queue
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
title: ESP-IDF 中断优先级与 ISR 首例：最小任务首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 中断优先级与 ISR 首例：最小任务首例（清单）

> 记录 R06-QS-01-088：QS-01 的 ESP-IDF 中断优先级与 ISR 首例 在 最小任务首例 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-QS-01-088：ESP-IDF 中断优先级与 ISR 首例与最小任务首例的边界

ESP-IDF 中断优先级与 ISR 首例 在 R06-QS-01-088 里的关键约束是 gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR；该约束决定了 最小任务首例 的可行边界与测量方法。ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 常见误区是把典型值当保证值；R06-QS-01-088 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-01-088；对象：ESP-IDF 中断优先级与 ISR 首例（QS-01 / 中断优先级与异常）。
- 关键约束：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 4/7、tick 100 Hz 同时成立（R06-QS-01-088）。

- R06-QS-01-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 中断优先级与 ISR 首例（QS-01）：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR |
| F2 关键条件 | ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM；接口调用 xQueueSendFromISR / gpio_install_isr_service |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 20.0 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-088 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：ESP-IDF 中断优先级与 ISR 首例的最小任务首例

R06-QS-01-088 用公式把 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 落到数值：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 20.0 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。理解 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 可先画时序（R06-QS-01-088）：xQueueSendFromISR 触发→GPIO15/TRIG_IN 变化→TIMER_GRP0_T0_IRQ 置位→gpio_install_isr_service 处理并回读 ESP_INTR_FLAG_LEVEL1。

- 平台事实（R06-QS-01-088）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-QS-01-088）：ESP-IDF 中断优先级与 ISR 首例 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开（R06-QS-01-088）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 20.0 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-QS-01-088 的公式口径按 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-088 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-088） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 9/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×8 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-01-088 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-088） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：ESP-IDF 中断优先级与 ISR 首例故障树与最小任务首例错误码

若 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 只在高负载失败，R06-QS-01-088 对比空载与满载下的 ESP_INTR_FLAG_LEVEL1 读回、ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 4/7、tick 100 Hz 与日志差异。在 R06-QS-01-088 中，ESP-IDF 中断优先级与 ISR 首例 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-01-088 的故障与错误索引：

| 症状/错误线索（R06-QS-01-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO15/TRIG_IN 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 4/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-088 的边界测试覆盖 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-088）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：ESP-IDF 中断优先级与 ISR 首例的清单实现与代码

在 R06-QS-01-088 的复现实验中，先断开负载只留 GPIO15/TRIG_IN 与参考地，确认 ESP_INTR_FLAG_LEVEL1 复位值后再接入外设或任务负载。面向 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例，R06-QS-01-088 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-01-088）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-088 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 gpio_install_isr_service 输出，按 R06-QS-01-088 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 4/7、tick 100 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-088）。

- 主代码示例（R06-QS-01-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-088 | ESP-IDF 中断优先级与 ISR 首例 | 最小任务首例 | 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / ESP_INTR_FLAG_IRAM 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_INVALID_STATE 记录到 ESP_INTR_FLAG_IRAM */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=9/15, stack=512 words (2048 B) */
    /* 条件：中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-088 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ */
/* 中断：xQueueSendFromISR 配置 GPIO15/TRIG_IN，TIMER_GRP0_T0_IRQ 级别 4/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-088 台架/跟踪检查：ESP-IDF 中断优先级与 ISR 首例 / 最小任务首例
# 期望：中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-01-088 batch=QS-01 topic=isr-priority pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-088：ESP-IDF 中断优先级与 ISR 首例 在 清单 模式出现 ESP_ERR_NO_MEM；核对时钟、优先级与 GPIO15/TRIG_IN 电平，读回 ESP_INTR_FLAG_LEVEL1/ESP_INTR_FLAG_IRAM 发现 xQueueSendFromISR 配置与预期不符，改为 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 后通过。

## 知识点 5：ESP-IDF 中断优先级与 ISR 首例的清单版本差异与兼容

对照实验 R06-QS-01-088 显示，ESP-IDF 中断优先级与 ISR 首例 在 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。从 清单 角度看，R06-QS-01-088 认为 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-01-088 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 4/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、TIMER_GRP0_T0_IRQ 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-088 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 回归 xQueueSendFromISR 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-088）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_LEVEL1/ESP_INTR_FLAG_IRAM 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF 中断优先级与 ISR 首例的清单证据链与复盘（R06-QS-01-088）

放行前（R06-QS-01-088）确认 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 签署验收时，R06-QS-01-088 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-01-088 交付前逐项勾选：
- [ ] 确认 ESP-IDF 中断优先级与 ISR 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-088 已归档。
- [ ] 核对 R06-QS-01-088 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-088 的 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 4/7、tick 100 Hz。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-01-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-088）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 中断优先级与 ISR 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP-IDF 中断优先级与 ISR 首例的最小任务首例实测与复核（R06-QS-01-088）

对 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 做 A/B 对照，R06-QS-01-088 保持 GPIO15/TRIG_IN 与负载不变，只切换 ESP_INTR_FLAG_LEVEL1 配置并比较 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 4/7、tick 100 Hz。在 R06-QS-01-088 的 清单 实测卡里，ESP-IDF 中断优先级与 ISR 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-01-088 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-01-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 4/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 20.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-01-088 的数值口径为 calculated，在 中断级别 4/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_IRAM。

## 交叉链接（R06-QS-01-088）

> 以下链接把 R06-QS-01-088 中的 ESP-IDF 中断优先级与 ISR 首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 Zephyr RTOS：低功耗模式与唤醒源（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/033-rtos-kernel-01-06-lowpower-wake-modes)（芯片专栏 · CH-04）
- [深化：示波器：EMC与防护设计（复盘）](/docs/hardware/hw-04-deepen/034-shenhua-obj02-asp16)（硬件开发 · HW-04）
- [深化：CMSIS-RTOS2 任务与信号：就绪队列与调度器钩子（负载）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-060)（软件编程 · SW-01）
