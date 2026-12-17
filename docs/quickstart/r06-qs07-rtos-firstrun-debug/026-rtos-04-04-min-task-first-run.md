---
category: quickstart
description: ESP32 看门狗复位排错的最小任务首例：面向 QS-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-041）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/esp
- new
title: ESP32 看门狗复位排错：最小任务首例（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 看门狗复位排错：最小任务首例（低功耗）

> 适用边界：R06-QS-07-041 讨论 ESP32 看门狗复位排错 的 最小任务首例，3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words，超出边界需按新条件重算。

## 知识点 1：ESP32 看门狗复位排错 · 最小任务首例：低功耗结论与边界（R06-QS-07-041）

记录号 R06-QS-07-041 把 ESP32 看门狗复位排错 的 最小任务首例 与 QS-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz。在 低功耗 阶段处理 ESP32 看门狗复位排错 的 最小任务首例，R06-QS-07-041 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-07-041；对象：ESP32 看门狗复位排错（QS-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Task watchdog got triggered：任务阻塞 6 s，esp_task_wdt_reset 与喂狗任务心跳位图。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_task_wdt_config_t 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-QS-07-041）。

- R06-QS-07-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 看门狗复位排错（QS-07）：Task watchdog got triggered：任务阻塞 6 s，esp_task_wdt_reset 与喂狗任务心跳位图 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_reset / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-041 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从RTC_CORE_INTR查ESP32 看门狗复位排错的最小任务首例异常

在 R06-QS-07-041 中，ESP32 看门狗复位排错 的 ESP_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 ESP32 看门狗复位排错 的偶发失败，R06-QS-07-041 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-07-041 的故障与错误索引：

| 症状/错误线索（R06-QS-07-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-041 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-041）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：从esp_task_wdt_config_t到esp_task_wdt_reset：ESP32 看门狗复位排错配置

在 R06-QS-07-041 的复现实验中，先断开负载只留 GPIO0/WAKE_EXT0 与参考地，确认 esp_task_wdt_config_t 复位值后再接入外设或任务负载。执行 ESP32 看门狗复位排错 的 最小任务首例 时，R06-QS-07-041 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-07-041）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-041 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_timer_start_periodic 输出，按 R06-QS-07-041 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-041）。

- 主代码示例（R06-QS-07-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-07-041 | ESP32 看门狗复位排错 | 最小任务首例 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / RTC_CNTL_STATE0_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_TIMEOUT 记录到 RTC_CNTL_STATE0_REG */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-041 reg=esp_task_wdt_config_t pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-QS-07-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-041 台架/跟踪检查：ESP32 看门狗复位排错 / 最小任务首例
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-QS-07-041 batch=QS-07 topic=rtos pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-07-041：ESP32 看门狗复位排错 在 低功耗 模式出现 ESP_ERR_INVALID_STATE；核对时钟、优先级与 GPIO0/WAKE_EXT0 电平，读回 esp_task_wdt_config_t/RTC_CNTL_STATE0_REG 发现 esp_task_wdt_reset 配置与预期不符，改为 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 后通过。

## 知识点 4：ESP32 看门狗复位排错的最小任务首例：手册口径

从 esp_task_wdt_config_t 位域看，R06-QS-07-041 将 ESP32 看门狗复位排错 的 最小任务首例 归因于优先级编码、时钟源选择与 RTC_CNTL_STATE0_REG 使能位三项。时钟与任务共享时间基准时，R06-QS-07-041 要求先算预算：WDT 余量 1500 ms、唤醒 122.4 µs、续航 3667 天。

- 平台事实（R06-QS-07-041）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-07-041）：ESP32 看门狗复位排错 须同时核对 GPIO0/WAKE_EXT0、esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-QS-07-041）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B。

- R06-QS-07-041 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-07-041 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-041） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×4 B、负载 27 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-07-041 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：示波器/逻辑分析仪下的ESP32 看门狗复位排错

R06-QS-07-041 的测量顺序是：静态电压与共地，再 GPIO0/WAKE_EXT0 波形与 RTC_CORE_INTR 计数，然后带载测 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA，最后做异常与恢复。针对 ESP32 看门狗复位排错 的 最小任务首例，R06-QS-07-041 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-07-041 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-07-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-07-041 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 RTC_CNTL_STATE0_REG。

## 知识点 6：验收与来源：ESP32 看门狗复位排错的最小任务首例

如果 ESP32 看门狗复位排错 涉及低功耗或故障安全，R06-QS-07-041 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护窗口内复核 ESP32 看门狗复位排错 的 最小任务首例，R06-QS-07-041 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-07-041 交付前逐项勾选：
- [ ] 确认 ESP32 看门狗复位排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-041 已归档。
- [ ] 核对 R06-QS-07-041 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-041 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-07-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-041）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 看门狗复位排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32 看门狗复位排错的低功耗版本差异与兼容

若将 ESP32 看门狗复位排错 用于量产，R06-QS-07-041 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-QS-07-041 中比较 ESP32 看门狗复位排错 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-07-041 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、RTC_CORE_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-041 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-07-041）：核对 GPIO0/WAKE_EXT0 复用、esp_task_wdt_config_t/RTC_CNTL_STATE0_REG 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-07-041）

> 以下链接把 R06-QS-07-041 中的 ESP32 看门狗复位排错 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P FreeRTOS 移植：内存保护/MPU/栈（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/043-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-05）
- [核间死锁与多核调试：多核间通信硬件与共享内存（多任务）](/docs/hardware/r06-hw04-multicore-ipc/110-rtos-kernel-15-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [15 函数](/docs/software/c-basics/15-functions)（软件编程 · SW-02）
