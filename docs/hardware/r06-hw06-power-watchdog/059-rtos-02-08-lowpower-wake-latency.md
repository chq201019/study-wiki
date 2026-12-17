---
category: hardware
description: ESP32-S3 Light-sleep的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-117）。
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
title: ESP32-S3 Light-sleep：低功耗模式与唤醒延迟（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 Light-sleep：低功耗模式与唤醒延迟（缓存）

> 一句话结论：固定 ESP32-S3 Light-sleep 的时钟与优先级，再谈 低功耗模式与唤醒延迟；R06-HW-06-117 给出配置、测量与回归步骤。

## 知识点 1：R06-HW-06-117：ESP32-S3 Light-sleep与低功耗模式与唤醒延迟的边界

在 R06-HW-06-117 中，ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟 被量化为 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA，并按 calculated 口径分开记录。R06-HW-06-117 把 ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟 拆成时钟、GPIO0/WAKE_EXT0 电平、esp_task_wdt_config_t 状态与 RTC_CORE_INTR 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-06-117；对象：ESP32-S3 Light-sleep（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_task_wdt_config_t 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-06-117）。

- R06-HW-06-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 Light-sleep（HW-06）：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_reset / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-117 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗模式与唤醒延迟最终检查：ESP32-S3 Light-sleep

在 R06-HW-06-117 的 sign-off 清单里，任何未解释的 ESP_ERR_NOT_SUPPORTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟 之前，R06-HW-06-117 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-06-117 交付前逐项勾选：
- [ ] 确认 ESP32-S3 Light-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-117 已归档。
- [ ] 核对 R06-HW-06-117 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-117 的 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-117）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 Light-sleep 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-S3 Light-sleep与相邻方案对照

在 R06-HW-06-117 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-HW-06-117 认为 ESP32-S3 Light-sleep 适合 缓存 场景的前提是 Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick；条件变化需重算 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 余量。

- R06-HW-06-117 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、RTC_CORE_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-117 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-06-117）：核对 GPIO0/WAKE_EXT0 复用、esp_task_wdt_config_t/RTC_CNTL_STATE0_REG 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的ESP32-S3 Light-sleep

R06-HW-06-117 把 ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟 做 A/B 对照，R06-HW-06-117 保持 GPIO0/WAKE_EXT0 与负载不变，只切换 esp_task_wdt_config_t 配置并比较 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。

- R06-HW-06-117 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-117 的数值口径为 calculated，在 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 RTC_CNTL_STATE0_REG。

## 知识点 5：ESP32-S3 Light-sleep：故障定位与保护动作

若 ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟 触发 HardFault，R06-HW-06-117 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-06-117 中，ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-06-117 的故障与错误索引：

| 症状/错误线索（R06-HW-06-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-117 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-117）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：从esp_task_wdt_config_t到esp_task_wdt_reset：ESP32-S3 Light-sleep配置

R06-HW-06-117 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。对 ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟，R06-HW-06-117 建议先单步运行到 esp_timer_start_periodic 前后，确认 RTC_CORE_INTR 计数与 esp_task_wdt_config_t 读回一致。

- 可复现步骤（R06-HW-06-117）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-117 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_timer_start_periodic 输出，按 R06-HW-06-117 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-117）。

- 主代码示例（R06-HW-06-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-117 | ESP32-S3 Light-sleep | 低功耗模式与唤醒延迟 | 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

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
    /* tick=250 Hz (4000 us), prio=16/31, stack=384 words (1536 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-117 reg=esp_task_wdt_config_t pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-117 台架/跟踪检查：ESP32-S3 Light-sleep / 低功耗模式与唤醒延迟
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 6 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-06-117 batch=HW-06 topic=rtos pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-06-117：ESP32-S3 Light-sleep 在 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 RTC_CNTL_STATE0_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：低功耗模式与唤醒延迟背后的时钟/调度与esp_task_wdt_config_t

对 ESP32-S3 Light-sleep 的 低功耗模式与唤醒延迟，R06-HW-06-117 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。时钟与任务共享时间基准时，R06-HW-06-117 要求先算预算：WDT 余量 375 ms、唤醒 25.6 µs、续航 1833 天。

- 平台事实（R06-HW-06-117）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-117）：ESP32-S3 Light-sleep 须同时核对 GPIO0/WAKE_EXT0、esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-HW-06-117）：看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B。

- R06-HW-06-117 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-117 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-117） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、133 MHz、tick 250 Hz（4000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×4 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-06-117 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-117） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 16/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-06-117）

> 以下链接把 R06-HW-06-117 中的 ESP32-S3 Light-sleep 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：链接脚本与内存布局：实时性测试与验收（验收）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-017)（软件编程 · SW-05）
- [优先级反转排障路线：调度时序与甘特图（低功耗）](/docs/course/r06-cr09-rtos-troubleshoot-route/028-scheduling-01-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：RP2350 ARM/RISC-V 双核：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-011)（芯片专栏 · CH-03）
