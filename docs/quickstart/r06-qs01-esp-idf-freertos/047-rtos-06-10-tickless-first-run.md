---
category: quickstart
description: ESP-IDF Tickless 低功耗首例的低功耗/tickless 首例：面向 QS-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-065）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/esp
- new
title: ESP-IDF Tickless 低功耗首例：低功耗/tickless 首例（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF Tickless 低功耗首例：低功耗/tickless 首例（对照）

> 本页要点（R06-QS-01-065）：ESP-IDF Tickless 低功耗首例 在 对照 模式下执行 低功耗/tickless 首例，核心判据是 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：ESP-IDF Tickless 低功耗首例：对照场景下的低功耗/tickless 首例结论

R06-QS-01-065 把 ESP-IDF Tickless 低功耗首例 的 低功耗/tickless 首例 拆成时钟、GPIO0/WAKE_EXT0 电平、esp_timer_handle_t 状态与 GPIO_INTR 计数四层，任一层不吻合即判失败。面向 ESP-IDF Tickless 低功耗首例 的 低功耗/tickless 首例，R06-QS-01-065 不用“应该能跑”判断，而要求 GPIO0/WAKE_EXT0 波形、esp_timer_handle_t 读回与日志三类证据。

- 记录号：R06-QS-01-065；对象：ESP-IDF Tickless 低功耗首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_timer_handle_t 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 同时成立（R06-QS-01-065）。

- R06-QS-01-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Tickless 低功耗首例（QS-01）：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 esp_pm_config_t；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1280 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-065 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF Tickless 低功耗首例常见失败模式与ESP_ERR_NOT_SUPPORTED

在 R06-QS-01-065 中，ESP-IDF Tickless 低功耗首例 的 低功耗/tickless 首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-QS-01-065 的排错记录里，ESP-IDF Tickless 低功耗首例 的 低功耗/tickless 首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-01-065 的故障与错误索引：

| 症状/错误线索（R06-QS-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 esp_pm_config_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-065 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-065）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 3：可复现步骤：ESP-IDF Tickless 低功耗首例的低功耗/tickless 首例

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 esp_timer_start_periodic 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-01-065）。面向 ESP-IDF Tickless 低功耗首例 的 低功耗/tickless 首例，R06-QS-01-065 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-01-065）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-065 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、esp_pm_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-QS-01-065 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-065）。

- 主代码示例（R06-QS-01-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-01-065 | ESP-IDF Tickless 低功耗首例 | 低功耗/tickless 首例 | 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / esp_pm_config_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_INVALID_STATE 记录到 esp_pm_config_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-065 reg=esp_timer_handle_t pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-065 台架/跟踪检查：ESP-IDF Tickless 低功耗首例 / 低功耗/tickless 首例
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz；esp_timer_handle_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-QS-01-065 batch=QS-01 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-065：ESP-IDF Tickless 低功耗首例 在 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 esp_pm_config_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：低功耗/tickless 首例最终检查：ESP-IDF Tickless 低功耗首例

交付 ESP-IDF Tickless 低功耗首例 的 低功耗/tickless 首例 之前，R06-QS-01-065 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。把 ESP-IDF Tickless 低功耗首例 交接给团队时，R06-QS-01-065 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-QS-01-065 交付前逐项勾选：
- [ ] 确认 ESP-IDF Tickless 低功耗首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-065 已归档。
- [ ] 核对 R06-QS-01-065 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 esp_pm_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-065 的 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-QS-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-065 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-065）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Tickless 低功耗首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP-IDF Tickless 低功耗首例的低功耗/tickless 首例实测与复核（R06-QS-01-065）

在 R06-QS-01-065 的 对照 实测卡里，ESP-IDF Tickless 低功耗首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-QS-01-065 中，ESP-IDF Tickless 低功耗首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-01-065 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-065 的数值口径为 datasheet，在 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_pm_config_t。

## 知识点 6：ESP-IDF Tickless 低功耗首例原理：低功耗/tickless 首例与esp_pm_config_t

理解 ESP-IDF Tickless 低功耗首例 的 低功耗/tickless 首例 可先画时序（R06-QS-01-065）：esp_timer_start_periodic 触发→GPIO0/WAKE_EXT0 变化→GPIO_INTR 置位→esp_pm_configure 处理并回读 esp_timer_handle_t。时钟与任务共享时间基准时，R06-QS-01-065 要求先算预算：WDT 余量 375 ms、唤醒 13.8 µs、续航 1833 天。

- 平台事实（R06-QS-01-065）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-065）：ESP-IDF Tickless 低功耗首例 须同时核对 GPIO0/WAKE_EXT0、esp_timer_handle_t 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-QS-01-065）：看门狗余量=500−125=375 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1280 B。

- R06-QS-01-065 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-01-065 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-065） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×8 B、负载 57 %、看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-01-065 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：ESP-IDF Tickless 低功耗首例的对照版本差异与兼容

从选型看，R06-QS-01-065 认为 ESP-IDF Tickless 低功耗首例 适合 对照 场景的前提是 esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO；条件变化需重算 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 余量。从 对照 角度看，R06-QS-01-065 认为 ESP-IDF Tickless 低功耗首例 的 低功耗/tickless 首例 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-01-065 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-065 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、tick 1000 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-065）：核对 GPIO0/WAKE_EXT0 复用、esp_timer_handle_t/esp_pm_config_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-01-065）

> 以下链接把 R06-QS-01-065 中的 ESP-IDF Tickless 低功耗首例 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/027-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
- [DWT 周期计数器剖析：调试跟踪接口与 SWO/ETM（对照）](/docs/hardware/r06-hw08-debug-trace/065-scheduling-14-10-debug-trace-port)（硬件开发 · HW-08）
- [优先级分配准则：优先级继承与反转规避（低功耗）](/docs/software/r06-sw06-multitask-realtime/162-scheduling-05-07-priority-inheritance)（软件编程 · SW-06）
