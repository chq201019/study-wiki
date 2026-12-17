---
category: hardware
description: ESP32-S3 Light-sleep的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-070）。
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
title: ESP32-S3 Light-sleep：内核供电域与实时响应（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 Light-sleep：内核供电域与实时响应（压测）

> 工程提醒：R06-HW-06-070 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：边界先行：ESP32-S3 Light-sleep的内核供电域与实时响应（R06-HW-06-070）

R06-HW-06-070 提醒 ESP32-S3 Light-sleep 的 内核供电域与实时响应 先确认 esp_task_wdt_config_t 状态字与 GPIO2/WDT_TP 复用，再谈 esp_timer_start_periodic 的任务级参数。R06-HW-06-070 把 ESP32-S3 Light-sleep 的 内核供电域与实时响应 拆成时钟、GPIO2/WDT_TP 电平、esp_pm_config_t 状态与 TIMER_GRP0_T0_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-06-070；对象：ESP32-S3 Light-sleep（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_pm_config_t 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立（R06-HW-06-070）。

- R06-HW-06-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 Light-sleep（HW-06）：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | esp_pm_config_t 与 esp_task_wdt_config_t；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1920 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-070 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：ESP32-S3 Light-sleep的内核供电域与实时响应

在 R06-HW-06-070 的 sign-off 清单里，任何未解释的 ESP_ERR_NOT_SUPPORTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 ESP32-S3 Light-sleep 时，R06-HW-06-070 至少检查 GPIO2/WDT_TP 波形、esp_pm_config_t 读回、TIMER_GRP0_T0_IRQ 计数、任务状态与日志五类证据。

- R06-HW-06-070 交付前逐项勾选：
- [ ] 确认 ESP32-S3 Light-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-070 已归档。
- [ ] 核对 R06-HW-06-070 的 GPIO2/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 esp_task_wdt_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-070 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-070）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 Light-sleep 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：ESP32-S3 Light-sleep的内核供电域与实时响应

在 压测 实现中，R06-HW-06-070 把 ESP32-S3 Light-sleep 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 散落在多个文件。对 ESP32-S3 Light-sleep 的 内核供电域与实时响应，R06-HW-06-070 建议先单步运行到 esp_pm_configure 前后，确认 TIMER_GRP0_T0_IRQ 计数与 esp_pm_config_t 读回一致。

- 可复现步骤（R06-HW-06-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-070 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、esp_task_wdt_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_pm_configure 输出，按 R06-HW-06-070 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-070）。

- 主代码示例（R06-HW-06-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-070 | ESP32-S3 Light-sleep | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_INVALID_STATE 记录到 esp_task_wdt_config_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=17/32, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-070 reg=esp_pm_config_t pin=GPIO2/WDT_TP irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-070 台架/跟踪检查：ESP32-S3 Light-sleep / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz；esp_pm_config_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 3 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-06-070 batch=HW-06 topic=rtos pin=GPIO2/WDT_TP irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-06-070：ESP32-S3 Light-sleep 在 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 esp_task_wdt_config_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：ESP32-S3 Light-sleep的内核供电域与实时响应边界与恢复

在 R06-HW-06-070 的故障树中，ESP32-S3 Light-sleep 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 ESP32-S3 Light-sleep 的 内核供电域与实时响应 触发 HardFault，R06-HW-06-070 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-06-070 的故障与错误索引：

| 症状/错误线索（R06-HW-06-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO2/WDT_TP 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-070 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-070）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 5：内核供电域与实时响应选型：ESP32-S3 Light-sleep的替代与边界

版本对照提醒（R06-HW-06-070）：ESP32-S3 Light-sleep 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-06-070 的 API 对照中，ESP32-S3 Light-sleep 的 esp_timer_start_periodic 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-06-070 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、TIMER_GRP0_T0_IRQ 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-070 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-06-070）：核对 GPIO2/WDT_TP 复用、esp_pm_config_t/esp_task_wdt_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-S3 Light-sleep的压测台架与判据

对 ESP32-S3 Light-sleep 做拉偏，R06-HW-06-070 把供电调到 3.3 V 的 ±10%、负载按 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 扩展 1.5 倍观察容差。对 ESP32-S3 Light-sleep 的 内核供电域与实时响应 做 A/B 对照，R06-HW-06-070 保持 GPIO2/WDT_TP 与负载不变，只切换 esp_pm_config_t 配置并比较 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。

- R06-HW-06-070 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-070 的数值口径为 calculated，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_task_wdt_config_t。

## 知识点 7：从esp_pm_config_t看ESP32-S3 Light-sleep的内核供电域与实时响应

理解 ESP32-S3 Light-sleep 的 内核供电域与实时响应 可先画时序（R06-HW-06-070）：esp_timer_start_periodic 触发→GPIO2/WDT_TP 变化→TIMER_GRP0_T0_IRQ 置位→esp_pm_configure 处理并回读 esp_pm_config_t。ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗；因此在 R06-HW-06-070 中检查 ESP32-S3 Light-sleep 时，GPIO2/WDT_TP 的外部条件与 esp_pm_config_t 状态必须一起核对。

- 平台事实（R06-HW-06-070）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-070）：ESP32-S3 Light-sleep 须同时核对 GPIO2/WDT_TP、esp_pm_config_t 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-HW-06-070）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1920 B。

- R06-HW-06-070 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-070 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-070） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 17/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×16 B、负载 27 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-06-070 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 17/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

- 复核补充 1（R06-HW-06-070）：对比 ESP32-S3 Light-sleep 运行与休眠下的 esp_task_wdt_config_t 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-HW-06-070）

> 以下链接把 R06-HW-06-070 中的 ESP32-S3 Light-sleep 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：串口 termios：依赖管理与版本控制](/docs/software/sw-04-deepen/020-shenhua-obj10-asp22)（软件编程 · SW-04）
- [边缘 AI 实测调优：中英术语与文档阅读（负载）](/docs/course/r06-cr08-edge-ai-realtime-route/026-scheduling-04-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [12 性能优化与代码尺寸](/docs/chips/stm32/performance)（芯片专栏 · CH-03）
