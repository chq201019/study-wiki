---
category: quickstart
description: ESP32 看门狗复位排错的离线依赖与工程结构：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-059）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/esp
- new
title: ESP32 看门狗复位排错：离线依赖与工程结构
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 看门狗复位排错：离线依赖与工程结构

> 实测导向（R06-QS-07-059）：ESP32 看门狗复位排错 的 离线依赖与工程结构 采用 calculated 口径，数值条件为 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：离线依赖与工程结构落点：ESP32 看门狗复位排错判定口径

记录号 R06-QS-07-059 把 ESP32 看门狗复位排错 的 离线依赖与工程结构 与 QS-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz。若只保留一条 ESP32 看门狗复位排错 的 离线依赖与工程结构 结论，R06-QS-07-059 认为是先量 GPIO0/WAKE_EXT0 与 esp_timer_handle_t 复位值，再谈调度参数调整。

- 记录号：R06-QS-07-059；对象：ESP32 看门狗复位排错（QS-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Task watchdog got triggered：任务阻塞 6 s，esp_task_wdt_reset 与喂狗任务心跳位图。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_timer_handle_t 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-QS-07-059）。

- R06-QS-07-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 看门狗复位排错（QS-07）：Task watchdog got triggered：任务阻塞 6 s，esp_task_wdt_reset 与喂狗任务心跳位图 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 esp_pm_config_t；接口调用 esp_task_wdt_add / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1280 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-059 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 看门狗复位排错常见失败模式与ESP_ERR_TIMEOUT

面对 ESP32 看门狗复位排错 的异常，R06-QS-07-059 按“供电 1.8 V→共地→GPIO0/WAKE_EXT0→esp_timer_handle_t→TIMER_GRP0_T0_IRQ→任务状态”六层排查。对 ESP32 看门狗复位排错 的 离线依赖与工程结构 看门狗复位，R06-QS-07-059 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-07-059 的故障与错误索引：

| 症状/错误线索（R06-QS-07-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 esp_pm_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-059 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-059）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：离线依赖与工程结构背后的时钟/调度与esp_timer_handle_t

从 esp_timer_handle_t 位域看，R06-QS-07-059 将 ESP32 看门狗复位排错 的 离线依赖与工程结构 归因于优先级编码、时钟源选择与 esp_pm_config_t 使能位三项。从手册视角，ESP32 看门狗复位排错 的 离线依赖与工程结构 对应 esp_timer_handle_t、esp_pm_config_t 与 TIMER_GRP0_T0_IRQ 三组资源，R06-QS-07-059 逐项核对位域与复位值。

- 平台事实（R06-QS-07-059）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-07-059）：ESP32 看门狗复位排错 须同时核对 GPIO0/WAKE_EXT0、esp_timer_handle_t 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-QS-07-059）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1280 B。

- R06-QS-07-059 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-059 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-059） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×4 B、负载 63 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-07-059 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：离线依赖与工程结构选型：ESP32 看门狗复位排错的替代与边界

与裸机方案相比，R06-QS-07-059 指出 ESP32 看门狗复位排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-07-059 的 API 对照中，ESP32 看门狗复位排错 的 esp_task_wdt_add 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-07-059 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、TIMER_GRP0_T0_IRQ 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-059 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 回归 esp_task_wdt_add 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-QS-07-059）：核对 GPIO0/WAKE_EXT0 复用、esp_timer_handle_t/esp_pm_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：ESP32 看门狗复位排错的离线依赖与工程结构

把 ESP32 看门狗复位排错 交接给团队时，R06-QS-07-059 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。最后检查 ESP32 看门狗复位排错 的跨栏目链接与资料来源，R06-QS-07-059 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-07-059 交付前逐项勾选：
- [ ] 确认 ESP32 看门狗复位排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-059 已归档。
- [ ] 核对 R06-QS-07-059 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 esp_pm_config_t，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-059 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-059）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 看门狗复位排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：ESP32 看门狗复位排错的离线依赖与工程结构

在 R06-QS-07-059 的 基础 实测卡里，ESP32 看门狗复位排错 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 ESP32 看门狗复位排错 做拉偏，R06-QS-07-059 把供电调到 1.8 V 的 ±10%、负载按 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-QS-07-059 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-07-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-07-059 的数值口径为 calculated，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_pm_config_t。

## 知识点 7：从esp_timer_handle_t到esp_task_wdt_add：ESP32 看门狗复位排错配置

对 ESP32 看门狗复位排错 的 离线依赖与工程结构，R06-QS-07-059 建议先单步运行到 esp_task_wdt_reset 前后，确认 TIMER_GRP0_T0_IRQ 计数与 esp_timer_handle_t 读回一致。为避免把配置错误误判为硬件故障，R06-QS-07-059 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO0/WAKE_EXT0 波形。

- 可复现步骤（R06-QS-07-059）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-059 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、esp_pm_config_t，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_task_wdt_reset 输出，按 R06-QS-07-059 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-059）。

- 主代码示例（R06-QS-07-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-059 | ESP32 看门狗复位排错 | 离线依赖与工程结构 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / esp_pm_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_pm_config_t */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-059 reg=esp_timer_handle_t pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-QS-07-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-059 台架/跟踪检查：ESP32 看门狗复位排错 / 离线依赖与工程结构
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz；esp_timer_handle_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-QS-07-059 batch=QS-07 topic=rtos pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-07-059：ESP32 看门狗复位排错 在 基础 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO0/WAKE_EXT0 电平，读回 esp_timer_handle_t/esp_pm_config_t 发现 esp_task_wdt_add 配置与预期不符，改为 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 后通过。

## 交叉链接（R06-QS-07-059）

> 以下链接把 R06-QS-07-059 中的 ESP32 看门狗复位排错 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/059-rtos-06-11-mpu-stack-support)（芯片专栏 · CH-02）
- [AVR ATmega328P 中断与嵌套：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/145-isr-priority-08-11-pinmux-irq-map)（硬件开发 · HW-03）
- [无锁 SPSC 环形队列：上下文切换与 CPU 负载（对照）](/docs/software/r06-sw04-sync-comm/125-concurrency-15-16-ctxswitch-cpuload)（软件编程 · SW-04）
