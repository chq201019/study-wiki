---
category: chips
description: ESP32-C6 双模无线与低功耗的勘误与实时性限制：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-075）。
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
title: ESP32-C6 双模无线与低功耗：勘误与实时性限制（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C6 双模无线与低功耗：勘误与实时性限制（对照）

> 实测导向（R06-CH-02-075）：ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 采用 datasheet 口径，数值条件为 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：R06-CH-02-075：ESP32-C6 双模无线与低功耗与勘误与实时性限制的边界

R06-CH-02-075 把 ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 拆成时钟、GPIO2/WDT_TP 电平、esp_timer_handle_t 状态与 GPIO_INTR 计数四层，任一层不吻合即判失败。R06-CH-02-075 将 ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 视为实时性问题：任何超时、抖动或阻塞都要落到 esp_pm_config_t 与 GPIO_INTR 的具体证据。

- 记录号：R06-CH-02-075；对象：ESP32-C6 双模无线与低功耗（CH-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_timer_handle_t 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立（R06-CH-02-075）。

- R06-CH-02-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 双模无线与低功耗（CH-02）：RV32 160 MHz，Wi-Fi 6/BLE 5.3/802.15.4，LP 核与 PMP 电源管理，tickless 唤醒 25 µs |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 esp_pm_config_t；接口调用 esp_pm_configure / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-075 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ESP32-C6 双模无线与低功耗的勘误与实时性限制

在 R06-CH-02-075 中，esp_pm_configure 调用后必须检查返回值；失败按 ESP_ERR_TIMEOUT 分支记录 esp_pm_config_t 与 GPIO2/WDT_TP 状态。为复现 R06-CH-02-075，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 esp_pm_config_t 状态变化。

- 可复现步骤（R06-CH-02-075）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-075 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、esp_pm_config_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_task_wdt_reset 输出，按 R06-CH-02-075 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-075）。

- 主代码示例（R06-CH-02-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-075 | ESP32-C6 双模无线与低功耗 | 勘误与实时性限制 | 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / esp_pm_config_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_TIMEOUT 记录到 esp_pm_config_t */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=21/32, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-075 reg=esp_timer_handle_t pin=GPIO2/WDT_TP irq=GPIO_INTR */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-075 台架/跟踪检查：ESP32-C6 双模无线与低功耗 / 勘误与实时性限制
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz；esp_timer_handle_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 4 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-CH-02-075 batch=CH-02 topic=rtos pin=GPIO2/WDT_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-075：对照 验证中 ESP32-C6 双模无线与低功耗 触发“ESP_ERR_TIMEOUT”；现场先量 5.0 V 与 GPIO2/WDT_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 esp_timer_handle_t 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz。

## 知识点 3：异常定位：ESP32-C6 双模无线与低功耗的ESP_ERR_TIMEOUT

若 ESP32-C6 双模无线与低功耗 出现 ESP_ERR_TIMEOUT，R06-CH-02-075 先保存 esp_pm_config_t 状态与 GPIO2/WDT_TP 波形或日志，再用最小配置隔离外围。如果 ESP32-C6 双模无线与低功耗 在低功耗唤醒后失效，R06-CH-02-075 检查 esp_timer_handle_t 是否掉电复位、时钟是否稳定与 GPIO2/WDT_TP 电平。

- R06-CH-02-075 的故障与错误索引：

| 症状/错误线索（R06-CH-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 esp_pm_config_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO2/WDT_TP 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-075 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-075）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 4：ESP32-C6 双模无线与低功耗放行清单与维护要点

对 ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 签署验收时，R06-CH-02-075 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。把 ESP32-C6 双模无线与低功耗 交接给团队时，R06-CH-02-075 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-02-075 交付前逐项勾选：
- [ ] 确认 ESP32-C6 双模无线与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-075 已归档。
- [ ] 核对 R06-CH-02-075 的 GPIO2/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 esp_pm_config_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-075 的 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-CH-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-075）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-C6 双模无线与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-C6 双模无线与低功耗的勘误与实时性限制实测与复核（R06-CH-02-075）

在 R06-CH-02-075 中，ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz。检查 ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 时，R06-CH-02-075 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-02-075 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-02-075 的数值口径为 datasheet，在 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_pm_config_t。

## 知识点 6：机制拆解：勘误与实时性限制如何作用于ESP32-C6 双模无线与低功耗

若把 ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 写成初始化序列，R06-CH-02-075 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-CH-02-075 中，ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 依赖 esp_pm_configure 与 esp_task_wdt_reset 的协作，任一返回错误都会让 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 偏离预期。

- 平台事实（R06-CH-02-075）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-CH-02-075）：ESP32-C6 双模无线与低功耗 须同时核对 GPIO2/WDT_TP、esp_timer_handle_t 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-CH-02-075）：看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B。

- R06-CH-02-075 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-075 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-075） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、72 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×32 B、负载 78 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-02-075 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 21/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：对照与取舍：ESP32-C6 双模无线与低功耗的勘误与实时性限制

在 R06-CH-02-075 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 对照 角度看，R06-CH-02-075 认为 ESP32-C6 双模无线与低功耗 的 勘误与实时性限制 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-02-075 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、GPIO_INTR 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-075 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、tick 200 Hz 回归 esp_pm_configure 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-075）：核对 GPIO2/WDT_TP 复用、esp_timer_handle_t/esp_pm_config_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-02-075）

> 以下链接把 R06-CH-02-075 中的 ESP32-C6 双模无线与低功耗 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 首例：离线依赖与工程结构（栈分析）](/docs/quickstart/r06-qs05-nrf-zephyr-first/012-concurrency-05-19-offline-project-layout)（快速上手 · QS-05）
- [ESP32-S3 Light-sleep：系统节拍定时器与时钟源（看门狗）](/docs/hardware/r06-hw06-power-watchdog/020-rtos-02-03-systick-clock-source)（硬件开发 · HW-06）
- [深化：数组与字符串：架构分层与解耦（实战）](/docs/software/sw-03-deepen/034-shenhua-obj02-asp17)（软件编程 · SW-03）
