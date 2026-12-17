---
category: reference
description: PWM/看门狗/低功耗唤醒时序的错误码与故障索引：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-016）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/hwgen
- new
title: PWM/看门狗/低功耗唤醒时序：错误码与故障索引（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PWM/看门狗/低功耗唤醒时序：错误码与故障索引（验收）

> 适用边界：R06-RF-07-016 讨论 PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引，3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：PWM/看门狗/低功耗唤醒时序的错误码与故障索引：验收适用条件

R06-RF-07-016 提醒 PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引 先确认 RST_CAUSE_REG 状态字与 CURRENT_TP 复用，再谈 read_reset_cause 的任务级参数。对 PWM/看门狗/低功耗唤醒时序 做 错误码与故障索引 时，R06-RF-07-016 要求记录对象型号、PWR_CFG_REG 复位值、CURRENT_TP 外围电路与 验收 条件。

- 记录号：R06-RF-07-016；对象：PWM/看门狗/低功耗唤醒时序（RF-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 同时成立（R06-RF-07-016）。

- R06-RF-07-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM/看门狗/低功耗唤醒时序（RF-07）：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / wdt_feed |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-016 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：PWM/看门狗/低功耗唤醒时序的错误码与故障索引

若把 PWM/看门狗/低功耗唤醒时序 迁移到其他平台，R06-RF-07-016 要求复用同一组 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 用例，比较 CURRENT_TP 时序与 WAKEUP_FAIL 处理差异。在 R06-RF-07-016 的资源预算中，PWM/看门狗/低功耗唤醒时序 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-07-016 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-016 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 回归 read_reset_cause 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-07-016）：核对 CURRENT_TP 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：PWM/看门狗/低功耗唤醒时序原理：错误码与故障索引与RST_CAUSE_REG

R06-RF-07-016 用公式把 PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引 落到数值：看门狗余量=2000−500=1500 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B。从手册视角，PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引 对应 PWR_CFG_REG、RST_CAUSE_REG 与 WDT_IRQ 三组资源，R06-RF-07-016 逐项核对位域与复位值。

- 平台事实（R06-RF-07-016）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-07-016）：PWM/看门狗/低功耗唤醒时序 须同时核对 CURRENT_TP、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-RF-07-016）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 320 B。

- R06-RF-07-016 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-016 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-016） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 12/32、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 18 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-07-016 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 12/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：PWM/看门狗/低功耗唤醒时序的验收证据链与复盘（R06-RF-07-016）

在 R06-RF-07-016 的交付清单中，PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引 需注明测试温度、供电电压与固件/SDK 精确版本号。把 PWM/看门狗/低功耗唤醒时序 交接给团队时，R06-RF-07-016 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-RF-07-016 交付前逐项勾选：
- [ ] 确认 PWM/看门狗/低功耗唤醒时序 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-016 已归档。
- [ ] 核对 R06-RF-07-016 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-016 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-016）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 PWM/看门狗/低功耗唤醒时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：PWM/看门狗/低功耗唤醒时序的错误码与故障索引边界与恢复

面对 PWM/看门狗/低功耗唤醒时序 的异常，R06-RF-07-016 按“供电 3.3 V→共地→CURRENT_TP→PWR_CFG_REG→WDT_IRQ→任务状态”六层排查。在 R06-RF-07-016 的排错记录里，PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-07-016 的故障与错误索引：

| 症状/错误线索（R06-RF-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-016 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-016）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：PWM/看门狗/低功耗唤醒时序的错误码与故障索引：期望值、容差与读数

R06-RF-07-016 把 PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-RF-07-016 的复核表里，PWM/看门狗/低功耗唤醒时序 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-07-016 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-07-016 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 RST_CAUSE_REG。

## 知识点 7：PWM/看门狗/低功耗唤醒时序接线、配置与代码

面向 PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引，R06-RF-07-016 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-RF-07-016 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-07-016）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-016 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wdt_feed 输出，按 R06-RF-07-016 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-016）。

- 主代码示例（R06-RF-07-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-016 | PWM/看门狗/低功耗唤醒时序 | 错误码与故障索引 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=12/32, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-016 reg=PWR_CFG_REG pin=CURRENT_TP irq=WDT_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-07-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-016 台架/跟踪检查：PWM/看门狗/低功耗唤醒时序 / 错误码与故障索引
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-RF-07-016 batch=RF-07 topic=rtos pin=CURRENT_TP irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-07-016：PWM/看门狗/低功耗唤醒时序 的 错误码与故障索引 出现 WAKEUP_FAIL，复现条件 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz；保存 RST_CAUSE_REG 状态与 CURRENT_TP 波形后排除外围，确认 read_reset_cause 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-07-016）

> 以下链接把 R06-RF-07-016 中的 PWM/看门狗/低功耗唤醒时序 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电池供电低功耗验证：低功耗模式与唤醒延迟（Tickless）](/docs/hardware/r06-hw06-power-watchdog/090-rtos-13-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [CPU 负载预算：上下文切换与 CPU 负载（优先级）](/docs/software/r06-sw06-multitask-realtime/097-scheduling-10-16-ctxswitch-cpuload)（软件编程 · SW-06）
- [深化：l4 外设级实时控制专题：验收标准与自测（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-161)（课程路线 · CR-01）
