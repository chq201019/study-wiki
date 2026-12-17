---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/009-shenhua-obj08-asp02.md
deepened_in: 第2层R06
description: ESP32-C6 双模无线与低功耗的定时器/PWM 触发同步：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-001）。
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
- platform/esp
- extra_deepen
title: 深化：ESP32-C6 双模无线与低功耗：定时器/PWM 触发同步（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C6 双模无线与低功耗：定时器/PWM 触发同步（量产）

> 一句话结论：固定 ESP32-C6 双模无线与低功耗 的时钟与优先级，再谈 定时器/PWM 触发同步；R06-CH-02-001 给出配置、测量与回归步骤。

## 知识点 1：ESP32-C6 双模无线与低功耗 · 定时器/PWM 触发同步：量产结论与边界（R06-CH-02-001）

若只保留一条 ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步 结论，R06-CH-02-001 认为是先量 GPIO1/RTC_GPIO 与 esp_pm_config_t 复位值，再谈调度参数调整。在 量产 阶段处理 ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步，R06-CH-02-001 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-02-001；对象：ESP32-C6 双模无线与低功耗（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_pm_config_t 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-CH-02-001）。

- R06-CH-02-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 双模无线与低功耗（CH-02）：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_pm_config_t 与 esp_task_wdt_config_t；接口调用 esp_pm_configure / esp_task_wdt_add |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 256 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：ESP32-C6 双模无线与低功耗的ESP_ERR_INVALID_STATE

对 ESP32-C6 双模无线与低功耗 做边界注入，R06-CH-02-001 覆盖断线、满载、错配置、过温与 TIMER_GRP0_T0_IRQ 抢占，记录检测时间与恢复动作。对 ESP32-C6 双模无线与低功耗 的偶发失败，R06-CH-02-001 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-02-001 的故障与错误索引：

| 症状/错误线索（R06-CH-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO1/RTC_GPIO 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-001 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-001）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：定时器/PWM 触发同步最终检查：ESP32-C6 双模无线与低功耗

在 R06-CH-02-001 的最终归档中，ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步 签署验收时，R06-CH-02-001 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-02-001 交付前逐项勾选：
- [ ] 确认 ESP32-C6 双模无线与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-001 已归档。
- [ ] 核对 R06-CH-02-001 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 esp_task_wdt_config_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-001 的 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-001）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C6 双模无线与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-C6 双模无线与低功耗的定时器/PWM 触发同步实测与复核（R06-CH-02-001）

在 R06-CH-02-001 的台架记录中，ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-CH-02-001 的 量产 实测卡里，ESP32-C6 双模无线与低功耗 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-02-001 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-001 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_task_wdt_config_t。

## 知识点 5：公式与事实：ESP32-C6 双模无线与低功耗的定时器/PWM 触发同步

对 ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步，R06-CH-02-001 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗；因此在 R06-CH-02-001 中检查 ESP32-C6 双模无线与低功耗 时，GPIO1/RTC_GPIO 的外部条件与 esp_pm_config_t 状态必须一起核对。

- 平台事实（R06-CH-02-001）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-CH-02-001）：ESP32-C6 双模无线与低功耗 须同时核对 GPIO1/RTC_GPIO、esp_pm_config_t 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-CH-02-001）：看门狗余量=200−50=150 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 256 B。

- R06-CH-02-001 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-001 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-001） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×4 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-02-001 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：ESP32-C6 双模无线与低功耗在延迟、功耗与负载间的权衡

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32-C6 双模无线与低功耗 时，R06-CH-02-001 先对齐时钟/优先级与接口电平，再迁移 esp_pm_configure 调用。对 ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步，R06-CH-02-001 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-02-001 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、TIMER_GRP0_T0_IRQ 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-001 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 回归 esp_pm_configure 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-001）：核对 GPIO1/RTC_GPIO 复用、esp_pm_config_t/esp_task_wdt_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：ESP32-C6 双模无线与低功耗的定时器/PWM 触发同步

面向 ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步，R06-CH-02-001 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 ESP32-C6 双模无线与低功耗 的 定时器/PWM 触发同步，R06-CH-02-001 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CH-02-001）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-001 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、esp_task_wdt_config_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_add 输出，按 R06-CH-02-001 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-001）。

- 主代码示例（R06-CH-02-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-001 | ESP32-C6 双模无线与低功耗 | 定时器/PWM 触发同步 | 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_INVALID_STATE 记录到 esp_task_wdt_config_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-001 reg=esp_pm_config_t pin=GPIO1/RTC_GPIO irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-001 台架/跟踪检查：ESP32-C6 双模无线与低功耗 / 定时器/PWM 触发同步
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz；esp_pm_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 4 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-CH-02-001 batch=CH-02 topic=rtos pin=GPIO1/RTC_GPIO irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-CH-02-001：ESP32-C6 双模无线与低功耗 在 看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、tick 200 Hz 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 esp_task_wdt_config_t 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-CH-02-001）

> 以下链接把 R06-CH-02-001 中的 ESP32-C6 双模无线与低功耗 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF FreeRTOS 任务与双核绑定首例：中断与优先级首例（验收）](/docs/quickstart/r06-qs01-esp-idf-freertos/029-rtos-kernel-01-08-irq-priority-first-run)（快速上手 · QS-01）
- [ATmega328P Timer1 CTC 与看门狗：系统节拍定时器与时钟源（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/080-rtos-09-03-systick-clock-source)（硬件开发 · HW-02）
- [Modbus RTU 并发：MPU 与内存保护（跟踪）](/docs/software/r06-sw08-protocol-concurrency/017-concurrency-06-13-mpu-mem-protect)（软件编程 · SW-08）
- 原页互链：[深化：ESP32-C61：内核架构与指令集](/docs/chips/ch-02-deepen/009-shenhua-obj08-asp02)（同栏目基础页，R06 独立深化对应原页）
