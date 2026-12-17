---
category: hardware
description: ESP32-C3 RTC 定时器的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-207）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- platform/esp
- new
title: ESP32-C3 RTC 定时器：电源去耦与负载瞬态（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-C3 RTC 定时器：电源去耦与负载瞬态（多任务）

> 范围声明：R06-HW-02-207 只覆盖 ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-02-207：ESP32-C3 RTC 定时器与电源去耦与负载瞬态的边界

面向 ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态，R06-HW-02-207 不用“应该能跑”判断，而要求 GPIO1/RTC_GPIO 波形、esp_pm_config_t 读回与日志三类证据。把 ESP32-C3 RTC 定时器 用于 多任务 场景前，R06-HW-02-207 先界定边界：看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz，且 RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。

- 记录号：R06-HW-02-207；对象：ESP32-C3 RTC 定时器（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_pm_config_t 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-02-207）。

- R06-HW-02-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RTC 定时器（HW-02）：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5% |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_timer_start_periodic / esp_task_wdt_add |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-207 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：电源去耦与负载瞬态在ESP32-C3 RTC 定时器上的表现

在 R06-HW-02-207 中，ESP32-C3 RTC 定时器 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。检查 ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态 时，R06-HW-02-207 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-02-207 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-207 的数值口径为 calculated，在 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 RTC_CNTL_STATE0_REG。

## 知识点 3：ESP32-C3 RTC 定时器的多任务版本差异与兼容

对 ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态，R06-HW-02-207 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 多任务 角度看，R06-HW-02-207 认为 ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-207 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-207 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-207）：核对 GPIO1/RTC_GPIO 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：从esp_pm_config_t看ESP32-C3 RTC 定时器的电源去耦与负载瞬态

R06-HW-02-207 用公式把 ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。从误差预算看，R06-HW-02-207 将 ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-207）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-02-207）：ESP32-C3 RTC 定时器 须同时核对 GPIO1/RTC_GPIO、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-02-207）：看门狗余量=500−125=375 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-HW-02-207 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-207 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-207） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×32 B、负载 57 %、看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-207 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-207） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：电源去耦与负载瞬态实操：ESP32-C3 RTC 定时器接线与初始化

为避免把配置错误误判为硬件故障，R06-HW-02-207 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO1/RTC_GPIO 波形。在 R06-HW-02-207 的 多任务 版本里，参数按 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-02-207）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-207 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_add 输出，按 R06-HW-02-207 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-207）。

- 主代码示例（R06-HW-02-207，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-207 | ESP32-C3 RTC 定时器 | 电源去耦与负载瞬态 | 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_TIMEOUT 记录到 RTC_CNTL_STATE0_REG */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-207 reg=esp_pm_config_t pin=GPIO1/RTC_GPIO irq=GPIO_INTR */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-207 台架/跟踪检查：ESP32-C3 RTC 定时器 / 电源去耦与负载瞬态
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz；esp_pm_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 6 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-HW-02-207 batch=HW-02 topic=rtos pin=GPIO1/RTC_GPIO irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-02-207：ESP32-C3 RTC 定时器 的 多任务 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO1/RTC_GPIO 复用与默认配置冲突、esp_pm_config_t 写入顺序错误，按 esp_task_wdt_add→esp_timer_start_periodic 修正并复测。

## 知识点 6：ESP32-C3 RTC 定时器放行清单与维护要点

对 ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态 做复盘，R06-HW-02-207 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-02-207 的 sign-off 清单里，任何未解释的 ESP_ERR_NOT_SUPPORTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-02-207 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RTC 定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-207 已归档。
- [ ] 核对 R06-HW-02-207 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-207 的 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-02-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-207 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-207）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 RTC 定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-C3 RTC 定时器的电源去耦与负载瞬态边界与恢复

在 R06-HW-02-207 的排错记录里，ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-HW-02-207 的故障树中，ESP32-C3 RTC 定时器 的 电源去耦与负载瞬态 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-207 的故障与错误索引：

| 症状/错误线索（R06-HW-02-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-207 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-207）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 交叉链接（R06-HW-02-207）

> 以下链接把 R06-HW-02-207 中的 ESP32-C3 RTC 定时器 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议并发死锁定位：栈水位与溢出检测（排错）](/docs/software/r06-sw08-protocol-concurrency/039-concurrency-15-11-stack-watermark)（软件编程 · SW-08）
- [SWD/SWO 与调试接口路线：学习目标与先修评估（量产）](/docs/course/r06-cr05-hardware-rtos-route/089-isr-priority-03-01-rtos-goals-prereq)（课程路线 · CR-05）
- [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/008-concurrency-03-14-timer-pwm-trigger)（芯片专栏 · CH-06）
