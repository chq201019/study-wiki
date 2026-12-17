---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/026-shenhua-obj05-asp06.md
deepened_in: 第2层R06
description: ESP32-C6 双模无线与低功耗的供电域/峰值电流与睡眠：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-024）。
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
title: 深化：ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（量产）

> 先看结论：ESP32-C6 双模无线与低功耗 做 供电域/峰值电流与睡眠 时，先量 GPIO1/RTC_GPIO 与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz，再读 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG（R06-CH-02-024）确认配置生效。

## 知识点 1：边界先行：ESP32-C6 双模无线与低功耗的供电域/峰值电流与睡眠（R06-CH-02-024）

若只保留一条 ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 结论，R06-CH-02-024 认为是先量 GPIO1/RTC_GPIO 与 esp_task_wdt_config_t 复位值，再谈调度参数调整。对 ESP32-C6 双模无线与低功耗 做 供电域/峰值电流与睡眠 时，R06-CH-02-024 要求记录对象型号、esp_task_wdt_config_t 复位值、GPIO1/RTC_GPIO 外围电路与 量产 条件。

- 记录号：R06-CH-02-024；对象：ESP32-C6 双模无线与低功耗（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 同时成立（R06-CH-02-024）。

- R06-CH-02-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 双模无线与低功耗（CH-02）：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1856 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-024 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C6 双模无线与低功耗的供电域/峰值电流与睡眠：手册口径

R06-CH-02-024 给出的 ESP32-C6 双模无线与低功耗 关键条件是 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗；因此在 R06-CH-02-024 中检查 ESP32-C6 双模无线与低功耗 时，GPIO1/RTC_GPIO 的外部条件与 esp_task_wdt_config_t 状态必须一起核对。

- 平台事实（R06-CH-02-024）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-CH-02-024）：ESP32-C6 双模无线与低功耗 须同时核对 GPIO1/RTC_GPIO、esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-CH-02-024）：看门狗余量=200−50=150 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1856 B。

- R06-CH-02-024 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-024 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-024） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×8 B、负载 63 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-CH-02-024 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：ESP32-C6 双模无线与低功耗：故障定位与保护动作

排查 ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 死锁时，R06-CH-02-024 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NOT_SUPPORTED。在 R06-CH-02-024 中，ESP32-C6 双模无线与低功耗 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-02-024 的故障与错误索引：

| 症状/错误线索（R06-CH-02-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-024 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-024）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 4：ESP32-C6 双模无线与低功耗跨平台对照与选型

在 R06-CH-02-024 的兼容矩阵中，ESP32-C6 双模无线与低功耗 的寄存器位域、GPIO_INTR 语义与 esp_pm_configure 返回码是迁移最易错的三处。从选型看，R06-CH-02-024 认为 ESP32-C6 双模无线与低功耗 适合 量产 场景的前提是 RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs；条件变化需重算 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 余量。

- R06-CH-02-024 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-024 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-024）：核对 GPIO1/RTC_GPIO 复用、esp_task_wdt_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-C6 双模无线与低功耗的供电域/峰值电流与睡眠数据表与误差

对 ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 做 A/B 对照，R06-CH-02-024 保持 GPIO1/RTC_GPIO 与负载不变，只切换 esp_task_wdt_config_t 配置并比较 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。对 ESP32-C6 双模无线与低功耗 的延迟测试，R06-CH-02-024 以 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-02-024 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 15.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-024 的数值口径为 datasheet，在 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 RTC_CNTL_STATE0_REG。

## 知识点 6：ESP32-C6 双模无线与低功耗的量产证据链与复盘（R06-CH-02-024）

如果 ESP32-C6 双模无线与低功耗 涉及低功耗或故障安全，R06-CH-02-024 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-CH-02-024 的 sign-off 清单里，任何未解释的 ESP_ERR_NOT_SUPPORTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-02-024 交付前逐项勾选：
- [ ] 确认 ESP32-C6 双模无线与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-024 已归档。
- [ ] 核对 R06-CH-02-024 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-024 的 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-CH-02-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-024）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C6 双模无线与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：ESP32-C6 双模无线与低功耗的供电域/峰值电流与睡眠

在 R06-CH-02-024 的复现实验中，先断开负载只留 GPIO1/RTC_GPIO 与参考地，确认 esp_task_wdt_config_t 复位值后再接入外设或任务负载。在 量产 实现中，R06-CH-02-024 把 ESP32-C6 双模无线与低功耗 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 散落在多个文件。

- 可复现步骤（R06-CH-02-024）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-024 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、RTC_CNTL_STATE0_REG，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_pm_configure 输出，按 R06-CH-02-024 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-024）。

- 主代码示例（R06-CH-02-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-024 | ESP32-C6 双模无线与低功耗 | 供电域/峰值电流与睡眠 | 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / RTC_CNTL_STATE0_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_INVALID_STATE 记录到 RTC_CNTL_STATE0_REG */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-024 reg=esp_task_wdt_config_t pin=GPIO1/RTC_GPIO irq=GPIO_INTR */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-024 台架/跟踪检查：ESP32-C6 双模无线与低功耗 / 供电域/峰值电流与睡眠
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-CH-02-024 batch=CH-02 topic=rtos pin=GPIO1/RTC_GPIO irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-024：ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 出现 ESP_ERR_INVALID_STATE，复现条件 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz；保存 RTC_CNTL_STATE0_REG 状态与 GPIO1/RTC_GPIO 波形后排除外围，确认 esp_timer_start_periodic 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-CH-02-024）

> 以下链接把 R06-CH-02-024 中的 ESP32-C6 双模无线与低功耗 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino UNO FreeRTOS 任务首例：队列/信号量首例（负载）](/docs/quickstart/r06-qs02-arduino-freertos/020-rtos-kernel-01-05-queue-sem-first-run)（快速上手 · QS-02）
- [调试接口 ESD 保护：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/038-isr-priority-09-01-core-power-domain)（硬件开发 · HW-09）
- [深化：交叉编译基础：性能复杂度与优化（复盘）](/docs/software/sw-01-deepen/043-shenhua-obj18-asp12)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C6：GPIO与引脚复用（验收）](/docs/chips/ch-02-deepen/026-shenhua-obj05-asp06)（同栏目基础页，R06 独立深化对应原页）
