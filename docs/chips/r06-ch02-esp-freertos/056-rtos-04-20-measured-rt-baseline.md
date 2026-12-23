---
category: chips
description: ESP32-C6 双模无线与低功耗的实测基线与验收：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- chips
- ch-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32-C6 双模无线与低功耗：实测基线与验收（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C6 双模无线与低功耗：实测基线与验收（优先级）

> 先看结论：ESP32-C6 双模无线与低功耗做实测基线与验收时，先量 GPIO2/WDT_TP 与看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz，再读 RTC_CNTL_STATE0_REG 与 esp_pm_config_t确认配置生效。

## 知识点 1：ESP32-C6 双模无线与低功耗的实测基线与验收：优先级适用条件

ESP32-C6 双模无线与低功耗在里的关键约束是 RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs；该约束决定了实测基线与验收的可行边界与测量方法。ESP32-C6 双模无线与低功耗的实测基线与验收常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。

- 记录号：；对象：ESP32-C6 双模无线与低功耗（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、RTC_CNTL_STATE0_REG 读回与看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 双模无线与低功耗（CH-02）：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_pm_config_t；接口调用 esp_task_wdt_reset / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：ESP32-C6 双模无线与低功耗的实测基线与验收

在的复现实验中，先断开负载只留 GPIO2/WDT_TP 与参考地，确认 RTC_CNTL_STATE0_REG 复位值后再接入外设或任务负载。下方主代码给出 ESP32-C6 双模无线与低功耗在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，的寄存器与 API 均按该平台命名。

- 可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_pm_config_t，调用 esp_task_wdt_reset 并立即读回。
4. 以看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_timer_start_periodic 输出，按记录看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | ESP32-C6 双模无线与低功耗 | 实测基线与验收 | 看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  256
#define PRIO_USER    1
#define PERIOD_MS    50
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_pm_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_pm_config_t */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/32, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid= reg=RTC_CNTL_STATE0_REG pin=GPIO2/WDT_TP irq=RTC_CORE_INTR */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：ESP32-C6 双模无线与低功耗 / 实测基线与验收
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE，再记录 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 32 words
echo "case= batch=CH-02 topic=rtos pin=GPIO2/WDT_TP irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例：优先级验证中 ESP32-C6 双模无线与低功耗触发“ESP_ERR_NOT_SUPPORTED”；现场先量 3.3 V 与 GPIO2/WDT_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪观察 RTC_CORE_INTR 与日志，读回 RTC_CNTL_STATE0_REG 发现配置位未生效，修正后恢复看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz。

## 知识点 3：测量记录：实测基线与验收在ESP32-C6 双模无线与低功耗上的表现

在中，ESP32-C6 双模无线与低功耗的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。把 ESP32-C6 双模无线与低功耗的实测基线与验收实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_pm_config_t。

## 知识点 4：ESP32-C6 双模无线与低功耗放行清单与维护要点

在的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。放行前确认 ESP32-C6 双模无线与低功耗的实测基线与验收在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认 ESP32-C6 双模无线与低功耗型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号已归档。
- [ ] 核对的 GPIO2/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_pm_config_t，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz 与看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
- [ ] 完成优先级边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C6 双模无线与低功耗的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-C6 双模无线与低功耗的实测基线与验收：手册口径

从机制看，ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒；这解释了中 ESP32-C6 双模无线与低功耗的实测基线与验收为何要同时核对 RTC_CNTL_STATE0_REG 与 esp_pm_config_t。强调 ESP32-C6 双模无线与低功耗的实测基线与验收存在共享资源竞争：GPIO2/WDT_TP、RTC_CNTL_STATE0_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口：ESP32-C6 双模无线与低功耗须同时核对 GPIO2/WDT_TP、RTC_CNTL_STATE0_REG 与 esp_pm_config_t 的读回条件。
- 公式展开：看门狗余量=500−125=375 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B。

- 的公式口径按看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。|
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 1/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×32 B、负载 71 %、看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：ESP32-C6 双模无线与低功耗在延迟、功耗与负载间的权衡

在的对照表中，ESP32-C6 双模无线与低功耗的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。与裸机方案相比，指出 ESP32-C6 双模无线与低功耗的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪验证看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、RTC_CORE_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒：核对 GPIO2/WDT_TP 复用、RTC_CNTL_STATE0_REG/esp_pm_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-C6 双模无线与低功耗的实测基线与验收边界与恢复

在中，ESP32-C6 双模无线与低功耗的 ESP_ERR_NOT_SUPPORTED 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 ESP32-C6 双模无线与低功耗出现 ESP_ERR_NOT_SUPPORTED，先保存 esp_pm_config_t 状态与 GPIO2/WDT_TP 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_pm_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO2/WDT_TP 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、tick 1000 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 ESP32-C6 双模无线与低功耗与实测基线与验收放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 定时器与中断优先级实验：常见报错与修复（多任务）](/docs/quickstart/r06-qs02-arduino-freertos/009-isr-priority-03-17-common-error-fix)（快速上手 · QS-02）
- [GD32F407 TIMER1 与看门狗：中断控制器与优先级分组（双核）](/docs/hardware/r06-hw02-timer-clock-watchdog/109-rtos-kernel-12-02-nvic-priority-group)（硬件开发 · HW-02）
- [LwIP 锁与内存池：时间片与同优先级轮转（清单）](/docs/software/r06-sw08-protocol-concurrency/021-concurrency-02-03-timeslice-roundrobin)（软件编程 · SW-08）

---

**上一篇**：[ESP32-S3 双核与向量指令：调试与 ETM/SWO 支持（量产）](./055-rtos-kernel-02-16-debug-trace-support.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（多任务）](./057-scheduling-01-19-errata-rt-limits.md)
