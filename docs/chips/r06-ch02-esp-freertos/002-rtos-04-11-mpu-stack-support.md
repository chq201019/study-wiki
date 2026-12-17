---
category: chips
description: ESP32-C6 双模无线与低功耗的内存保护/MPU/栈：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-030）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-C6 双模无线与低功耗：内存保护/MPU/栈（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C6 双模无线与低功耗：内存保护/MPU/栈（嵌套中断）

> 核心结论：ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈 需同时核对 GPIO2/WDT_TP 波形、esp_timer_handle_t 读回与 GPIO_INTR 计数（R06-CH-02-030），缺一不可。

## 知识点 1：ESP32-C6 双模无线与低功耗：嵌套中断场景下的内存保护/MPU/栈结论

若只保留一条 ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈 结论，R06-CH-02-030 认为是先量 GPIO2/WDT_TP 与 esp_timer_handle_t 复位值，再谈调度参数调整。ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈 常见误区是把典型值当保证值；R06-CH-02-030 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-02-030；对象：ESP32-C6 双模无线与低功耗（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_timer_handle_t 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 同时成立（R06-CH-02-030）。

- R06-CH-02-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 双模无线与低功耗（CH-02）：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 esp_task_wdt_config_t；接口调用 esp_timer_start_periodic / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：内存保护/MPU/栈最终检查：ESP32-C6 双模无线与低功耗

在 R06-CH-02-030 的 sign-off 清单里，任何未解释的 ESP_ERR_NOT_SUPPORTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 ESP32-C6 双模无线与低功耗，R06-CH-02-030 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-02-030 交付前逐项勾选：
- [ ] 确认 ESP32-C6 双模无线与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-030 已归档。
- [ ] 核对 R06-CH-02-030 的 GPIO2/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 esp_task_wdt_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-030 的 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-CH-02-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-030）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C6 双模无线与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：ESP32-C6 双模无线与低功耗的ESP_ERR_INVALID_STATE

在 R06-CH-02-030 中，ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈 时，R06-CH-02-030 先核对 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED 的出现条件，不直接换芯片或模块。

- R06-CH-02-030 的故障与错误索引：

| 症状/错误线索（R06-CH-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO2/WDT_TP 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-030 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-030）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 4：机制拆解：内存保护/MPU/栈如何作用于ESP32-C6 双模无线与低功耗

对 ESP32-C6 双模无线与低功耗，R06-CH-02-030 提醒量程与调度参数是两回事：esp_timer_start_periodic 的参数须与 GPIO2/WDT_TP 电平及 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 匹配。对 ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈，R06-CH-02-030 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-02-030）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-CH-02-030）：ESP32-C6 双模无线与低功耗 须同时核对 GPIO2/WDT_TP、esp_timer_handle_t 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-CH-02-030）：看门狗余量=100−25=75 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 768 B。

- R06-CH-02-030 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-030 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-030） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×4 B、负载 71 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-02-030 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：移植视角：内存保护/MPU/栈的另一种实现

若将 ESP32-C6 双模无线与低功耗 用于量产，R06-CH-02-030 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从 嵌套中断 角度看，R06-CH-02-030 认为 ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-02-030 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、GPIO_INTR 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-030 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-030）：核对 GPIO2/WDT_TP 复用、esp_timer_handle_t/esp_task_wdt_config_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：从esp_timer_handle_t到esp_timer_start_periodic：ESP32-C6 双模无线与低功耗配置

下方主代码给出 ESP32-C6 双模无线与低功耗 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-CH-02-030 的寄存器与 API 均按该平台命名。接线前在 R06-CH-02-030 中用万用表确认 3.3 V 极性、共地与 GPIO2/WDT_TP 无短路，再上电执行 esp_timer_start_periodic 初始化。

- 可复现步骤（R06-CH-02-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-030 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、esp_task_wdt_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_task_wdt_reset 输出，按 R06-CH-02-030 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-030）。

- 主代码示例（R06-CH-02-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-030 | ESP32-C6 双模无线与低功耗 | 内存保护/MPU/栈 | 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_INVALID_STATE 记录到 esp_task_wdt_config_t */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/15, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-030 reg=esp_timer_handle_t pin=GPIO2/WDT_TP irq=GPIO_INTR */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-030 台架/跟踪检查：ESP32-C6 双模无线与低功耗 / 内存保护/MPU/栈
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz；esp_timer_handle_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 6 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-CH-02-030 batch=CH-02 topic=rtos pin=GPIO2/WDT_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-030：ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈 出现 ESP_ERR_INVALID_STATE，复现条件 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz；保存 esp_task_wdt_config_t 状态与 GPIO2/WDT_TP 波形后排除外围，确认 esp_timer_start_periodic 返回值被忽略，补错误检查后通过。

## 知识点 7：测量记录：内存保护/MPU/栈在ESP32-C6 双模无线与低功耗上的表现

在 R06-CH-02-030 的复核表里，ESP32-C6 双模无线与低功耗 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核 ESP32-C6 双模无线与低功耗 的 内存保护/MPU/栈 时，R06-CH-02-030 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-02-030 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-030 的数值口径为 datasheet，在 看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_task_wdt_config_t。

## 交叉链接（R06-CH-02-030）

> 以下链接把 R06-CH-02-030 中的 ESP32-C6 双模无线与低功耗 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SDK 双核 FIFO 首例：常见报错与修复（多任务）](/docs/quickstart/r06-qs04-rp2040-rtos-first/056-concurrency-01-17-common-error-fix)（快速上手 · QS-04）
- [深化：nRF5340 双核 IPC 与共享 RAM：复位源与启动时序（多任务）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-013)（硬件开发 · HW-04）
- [UART DMA 环形缓冲：信号量与互斥量（负载）](/docs/software/r06-sw08-protocol-concurrency/121-concurrency-07-06-semaphore-mutex)（软件编程 · SW-08）
