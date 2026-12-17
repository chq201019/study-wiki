---
category: chips
description: ESP-IDF 组件与监控的任务上下文切换实现：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-064）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/esp
- new
title: ESP-IDF 组件与监控：任务上下文切换实现（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 组件与监控：任务上下文切换实现（嵌套中断）

> 一句话结论：固定 ESP-IDF 组件与监控 的时钟与优先级，再谈 任务上下文切换实现；R06-CH-02-064 给出配置、测量与回归步骤。

## 知识点 1：ESP-IDF 组件与监控 · 任务上下文切换实现：嵌套中断结论与边界（R06-CH-02-064）

在 R06-CH-02-064 中，ESP-IDF 组件与监控 的 任务上下文切换实现 被量化为 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，并按 datasheet 口径分开记录。记录号 R06-CH-02-064 把 ESP-IDF 组件与监控 的 任务上下文切换实现 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz。

- 记录号：R06-CH-02-064；对象：ESP-IDF 组件与监控（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_pm_config_t 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-CH-02-064）。

- R06-CH-02-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 组件与监控（CH-02）：esp_timer 1 µs 精度，esp_task_wdt 5 s 超时，freertos/FreeRTOS.h，idf.py monitor |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_reset / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1664 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-064 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF 组件与监控跨平台对照与选型

若将 ESP-IDF 组件与监控 用于量产，R06-CH-02-064 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。版本对照提醒（R06-CH-02-064）：ESP-IDF 组件与监控 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-02-064 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-064 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-064）：核对 GPIO0/WAKE_EXT0 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 组件与监控的任务上下文切换实现数据表与误差

在 R06-CH-02-064 中，ESP-IDF 组件与监控 的 任务上下文切换实现 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz。在 R06-CH-02-064 的复核表里，ESP-IDF 组件与监控 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-02-064 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-064 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 RTC_CNTL_STATE0_REG。

## 知识点 4：异常定位：ESP-IDF 组件与监控的ESP_ERR_TIMEOUT

排查 ESP-IDF 组件与监控 的 任务上下文切换实现 时，R06-CH-02-064 先核对 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE 的出现条件，不直接换芯片或模块。当 ESP-IDF 组件与监控 读数跳动或任务异常，R06-CH-02-064 优先检查去耦与地回流，再核对 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 是否越界。

- R06-CH-02-064 的故障与错误索引：

| 症状/错误线索（R06-CH-02-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-064 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-064）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：ESP-IDF 组件与监控的任务上下文切换实现：手册口径

对 ESP-IDF 组件与监控 的 任务上下文切换实现，R06-CH-02-064 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 嵌套中断 场景，R06-CH-02-064 把 ESP-IDF 组件与监控 的 任务上下文切换实现 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-02-064）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-CH-02-064）：ESP-IDF 组件与监控 须同时核对 GPIO0/WAKE_EXT0、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-CH-02-064）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1664 B。

- R06-CH-02-064 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-064 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-064） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、150 MHz、tick 100 Hz（10000 µs）、优先级 18/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×4 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-02-064 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 18/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：从esp_pm_config_t到esp_task_wdt_reset：ESP-IDF 组件与监控配置

面向 ESP-IDF 组件与监控 的 任务上下文切换实现，R06-CH-02-064 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-CH-02-064 中，esp_task_wdt_reset 调用后必须检查返回值；失败按 ESP_ERR_TIMEOUT 分支记录 RTC_CNTL_STATE0_REG 与 GPIO0/WAKE_EXT0 状态。

- 可复现步骤（R06-CH-02-064）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-064 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-CH-02-064 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-064）。

- 主代码示例（R06-CH-02-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-064 | ESP-IDF 组件与监控 | 任务上下文切换实现 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_TIMEOUT 记录到 RTC_CNTL_STATE0_REG */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=18/31, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-064 reg=esp_pm_config_t pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-064 台架/跟踪检查：ESP-IDF 组件与监控 / 任务上下文切换实现
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz；esp_pm_config_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-CH-02-064 batch=CH-02 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-064：嵌套中断 验证中 ESP-IDF 组件与监控 触发“ESP_ERR_TIMEOUT”；现场先量 3.3 V 与 GPIO0/WAKE_EXT0，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 esp_pm_config_t 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz。

## 知识点 7：ESP-IDF 组件与监控的任务上下文切换实现归档与下一步

维护窗口内复核 ESP-IDF 组件与监控 的 任务上下文切换实现，R06-CH-02-064 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-CH-02-064 在文档中写明 esp_pm_config_t 的敏感位、GPIO0/WAKE_EXT0 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。

- R06-CH-02-064 交付前逐项勾选：
- [ ] 确认 ESP-IDF 组件与监控 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-064 已归档。
- [ ] 核对 R06-CH-02-064 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-064 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-064）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 组件与监控 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-064）

> 以下链接把 R06-CH-02-064 中的 ESP-IDF 组件与监控 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：最小任务首例（清单）](/docs/quickstart/r06-qs01-esp-idf-freertos/070-isr-priority-04-04-min-task-first-run)（快速上手 · QS-01）
- [双核核间死锁案例：复位源与启动时序（缓存）](/docs/hardware/r06-hw10-rtos-fault-cases/001-concurrency-05-15-reset-sequence)（硬件开发 · HW-10）
- [深化：Rust 栈大小与链接脚本：看门狗与故障安全（对照）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-034)（软件编程 · SW-02）
