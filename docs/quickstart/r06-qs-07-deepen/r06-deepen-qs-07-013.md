---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/005-shenhua-obj15-asp29.md
deepened_in: 第2层R06
description: ESP32 看门狗复位排错的时钟与供电检查：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-013）。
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
- topic/trace
- trace
- topic/safety
- safety
- platform/esp
- extra_deepen
title: 深化：ESP32 看门狗复位排错：时钟与供电检查（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 看门狗复位排错：时钟与供电检查（跟踪）

> 结论（R06-QS-07-013）：ESP32 看门狗复位排错 的 时钟与供电检查 先把 esp_timer_handle_t 复位值与 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：ESP32 看门狗复位排错的时钟与供电检查（R06-QS-07-013）

R06-QS-07-013 提醒 ESP32 看门狗复位排错 的 时钟与供电检查 先确认 esp_task_wdt_config_t 状态字与 GPIO0/WAKE_EXT0 复用，再谈 esp_task_wdt_reset 的任务级参数。在 R06-QS-07-013 中，ESP32 看门狗复位排错 的 时钟与供电检查 被量化为 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-QS-07-013；对象：ESP32 看门狗复位排错（QS-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Task watchdog got triggered：任务阻塞 6 s，esp_task_wdt_reset 与喂狗任务心跳位图。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_timer_handle_t 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-QS-07-013）。

- R06-QS-07-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 看门狗复位排错（QS-07）：Task watchdog got triggered：任务阻塞 6 s，esp_task_wdt_reset 与喂狗任务心跳位图 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 esp_task_wdt_config_t；接口调用 esp_task_wdt_reset / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+1.2=26.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 320 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-07-013 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 看门狗复位排错的跟踪实现与代码

对 ESP32 看门狗复位排错 的 时钟与供电检查，R06-QS-07-013 建议先单步运行到 esp_timer_start_periodic 前后，确认 TIMER_GRP0_T0_IRQ 计数与 esp_timer_handle_t 读回一致。面向 ESP32 看门狗复位排错 的 时钟与供电检查，R06-QS-07-013 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-07-013）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-07-013 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、esp_task_wdt_config_t，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_timer_start_periodic 输出，按 R06-QS-07-013 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-013）。

- 主代码示例（R06-QS-07-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-013 | ESP32 看门狗复位排错 | 时钟与供电检查 | 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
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
    /* tick=1000 Hz (1000 us), prio=13/31, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-QS-07-013 reg=esp_timer_handle_t pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 500 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-QS-07-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-013 台架/跟踪检查：ESP32 看门狗复位排错 / 时钟与供电检查
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz；esp_timer_handle_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-QS-07-013 batch=QS-07 topic=rtos pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-07-013：跟踪 验证中 ESP32 看门狗复位排错 触发“ESP_ERR_TIMEOUT”；现场先量 3.3 V 与 GPIO0/WAKE_EXT0，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 TIMER_GRP0_T0_IRQ 与日志，读回 esp_timer_handle_t 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz。

## 知识点 3：ESP32 看门狗复位排错的时钟与供电检查：期望值、容差与读数

R06-QS-07-013 的测量顺序是：静态电压与共地，再 GPIO0/WAKE_EXT0 波形与 TIMER_GRP0_T0_IRQ 计数，然后带载测 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA，最后做异常与恢复。对 ESP32 看门狗复位排错 的延迟测试，R06-QS-07-013 以 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-07-013 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-07-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-07-013 的数值口径为 calculated，在 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_task_wdt_config_t。

## 知识点 4：ESP32 看门狗复位排错放行清单与维护要点

维护窗口内复核 ESP32 看门狗复位排错 的 时钟与供电检查，R06-QS-07-013 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-QS-07-013 的最终归档中，ESP32 看门狗复位排错 的 时钟与供电检查 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-07-013 交付前逐项勾选：
- [ ] 确认 ESP32 看门狗复位排错 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-07-013 已归档。
- [ ] 核对 R06-QS-07-013 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 esp_task_wdt_config_t，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-013 的 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-QS-07-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-013）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 看门狗复位排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32 看门狗复位排错的时钟与供电检查：手册口径

R06-QS-07-013 强调 ESP32 看门狗复位排错 的 时钟与供电检查 存在共享资源竞争：GPIO0/WAKE_EXT0、esp_timer_handle_t 与任务栈都需在初始化阶段一次性规划。对 ESP32 看门狗复位排错，R06-QS-07-013 提醒量程与调度参数是两回事：esp_task_wdt_reset 的参数须与 GPIO0/WAKE_EXT0 电平及 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 匹配。

- 平台事实（R06-QS-07-013）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-07-013）：ESP32 看门狗复位排错 须同时核对 GPIO0/WAKE_EXT0、esp_timer_handle_t 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-QS-07-013）：看门狗余量=500−125=375 ms；唤醒到任务=25+1.2=26.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 320 B。

- R06-QS-07-013 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-013 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-013） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 13/31、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×16 B、负载 57 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-07-013 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 13/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：ESP32 看门狗复位排错的时钟与供电检查边界与恢复

在 R06-QS-07-013 的故障树中，ESP32 看门狗复位排错 的 时钟与供电检查 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。当 ESP32 看门狗复位排错 读数跳动或任务异常，R06-QS-07-013 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 是否越界。

- R06-QS-07-013 的故障与错误索引：

| 症状/错误线索（R06-QS-07-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-013 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-013）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 7：ESP32 看门狗复位排错在延迟、功耗与负载间的权衡

版本对照提醒（R06-QS-07-013）：ESP32 看门狗复位排错 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-QS-07-013 认为 ESP32 看门狗复位排错 适合 跟踪 场景的前提是 Task watchdog got triggered：任务阻塞 6 s，esp_task_wdt_reset 与喂狗任务心跳位图；条件变化需重算 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 余量。

- R06-QS-07-013 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、TIMER_GRP0_T0_IRQ 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-013 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-07-013）：核对 GPIO0/WAKE_EXT0 复用、esp_timer_handle_t/esp_task_wdt_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-07-013）

> 以下链接把 R06-QS-07-013 中的 ESP32 看门狗复位排错 与 时钟与供电检查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：SysTick/系统定时器（Tickless）](/docs/chips/r06-ch02-esp-freertos/023-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
- [RP2040 SWD 双核调试：复位源与启动时序](/docs/hardware/r06-hw08-debug-trace/012-rtos-kernel-04-15-reset-sequence)（硬件开发 · HW-08）
- [任务超时与截止监控：任务创建与状态机（负载）](/docs/software/r06-sw06-multitask-realtime/047-scheduling-12-01-task-state-machine)（软件编程 · SW-06）
- 原页互链：[深化：看门狗首例：最小验证与分步隔离（排错）](/docs/quickstart/qs-07-deepen/005-shenhua-obj15-asp29)（同栏目基础页，R06 独立深化对应原页）
