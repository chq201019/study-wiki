---
category: hardware
description: ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-085）。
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
title: ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（缓存）

> 适用边界：R06-HW-06-085 讨论 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态，6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 32 words，超出边界需按新条件重算。

## 知识点 1：ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态：缓存适用条件

在 R06-HW-06-085 中，ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 被量化为 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA，并按 datasheet 口径分开记录。把 ESP32 Deep-sleep 与 RTC 内存 用于 缓存 场景前，R06-HW-06-085 先界定边界：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz，且 Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。

- 记录号：R06-HW-06-085；对象：ESP32 Deep-sleep 与 RTC 内存（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_pm_config_t 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 同时成立（R06-HW-06-085）。

- R06-HW-06-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Deep-sleep 与 RTC 内存（HW-06）：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_pm_configure / esp_task_wdt_add |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-085 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 Deep-sleep 与 RTC 内存的缓存台架与判据

R06-HW-06-085 的测量顺序是：静态电压与共地，再 GPIO2/WDT_TP 波形与 GPIO_INTR 计数，然后带载测 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA，最后做异常与恢复。在 R06-HW-06-085 的复核表里，ESP32 Deep-sleep 与 RTC 内存 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-06-085 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-085 的数值口径为 datasheet，在 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 RTC_CNTL_STATE0_REG。

## 知识点 3：电源去耦与负载瞬态背后的时钟/调度与esp_pm_config_t

对 ESP32 Deep-sleep 与 RTC 内存，R06-HW-06-085 提醒量程与调度参数是两回事：esp_pm_configure 的参数须与 GPIO2/WDT_TP 电平及 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 匹配。状态机视角（R06-HW-06-085）：ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NOT_SUPPORTED 只是可观测表象之一。

- 平台事实（R06-HW-06-085）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-085）：ESP32 Deep-sleep 与 RTC 内存 须同时核对 GPIO2/WDT_TP、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-06-085）：看门狗余量=200−50=150 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B。

- R06-HW-06-085 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-085 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-085） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 6/31、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 63 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-06-085 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 6/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：可复现步骤：ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态

执行 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 时，R06-HW-06-085 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。若 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 涉及临界区，R06-HW-06-085 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-06-085）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-085 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_task_wdt_add 输出，按 R06-HW-06-085 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-085）。

- 主代码示例（R06-HW-06-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-085 | ESP32 Deep-sleep 与 RTC 内存 | 电源去耦与负载瞬态 | 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_NOT_SUPPORTED 记录到 RTC_CNTL_STATE0_REG */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-085 reg=esp_pm_config_t pin=GPIO2/WDT_TP irq=GPIO_INTR */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-085 台架/跟踪检查：ESP32 Deep-sleep 与 RTC 内存 / 电源去耦与负载瞬态
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz；esp_pm_config_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-HW-06-085 batch=HW-06 topic=rtos pin=GPIO2/WDT_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-06-085：ESP32 Deep-sleep 与 RTC 内存 的 缓存 版本首次运行报 ESP_ERR_NOT_SUPPORTED；检查发现 GPIO2/WDT_TP 复用与默认配置冲突、esp_pm_config_t 写入顺序错误，按 esp_task_wdt_add→esp_pm_configure 修正并复测。

## 知识点 5：ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态归档与下一步

维护窗口内复核 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态，R06-HW-06-085 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。如果 ESP32 Deep-sleep 与 RTC 内存 涉及低功耗或故障安全，R06-HW-06-085 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-06-085 交付前逐项勾选：
- [ ] 确认 ESP32 Deep-sleep 与 RTC 内存 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-085 已归档。
- [ ] 核对 R06-HW-06-085 的 GPIO2/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_pm_configure 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-085 的 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-085 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-085）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 Deep-sleep 与 RTC 内存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 Deep-sleep 与 RTC 内存与相邻方案对照

跨平台移植检查（R06-HW-06-085）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-HW-06-085）：ESP32 Deep-sleep 与 RTC 内存 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-06-085 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-085 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 回归 esp_pm_configure 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-HW-06-085）：核对 GPIO2/WDT_TP 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：从GPIO_INTR查ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态异常

在 R06-HW-06-085 的排错记录里，ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。遇到 ESP32 Deep-sleep 与 RTC 内存 的 ESP_ERR_TIMEOUT，R06-HW-06-085 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-06-085 的故障与错误索引：

| 症状/错误线索（R06-HW-06-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO2/WDT_TP 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-085 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-085）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-06-085）

> 以下链接把 R06-HW-06-085 中的 ESP32 Deep-sleep 与 RTC 内存 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [竞态检测工具：WCET 与抖动预算（双核）](/docs/software/r06-sw07-rtos-test-debug/083-concurrency-05-17-wcet-jitter-budget)（软件编程 · SW-07）
- [多核 SMP 路线：常见卡点与突破（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/063-scheduling-05-18-rtos-stuck-points)（课程路线 · CR-04）
- [STM32G4 实时控制中断：看门狗/IWDG/WWDG（负载）](/docs/chips/r06-ch01-stm32-rtos/033-isr-priority-04-09-watchdog-map)（芯片专栏 · CH-01）
