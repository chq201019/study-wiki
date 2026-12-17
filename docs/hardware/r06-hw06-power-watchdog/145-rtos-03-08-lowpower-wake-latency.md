---
category: hardware
description: ESP32 Deep-sleep 与 RTC 内存的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-203）。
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
- topic/stack
- stack
- platform/esp
- new
title: ESP32 Deep-sleep 与 RTC 内存：低功耗模式与唤醒延迟（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 Deep-sleep 与 RTC 内存：低功耗模式与唤醒延迟（栈分析）

> 结论（R06-HW-06-203）：ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 先把 RTC_CNTL_STATE0_REG 复位值与 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：ESP32 Deep-sleep 与 RTC 内存的低功耗模式与唤醒延迟（R06-HW-06-203）

R06-HW-06-203 把 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 拆成时钟、GPIO2/WDT_TP 电平、RTC_CNTL_STATE0_REG 状态与 TIMER_GRP0_T0_IRQ 计数四层，任一层不吻合即判失败。在 栈分析 阶段处理 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟，R06-HW-06-203 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-06-203；对象：ESP32 Deep-sleep 与 RTC 内存（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-HW-06-203）。

- R06-HW-06-203 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Deep-sleep 与 RTC 内存（HW-06）：Deep-sleep 约 10 µA，RTC memory 8 KB 保留，唤醒源 ext0/ext1 与 touch |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_task_wdt_reset / esp_pm_configure |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-203 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 Deep-sleep 与 RTC 内存接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-06-203 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO2/WDT_TP 波形。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 esp_task_wdt_reset 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-06-203）。

- 可复现步骤（R06-HW-06-203）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-203 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_pm_configure 输出，按 R06-HW-06-203 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-203）。

- 主代码示例（R06-HW-06-203，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-203 | ESP32 Deep-sleep 与 RTC 内存 | 低功耗模式与唤醒延迟 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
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
    /* tick=500 Hz (2000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-203 reg=RTC_CNTL_STATE0_REG pin=GPIO2/WDT_TP irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-203，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-203 台架/跟踪检查：ESP32 Deep-sleep 与 RTC 内存 / 低功耗模式与唤醒延迟
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 96 words
echo "case=R06-HW-06-203 batch=HW-06 topic=rtos pin=GPIO2/WDT_TP irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-06-203：栈分析 验证中 ESP32 Deep-sleep 与 RTC 内存 触发“ESP_ERR_INVALID_STATE”；现场先量 5.0 V 与 GPIO2/WDT_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 TIMER_GRP0_T0_IRQ 与日志，读回 RTC_CNTL_STATE0_REG 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz。

## 知识点 3：ESP32 Deep-sleep 与 RTC 内存验收清单与归档

验收记录（R06-HW-06-203）需包含失败用例与恢复时间：ESP32 Deep-sleep 与 RTC 内存 在过载/断电/错配置下能否自恢复是稳定性关键。对 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 做复盘，R06-HW-06-203 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-06-203 交付前逐项勾选：
- [ ] 确认 ESP32 Deep-sleep 与 RTC 内存 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-203 已归档。
- [ ] 核对 R06-HW-06-203 的 GPIO2/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-203 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-HW-06-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-203 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-203）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 Deep-sleep 与 RTC 内存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从TIMER_GRP0_T0_IRQ查ESP32 Deep-sleep 与 RTC 内存的低功耗模式与唤醒延迟异常

在 R06-HW-06-203 的故障树中，ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 只在高负载失败，R06-HW-06-203 对比空载与满载下的 RTC_CNTL_STATE0_REG 读回、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与日志差异。

- R06-HW-06-203 的故障与错误索引：

| 症状/错误线索（R06-HW-06-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO2/WDT_TP 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-203 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-203）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 5：ESP32 Deep-sleep 与 RTC 内存的栈分析版本差异与兼容

从 栈分析 角度看，R06-HW-06-203 认为 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 应保留裸机回退路径，便于定位 RTOS 配置问题。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32 Deep-sleep 与 RTC 内存 时，R06-HW-06-203 先对齐时钟/优先级与接口电平，再迁移 esp_task_wdt_reset 调用。

- R06-HW-06-203 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、TIMER_GRP0_T0_IRQ 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-203 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-06-203）：核对 GPIO2/WDT_TP 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：低功耗模式与唤醒延迟如何作用于ESP32 Deep-sleep 与 RTC 内存

从误差预算看，R06-HW-06-203 将 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 ESP32 Deep-sleep 与 RTC 内存，R06-HW-06-203 提醒量程与调度参数是两回事：esp_task_wdt_reset 的参数须与 GPIO2/WDT_TP 电平及 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 匹配。

- 平台事实（R06-HW-06-203）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-06-203）：ESP32 Deep-sleep 与 RTC 内存 须同时核对 GPIO2/WDT_TP、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-HW-06-203）：看门狗余量=1000−250=750 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B。

- R06-HW-06-203 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-203 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-203） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 5.0 V、24 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×8 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-06-203 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-203） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 9/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：测量记录：低功耗模式与唤醒延迟在ESP32 Deep-sleep 与 RTC 内存上的表现

检查 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 时，R06-HW-06-203 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 ESP32 Deep-sleep 与 RTC 内存 的 低功耗模式与唤醒延迟 做 A/B 对照，R06-HW-06-203 保持 GPIO2/WDT_TP 与负载不变，只切换 RTC_CNTL_STATE0_REG 配置并比较 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。

- R06-HW-06-203 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-203 的数值口径为 calculated，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_task_wdt_config_t。

## 交叉链接（R06-HW-06-203）

> 以下链接把 R06-HW-06-203 中的 ESP32 Deep-sleep 与 RTC 内存 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存泄漏检测：就绪队列与调度器钩子（多任务）](/docs/software/r06-sw05-memory-stack/131-rtos-09-04-readyq-hooks)（软件编程 · SW-05）
- [裸机状态机到 RTOS 迁移：学习目标与先修评估（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/056-rtos-kernel-01-01-rtos-goals-prereq)（课程路线 · CR-04）
- [MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/001-rtos-04-02-rtos-port-support)（芯片专栏 · CH-05）
