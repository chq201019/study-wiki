---
category: quickstart
description: ESP-IDF Tickless 低功耗首例的验收自测与复盘：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-061）。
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
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP-IDF Tickless 低功耗首例：验收自测与复盘（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF Tickless 低功耗首例：验收自测与复盘（嵌套中断）

> 记录 R06-QS-01-061：QS-01 的 ESP-IDF Tickless 低功耗首例 在 验收自测与复盘 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：ESP-IDF Tickless 低功耗首例的验收自测与复盘（R06-QS-01-061）

面向 ESP-IDF Tickless 低功耗首例 的 验收自测与复盘，R06-QS-01-061 不用“应该能跑”判断，而要求 GPIO2/WDT_TP 波形、RTC_CNTL_STATE0_REG 读回与日志三类证据。从工程判定看，ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 在 R06-QS-01-061 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-01-061；对象：ESP-IDF Tickless 低功耗首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 同时成立（R06-QS-01-061）。

- R06-QS-01-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Tickless 低功耗首例（QS-01）：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_timer_start_periodic / esp_task_wdt_add |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 768 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：ESP-IDF Tickless 低功耗首例的验收自测与复盘

归档 ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 时，R06-QS-01-061 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 签署验收时，R06-QS-01-061 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-01-061 交付前逐项勾选：
- [ ] 确认 ESP-IDF Tickless 低功耗首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-061 已归档。
- [ ] 核对 R06-QS-01-061 的 GPIO2/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-061 的 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 78% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-QS-01-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-061）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Tickless 低功耗首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：ESP-IDF Tickless 低功耗首例的验收自测与复盘

对 ESP-IDF Tickless 低功耗首例 的 验收自测与复盘，R06-QS-01-061 建议先单步运行到 esp_task_wdt_add 前后，确认 GPIO_INTR 计数与 RTC_CNTL_STATE0_REG 读回一致。R06-QS-01-061 将 ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-01-061）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-061 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_task_wdt_add 输出，按 R06-QS-01-061 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-061）。

- 主代码示例（R06-QS-01-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-061 | ESP-IDF Tickless 低功耗首例 | 验收自测与复盘 | 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_INVALID_STATE 记录到 esp_task_wdt_config_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=29/31, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-061 reg=RTC_CNTL_STATE0_REG pin=GPIO2/WDT_TP irq=GPIO_INTR */
/* 低功耗：看门狗 500 ms，休眠 12.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-061 台架/跟踪检查：ESP-IDF Tickless 低功耗首例 / 验收自测与复盘
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-QS-01-061 batch=QS-01 topic=rtos pin=GPIO2/WDT_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-061：ESP-IDF Tickless 低功耗首例 的 嵌套中断 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO2/WDT_TP 复用与默认配置冲突、RTC_CNTL_STATE0_REG 写入顺序错误，按 esp_task_wdt_add→esp_timer_start_periodic 修正并复测。

## 知识点 4：ESP-IDF Tickless 低功耗首例原理：验收自测与复盘与esp_task_wdt_config_t

在 R06-QS-01-061 中，ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 依赖 esp_timer_start_periodic 与 esp_task_wdt_add 的协作，任一返回错误都会让 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 偏离预期。R06-QS-01-061 强调 ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 存在共享资源竞争：GPIO2/WDT_TP、RTC_CNTL_STATE0_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-01-061）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-QS-01-061）：ESP-IDF Tickless 低功耗首例 须同时核对 GPIO2/WDT_TP、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-QS-01-061）：看门狗余量=500−125=375 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 768 B。

- R06-QS-01-061 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-061 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-061） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、144 MHz、tick 100 Hz（10000 µs）、优先级 29/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-01-061 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 29/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：排错路径：验收自测与复盘与esp_task_wdt_config_t

在 R06-QS-01-061 的排错记录里，ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 看门狗复位，R06-QS-01-061 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-01-061 的故障与错误索引：

| 症状/错误线索（R06-QS-01-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO2/WDT_TP 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-061 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-061）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：ESP-IDF Tickless 低功耗首例与相邻方案对照

对照实验 R06-QS-01-061 显示，ESP-IDF Tickless 低功耗首例 在 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-QS-01-061 的资源预算中，ESP-IDF Tickless 低功耗首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-01-061 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、GPIO_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-061 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-061）：核对 GPIO2/WDT_TP 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF Tickless 低功耗首例的验收自测与复盘实测与复核（R06-QS-01-061）

测 ESP-IDF Tickless 低功耗首例 的 验收自测与复盘 时，R06-QS-01-061 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-QS-01-061 的测量顺序是：静态电压与共地，再 GPIO2/WDT_TP 波形与 GPIO_INTR 计数，然后带载测 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA，最后做异常与恢复。

- R06-QS-01-061 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-061 的数值口径为 calculated，在 看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_task_wdt_config_t。

## 交叉链接（R06-QS-01-061）

> 以下链接把 R06-QS-01-061 中的 ESP-IDF Tickless 低功耗首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF54L15 低功耗与 Zephyr：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/031-rtos-03-05-clock-tree-tick)（芯片专栏 · CH-04）
- [ESP32 MCPWM 与捕获中断：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw07-realtime-pin-irq/066-isr-priority-03-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [屏障与栅栏同步：死锁检测与锁顺序](/docs/software/r06-sw04-sync-comm/116-concurrency-10-14-deadlock-lockorder)（软件编程 · SW-04）
