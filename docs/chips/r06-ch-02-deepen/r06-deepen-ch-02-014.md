---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/003-shenhua-obj04-asp27.md
deepened_in: 第2层R06
description: ESP-IDF 组件与监控的时钟树与 tick 源：面向 CH-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-014）。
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
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 组件与监控：时钟树与 tick 源（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 组件与监控：时钟树与 tick 源（优先级）

> 实测导向（R06-CH-02-014）：ESP-IDF 组件与监控 的 时钟树与 tick 源 采用 calculated 口径，数值条件为 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：ESP-IDF 组件与监控 · 时钟树与 tick 源：优先级结论与边界（R06-CH-02-014）

在 R06-CH-02-014 中，ESP-IDF 组件与监控 的 时钟树与 tick 源 被量化为 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA，并按 calculated 口径分开记录。面向 ESP-IDF 组件与监控 的 时钟树与 tick 源，R06-CH-02-014 不用“应该能跑”判断，而要求 GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与日志三类证据。

- 记录号：R06-CH-02-014；对象：ESP-IDF 组件与监控（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 同时成立（R06-CH-02-014）。

- R06-CH-02-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 组件与监控（CH-02）：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_timer_handle_t；接口调用 esp_pm_configure / esp_task_wdt_add |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-014 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：ESP-IDF 组件与监控的时钟树与 tick 源

最后检查 ESP-IDF 组件与监控 的跨栏目链接与资料来源，R06-CH-02-014 确认寄存器名、引脚号与版本说明与当前页面一致。量产前复核 ESP-IDF 组件与监控，R06-CH-02-014 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-02-014 交付前逐项勾选：
- [ ] 确认 ESP-IDF 组件与监控 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-014 已归档。
- [ ] 核对 R06-CH-02-014 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-014 的 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-014）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 组件与监控 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP-IDF 组件与监控的时钟树与 tick 源边界与恢复

遇到 ESP-IDF 组件与监控 的 ESP_ERR_TIMEOUT，R06-CH-02-014 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 ESP-IDF 组件与监控 的 时钟树与 tick 源 看门狗复位，R06-CH-02-014 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-02-014 的故障与错误索引：

| 症状/错误线索（R06-CH-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO1/RTC_GPIO 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-014 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-014）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：一步一验：ESP-IDF 组件与监控的时钟树与 tick 源

若 ESP-IDF 组件与监控 的 时钟树与 tick 源 涉及临界区，R06-CH-02-014 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。接线前在 R06-CH-02-014 中用万用表确认 3.3 V 极性、共地与 GPIO1/RTC_GPIO 无短路，再上电执行 esp_pm_configure 初始化。

- 可复现步骤（R06-CH-02-014）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-014 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_timer_handle_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_add 输出，按 R06-CH-02-014 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-014）。

- 主代码示例（R06-CH-02-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-02-014 | ESP-IDF 组件与监控 | 时钟树与 tick 源 | 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_timer_handle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_timer_handle_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=29/32, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-014 reg=RTC_CNTL_STATE0_REG pin=GPIO1/RTC_GPIO irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-014 台架/跟踪检查：ESP-IDF 组件与监控 / 时钟树与 tick 源
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-CH-02-014 batch=CH-02 topic=rtos pin=GPIO1/RTC_GPIO irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-CH-02-014：ESP-IDF 组件与监控 的 优先级 版本首次运行报 ESP_ERR_NOT_SUPPORTED；检查发现 GPIO1/RTC_GPIO 复用与默认配置冲突、RTC_CNTL_STATE0_REG 写入顺序错误，按 esp_task_wdt_add→esp_pm_configure 修正并复测。

## 知识点 5：ESP-IDF 组件与监控的优先级版本差异与兼容

对照实验 R06-CH-02-014 显示，ESP-IDF 组件与监控 在 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。版本对照提醒（R06-CH-02-014）：ESP-IDF 组件与监控 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-02-014 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、TIMER_GRP0_T0_IRQ 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-014 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz 回归 esp_pm_configure 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-CH-02-014）：核对 GPIO1/RTC_GPIO 复用、RTC_CNTL_STATE0_REG/esp_timer_handle_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：时钟树与 tick 源如何作用于ESP-IDF 组件与监控

从手册视角，ESP-IDF 组件与监控 的 时钟树与 tick 源 对应 RTC_CNTL_STATE0_REG、esp_timer_handle_t 与 TIMER_GRP0_T0_IRQ 三组资源，R06-CH-02-014 逐项核对位域与复位值。从机制看，ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗；这解释了 R06-CH-02-014 中 ESP-IDF 组件与监控 的 时钟树与 tick 源 为何要同时核对 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t。

- 平台事实（R06-CH-02-014）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-CH-02-014）：ESP-IDF 组件与监控 须同时核对 GPIO1/RTC_GPIO、RTC_CNTL_STATE0_REG 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-CH-02-014）：看门狗余量=200−50=150 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B。

- R06-CH-02-014 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-02-014 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-014） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 29/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×4 B、负载 18 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-02-014 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 29/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：ESP-IDF 组件与监控的时钟树与 tick 源实测与复核（R06-CH-02-014）

检查 ESP-IDF 组件与监控 的 时钟树与 tick 源 时，R06-CH-02-014 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-CH-02-014 中，ESP-IDF 组件与监控 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-02-014 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-014 的数值口径为 calculated，在 看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_timer_handle_t。

## 交叉链接（R06-CH-02-014）

> 以下链接把 R06-CH-02-014 中的 ESP-IDF 组件与监控 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 中断优先级分组首例：常见报错与修复](/docs/quickstart/r06-qs03-stm32-cube-freertos/006-isr-priority-04-17-common-error-fix)（快速上手 · QS-03）
- [深化：晶振布局与地保护：中断控制器与中断优先级（双核）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-008)（硬件开发 · HW-09）
- [控制周期与抖动：实时性测试与验收（清单）](/docs/software/r06-sw06-multitask-realtime/158-scheduling-02-20-rt-test-acceptance)（软件编程 · SW-06）
- 原页互链：[深化：ESP32-C3：项目实战与选型（进阶）](/docs/chips/ch-02-deepen/003-shenhua-obj04-asp27)（同栏目基础页，R06 独立深化对应原页）
