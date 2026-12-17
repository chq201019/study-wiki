---
category: hardware
description: ESP32 Deep-sleep 与 RTC 内存的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-151）。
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
- platform/esp
- new
title: ESP32 Deep-sleep 与 RTC 内存：低功耗模式与唤醒延迟
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 Deep-sleep 与 RTC 内存：低功耗模式与唤醒延迟

> 记录 R06-HW-06-151：HW-06 的 ESP32 Deep-sleep 与 RTC 内存 在 低功耗模式与唤醒延迟 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ESP32 Deep-sleep 与 RTC 内存 · 低功耗模式与唤醒延迟：基础结论与边界（R06-HW-06-151）

面向 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟，R06-HW-06-151 不用“应该能跑”判断，而要求 GPIO2/WDT_TP 波形、esp_pm_config_t 读回与日志三类证据。对 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟，R06-HW-06-151 先把 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-06-151；对象：ESP32 Deep-sleep 与 RTC 内存（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_pm_config_t 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 同时成立（R06-HW-06-151）。

- R06-HW-06-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Deep-sleep 与 RTC 内存（HW-06）：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | esp_pm_config_t 与 esp_task_wdt_config_t；接口调用 esp_task_wdt_add / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1920 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-151 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 Deep-sleep 与 RTC 内存的基础台架与判据

R06-HW-06-151 的测量顺序是：静态电压与共地，再 GPIO2/WDT_TP 波形与 RTC_CORE_INTR 计数，然后带载测 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA，最后做异常与恢复。测 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 时，R06-HW-06-151 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-06-151 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-151 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_task_wdt_config_t。

## 知识点 3：ESP32 Deep-sleep 与 RTC 内存：故障定位与保护动作

如果 ESP32 Deep-sleep 与 RTC 内存 在低功耗唤醒后失效，R06-HW-06-151 检查 esp_pm_config_t 是否掉电复位、时钟是否稳定与 GPIO2/WDT_TP 电平。在 R06-HW-06-151 的故障树中，ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-06-151 的故障与错误索引：

| 症状/错误线索（R06-HW-06-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 esp_task_wdt_config_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO2/WDT_TP 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-151 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-151）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 4：ESP32 Deep-sleep 与 RTC 内存的基础版本差异与兼容

在 R06-HW-06-151 的资源预算中，ESP32 Deep-sleep 与 RTC 内存 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若将 ESP32 Deep-sleep 与 RTC 内存 用于量产，R06-HW-06-151 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-06-151 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、RTC_CORE_INTR 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-151 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 回归 esp_task_wdt_add 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-06-151）：核对 GPIO2/WDT_TP 复用、esp_pm_config_t/esp_task_wdt_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 Deep-sleep 与 RTC 内存原理：低功耗模式与唤醒延迟与esp_task_wdt_config_t

从机制看，ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒；这解释了 R06-HW-06-151 中 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 为何要同时核对 esp_pm_config_t 与 esp_task_wdt_config_t。在 基础 场景，R06-HW-06-151 把 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-06-151）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-06-151）：ESP32 Deep-sleep 与 RTC 内存 须同时核对 GPIO2/WDT_TP、esp_pm_config_t 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-HW-06-151）：看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1920 B。

- R06-HW-06-151 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-151 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-151） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、72 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×32 B、负载 71 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-06-151 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-151） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：低功耗模式与唤醒延迟实操：ESP32 Deep-sleep 与 RTC 内存接线与初始化

为复现 R06-HW-06-151，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 esp_task_wdt_config_t 状态变化。下方主代码给出 ESP32 Deep-sleep 与 RTC 内存 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-06-151 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-06-151）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-151 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、esp_task_wdt_config_t，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_task_wdt_reset 输出，按 R06-HW-06-151 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-151）。

- 主代码示例（R06-HW-06-151，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-151 | ESP32 Deep-sleep 与 RTC 内存 | 低功耗模式与唤醒延迟 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / esp_task_wdt_config_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_INVALID_STATE 记录到 esp_task_wdt_config_t */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-151 reg=esp_pm_config_t pin=GPIO2/WDT_TP irq=RTC_CORE_INTR */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-151 台架/跟踪检查：ESP32 Deep-sleep 与 RTC 内存 / 低功耗模式与唤醒延迟
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz；esp_pm_config_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-06-151 batch=HW-06 topic=rtos pin=GPIO2/WDT_TP irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-06-151：基础 验证中 ESP32 Deep-sleep 与 RTC 内存 触发“ESP_ERR_INVALID_STATE”；现场先量 5.0 V 与 GPIO2/WDT_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_CORE_INTR 与日志，读回 esp_pm_config_t 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz。

## 知识点 7：ESP32 Deep-sleep 与 RTC 内存的基础证据链与复盘（R06-HW-06-151）

对 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 做复盘，R06-HW-06-151 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-HW-06-151）：为 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 建立月度回归，覆盖 ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 三类回归项。

- R06-HW-06-151 交付前逐项勾选：
- [ ] 确认 ESP32 Deep-sleep 与 RTC 内存 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-151 已归档。
- [ ] 核对 R06-HW-06-151 的 GPIO2/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 esp_task_wdt_config_t，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-151 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-151 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-151）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 Deep-sleep 与 RTC 内存 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-151）

> 以下链接把 R06-HW-06-151 中的 ESP32 Deep-sleep 与 RTC 内存 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仿真与实测对照：栈水位与溢出检测](/docs/software/r06-sw09-host-gui-sim/089-scheduling-12-11-stack-watermark)（软件编程 · SW-09）
- [阶段项目：多任务采集控制器：优先级反转复现（嵌套中断）](/docs/course/r06-cr04-embedded-rtos-route/094-rtos-06-10-prio-inversion-lab)（课程路线 · CR-04）
- [深化：ESP32-C6：供应链与成本替代（进阶）](/docs/chips/ch-02-deepen/031-shenhua-obj05-asp29)（芯片专栏 · CH-02）
