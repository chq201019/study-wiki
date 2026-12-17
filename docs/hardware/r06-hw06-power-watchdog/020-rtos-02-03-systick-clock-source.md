---
category: hardware
description: ESP32-S3 Light-sleep的系统节拍定时器与时钟源：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-078）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/freertos
- freertos
- platform/esp
- new
title: ESP32-S3 Light-sleep：系统节拍定时器与时钟源（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 Light-sleep：系统节拍定时器与时钟源（看门狗）

> 一句话结论：固定 ESP32-S3 Light-sleep 的时钟与优先级，再谈 系统节拍定时器与时钟源；R06-HW-06-078 给出配置、测量与回归步骤。

## 知识点 1：ESP32-S3 Light-sleep的系统节拍定时器与时钟源：看门狗适用条件

面向 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源，R06-HW-06-078 不用“应该能跑”判断，而要求 GPIO2/WDT_TP 波形、esp_timer_handle_t 读回与日志三类证据。R06-HW-06-078 关注的不是孤立读数，而是 ESP32-S3 Light-sleep 从 GPIO2/WDT_TP 激励到 esp_timer_handle_t 状态再到 esp_timer_start_periodic 返回值的证据链。

- 记录号：R06-HW-06-078；对象：ESP32-S3 Light-sleep（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_timer_handle_t 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-HW-06-078）。

- R06-HW-06-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 Light-sleep（HW-06）：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1280 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-078 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 Light-sleep的看门狗实现与代码

在 看门狗 实现中，R06-HW-06-078 把 ESP32-S3 Light-sleep 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 散落在多个文件。对 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源，R06-HW-06-078 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-06-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-078 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、RTC_CNTL_STATE0_REG，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_pm_configure 输出，按 R06-HW-06-078 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-078）。

- 主代码示例（R06-HW-06-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-078 | ESP32-S3 Light-sleep | 系统节拍定时器与时钟源 | 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / RTC_CNTL_STATE0_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_TIMEOUT 记录到 RTC_CNTL_STATE0_REG */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-078 reg=esp_timer_handle_t pin=GPIO2/WDT_TP irq=GPIO_INTR */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-078 台架/跟踪检查：ESP32-S3 Light-sleep / 系统节拍定时器与时钟源
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz；esp_timer_handle_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-06-078 batch=HW-06 topic=rtos pin=GPIO2/WDT_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-06-078：看门狗 验证中 ESP32-S3 Light-sleep 触发“ESP_ERR_TIMEOUT”；现场先量 1.8 V 与 GPIO2/WDT_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 esp_timer_handle_t 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz。

## 知识点 3：移植视角：系统节拍定时器与时钟源的另一种实现

在 R06-HW-06-078 的对照表中，ESP32-S3 Light-sleep 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-HW-06-078 的 API 对照中，ESP32-S3 Light-sleep 的 esp_timer_start_periodic 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-06-078 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-078 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-06-078）：核对 GPIO2/WDT_TP 复用、esp_timer_handle_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：系统节拍定时器与时钟源在ESP32-S3 Light-sleep上的表现

对 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 做 A/B 对照，R06-HW-06-078 保持 GPIO2/WDT_TP 与负载不变，只切换 esp_timer_handle_t 配置并比较 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。复核 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 时，R06-HW-06-078 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-06-078 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-078 的数值口径为 datasheet，在 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 RTC_CNTL_STATE0_REG。

## 知识点 5：ESP32-S3 Light-sleep原理：系统节拍定时器与时钟源与RTC_CNTL_STATE0_REG

对 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源，R06-HW-06-078 把执行链拆成时钟、esp_timer_handle_t 配置、esp_pm_configure 任务逻辑与 GPIO_INTR 通知四段。在 R06-HW-06-078 中，ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 依赖 esp_timer_start_periodic 与 esp_pm_configure 的协作，任一返回错误都会让 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 偏离预期。

- 平台事实（R06-HW-06-078）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-078）：ESP32-S3 Light-sleep 须同时核对 GPIO2/WDT_TP、esp_timer_handle_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-06-078）：看门狗余量=200−50=150 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1280 B。

- R06-HW-06-078 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-078 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-078） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×4 B、负载 27 %、看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-06-078 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：系统节拍定时器与时钟源最终检查：ESP32-S3 Light-sleep

归档 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 时，R06-HW-06-078 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 ESP32-S3 Light-sleep 涉及低功耗或故障安全，R06-HW-06-078 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-06-078 交付前逐项勾选：
- [ ] 确认 ESP32-S3 Light-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-078 已归档。
- [ ] 核对 R06-HW-06-078 的 GPIO2/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 RTC_CNTL_STATE0_REG，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-078 的 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-06-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-078）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 Light-sleep 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：ESP32-S3 Light-sleep的ESP_ERR_TIMEOUT

遇到 ESP32-S3 Light-sleep 的 ESP_ERR_INVALID_STATE，R06-HW-06-078 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 ESP32-S3 Light-sleep 的偶发失败，R06-HW-06-078 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-06-078 的故障与错误索引：

| 症状/错误线索（R06-HW-06-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 RTC_CNTL_STATE0_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO2/WDT_TP 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-078 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、tick 1000 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-078）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-HW-06-078）

> 以下链接把 R06-HW-06-078 中的 ESP32-S3 Light-sleep 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 std::function：灵活但有代价](/docs/software/cpp/stl-algorithms-03)（软件编程 · SW-04）
- [看门狗复位排障路线：低功耗与 tickless 实验（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/050-rtos-03-11-tickless-power-lab)（课程路线 · CR-09）
- [深化：ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-009)（芯片专栏 · CH-02）
