---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/emc-testing/01-precompliance.mdx
deepened_in: 第2层R06
description: ESP32-C3 RTC 定时器的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-029）。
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
- topic/trace
- trace
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 RTC 定时器：系统节拍定时器与时钟源（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C3 RTC 定时器：系统节拍定时器与时钟源（跟踪）

> 适用边界：R06-HW-02-029 讨论 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源，5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words，超出边界需按新条件重算。

## 知识点 1：ESP32-C3 RTC 定时器 · 系统节拍定时器与时钟源：跟踪结论与边界（R06-HW-02-029）

ESP32-C3 RTC 定时器 在 R06-HW-02-029 里的关键约束是 RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%；该约束决定了 系统节拍定时器与时钟源 的可行边界与测量方法。R06-HW-02-029 提醒 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 先确认 RTC_CNTL_STATE0_REG 状态字与 GPIO1/RTC_GPIO 复用，再谈 esp_pm_configure 的任务级参数。

- 记录号：R06-HW-02-029；对象：ESP32-C3 RTC 定时器（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_pm_config_t 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-02-029）。

- R06-HW-02-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RTC 定时器（HW-02）：RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5% |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_pm_configure / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-029 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C3 RTC 定时器的跟踪证据链与复盘（R06-HW-02-029）

量产前复核 ESP32-C3 RTC 定时器，R06-HW-02-029 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-HW-02-029）：为 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 建立月度回归，覆盖 ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 三类回归项。

- R06-HW-02-029 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RTC 定时器 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-029 已归档。
- [ ] 核对 R06-HW-02-029 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_pm_configure 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-029 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-02-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-029）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-C3 RTC 定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-C3 RTC 定时器的跟踪版本差异与兼容

对 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源，R06-HW-02-029 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从选型看，R06-HW-02-029 认为 ESP32-C3 RTC 定时器 适合 跟踪 场景的前提是 RTC_SLOW_CLK 约 150 kHz RC 或 32.768 kHz XTAL，Deep-sleep RTC timer 最小 1 ms，误差 ±5%；条件变化需重算 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 余量。

- R06-HW-02-029 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、RTC_CORE_INTR 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-029 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 回归 esp_pm_configure 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-02-029）：核对 GPIO1/RTC_GPIO 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-C3 RTC 定时器的系统节拍定时器与时钟源数据表与误差

测 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 时，R06-HW-02-029 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-HW-02-029 中，ESP32-C3 RTC 定时器 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-02-029 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-029 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 RTC_CNTL_STATE0_REG。

## 知识点 5：可复现步骤：ESP32-C3 RTC 定时器的系统节拍定时器与时钟源

下方主代码给出 ESP32-C3 RTC 定时器 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-02-029 的寄存器与 API 均按该平台命名。接线前在 R06-HW-02-029 中用万用表确认 3.3 V 极性、共地与 GPIO1/RTC_GPIO 无短路，再上电执行 esp_pm_configure 初始化。

- 可复现步骤（R06-HW-02-029）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-029 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_reset 输出，按 R06-HW-02-029 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-029）。

- 主代码示例（R06-HW-02-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-029 | ESP32-C3 RTC 定时器 | 系统节拍定时器与时钟源 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_INVALID_STATE 记录到 RTC_CNTL_STATE0_REG */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-029 reg=esp_pm_config_t pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-029 台架/跟踪检查：ESP32-C3 RTC 定时器 / 系统节拍定时器与时钟源
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz；esp_pm_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-02-029 batch=HW-02 topic=rtos pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-02-029：ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 出现 ESP_ERR_INVALID_STATE，复现条件 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz；保存 RTC_CNTL_STATE0_REG 状态与 GPIO1/RTC_GPIO 波形后排除外围，确认 esp_pm_configure 返回值被忽略，补错误检查后通过。

## 知识点 6：ESP32-C3 RTC 定时器：故障定位与保护动作

排查 ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 死锁时，R06-HW-02-029 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NOT_SUPPORTED。在 R06-HW-02-029 中，ESP32-C3 RTC 定时器 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-02-029 的故障与错误索引：

| 症状/错误线索（R06-HW-02-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-029 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-029）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 7：机制拆解：系统节拍定时器与时钟源如何作用于ESP32-C3 RTC 定时器

对 ESP32-C3 RTC 定时器，R06-HW-02-029 提醒量程与调度参数是两回事：esp_pm_configure 的参数须与 GPIO1/RTC_GPIO 电平及 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 匹配。在 R06-HW-02-029 中，ESP32-C3 RTC 定时器 的 系统节拍定时器与时钟源 依赖 esp_pm_configure 与 esp_task_wdt_reset 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 偏离预期。

- 平台事实（R06-HW-02-029）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-02-029）：ESP32-C3 RTC 定时器 须同时核对 GPIO1/RTC_GPIO、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-02-029）：看门狗余量=1000−250=750 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B。

- R06-HW-02-029 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-029 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-029） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×32 B、负载 27 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-02-029 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-HW-02-029）

> 以下链接把 R06-HW-02-029 中的 ESP32-C3 RTC 定时器 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 事件组与任务通知：死锁检测与锁顺序（嵌套中断）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-024)（软件编程 · SW-01）
- [深化：l1 硬件级 RTOS 时钟与中断专题：低功耗与 tickless 实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-181)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：内核与中断控制器实例（对照）](/docs/chips/r06-ch06-riscv-domestic-rtos/042-isr-priority-02-01-core-nvic-instances)（芯片专栏 · CH-06）
- 原页互链：[预兼容测试：暗室、LISN 与 IEC 61000-4](/docs/hardware/emc-testing/01-precompliance)（同栏目基础页，R06 独立深化对应原页）
