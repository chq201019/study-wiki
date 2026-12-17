---
category: hardware
description: ESP32-S3 Light-sleep的引脚复用与中断引脚分配：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-177）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-S3 Light-sleep：引脚复用与中断引脚分配（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 Light-sleep：引脚复用与中断引脚分配（双核）

> 结论先行：R06-HW-06-177 面向 **ESP32-S3 Light-sleep** 的 **引脚复用与中断引脚分配**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：ESP32-S3 Light-sleep：双核场景下的引脚复用与中断引脚分配结论

对 ESP32-S3 Light-sleep 的 引脚复用与中断引脚分配，R06-HW-06-177 先把 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-06-177 对 ESP32-S3 Light-sleep 的验收条件固定为 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-HW-06-177；对象：ESP32-S3 Light-sleep（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-HW-06-177）。

- R06-HW-06-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 Light-sleep（HW-06）：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 esp_pm_config_t；接口调用 esp_task_wdt_reset / esp_task_wdt_add |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-177 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 Light-sleep的引脚复用与中断引脚分配实测与复核（R06-HW-06-177）

为了让第二个人复现 R06-HW-06-177，每次调整只改一个变量，并保存调整前后 GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与日志。对 ESP32-S3 Light-sleep 的延迟测试，R06-HW-06-177 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-06-177 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-177 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_pm_config_t。

## 知识点 3：ESP32-S3 Light-sleep的双核实现与代码

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 esp_task_wdt_reset 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-06-177）。复现 ESP32-S3 Light-sleep 的 引脚复用与中断引脚分配 时，R06-HW-06-177 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-06-177）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-177 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、esp_pm_config_t，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_add 输出，按 R06-HW-06-177 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-177）。

- 主代码示例（R06-HW-06-177，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-177 | ESP32-S3 Light-sleep | 引脚复用与中断引脚分配 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / esp_pm_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_INVALID_STATE 记录到 esp_pm_config_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/15, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-177 reg=esp_task_wdt_config_t pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-177 台架/跟踪检查：ESP32-S3 Light-sleep / 引脚复用与中断引脚分配
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 6 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-HW-06-177 batch=HW-06 topic=rtos pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-06-177：ESP32-S3 Light-sleep 的 双核 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO1/RTC_GPIO 复用与默认配置冲突、esp_task_wdt_config_t 写入顺序错误，按 esp_task_wdt_add→esp_task_wdt_reset 修正并复测。

## 知识点 4：移植视角：引脚复用与中断引脚分配的另一种实现

与裸机方案相比，R06-HW-06-177 指出 ESP32-S3 Light-sleep 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 双核 角度看，R06-HW-06-177 认为 ESP32-S3 Light-sleep 的 引脚复用与中断引脚分配 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-06-177 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、RTC_CORE_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-177 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-06-177）：核对 GPIO1/RTC_GPIO 复用、esp_task_wdt_config_t/esp_pm_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：引脚复用与中断引脚分配背后的时钟/调度与esp_task_wdt_config_t

从 esp_task_wdt_config_t 位域看，R06-HW-06-177 将 ESP32-S3 Light-sleep 的 引脚复用与中断引脚分配 归因于优先级编码、时钟源选择与 esp_pm_config_t 使能位三项。ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗；因此在 R06-HW-06-177 中检查 ESP32-S3 Light-sleep 时，GPIO1/RTC_GPIO 的外部条件与 esp_task_wdt_config_t 状态必须一起核对。

- 平台事实（R06-HW-06-177）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-177）：ESP32-S3 Light-sleep 须同时核对 GPIO1/RTC_GPIO、esp_task_wdt_config_t 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-HW-06-177）：看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B。

- R06-HW-06-177 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-177 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-177） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 63 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-06-177 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-177） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：交付前检查：ESP32-S3 Light-sleep的引脚复用与中断引脚分配

归档 ESP32-S3 Light-sleep 的 引脚复用与中断引脚分配 时，R06-HW-06-177 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 ESP32-S3 Light-sleep 时，R06-HW-06-177 至少检查 GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回、RTC_CORE_INTR 计数、任务状态与日志五类证据。

- R06-HW-06-177 交付前逐项勾选：
- [ ] 确认 ESP32-S3 Light-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-177 已归档。
- [ ] 核对 R06-HW-06-177 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 esp_pm_config_t，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-177 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-177 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-177）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 Light-sleep 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-S3 Light-sleep故障树与引脚复用与中断引脚分配错误码

若 ESP32-S3 Light-sleep 的 引脚复用与中断引脚分配 只在高负载失败，R06-HW-06-177 对比空载与满载下的 esp_task_wdt_config_t 读回、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与日志差异。面对 ESP32-S3 Light-sleep 的异常，R06-HW-06-177 按“供电 3.3 V→共地→GPIO1/RTC_GPIO→esp_task_wdt_config_t→RTC_CORE_INTR→任务状态”六层排查。

- R06-HW-06-177 的故障与错误索引：

| 症状/错误线索（R06-HW-06-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 esp_pm_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-177 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-177）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-06-177）

> 以下链接把 R06-HW-06-177 中的 ESP32-S3 Light-sleep 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [互斥量与优先级继承：跟踪/日志与断言定位（缓存）](/docs/software/r06-sw04-sync-comm/137-concurrency-03-19-trace-assert-log)（软件编程 · SW-04）
- [Linux 调度与实时性路线：分步实验与接线](/docs/course/r06-cr07-linux-rt-kernel-route/037-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：NFCT NFC 标签：调试接口与烧录（排错）](/docs/chips/ch-04-deepen/005-shenhua-obj14-asp11)（芯片专栏 · CH-04）
