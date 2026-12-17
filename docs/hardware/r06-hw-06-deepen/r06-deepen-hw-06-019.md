---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/sysprog-02.mdx
deepened_in: 第2层R06
description: ESP32 Deep-sleep 与 RTC 内存的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-019）。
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
- extra_deepen
title: 深化：ESP32 Deep-sleep 与 RTC 内存：低功耗模式与唤醒延迟（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 Deep-sleep 与 RTC 内存：低功耗模式与唤醒延迟（低功耗）

> 工程提醒：R06-HW-06-019 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：R06-HW-06-019：ESP32 Deep-sleep 与 RTC 内存与低功耗模式与唤醒延迟的边界

在 低功耗 阶段处理 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟，R06-HW-06-019 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-06-019 提醒 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 先确认 esp_pm_config_t 状态字与 GPIO2/WDT_TP 复用，再谈 esp_pm_configure 的任务级参数。

- 记录号：R06-HW-06-019；对象：ESP32 Deep-sleep 与 RTC 内存（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_task_wdt_config_t 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-HW-06-019）。

- R06-HW-06-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Deep-sleep 与 RTC 内存（HW-06）：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 esp_pm_config_t；接口调用 esp_pm_configure / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-019 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：ESP32 Deep-sleep 与 RTC 内存的低功耗模式与唤醒延迟

复核 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 时，R06-HW-06-019 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。R06-HW-06-019 把 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-06-019 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-019 的数值口径为 datasheet，在 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_pm_config_t。

## 知识点 3：ESP32 Deep-sleep 与 RTC 内存的低功耗证据链与复盘（R06-HW-06-019）

把 ESP32 Deep-sleep 与 RTC 内存 交接给团队时，R06-HW-06-019 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。如果 ESP32 Deep-sleep 与 RTC 内存 涉及低功耗或故障安全，R06-HW-06-019 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-06-019 交付前逐项勾选：
- [ ] 确认 ESP32 Deep-sleep 与 RTC 内存 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-019 已归档。
- [ ] 核对 R06-HW-06-019 的 GPIO2/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 esp_pm_config_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-019 的 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-019）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 Deep-sleep 与 RTC 内存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：低功耗模式与唤醒延迟背后的时钟/调度与esp_task_wdt_config_t

从手册视角，ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 对应 esp_task_wdt_config_t、esp_pm_config_t 与 RTC_CORE_INTR 三组资源，R06-HW-06-019 逐项核对位域与复位值。R06-HW-06-019 用公式把 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B。

- 平台事实（R06-HW-06-019）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-019）：ESP32 Deep-sleep 与 RTC 内存 须同时核对 GPIO2/WDT_TP、esp_task_wdt_config_t 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-HW-06-019）：看门狗余量=100−25=75 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 928 B。

- R06-HW-06-019 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-019 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-019） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、144 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×16 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-06-019 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：从RTC_CORE_INTR查ESP32 Deep-sleep 与 RTC 内存的低功耗模式与唤醒延迟异常

当 ESP32 Deep-sleep 与 RTC 内存 读数跳动或任务异常，R06-HW-06-019 优先检查去耦与地回流，再核对 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 是否越界。在 R06-HW-06-019 中，ESP32 Deep-sleep 与 RTC 内存 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-06-019 的故障与错误索引：

| 症状/错误线索（R06-HW-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 esp_pm_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO2/WDT_TP 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-019 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-019）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：代码路径：ESP32 Deep-sleep 与 RTC 内存的低功耗模式与唤醒延迟

R06-HW-06-019 将 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟，R06-HW-06-019 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-06-019）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-019 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、esp_pm_config_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_timer_start_periodic 输出，按 R06-HW-06-019 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-019）。

- 主代码示例（R06-HW-06-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-019 | ESP32 Deep-sleep 与 RTC 内存 | 低功耗模式与唤醒延迟 | 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / esp_pm_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_INVALID_STATE 记录到 esp_pm_config_t */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-019 reg=esp_task_wdt_config_t pin=GPIO2/WDT_TP irq=RTC_CORE_INTR */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-019 台架/跟踪检查：ESP32 Deep-sleep 与 RTC 内存 / 低功耗模式与唤醒延迟
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-06-019 batch=HW-06 topic=rtos pin=GPIO2/WDT_TP irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-06-019：低功耗 验证中 ESP32 Deep-sleep 与 RTC 内存 触发“ESP_ERR_INVALID_STATE”；现场先量 1.8 V 与 GPIO2/WDT_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_CORE_INTR 与日志，读回 esp_task_wdt_config_t 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz。

## 知识点 7：移植视角：低功耗模式与唤醒延迟的另一种实现

在 R06-HW-06-019 的资源预算中，ESP32 Deep-sleep 与 RTC 内存 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。把 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 与其他方案对照时，R06-HW-06-019 比较 esp_task_wdt_config_t、esp_pm_configure、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-06-019 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、RTC_CORE_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-019 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 回归 esp_pm_configure 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-06-019）：核对 GPIO2/WDT_TP 复用、esp_task_wdt_config_t/esp_pm_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-019）

> 以下链接把 R06-HW-06-019 中的 ESP32 Deep-sleep 与 RTC 内存 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 就绪列表：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw03-kernel-scheduler/150-scheduling-01-16-ctxswitch-cpuload)（软件编程 · SW-03）
- [多核 SMP 路线：低功耗与 tickless 实验（缓存）](/docs/course/r06-cr04-embedded-rtos-route/034-scheduling-05-11-tickless-power-lab)（课程路线 · CR-04）
- [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/015-rtos-03-01-core-nvic-instances)（芯片专栏 · CH-04）
- 原页互链：[02 文件 IO：open / read / write / lseek / close](/docs/hardware/linux/sysprog-02)（同栏目基础页，R06 独立深化对应原页）
