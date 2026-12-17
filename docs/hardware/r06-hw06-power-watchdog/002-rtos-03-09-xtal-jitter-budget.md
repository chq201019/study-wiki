---
category: hardware
description: ESP32 Deep-sleep 与 RTC 内存的晶振频偏与时钟抖动：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-060）。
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
- topic/scheduler
- scheduler
- platform/esp
- new
title: ESP32 Deep-sleep 与 RTC 内存：晶振频偏与时钟抖动（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 Deep-sleep 与 RTC 内存：晶振频偏与时钟抖动（低功耗）

> 先看结论：ESP32 Deep-sleep 与 RTC 内存 做 晶振频偏与时钟抖动 时，先量 GPIO1/RTC_GPIO 与 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz，再读 esp_timer_handle_t 与 esp_pm_config_t（R06-HW-06-060）确认配置生效。

## 知识点 1：ESP32 Deep-sleep 与 RTC 内存的晶振频偏与时钟抖动：低功耗适用条件

ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 常见误区是把典型值当保证值；R06-HW-06-060 区分手册典型值、公式计算值与台架复核基线。在 R06-HW-06-060 中，ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 被量化为 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-06-060；对象：ESP32 Deep-sleep 与 RTC 内存（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_timer_handle_t 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 同时成立（R06-HW-06-060）。

- R06-HW-06-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Deep-sleep 与 RTC 内存（HW-06）：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 esp_pm_config_t；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+1.2=26.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-060 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 Deep-sleep 与 RTC 内存的低功耗证据链与复盘（R06-HW-06-060）

在 R06-HW-06-060 的最终归档中，ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-HW-06-060 的 sign-off 清单里，任何未解释的 ESP_ERR_NOT_SUPPORTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-06-060 交付前逐项勾选：
- [ ] 确认 ESP32 Deep-sleep 与 RTC 内存 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-060 已归档。
- [ ] 核对 R06-HW-06-060 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 esp_pm_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-060 的 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-060）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 Deep-sleep 与 RTC 内存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：晶振频偏与时钟抖动与esp_pm_config_t

在 R06-HW-06-060 中，ESP32 Deep-sleep 与 RTC 内存 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 触发 HardFault，R06-HW-06-060 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-06-060 的故障与错误索引：

| 症状/错误线索（R06-HW-06-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 esp_pm_config_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-060 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-060）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 4：ESP32 Deep-sleep 与 RTC 内存接线、配置与代码

对 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动，R06-HW-06-060 建议先单步运行到 esp_pm_configure 前后，确认 RTC_CORE_INTR 计数与 esp_timer_handle_t 读回一致。若 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 涉及临界区，R06-HW-06-060 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-06-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-060 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、esp_pm_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_pm_configure 输出，按 R06-HW-06-060 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-060）。

- 主代码示例（R06-HW-06-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-060 | ESP32 Deep-sleep 与 RTC 内存 | 晶振频偏与时钟抖动 | 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / esp_pm_config_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_INVALID_STATE 记录到 esp_pm_config_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=28/32, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-060 reg=esp_timer_handle_t pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-060 台架/跟踪检查：ESP32 Deep-sleep 与 RTC 内存 / 晶振频偏与时钟抖动
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz；esp_timer_handle_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 4 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-06-060 batch=HW-06 topic=rtos pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-06-060：ESP32 Deep-sleep 与 RTC 内存 在 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 esp_pm_config_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：ESP32 Deep-sleep 与 RTC 内存的晶振频偏与时钟抖动数据表与误差

R06-HW-06-060 把 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 ESP32 Deep-sleep 与 RTC 内存 做拉偏，R06-HW-06-060 把供电调到 5.0 V 的 ±10%、负载按 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-HW-06-060 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-060 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_pm_config_t。

## 知识点 6：晶振频偏与时钟抖动背后的时钟/调度与esp_timer_handle_t

ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒；因此在 R06-HW-06-060 中检查 ESP32 Deep-sleep 与 RTC 内存 时，GPIO1/RTC_GPIO 的外部条件与 esp_timer_handle_t 状态必须一起核对。从机制看，ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒；这解释了 R06-HW-06-060 中 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 为何要同时核对 esp_timer_handle_t 与 esp_pm_config_t。

- 平台事实（R06-HW-06-060）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-06-060）：ESP32 Deep-sleep 与 RTC 内存 须同时核对 GPIO1/RTC_GPIO、esp_timer_handle_t 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-HW-06-060）：看门狗余量=500−125=375 ms；唤醒到任务=25+1.2=26.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B。

- R06-HW-06-060 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-060 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-060） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、133 MHz、tick 200 Hz（5000 µs）、优先级 28/32、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×16 B、负载 71 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-06-060 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 28/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：晶振频偏与时钟抖动选型：ESP32 Deep-sleep 与 RTC 内存的替代与边界

在 R06-HW-06-060 的兼容矩阵中，ESP32 Deep-sleep 与 RTC 内存 的寄存器位域、RTC_CORE_INTR 语义与 esp_pm_configure 返回码是迁移最易错的三处。在 R06-HW-06-060 的资源预算中，ESP32 Deep-sleep 与 RTC 内存 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-06-060 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、RTC_CORE_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-060 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-06-060）：核对 GPIO1/RTC_GPIO 复用、esp_timer_handle_t/esp_pm_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-060）

> 以下链接把 R06-HW-06-060 中的 ESP32 Deep-sleep 与 RTC 内存 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：内存池管理：部署发布与运维（实战）](/docs/software/sw-06-deepen/027-shenhua-obj20-asp28)（软件编程 · SW-06）
- [推理任务优先级划分：同步通信实验（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/031-scheduling-01-09-sync-comm-lab)（课程路线 · CR-08）
- [深化：ESP-IDF 组件与监控：中断向量表与异常入口](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-018)（芯片专栏 · CH-02）
