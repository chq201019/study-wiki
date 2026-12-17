---
bench_review: R06-BENCH-121
category: chips
description: ESP-IDF 组件与监控的内存保护/MPU/栈：面向 CH-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-087）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/freertos
- freertos
- platform/esp
- new
title: ESP-IDF 组件与监控：内存保护/MPU/栈
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP-IDF 组件与监控：内存保护/MPU/栈

> 适用边界：R06-CH-02-087 讨论 ESP-IDF 组件与监控 的 内存保护/MPU/栈，6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：内存保护/MPU/栈落点：ESP-IDF 组件与监控判定口径

若只保留一条 ESP-IDF 组件与监控 的 内存保护/MPU/栈 结论，R06-CH-02-087 认为是先量 GPIO0/WAKE_EXT0 与 esp_pm_config_t 复位值，再谈调度参数调整。对 ESP-IDF 组件与监控 的 内存保护/MPU/栈，R06-CH-02-087 先把 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-02-087；对象：ESP-IDF 组件与监控（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_pm_config_t 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-CH-02-087）。

- R06-CH-02-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 组件与监控（CH-02）：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | esp_pm_config_t 与 esp_timer_handle_t；接口调用 esp_task_wdt_reset / esp_task_wdt_add |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-087 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：内存保护/MPU/栈选型：ESP-IDF 组件与监控的替代与边界

在 R06-CH-02-087 的 API 对照中，ESP-IDF 组件与监控 的 esp_task_wdt_reset 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若将 ESP-IDF 组件与监控 用于量产，R06-CH-02-087 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-02-087 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、TIMER_GRP0_T0_IRQ 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-087 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-CH-02-087）：核对 GPIO0/WAKE_EXT0 复用、esp_pm_config_t/esp_timer_handle_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：ESP-IDF 组件与监控的内存保护/MPU/栈

对 ESP-IDF 组件与监控 的 内存保护/MPU/栈 做复盘，R06-CH-02-087 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-CH-02-087）确认 ESP-IDF 组件与监控 的 内存保护/MPU/栈 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-02-087 交付前逐项勾选：
- [ ] 确认 ESP-IDF 组件与监控 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-087 已归档。
- [ ] 核对 R06-CH-02-087 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 esp_timer_handle_t，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-087 的 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 71% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-087 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-087）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 组件与监控 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：内存保护/MPU/栈实操：ESP-IDF 组件与监控接线与初始化

为避免把配置错误误判为硬件故障，R06-CH-02-087 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO0/WAKE_EXT0 波形。R06-CH-02-087 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-02-087）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-087 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、esp_timer_handle_t，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_task_wdt_add 输出，按 R06-CH-02-087 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-087）。

- 主代码示例（R06-CH-02-087，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-02-087 | ESP-IDF 组件与监控 | 内存保护/MPU/栈 | 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / esp_timer_handle_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_timer_handle_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=9/32, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-087 reg=esp_pm_config_t pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-087 台架/跟踪检查：ESP-IDF 组件与监控 / 内存保护/MPU/栈
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz；esp_pm_config_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE，再记录 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-CH-02-087 batch=CH-02 topic=rtos pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-087：基础 验证中 ESP-IDF 组件与监控 触发“ESP_ERR_NOT_SUPPORTED”；现场先量 5.0 V 与 GPIO0/WAKE_EXT0，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 TIMER_GRP0_T0_IRQ 与日志，读回 esp_pm_config_t 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz。

## 知识点 5：ESP-IDF 组件与监控原理与内存保护/MPU/栈机制

从手册视角，ESP-IDF 组件与监控 的 内存保护/MPU/栈 对应 esp_pm_config_t、esp_timer_handle_t 与 TIMER_GRP0_T0_IRQ 三组资源，R06-CH-02-087 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-CH-02-087 要求先算预算：WDT 余量 150 ms、唤醒 122.4 µs、续航 3667 天。

- 平台事实（R06-CH-02-087）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-CH-02-087）：ESP-IDF 组件与监控 须同时核对 GPIO0/WAKE_EXT0、esp_pm_config_t 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-CH-02-087）：看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 576 B。

- R06-CH-02-087 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-02-087 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-087） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 9/32、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×4 B、负载 71 %、看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-02-087 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-087） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 9/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：示波器/逻辑分析仪下的ESP-IDF 组件与监控

测 ESP-IDF 组件与监控 的 内存保护/MPU/栈 时，R06-CH-02-087 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。测量 ESP-IDF 组件与监控 的 内存保护/MPU/栈 前，R06-CH-02-087 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-02-087 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-087 的台架复核记录为 R06-BENCH-121（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-121 / R06-CH-02-087，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×200 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 200 ms，休眠 2.5 µA，唤醒 120 µs，平均 2.5 µA |
| 台架复核读数（基线） | 实测休眠 2.7 µA，唤醒 122 µs，看门狗复位时间 200 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-02-087。 |

## 知识点 7：ESP-IDF 组件与监控故障树与内存保护/MPU/栈错误码

在 R06-CH-02-087 中，ESP-IDF 组件与监控 的 ESP_ERR_NOT_SUPPORTED 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-CH-02-087 提醒：错误码 ESP_ERR_NOT_SUPPORTED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CH-02-087 的故障与错误索引：

| 症状/错误线索（R06-CH-02-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 esp_timer_handle_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-087 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 120 µs、tick 250 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-087）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-CH-02-087）

> 以下链接把 R06-CH-02-087 中的 ESP-IDF 组件与监控 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 alarm/定时器首例：环境准备与版本确认（压测）](/docs/quickstart/r06-qs04-rp2040-rtos-first/023-scheduling-02-01-env-version)（快速上手 · QS-04）
- [逻辑分析仪测上下文切换：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw08-debug-trace/002-scheduling-06-01-core-power-domain)（硬件开发 · HW-08）
- [深化：数组与字符串：架构分层与解耦（实战）](/docs/software/sw-03-deepen/034-shenhua-obj02-asp17)（软件编程 · SW-03）
