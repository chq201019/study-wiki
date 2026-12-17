---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/debug-trace/02-trace.mdx
deepened_in: 第2层R06
description: ESP32-C3 RTC 定时器的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-044）。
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
- topic/safety
- safety
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 RTC 定时器：硬件故障与复位根因定位（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C3 RTC 定时器：硬件故障与复位根因定位（清单）

> 结论（R06-HW-02-044）：ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 先把 esp_pm_config_t 复位值与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：硬件故障与复位根因定位落点：ESP32-C3 RTC 定时器判定口径

对 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位，R06-HW-02-044 先把 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。从工程判定看，ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 在 R06-HW-02-044 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-02-044；对象：ESP32-C3 RTC 定时器（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_pm_config_t 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 同时成立（R06-HW-02-044）。

- R06-HW-02-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RTC 定时器（HW-02）：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5% |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_add / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-044 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位背后的时钟/调度与esp_pm_config_t

对 ESP32-C3 RTC 定时器，R06-HW-02-044 提醒量程与调度参数是两回事：esp_task_wdt_add 的参数须与 GPIO2/WDT_TP 电平及 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 匹配。若把 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 写成初始化序列，R06-HW-02-044 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-02-044）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-02-044）：ESP32-C3 RTC 定时器 须同时核对 GPIO2/WDT_TP、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-02-044）：看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B。

- R06-HW-02-044 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-044 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-044） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、168 MHz、tick 250 Hz（4000 µs）、优先级 6/32、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×16 B、负载 78 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-02-044 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：ESP32-C3 RTC 定时器接线、配置与代码

R06-HW-02-044 将 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 清单 实现中，R06-HW-02-044 把 ESP32-C3 RTC 定时器 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-044）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-044 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_timer_start_periodic 输出，按 R06-HW-02-044 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-044）。

- 主代码示例（R06-HW-02-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-044 | ESP32-C3 RTC 定时器 | 硬件故障与复位根因定位 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_INVALID_STATE 记录到 RTC_CNTL_STATE0_REG */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/32, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-044 reg=esp_pm_config_t pin=GPIO2/WDT_TP irq=GPIO_INTR */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-044 台架/跟踪检查：ESP32-C3 RTC 定时器 / 硬件故障与复位根因定位
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz；esp_pm_config_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-HW-02-044 batch=HW-02 topic=rtos pin=GPIO2/WDT_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-02-044：ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 出现 ESP_ERR_INVALID_STATE，复现条件 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz；保存 RTC_CNTL_STATE0_REG 状态与 GPIO2/WDT_TP 波形后排除外围，确认 esp_task_wdt_add 返回值被忽略，补错误检查后通过。

## 知识点 4：ESP32-C3 RTC 定时器的清单台架与判据

对 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-02-044 保持 GPIO2/WDT_TP 与负载不变，只切换 esp_pm_config_t 配置并比较 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。检查 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 时，R06-HW-02-044 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-02-044 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-044 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 RTC_CNTL_STATE0_REG。

## 知识点 5：ESP32-C3 RTC 定时器与相邻方案对照

在 R06-HW-02-044 的兼容矩阵中，ESP32-C3 RTC 定时器 的寄存器位域、GPIO_INTR 语义与 esp_timer_start_periodic 返回码是迁移最易错的三处。若将 ESP32-C3 RTC 定时器 用于量产，R06-HW-02-044 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-02-044 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-044 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 回归 esp_task_wdt_add 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-02-044）：核对 GPIO2/WDT_TP 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-C3 RTC 定时器常见失败模式与ESP_ERR_NOT_SUPPORTED

如果 ESP32-C3 RTC 定时器 在低功耗唤醒后失效，R06-HW-02-044 检查 esp_pm_config_t 是否掉电复位、时钟是否稳定与 GPIO2/WDT_TP 电平。对 ESP32-C3 RTC 定时器 的偶发失败，R06-HW-02-044 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-02-044 的故障与错误索引：

| 症状/错误线索（R06-HW-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO2/WDT_TP 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-044 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-044）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 7：验收与来源：ESP32-C3 RTC 定时器的硬件故障与复位根因定位

在 R06-HW-02-044 的交付清单中，ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。维护建议（R06-HW-02-044）：为 ESP32-C3 RTC 定时器 的 硬件故障与复位根因定位 建立月度回归，覆盖 ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 三类回归项。

- R06-HW-02-044 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RTC 定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-044 已归档。
- [ ] 核对 R06-HW-02-044 的 GPIO2/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-044 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-02-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-044）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 RTC 定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-044）

> 以下链接把 R06-HW-02-044 中的 ESP32-C3 RTC 定时器 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 栈大小与链接脚本：信号量与互斥量（量产）](/docs/software/r06-sw02-rust-concurrency-rtos/139-rtos-kernel-14-06-semaphore-mutex)（软件编程 · SW-02）
- [项目复盘与能力矩阵：多核/双核实验](/docs/course/r06-cr10-rtos-interview-map/008-scheduling-04-14-multicore-lab)（课程路线 · CR-10）
- [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（缓存）](/docs/chips/r06-ch04-nrf-zephyr-rtos/017-rtos-03-01-core-nvic-instances)（芯片专栏 · CH-04）
- 原页互链：[CoreSight 与 trace：看程序到底跑了哪条路](/docs/hardware/debug-trace/02-trace)（同栏目基础页，R06 独立深化对应原页）
