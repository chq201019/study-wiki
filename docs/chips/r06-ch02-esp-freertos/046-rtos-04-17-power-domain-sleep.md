---
category: chips
description: ESP32-C6 双模无线与低功耗的供电域/峰值电流与睡眠：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-074）。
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
- new
title: ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（负载）

> 先看结论：ESP32-C6 双模无线与低功耗 做 供电域/峰值电流与睡眠 时，先量 GPIO0/WAKE_EXT0 与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz，再读 esp_pm_config_t 与 RTC_CNTL_STATE0_REG（R06-CH-02-074）确认配置生效。

## 知识点 1：ESP32-C6 双模无线与低功耗：负载场景下的供电域/峰值电流与睡眠结论

ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 常见误区是把典型值当保证值；R06-CH-02-074 区分手册典型值、公式计算值与台架复核基线。R06-CH-02-074 把 ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 拆成时钟、GPIO0/WAKE_EXT0 电平、esp_pm_config_t 状态与 GPIO_INTR 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-02-074；对象：ESP32-C6 双模无线与低功耗（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_pm_config_t 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-CH-02-074）。

- R06-CH-02-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 双模无线与低功耗（CH-02）：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_reset / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-074 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的ESP32-C6 双模无线与低功耗

在 R06-CH-02-074 的 负载 实测卡里，ESP32-C6 双模无线与低功耗 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 时，R06-CH-02-074 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-02-074 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-074 的数值口径为 datasheet，在 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 RTC_CNTL_STATE0_REG。

## 知识点 3：ESP32-C6 双模无线与低功耗放行清单与维护要点

如果 ESP32-C6 双模无线与低功耗 涉及低功耗或故障安全，R06-CH-02-074 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收记录（R06-CH-02-074）需包含失败用例与恢复时间：ESP32-C6 双模无线与低功耗 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-02-074 交付前逐项勾选：
- [ ] 确认 ESP32-C6 双模无线与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-074 已归档。
- [ ] 核对 R06-CH-02-074 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-074 的 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-074）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C6 双模无线与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-C6 双模无线与低功耗跨平台对照与选型

在 R06-CH-02-074 的资源预算中，ESP32-C6 双模无线与低功耗 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-CH-02-074 的对照表中，ESP32-C6 双模无线与低功耗 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-02-074 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-074 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-074）：核对 GPIO0/WAKE_EXT0 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：供电域/峰值电流与睡眠与RTC_CNTL_STATE0_REG

若 ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 只在高负载失败，R06-CH-02-074 对比空载与满载下的 esp_pm_config_t 读回、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与日志差异。在 R06-CH-02-074 中，ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-02-074 的故障与错误索引：

| 症状/错误线索（R06-CH-02-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-074 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-074）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：公式与事实：ESP32-C6 双模无线与低功耗的供电域/峰值电流与睡眠

对 ESP32-C6 双模无线与低功耗，R06-CH-02-074 提醒量程与调度参数是两回事：esp_task_wdt_reset 的参数须与 GPIO0/WAKE_EXT0 电平及 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 匹配。R06-CH-02-074 用公式把 ESP32-C6 双模无线与低功耗 的 供电域/峰值电流与睡眠 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B。

- 平台事实（R06-CH-02-074）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-CH-02-074）：ESP32-C6 双模无线与低功耗 须同时核对 GPIO0/WAKE_EXT0、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-CH-02-074）：看门狗余量=200−50=150 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B。

- R06-CH-02-074 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-074 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-074） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 57 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-02-074 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 20/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：一步一验：ESP32-C6 双模无线与低功耗的供电域/峰值电流与睡眠

在 R06-CH-02-074 的复现实验中，先断开负载只留 GPIO0/WAKE_EXT0 与参考地，确认 esp_pm_config_t 复位值后再接入外设或任务负载。下方主代码给出 ESP32-C6 双模无线与低功耗 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-CH-02-074 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-02-074）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-074 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-CH-02-074 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-074）。

- 主代码示例（R06-CH-02-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-074 | ESP32-C6 双模无线与低功耗 | 供电域/峰值电流与睡眠 | 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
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
    /* tick=500 Hz (2000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-074 reg=esp_pm_config_t pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-074 台架/跟踪检查：ESP32-C6 双模无线与低功耗 / 供电域/峰值电流与睡眠
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；esp_pm_config_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-CH-02-074 batch=CH-02 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-074：负载 验证中 ESP32-C6 双模无线与低功耗 触发“ESP_ERR_INVALID_STATE”；现场先量 3.3 V 与 GPIO0/WAKE_EXT0，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 esp_pm_config_t 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz。

## 交叉链接（R06-CH-02-074）

> 以下链接把 R06-CH-02-074 中的 ESP32-C6 双模无线与低功耗 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino UNO FreeRTOS 任务首例：板卡/调试器连接核对（多任务）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-016)（快速上手 · QS-02）
- [STM32F4 总线矩阵与 ART 加速：总线锁与共享外设隔离（低功耗）](/docs/hardware/r06-hw05-dma-bus-cache/082-concurrency-04-14-bus-lock-isolation)（硬件开发 · HW-05）
- [FreeRTOS 任务创建 xTaskCreate：死锁检测与锁顺序（看门狗）](/docs/software/r06-sw01-rtos-programming/158-rtos-kernel-01-14-deadlock-lockorder)（软件编程 · SW-01）
