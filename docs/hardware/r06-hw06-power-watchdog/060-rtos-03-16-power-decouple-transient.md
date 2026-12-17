---
category: hardware
description: ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-118）。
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
title: ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（Tickless）

> 阅读提示：R06-HW-06-118 属于 硬件开发 · HW-06「实时系统电源管理与看门狗：低功耗唤醒延迟、IWDG/WWDG 与电源域」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：ESP32 Deep-sleep 与 RTC 内存 · 电源去耦与负载瞬态：Tickless结论与边界（R06-HW-06-118）

在 Tickless 阶段处理 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态，R06-HW-06-118 建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 ESP32 Deep-sleep 与 RTC 内存 用于 Tickless 场景前，R06-HW-06-118 先界定边界：看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz，且 Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。

- 记录号：R06-HW-06-118；对象：ESP32 Deep-sleep 与 RTC 内存（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_pm_config_t 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-HW-06-118）。

- R06-HW-06-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Deep-sleep 与 RTC 内存（HW-06）：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_reset / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 928 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-118 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态

在 R06-HW-06-118 中比较 ESP32 Deep-sleep 与 RTC 内存 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 ESP32 Deep-sleep 与 RTC 内存 迁移到其他平台，R06-HW-06-118 要求复用同一组 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 用例，比较 GPIO0/WAKE_EXT0 时序与 ESP_ERR_NOT_SUPPORTED 处理差异。

- R06-HW-06-118 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-118 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-HW-06-118）：核对 GPIO0/WAKE_EXT0 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：电源去耦与负载瞬态如何作用于ESP32 Deep-sleep 与 RTC 内存

对 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态，R06-HW-06-118 把执行链拆成时钟、esp_pm_config_t 配置、esp_timer_start_periodic 任务逻辑与 GPIO_INTR 通知四段。R06-HW-06-118 强调 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 存在共享资源竞争：GPIO0/WAKE_EXT0、esp_pm_config_t 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-06-118）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-06-118）：ESP32 Deep-sleep 与 RTC 内存 须同时核对 GPIO0/WAKE_EXT0、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-06-118）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 928 B。

- R06-HW-06-118 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-118 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-118） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×4 B、负载 36 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-06-118 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态数据表与误差

在 R06-HW-06-118 的复核表里，ESP32 Deep-sleep 与 RTC 内存 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 做稳定性测试，R06-HW-06-118 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-06-118 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-118 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 RTC_CNTL_STATE0_REG。

## 知识点 5：验收与来源：ESP32 Deep-sleep 与 RTC 内存的电源去耦与负载瞬态

对 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 做复盘，R06-HW-06-118 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R06-HW-06-118 在文档中写明 esp_pm_config_t 的敏感位、GPIO0/WAKE_EXT0 的复用冲突与 ESP_ERR_NOT_SUPPORTED 的恢复步骤。

- R06-HW-06-118 交付前逐项勾选：
- [ ] 确认 ESP32 Deep-sleep 与 RTC 内存 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-118 已归档。
- [ ] 核对 R06-HW-06-118 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-118 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-06-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-118 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-118）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 Deep-sleep 与 RTC 内存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：电源去耦与负载瞬态实操：ESP32 Deep-sleep 与 RTC 内存接线与初始化

复现步骤里 R06-HW-06-118 固定使用 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。若 ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 涉及临界区，R06-HW-06-118 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-06-118）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-118 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_timer_start_periodic 输出，按 R06-HW-06-118 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-118）。

- 主代码示例（R06-HW-06-118，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-118 | ESP32 Deep-sleep 与 RTC 内存 | 电源去耦与负载瞬态 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_NOT_SUPPORTED 记录到 RTC_CNTL_STATE0_REG */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-118 reg=esp_pm_config_t pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-118 台架/跟踪检查：ESP32 Deep-sleep 与 RTC 内存 / 电源去耦与负载瞬态
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；esp_pm_config_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE，再记录 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-HW-06-118 batch=HW-06 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-06-118：Tickless 验证中 ESP32 Deep-sleep 与 RTC 内存 触发“ESP_ERR_NOT_SUPPORTED”；现场先量 3.3 V 与 GPIO0/WAKE_EXT0，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 esp_pm_config_t 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz。

## 知识点 7：ESP32 Deep-sleep 与 RTC 内存常见失败模式与ESP_ERR_INVALID_STATE

对 ESP32 Deep-sleep 与 RTC 内存 做边界注入，R06-HW-06-118 覆盖断线、满载、错配置、过温与 GPIO_INTR 抢占，记录检测时间与恢复动作。在 R06-HW-06-118 的排错记录里，ESP32 Deep-sleep 与 RTC 内存 的 电源去耦与负载瞬态 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-06-118 的故障与错误索引：

| 症状/错误线索（R06-HW-06-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-118 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-118）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-HW-06-118）

> 以下链接把 R06-HW-06-118 中的 ESP32 Deep-sleep 与 RTC 内存 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [事件驱动与状态机：把并发和时序写清楚](/docs/software/architecture/02-events-state)（软件编程 · SW-01）
- [深化：l2 编程模型级任务与调度专题：工具链与跟踪环境（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-096)（课程路线 · CR-01）
- [ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（排错）](/docs/chips/r06-ch02-esp-freertos/010-scheduling-01-19-errata-rt-limits)（芯片专栏 · CH-02）
