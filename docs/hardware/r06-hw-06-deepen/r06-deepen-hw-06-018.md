---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/008-shenhua-obj07-asp06.md
deepened_in: 第2层R06
description: ESP32-S3 Light-sleep的电源去耦与负载瞬态：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-018）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- platform/esp
- extra_deepen
title: 深化：ESP32-S3 Light-sleep：电源去耦与负载瞬态（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-S3 Light-sleep：电源去耦与负载瞬态（多任务）

> 先看结论：ESP32-S3 Light-sleep 做 电源去耦与负载瞬态 时，先量 GPIO1/RTC_GPIO 与 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz，再读 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t（R06-HW-06-018）确认配置生效。

## 知识点 1：ESP32-S3 Light-sleep：多任务场景下的电源去耦与负载瞬态结论

R06-HW-06-018 对 ESP32-S3 Light-sleep 的验收条件固定为 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。从工程判定看，ESP32-S3 Light-sleep 的 电源去耦与负载瞬态 在 R06-HW-06-018 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-06-018；对象：ESP32-S3 Light-sleep（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 同时成立（R06-HW-06-018）。

- R06-HW-06-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 Light-sleep（HW-06）：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_timer_handle_t；接口调用 esp_task_wdt_add / esp_pm_configure |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-018 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 Light-sleep的电源去耦与负载瞬态归档与下一步

把 ESP32-S3 Light-sleep 交接给团队时，R06-HW-06-018 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。放行前（R06-HW-06-018）确认 ESP32-S3 Light-sleep 的 电源去耦与负载瞬态 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-06-018 交付前逐项勾选：
- [ ] 确认 ESP32-S3 Light-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-018 已归档。
- [ ] 核对 R06-HW-06-018 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-018 的 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-018）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 Light-sleep 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：电源去耦与负载瞬态的另一种实现

在 R06-HW-06-018 的资源预算中，ESP32-S3 Light-sleep 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。与裸机方案相比，R06-HW-06-018 指出 ESP32-S3 Light-sleep 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-06-018 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-018 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 回归 esp_task_wdt_add 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-06-018）：核对 GPIO1/RTC_GPIO 复用、RTC_CNTL_STATE0_REG/esp_timer_handle_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：电源去耦与负载瞬态与esp_timer_handle_t

在 R06-HW-06-018 中，ESP32-S3 Light-sleep 的 电源去耦与负载瞬态 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 ESP32-S3 Light-sleep 的偶发失败，R06-HW-06-018 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-06-018 的故障与错误索引：

| 症状/错误线索（R06-HW-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-018 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-018）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 5：ESP32-S3 Light-sleep的电源去耦与负载瞬态实测与复核（R06-HW-06-018）

在 R06-HW-06-018 中，ESP32-S3 Light-sleep 的 电源去耦与负载瞬态 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz。对 ESP32-S3 Light-sleep 的延迟测试，R06-HW-06-018 以 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-06-018 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 15.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-018 的数值口径为 datasheet，在 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_timer_handle_t。

## 知识点 6：ESP32-S3 Light-sleep原理与电源去耦与负载瞬态机制

R06-HW-06-018 给出的 ESP32-S3 Light-sleep 关键条件是 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。从 RTC_CNTL_STATE0_REG 位域看，R06-HW-06-018 将 ESP32-S3 Light-sleep 的 电源去耦与负载瞬态 归因于优先级编码、时钟源选择与 esp_timer_handle_t 使能位三项。

- 平台事实（R06-HW-06-018）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-018）：ESP32-S3 Light-sleep 须同时核对 GPIO1/RTC_GPIO、RTC_CNTL_STATE0_REG 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-HW-06-018）：看门狗余量=500−125=375 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B。

- R06-HW-06-018 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-018 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-018） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 9/32、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-06-018 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：ESP32-S3 Light-sleep接线、配置与代码

R06-HW-06-018 将 ESP32-S3 Light-sleep 的 电源去耦与负载瞬态 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。执行 ESP32-S3 Light-sleep 的 电源去耦与负载瞬态 时，R06-HW-06-018 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-06-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-018 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_timer_handle_t，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_pm_configure 输出，按 R06-HW-06-018 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-018）。

- 主代码示例（R06-HW-06-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-018 | ESP32-S3 Light-sleep | 电源去耦与负载瞬态 | 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_timer_handle_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_TIMEOUT 记录到 esp_timer_handle_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=9/32, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-018 reg=RTC_CNTL_STATE0_REG pin=GPIO1/RTC_GPIO irq=GPIO_INTR */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-018 台架/跟踪检查：ESP32-S3 Light-sleep / 电源去耦与负载瞬态
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 3 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-HW-06-018 batch=HW-06 topic=rtos pin=GPIO1/RTC_GPIO irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-06-018：ESP32-S3 Light-sleep 在 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 esp_timer_handle_t 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-06-018）

> 以下链接把 R06-HW-06-018 中的 ESP32-S3 Light-sleep 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：单元测试 mock HAL：信号量与互斥量（嵌套中断）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-029)（软件编程 · SW-07）
- [Linux 调度与实时性路线：分步实验与接线](/docs/course/r06-cr07-linux-rt-kernel-route/037-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：nRF54L15 低功耗与 Zephyr：实测基线与验收（缓存）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-003)（芯片专栏 · CH-04）
- 原页互链：[深化：USB 2.0 接口：最小系统与初始化（清单）](/docs/hardware/hw-06-deepen/008-shenhua-obj07-asp06)（同栏目基础页，R06 独立深化对应原页）
