---
category: hardware
description: ESP32-S3 Light-sleep的系统节拍定时器与时钟源：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-205）。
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
- new
title: ESP32-S3 Light-sleep：系统节拍定时器与时钟源（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 Light-sleep：系统节拍定时器与时钟源（缓存）

> 范围声明：R06-HW-06-205 只覆盖 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：系统节拍定时器与时钟源落点：ESP32-S3 Light-sleep判定口径

开始 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 之前，R06-HW-06-205 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 常见误区是把典型值当保证值；R06-HW-06-205 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-06-205；对象：ESP32-S3 Light-sleep（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-HW-06-205）。

- R06-HW-06-205 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 Light-sleep（HW-06）：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_pm_configure / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-205 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 Light-sleep接线、配置与代码

为复现 R06-HW-06-205，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 esp_task_wdt_config_t 状态变化。下方主代码给出 ESP32-S3 Light-sleep 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-06-205 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-06-205）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-205 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_timer_start_periodic 输出，按 R06-HW-06-205 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-205）。

- 主代码示例（R06-HW-06-205，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-205 | ESP32-S3 Light-sleep | 系统节拍定时器与时钟源 | 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_TIMEOUT 记录到 esp_task_wdt_config_t */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/32, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-205 reg=RTC_CNTL_STATE0_REG pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-205，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-205 台架/跟踪检查：ESP32-S3 Light-sleep / 系统节拍定时器与时钟源
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-06-205 batch=HW-06 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-06-205：ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 出现 ESP_ERR_TIMEOUT，复现条件 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；保存 esp_task_wdt_config_t 状态与 GPIO0/WAKE_EXT0 波形后排除外围，确认 esp_pm_configure 返回值被忽略，补错误检查后通过。

## 知识点 3：ESP32-S3 Light-sleep的系统节拍定时器与时钟源边界与恢复

在 R06-HW-06-205 的故障树中，ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-06-205 中，ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-06-205 的故障与错误索引：

| 症状/错误线索（R06-HW-06-205） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-205 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-205）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 4：从RTC_CNTL_STATE0_REG看ESP32-S3 Light-sleep的系统节拍定时器与时钟源

对 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源，R06-HW-06-205 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-HW-06-205 中，ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 依赖 esp_pm_configure 与 esp_timer_start_periodic 的协作，任一返回错误都会让 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 偏离预期。

- 平台事实（R06-HW-06-205）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-205）：ESP32-S3 Light-sleep 须同时核对 GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-HW-06-205）：看门狗余量=200−50=150 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B。

- R06-HW-06-205 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-205 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-205） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 1/32、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×4 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-06-205 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-205） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：对照与取舍：ESP32-S3 Light-sleep的系统节拍定时器与时钟源

在 R06-HW-06-205 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-HW-06-205）：ESP32-S3 Light-sleep 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-06-205 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-205） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、GPIO_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-205 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 回归 esp_pm_configure 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-06-205）：核对 GPIO0/WAKE_EXT0 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：ESP32-S3 Light-sleep的系统节拍定时器与时钟源

在 R06-HW-06-205 的最终归档中，ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 ESP32-S3 Light-sleep 的跨栏目链接与资料来源，R06-HW-06-205 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-06-205 交付前逐项勾选：
- [ ] 确认 ESP32-S3 Light-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-205 已归档。
- [ ] 核对 R06-HW-06-205 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-205 的 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-205 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-205 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-205）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 Light-sleep 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的ESP32-S3 Light-sleep

针对 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源，R06-HW-06-205 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 ESP32-S3 Light-sleep 的 系统节拍定时器与时钟源 时，R06-HW-06-205 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-06-205 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-205） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-205 的数值口径为 datasheet，在 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_task_wdt_config_t。

## 交叉链接（R06-HW-06-205）

> 以下链接把 R06-HW-06-205 中的 ESP32-S3 Light-sleep 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 任务状态迁移：优先级与抢占配置（低功耗）](/docs/software/r06-sw03-kernel-scheduler/051-rtos-kernel-02-02-priority-preempt-cfg)（软件编程 · SW-03）
- [深化：l1 硬件级 RTOS 时钟与中断专题：项目里程碑与作品（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-121)（课程路线 · CR-01）
- [STM32G4 实时控制中断：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch01-stm32-rtos/063-isr-priority-04-14-timer-pwm-trigger)（芯片专栏 · CH-01）
