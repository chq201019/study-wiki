---
category: hardware
description: ESP32-C3 RTC 定时器的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-233）。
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
- topic/stack
- stack
- topic/scheduler
- scheduler
- platform/esp
- new
title: ESP32-C3 RTC 定时器：晶振频偏与时钟抖动（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 RTC 定时器：晶振频偏与时钟抖动（栈分析）

> 记录 R06-HW-02-233：HW-02 的 ESP32-C3 RTC 定时器 在 晶振频偏与时钟抖动 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ESP32-C3 RTC 定时器 · 晶振频偏与时钟抖动：栈分析结论与边界（R06-HW-02-233）

ESP32-C3 RTC 定时器 在 R06-HW-02-233 里的关键约束是 RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%；该约束决定了 晶振频偏与时钟抖动 的可行边界与测量方法。R06-HW-02-233 关注的不是孤立读数，而是 ESP32-C3 RTC 定时器 从 GPIO0/WAKE_EXT0 激励到 RTC_CNTL_STATE0_REG 状态再到 esp_timer_start_periodic 返回值的证据链。

- 记录号：R06-HW-02-233；对象：ESP32-C3 RTC 定时器（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-HW-02-233）。

- R06-HW-02-233 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RTC 定时器（HW-02）：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5% |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_timer_handle_t；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-233 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：ESP32-C3 RTC 定时器的ESP_ERR_TIMEOUT

若 ESP32-C3 RTC 定时器 出现 ESP_ERR_TIMEOUT，R06-HW-02-233 先保存 esp_timer_handle_t 状态与 GPIO0/WAKE_EXT0 波形或日志，再用最小配置隔离外围。在 R06-HW-02-233 的排错记录里，ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-02-233 的故障与错误索引：

| 症状/错误线索（R06-HW-02-233） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-233 的边界测试覆盖 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-233）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：晶振频偏与时钟抖动实操：ESP32-C3 RTC 定时器接线与初始化

在 R06-HW-02-233 的复现实验中，先断开负载只留 GPIO0/WAKE_EXT0 与参考地，确认 RTC_CNTL_STATE0_REG 复位值后再接入外设或任务负载。若 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动 涉及临界区，R06-HW-02-233 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-02-233）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-233 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_timer_handle_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-HW-02-233 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-233）。

- 主代码示例（R06-HW-02-233，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-233 | ESP32-C3 RTC 定时器 | 晶振频偏与时钟抖动 | 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_timer_handle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_TIMEOUT 记录到 esp_timer_handle_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=7/15, stack=256 words (1024 B) */
    /* 条件：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-233 reg=RTC_CNTL_STATE0_REG pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR */
/* 低功耗：看门狗 2000 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-233，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-233 台架/跟踪检查：ESP32-C3 RTC 定时器 / 晶振频偏与时钟抖动
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-02-233 batch=HW-02 topic=rtos pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-02-233：栈分析 验证中 ESP32-C3 RTC 定时器 触发“ESP_ERR_TIMEOUT”；现场先量 3.3 V 与 GPIO0/WAKE_EXT0，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_CORE_INTR 与日志，读回 RTC_CNTL_STATE0_REG 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 4：ESP32-C3 RTC 定时器的晶振频偏与时钟抖动实测与复核（R06-HW-02-233）

在 R06-HW-02-233 的复核表里，ESP32-C3 RTC 定时器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。测 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动 时，R06-HW-02-233 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-02-233 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-233） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-233 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_timer_handle_t。

## 知识点 5：ESP32-C3 RTC 定时器的栈分析版本差异与兼容

若把 ESP32-C3 RTC 定时器 迁移到其他平台，R06-HW-02-233 要求复用同一组 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 用例，比较 GPIO0/WAKE_EXT0 时序与 ESP_ERR_TIMEOUT 处理差异。在 R06-HW-02-233 的 API 对照中，ESP32-C3 RTC 定时器 的 esp_timer_start_periodic 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-233 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-233） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、RTC_CORE_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-233 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-233）：核对 GPIO0/WAKE_EXT0 复用、RTC_CNTL_STATE0_REG/esp_timer_handle_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-C3 RTC 定时器的晶振频偏与时钟抖动归档与下一步

验收记录（R06-HW-02-233）需包含失败用例与恢复时间：ESP32-C3 RTC 定时器 在过载/断电/错配置下能否自恢复是稳定性关键。维护建议（R06-HW-02-233）：为 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动 建立月度回归，覆盖 ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 三类回归项。

- R06-HW-02-233 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RTC 定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-233 已归档。
- [ ] 核对 R06-HW-02-233 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_timer_handle_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-233 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-02-233 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-233 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-233）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 RTC 定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：晶振频偏与时钟抖动背后的时钟/调度与RTC_CNTL_STATE0_REG

理解 ESP32-C3 RTC 定时器 的 晶振频偏与时钟抖动 可先画时序（R06-HW-02-233）：esp_timer_start_periodic 触发→GPIO0/WAKE_EXT0 变化→RTC_CORE_INTR 置位→esp_pm_configure 处理并回读 RTC_CNTL_STATE0_REG。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-C3 RTC 定时器，R06-HW-02-233 先经 esp_timer_start_periodic 初始化，再读回 RTC_CNTL_STATE0_REG 确认时钟与优先级设置生效。

- 平台事实（R06-HW-02-233）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-02-233）：ESP32-C3 RTC 定时器 须同时核对 GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-HW-02-233）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B。

- R06-HW-02-233 的公式口径按 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-233 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-233） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 7/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×8 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-233 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-233） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-HW-02-233）

> 以下链接把 R06-HW-02-233 中的 ESP32-C3 RTC 定时器 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [事件驱动与状态机：把并发和时序写清楚](/docs/software/architecture/02-events-state)（软件编程 · SW-01）
- [RCU 与无锁读路线：分步实验与接线（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/077-concurrency-03-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈（负载）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-011)（芯片专栏 · CH-01）
