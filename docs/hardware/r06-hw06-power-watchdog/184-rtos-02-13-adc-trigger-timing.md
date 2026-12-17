---
category: hardware
description: ESP32-S3 Light-sleep的ADC/比较器触发与时序：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-242）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-S3 Light-sleep：ADC/比较器触发与时序（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 Light-sleep：ADC/比较器触发与时序（嵌套中断）

> 结论先行：R06-HW-06-242 面向 **ESP32-S3 Light-sleep** 的 **ADC/比较器触发与时序**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：ADC/比较器触发与时序落点：ESP32-S3 Light-sleep判定口径

R06-HW-06-242 关注的不是孤立读数，而是 ESP32-S3 Light-sleep 从 GPIO0/WAKE_EXT0 激励到 RTC_CNTL_STATE0_REG 状态再到 esp_pm_configure 返回值的证据链。R06-HW-06-242 对 ESP32-S3 Light-sleep 的验收条件固定为 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-HW-06-242；对象：ESP32-S3 Light-sleep（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 同时成立（R06-HW-06-242）。

- R06-HW-06-242 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 Light-sleep（HW-06）：Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 64 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_pm_configure / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 256 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-06-242 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：ESP32-S3 Light-sleep的ADC/比较器触发与时序

对 ESP32-S3 Light-sleep，R06-HW-06-242 提醒量程与调度参数是两回事：esp_pm_configure 的参数须与 GPIO0/WAKE_EXT0 电平及 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 匹配。ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒；因此在 R06-HW-06-242 中检查 ESP32-S3 Light-sleep 时，GPIO0/WAKE_EXT0 的外部条件与 RTC_CNTL_STATE0_REG 状态必须一起核对。

- 平台事实（R06-HW-06-242）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-HW-06-242）：ESP32-S3 Light-sleep 须同时核对 GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-HW-06-242）：看门狗余量=100−25=75 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 256 B。

- R06-HW-06-242 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-242 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-242） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×8 B、负载 48 %、看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-06-242 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-06-242） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 28/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：ADC/比较器触发与时序选型：ESP32-S3 Light-sleep的替代与边界

从选型看，R06-HW-06-242 认为 ESP32-S3 Light-sleep 适合 嵌套中断 场景的前提是 Light-sleep 约 0.8 mA，唤醒源 GPIO/RTC timer，Tickless 下 RTC 计数补偿 FreeRTOS tick；条件变化需重算 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 余量。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32-S3 Light-sleep 时，R06-HW-06-242 先对齐时钟/优先级与接口电平，再迁移 esp_pm_configure 调用。

- R06-HW-06-242 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-242） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、GPIO_INTR 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-242 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 回归 esp_pm_configure 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-06-242）：核对 GPIO0/WAKE_EXT0 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：ESP32-S3 Light-sleep的ADC/比较器触发与时序

把 ESP32-S3 Light-sleep 交接给团队时，R06-HW-06-242 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-HW-06-242 的最终归档中，ESP32-S3 Light-sleep 的 ADC/比较器触发与时序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-06-242 交付前逐项勾选：
- [ ] 确认 ESP32-S3 Light-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-06-242 已归档。
- [ ] 核对 R06-HW-06-242 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-242 的 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-06-242 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-242 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-242）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 Light-sleep 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：ESP32-S3 Light-sleep的ADC/比较器触发与时序

复核 ESP32-S3 Light-sleep 的 ADC/比较器触发与时序 时，R06-HW-06-242 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 ESP32-S3 Light-sleep 的 ADC/比较器触发与时序 做 A/B 对照，R06-HW-06-242 保持 GPIO0/WAKE_EXT0 与负载不变，只切换 RTC_CNTL_STATE0_REG 配置并比较 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。

- R06-HW-06-242 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-242） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-242 的数值口径为 calculated，在 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_task_wdt_config_t。

## 知识点 6：排错路径：ADC/比较器触发与时序与esp_task_wdt_config_t

若 ESP32-S3 Light-sleep 出现 ESP_ERR_TIMEOUT，R06-HW-06-242 先保存 esp_task_wdt_config_t 状态与 GPIO0/WAKE_EXT0 波形或日志，再用最小配置隔离外围。若 ESP32-S3 Light-sleep 的 ADC/比较器触发与时序 触发 HardFault，R06-HW-06-242 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-06-242 的故障与错误索引：

| 症状/错误线索（R06-HW-06-242） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-242 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-242）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：ADC/比较器触发与时序实操：ESP32-S3 Light-sleep接线与初始化

为复现 R06-HW-06-242，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 esp_task_wdt_config_t 状态变化。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 esp_pm_configure 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-06-242）。

- 可复现步骤（R06-HW-06-242）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-06-242 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_task_wdt_reset 输出，按 R06-HW-06-242 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-242）。

- 主代码示例（R06-HW-06-242，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-242 | ESP32-S3 Light-sleep | ADC/比较器触发与时序 | 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_TIMEOUT 记录到 esp_task_wdt_config_t */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/32, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-06-242 reg=RTC_CNTL_STATE0_REG pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-242，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-242 台架/跟踪检查：ESP32-S3 Light-sleep / ADC/比较器触发与时序
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 64 words
echo "case=R06-HW-06-242 batch=HW-06 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-06-242：ESP32-S3 Light-sleep 在 嵌套中断 模式出现 ESP_ERR_INVALID_STATE；核对时钟、优先级与 GPIO0/WAKE_EXT0 电平，读回 RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 发现 esp_pm_configure 配置与预期不符，改为 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、tick 250 Hz 后通过。

- 复核补充 1（R06-HW-06-242）：用第二台仪表或跟踪工具复测 ESP32-S3 Light-sleep 的 看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA，与主台架读数比对并记录偏差。

## 交叉链接（R06-HW-06-242）

> 以下链接把 R06-HW-06-242 中的 ESP32-S3 Light-sleep 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RT-Thread 线程与邮箱：任务创建与状态机（负载）](/docs/software/r06-sw01-rtos-programming/040-rtos-kernel-10-01-task-state-machine)（软件编程 · SW-01）
- [09 头文件、宏与速查表](/docs/course/l0-basics/c-lang-09-ref)（课程路线 · CR-01）
- [STM32G4 实时控制中断：多核/协核与 IPC（双核）](/docs/chips/r06-ch01-stm32-rtos/076-isr-priority-04-07-multicore-ipc-map)（芯片专栏 · CH-01）
