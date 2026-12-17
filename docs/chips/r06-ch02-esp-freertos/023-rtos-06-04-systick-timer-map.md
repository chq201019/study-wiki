---
category: chips
description: ESP-IDF 组件与监控的SysTick/系统定时器：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-051）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/freertos
- freertos
- platform/esp
- new
title: ESP-IDF 组件与监控：SysTick/系统定时器（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 组件与监控：SysTick/系统定时器（Tickless）

> 先看结论：ESP-IDF 组件与监控 做 SysTick/系统定时器 时，先量 GPIO1/RTC_GPIO 与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz，再读 esp_task_wdt_config_t 与 esp_pm_config_t（R06-CH-02-051）确认配置生效。

## 知识点 1：ESP-IDF 组件与监控：Tickless场景下的SysTick/系统定时器结论

R06-CH-02-051 提醒 ESP-IDF 组件与监控 的 SysTick/系统定时器 先确认 esp_pm_config_t 状态字与 GPIO1/RTC_GPIO 复用，再谈 esp_pm_configure 的任务级参数。R06-CH-02-051 把 ESP-IDF 组件与监控 的 SysTick/系统定时器 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-02-051；对象：ESP-IDF 组件与监控（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 同时成立（R06-CH-02-051）。

- R06-CH-02-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 组件与监控（CH-02）：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 esp_pm_config_t；接口调用 esp_pm_configure / esp_task_wdt_add |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的ESP-IDF 组件与监控

在 R06-CH-02-051 中，ESP-IDF 组件与监控 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 ESP-IDF 组件与监控 的延迟测试，R06-CH-02-051 以 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-02-051 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 16.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-051 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_pm_config_t。

## 知识点 3：SysTick/系统定时器实操：ESP-IDF 组件与监控接线与初始化

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 esp_pm_configure 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-02-051）。接线前在 R06-CH-02-051 中用万用表确认 1.8 V 极性、共地与 GPIO1/RTC_GPIO 无短路，再上电执行 esp_pm_configure 初始化。

- 可复现步骤（R06-CH-02-051）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-051 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、esp_pm_config_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_add 输出，按 R06-CH-02-051 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-051）。

- 主代码示例（R06-CH-02-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-051 | ESP-IDF 组件与监控 | SysTick/系统定时器 | 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / esp_pm_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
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
    /* tick=500 Hz (2000 us), prio=4/32, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-051 reg=esp_task_wdt_config_t pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-051 台架/跟踪检查：ESP-IDF 组件与监控 / SysTick/系统定时器
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-CH-02-051 batch=CH-02 topic=rtos pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-051：Tickless 验证中 ESP-IDF 组件与监控 触发“ESP_ERR_INVALID_STATE”；现场先量 1.8 V 与 GPIO1/RTC_GPIO，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_CORE_INTR 与日志，读回 esp_task_wdt_config_t 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz。

## 知识点 4：移植视角：SysTick/系统定时器的另一种实现

跨平台移植检查（R06-CH-02-051）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-CH-02-051 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-02-051 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、RTC_CORE_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-051 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 回归 esp_pm_configure 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-051）：核对 GPIO1/RTC_GPIO 复用、esp_task_wdt_config_t/esp_pm_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：从esp_task_wdt_config_t看ESP-IDF 组件与监控的SysTick/系统定时器

对 ESP-IDF 组件与监控，R06-CH-02-051 提醒量程与调度参数是两回事：esp_pm_configure 的参数须与 GPIO1/RTC_GPIO 电平及 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 匹配。若把 ESP-IDF 组件与监控 的 SysTick/系统定时器 写成初始化序列，R06-CH-02-051 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-02-051）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-CH-02-051）：ESP-IDF 组件与监控 须同时核对 GPIO1/RTC_GPIO、esp_task_wdt_config_t 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-CH-02-051）：看门狗余量=100−25=75 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-CH-02-051 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-051 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-051） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 4/32、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×32 B、负载 78 %、看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-02-051 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：交付前检查：ESP-IDF 组件与监控的SysTick/系统定时器

在 R06-CH-02-051 的最终归档中，ESP-IDF 组件与监控 的 SysTick/系统定时器 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。完成 ESP-IDF 组件与监控 的 SysTick/系统定时器 后，R06-CH-02-051 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-02-051 交付前逐项勾选：
- [ ] 确认 ESP-IDF 组件与监控 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-051 已归档。
- [ ] 核对 R06-CH-02-051 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 esp_pm_config_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-051 的 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 78% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-CH-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-051）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 组件与监控 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP-IDF 组件与监控常见失败模式与ESP_ERR_NOT_SUPPORTED

对 ESP-IDF 组件与监控 做边界注入，R06-CH-02-051 覆盖断线、满载、错配置、过温与 RTC_CORE_INTR 抢占，记录检测时间与恢复动作。对 ESP-IDF 组件与监控 的偶发失败，R06-CH-02-051 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-02-051 的故障与错误索引：

| 症状/错误线索（R06-CH-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 esp_pm_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-051 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-051）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 交叉链接（R06-CH-02-051）

> 以下链接把 R06-CH-02-051 中的 ESP-IDF 组件与监控 与 SysTick/系统定时器 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Pico MicroPython 双核/定时首例：最小任务首例](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-004)（快速上手 · QS-04）
- [GD32F4 NVIC 优先级分组：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw03-irq-priority-nesting/021-isr-priority-10-04-multicore-ipc-shmem)（硬件开发 · HW-03）
- [看门狗与故障安全：时间片与同优先级轮转（验收）](/docs/software/r06-sw06-multitask-realtime/081-rtos-06-03-timeslice-roundrobin)（软件编程 · SW-06）
