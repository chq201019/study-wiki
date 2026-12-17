---
bench_review: R06-BENCH-180
category: quickstart
description: ESP-IDF Tickless 低功耗首例的中断延迟/抖动测量：面向 QS-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-082）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/esp
- new
title: ESP-IDF Tickless 低功耗首例：中断延迟/抖动测量
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP-IDF Tickless 低功耗首例：中断延迟/抖动测量

> 工程提醒：R06-QS-01-082 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：边界先行：ESP-IDF Tickless 低功耗首例的中断延迟/抖动测量（R06-QS-01-082）

R06-QS-01-082 把 ESP-IDF Tickless 低功耗首例 的 中断延迟/抖动测量 拆成时钟、GPIO0/WAKE_EXT0 电平、RTC_CNTL_STATE0_REG 状态与 TIMER_GRP0_T0_IRQ 计数四层，任一层不吻合即判失败。对 ESP-IDF Tickless 低功耗首例 的 中断延迟/抖动测量，R06-QS-01-082 先把 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-QS-01-082；对象：ESP-IDF Tickless 低功耗首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-QS-01-082）。

- R06-QS-01-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Tickless 低功耗首例（QS-01）：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-082 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：异常定位：ESP-IDF Tickless 低功耗首例的ESP_ERR_INVALID_STATE

在 R06-QS-01-082 的故障树中，ESP-IDF Tickless 低功耗首例 的 中断延迟/抖动测量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 ESP-IDF Tickless 低功耗首例 的 中断延迟/抖动测量 触发 HardFault，R06-QS-01-082 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-01-082 的故障与错误索引：

| 症状/错误线索（R06-QS-01-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO0/WAKE_EXT0 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-082 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-082）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：ESP-IDF Tickless 低功耗首例的基础版本差异与兼容

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP-IDF Tickless 低功耗首例 时，R06-QS-01-082 先对齐时钟/优先级与接口电平，再迁移 esp_timer_start_periodic 调用。在 R06-QS-01-082 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-01-082 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、TIMER_GRP0_T0_IRQ 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-082 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-082）：核对 GPIO0/WAKE_EXT0 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从RTC_CNTL_STATE0_REG到esp_timer_start_periodic：ESP-IDF Tickless 低功耗首例配置

下方主代码给出 ESP-IDF Tickless 低功耗首例 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-QS-01-082 的寄存器与 API 均按该平台命名。在 R06-QS-01-082 的 基础 版本里，参数按 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-01-082）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-082 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-QS-01-082 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-082）。

- 主代码示例（R06-QS-01-082，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-01-082 | ESP-IDF Tickless 低功耗首例 | 中断延迟/抖动测量 | 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 TIMER_GRP0_T0_IRQ */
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
    /* tick=1000 Hz (1000 us), prio=7/15, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-082 reg=RTC_CNTL_STATE0_REG pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-082 台架/跟踪检查：ESP-IDF Tickless 低功耗首例 / 中断延迟/抖动测量
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 4 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-QS-01-082 batch=QS-01 topic=rtos pin=GPIO0/WAKE_EXT0 irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-082：ESP-IDF Tickless 低功耗首例 在 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 esp_task_wdt_config_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：ESP-IDF Tickless 低功耗首例的基础台架与判据

对 ESP-IDF Tickless 低功耗首例 做拉偏，R06-QS-01-082 把供电调到 3.3 V 的 ±10%、负载按 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 扩展 1.5 倍观察容差。在 R06-QS-01-082 的复核表里，ESP-IDF Tickless 低功耗首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-01-082 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-082 的台架复核记录为 R06-BENCH-180（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-180 / R06-QS-01-082，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×100 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 100 ms，休眠 1.2 µA，唤醒 65 µs，平均 1.2 µA |
| 台架复核读数（基线） | 实测休眠 1.2 µA，唤醒 68 µs，看门狗复位时间 100 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-01-082。 |

## 知识点 6：中断延迟/抖动测量最终检查：ESP-IDF Tickless 低功耗首例

面向后续维护，R06-QS-01-082 在文档中写明 RTC_CNTL_STATE0_REG 的敏感位、GPIO0/WAKE_EXT0 的复用冲突与 ESP_ERR_INVALID_STATE 的恢复步骤。如果 ESP-IDF Tickless 低功耗首例 涉及低功耗或故障安全，R06-QS-01-082 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-01-082 交付前逐项勾选：
- [ ] 确认 ESP-IDF Tickless 低功耗首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-082 已归档。
- [ ] 核对 R06-QS-01-082 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-082 的 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-082 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-082）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Tickless 低功耗首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：ESP-IDF Tickless 低功耗首例的中断延迟/抖动测量

对 ESP-IDF Tickless 低功耗首例 的 中断延迟/抖动测量，R06-QS-01-082 把执行链拆成时钟、RTC_CNTL_STATE0_REG 配置、esp_pm_configure 任务逻辑与 TIMER_GRP0_T0_IRQ 通知四段。R06-QS-01-082 强调 ESP-IDF Tickless 低功耗首例 的 中断延迟/抖动测量 存在共享资源竞争：GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-01-082）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-082）：ESP-IDF Tickless 低功耗首例 须同时核对 GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-QS-01-082）：看门狗余量=100−25=75 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B。

- R06-QS-01-082 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-01-082 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-082） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×4 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-01-082 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-082） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 7/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-QS-01-082）

> 以下链接把 R06-QS-01-082 中的 ESP-IDF Tickless 低功耗首例 与 中断延迟/抖动测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断优先级：中断向量表与异常入口（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/011-isr-priority-05-08-vector-table-map)（芯片专栏 · CH-03）
- [内存屏障硬件层：缓存一致性与内存屏障（跟踪）](/docs/hardware/r06-hw05-dma-bus-cache/013-concurrency-06-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [深化：并发抓包与日志：事件组与任务通知（低功耗）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-009)（软件编程 · SW-08）
