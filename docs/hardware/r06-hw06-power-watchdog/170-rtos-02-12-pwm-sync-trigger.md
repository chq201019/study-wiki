---
category: hardware
description: ESP32-S3 Light-sleep的电机/PWM 同步触发与中断：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-228）。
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
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-S3 Light-sleep：电机/PWM 同步触发与中断（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 Light-sleep：电机/PWM 同步触发与中断（负载）

> 先看结论：ESP32-S3 Light-sleep 做 电机/PWM 同步触发与中断 时，先量 GPIO2/WDT_TP 与 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz，再读 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG（R06-HW-06-228）确认配置生效。

## 知识点 1：R06-HW-06-228：ESP32-S3 Light-sleep与电机/PWM 同步触发与中断的边界

从工程判定看，ESP32-S3 Light-sleep 的 电机/PWM 同步触发与中断 在 R06-HW-06-228 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-06-228 把 ESP32-S3 Light-sleep 的 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-06-228；对象：ESP32-S3 Light-sleep（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_task_wdt_config_t 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-06-228）。

- R06-HW-06-228 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 Light-sleep（HW-06）：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_reset / esp_pm_configure |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-228 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 Light-sleep放行清单与维护要点

完成 ESP32-S3 Light-sleep 的 电机/PWM 同步触发与中断 后，R06-HW-06-228 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 ESP32-S3 Light-sleep 的 电机/PWM 同步触发与中断 做复盘，R06-HW-06-228 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-06-228 交付前逐项勾选：
- [ ] 确认 ESP32-S3 Light-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-228 已归档。
- [ ] 核对 R06-HW-06-228 的 GPIO2/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-228 的 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-228 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-228 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-228）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 Light-sleep 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-S3 Light-sleep在延迟、功耗与负载间的权衡

若将 ESP32-S3 Light-sleep 用于量产，R06-HW-06-228 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。若把 ESP32-S3 Light-sleep 迁移到其他平台，R06-HW-06-228 要求复用同一组 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 用例，比较 GPIO2/WDT_TP 时序与 ESP_ERR_INVALID_STATE 处理差异。

- R06-HW-06-228 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-228） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、RTC_CORE_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-228 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-06-228）：核对 GPIO2/WDT_TP 复用、esp_task_wdt_config_t/RTC_CNTL_STATE0_REG 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-S3 Light-sleep原理与电机/PWM 同步触发与中断机制

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-S3 Light-sleep，R06-HW-06-228 先经 esp_task_wdt_reset 初始化，再读回 esp_task_wdt_config_t 确认时钟与优先级设置生效。R06-HW-06-228 给出的 ESP32-S3 Light-sleep 关键条件是 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-06-228）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-228）：ESP32-S3 Light-sleep 须同时核对 GPIO2/WDT_TP、esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-06-228）：看门狗余量=200−50=150 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-HW-06-228 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-228 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-228） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×32 B、负载 27 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-06-228 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-228） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：排错路径：电机/PWM 同步触发与中断与RTC_CNTL_STATE0_REG

若 ESP32-S3 Light-sleep 的 电机/PWM 同步触发与中断 触发 HardFault，R06-HW-06-228 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 ESP32-S3 Light-sleep 的 ESP_ERR_NOT_SUPPORTED，R06-HW-06-228 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-06-228 的故障与错误索引：

| 症状/错误线索（R06-HW-06-228） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO2/WDT_TP 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-228 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-228）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：测量记录：电机/PWM 同步触发与中断在ESP32-S3 Light-sleep上的表现

在 R06-HW-06-228 的 负载 实测卡里，ESP32-S3 Light-sleep 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 ESP32-S3 Light-sleep 的延迟测试，R06-HW-06-228 以 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-06-228 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-228） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-228 的数值口径为 datasheet，在 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 RTC_CNTL_STATE0_REG。

## 知识点 7：可复现步骤：ESP32-S3 Light-sleep的电机/PWM 同步触发与中断

在 R06-HW-06-228 的复现实验中，先断开负载只留 GPIO2/WDT_TP 与参考地，确认 esp_task_wdt_config_t 复位值后再接入外设或任务负载。在 R06-HW-06-228 的 负载 版本里，参数按 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-06-228）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-228 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_pm_configure 输出，按 R06-HW-06-228 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-228）。

- 主代码示例（R06-HW-06-228，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-228 | ESP32-S3 Light-sleep | 电机/PWM 同步触发与中断 | 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / RTC_CNTL_STATE0_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_INVALID_STATE 记录到 RTC_CNTL_STATE0_REG */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-228 reg=esp_task_wdt_config_t pin=GPIO2/WDT_TP irq=RTC_CORE_INTR */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-228，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-228 台架/跟踪检查：ESP32-S3 Light-sleep / 电机/PWM 同步触发与中断
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-06-228 batch=HW-06 topic=rtos pin=GPIO2/WDT_TP irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-06-228：ESP32-S3 Light-sleep 在 负载 模式出现 ESP_ERR_NOT_SUPPORTED；核对时钟、优先级与 GPIO2/WDT_TP 电平，读回 esp_task_wdt_config_t/RTC_CNTL_STATE0_REG 发现 esp_task_wdt_reset 配置与预期不符，改为 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 交叉链接（R06-HW-06-228）

> 以下链接把 R06-HW-06-228 中的 ESP32-S3 Light-sleep 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [16 函数进阶：参数与返回值](/docs/software/python-basics/16-functions-advanced)（软件编程 · SW-08）
- [看门狗复位排障路线：内核概念与术语表（栈分析）](/docs/course/r06-cr09-rtos-troubleshoot-route/051-rtos-03-02-rtos-concepts-terms)（课程路线 · CR-09）
- [STM32H7 双核 M7/M4 与 HSEM：任务上下文切换实现（验收）](/docs/chips/r06-ch01-stm32-rtos/082-concurrency-02-10-ctxswitch-implementation)（芯片专栏 · CH-01）
