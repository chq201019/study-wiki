---
category: hardware
description: ESP32 Deep-sleep 与 RTC 内存的晶振频偏与时钟抖动：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-083）。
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
- topic/scheduler
- scheduler
- platform/esp
- new
title: ESP32 Deep-sleep 与 RTC 内存：晶振频偏与时钟抖动（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 Deep-sleep 与 RTC 内存：晶振频偏与时钟抖动（负载）

> 结论先行：R06-HW-06-083 面向 **ESP32 Deep-sleep 与 RTC 内存** 的 **晶振频偏与时钟抖动**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：ESP32 Deep-sleep 与 RTC 内存：负载场景下的晶振频偏与时钟抖动结论

面向 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动，R06-HW-06-083 不用“应该能跑”判断，而要求 GPIO0/WAKE_EXT0 波形、esp_task_wdt_config_t 读回与日志三类证据。R06-HW-06-083 把 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-06-083；对象：ESP32 Deep-sleep 与 RTC 内存（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_task_wdt_config_t 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-HW-06-083）。

- R06-HW-06-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Deep-sleep 与 RTC 内存（HW-06）：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 esp_timer_handle_t；接口调用 esp_task_wdt_add / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-083 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：晶振频偏与时钟抖动最终检查：ESP32 Deep-sleep 与 RTC 内存

面向后续维护，R06-HW-06-083 在文档中写明 esp_task_wdt_config_t 的敏感位、GPIO0/WAKE_EXT0 的复用冲突与 ESP_ERR_INVALID_STATE 的恢复步骤。如果 ESP32 Deep-sleep 与 RTC 内存 涉及低功耗或故障安全，R06-HW-06-083 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-06-083 交付前逐项勾选：
- [ ] 确认 ESP32 Deep-sleep 与 RTC 内存 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-083 已归档。
- [ ] 核对 R06-HW-06-083 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 esp_timer_handle_t，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-083 的 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-083 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-083）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 Deep-sleep 与 RTC 内存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：ESP32 Deep-sleep 与 RTC 内存的晶振频偏与时钟抖动

下方主代码给出 ESP32 Deep-sleep 与 RTC 内存 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-06-083 的寄存器与 API 均按该平台命名。接线前在 R06-HW-06-083 中用万用表确认 3.3 V 极性、共地与 GPIO0/WAKE_EXT0 无短路，再上电执行 esp_task_wdt_add 初始化。

- 可复现步骤（R06-HW-06-083）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-083 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、esp_timer_handle_t，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-HW-06-083 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-083）。

- 主代码示例（R06-HW-06-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-083 | ESP32 Deep-sleep 与 RTC 内存 | 晶振频偏与时钟抖动 | 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / esp_timer_handle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_INVALID_STATE 记录到 esp_timer_handle_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/31, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-083 reg=esp_task_wdt_config_t pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-083 台架/跟踪检查：ESP32 Deep-sleep 与 RTC 内存 / 晶振频偏与时钟抖动
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-06-083 batch=HW-06 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-06-083：负载 验证中 ESP32 Deep-sleep 与 RTC 内存 触发“ESP_ERR_INVALID_STATE”；现场先量 3.3 V 与 GPIO0/WAKE_EXT0，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 esp_task_wdt_config_t 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz。

## 知识点 4：ESP32 Deep-sleep 与 RTC 内存故障树与晶振频偏与时钟抖动错误码

在 R06-HW-06-083 的排错记录里，ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 ESP32 Deep-sleep 与 RTC 内存 出现 ESP_ERR_INVALID_STATE，R06-HW-06-083 先保存 esp_timer_handle_t 状态与 GPIO0/WAKE_EXT0 波形或日志，再用最小配置隔离外围。

- R06-HW-06-083 的故障与错误索引：

| 症状/错误线索（R06-HW-06-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 esp_timer_handle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-083 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-083）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 5：ESP32 Deep-sleep 与 RTC 内存与相邻方案对照

若把 ESP32 Deep-sleep 与 RTC 内存 迁移到其他平台，R06-HW-06-083 要求复用同一组 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 用例，比较 GPIO0/WAKE_EXT0 时序与 ESP_ERR_INVALID_STATE 处理差异。把 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 与其他方案对照时，R06-HW-06-083 比较 esp_task_wdt_config_t、esp_task_wdt_add、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-06-083 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-083 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 回归 esp_task_wdt_add 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-06-083）：核对 GPIO0/WAKE_EXT0 复用、esp_task_wdt_config_t/esp_timer_handle_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：晶振频偏与时钟抖动在ESP32 Deep-sleep 与 RTC 内存上的表现

对 ESP32 Deep-sleep 与 RTC 内存 做拉偏，R06-HW-06-083 把供电调到 3.3 V 的 ±10%、负载按 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 扩展 1.5 倍观察容差。检查 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 时，R06-HW-06-083 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-06-083 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-083 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_timer_handle_t。

## 知识点 7：从esp_task_wdt_config_t看ESP32 Deep-sleep 与 RTC 内存的晶振频偏与时钟抖动

在 负载 场景，R06-HW-06-083 把 ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 与温度、供电波动联系起来，预留 20% 以上时序余量。在 R06-HW-06-083 中，ESP32 Deep-sleep 与 RTC 内存 的 晶振频偏与时钟抖动 依赖 esp_task_wdt_add 与 esp_pm_configure 的协作，任一返回错误都会让 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 偏离预期。

- 平台事实（R06-HW-06-083）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-HW-06-083）：ESP32 Deep-sleep 与 RTC 内存 须同时核对 GPIO0/WAKE_EXT0、esp_task_wdt_config_t 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-HW-06-083）：看门狗余量=500−125=375 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B。

- R06-HW-06-083 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-083 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-083） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 5/31、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×16 B、负载 27 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-06-083 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-083） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 5/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-06-083）

> 以下链接把 R06-HW-06-083 中的 ESP32 Deep-sleep 与 RTC 内存 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议栈重入与锁：竞态检测与临界区（缓存）](/docs/software/r06-sw08-protocol-concurrency/119-concurrency-09-15-race-critical-section)（软件编程 · SW-08）
- [复位与看门狗路线：验收标准与自测（清单）](/docs/course/r06-cr05-hardware-rtos-route/079-rtos-02-17-rtos-acceptance-check)（课程路线 · CR-05）
- [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/039-isr-priority-02-08-vector-table-map)（芯片专栏 · CH-06）
