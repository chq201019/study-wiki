---
category: reference
description: PWM/看门狗/低功耗唤醒时序的看门狗参数与复位源表：面向 RF-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-020）。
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
title: PWM/看门狗/低功耗唤醒时序：看门狗参数与复位源表（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PWM/看门狗/低功耗唤醒时序：看门狗参数与复位源表（低功耗）

> 本页要点（R06-RF-07-020）：PWM/看门狗/低功耗唤醒时序 在 低功耗 模式下执行 看门狗参数与复位源表，核心判据是 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：看门狗参数与复位源表落点：PWM/看门狗/低功耗唤醒时序判定口径

R06-RF-07-020 把 PWM/看门狗/低功耗唤醒时序 的 看门狗参数与复位源表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-RF-07-020 把 PWM/看门狗/低功耗唤醒时序 的 看门狗参数与复位源表 拆成时钟、CURRENT_TP 电平、WDT_CFG_REG 状态与 EXTI_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-07-020；对象：PWM/看门狗/低功耗唤醒时序（RF-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WDT_CFG_REG 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-RF-07-020）。

- R06-RF-07-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM/看门狗/低功耗唤醒时序（RF-07）：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-020 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PWM/看门狗/低功耗唤醒时序的看门狗参数与复位源表边界与恢复

面对 PWM/看门狗/低功耗唤醒时序 的异常，R06-RF-07-020 按“供电 3.3 V→共地→CURRENT_TP→WDT_CFG_REG→EXTI_IRQ→任务状态”六层排查。若 PWM/看门狗/低功耗唤醒时序 的 看门狗参数与复位源表 触发 HardFault，R06-RF-07-020 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-07-020 的故障与错误索引：

| 症状/错误线索（R06-RF-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-020 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-020）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 3：PWM/看门狗/低功耗唤醒时序的看门狗参数与复位源表实测与复核（R06-RF-07-020）

在 R06-RF-07-020 中，PWM/看门狗/低功耗唤醒时序 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 PWM/看门狗/低功耗唤醒时序 的 看门狗参数与复位源表 时，R06-RF-07-020 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-07-020 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-07-020 的数值口径为 calculated，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 4：看门狗参数与复位源表最终检查：PWM/看门狗/低功耗唤醒时序

对 PWM/看门狗/低功耗唤醒时序 的 看门狗参数与复位源表 签署验收时，R06-RF-07-020 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 PWM/看门狗/低功耗唤醒时序 涉及低功耗或故障安全，R06-RF-07-020 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-07-020 交付前逐项勾选：
- [ ] 确认 PWM/看门狗/低功耗唤醒时序 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-020 已归档。
- [ ] 核对 R06-RF-07-020 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 read_reset_cause 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-020 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-07-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-020）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 PWM/看门狗/低功耗唤醒时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从WDT_CFG_REG看PWM/看门狗/低功耗唤醒时序的看门狗参数与复位源表

在 通用 RTOS 硬件/板级与实时设计 上配置 PWM/看门狗/低功耗唤醒时序，R06-RF-07-020 先经 read_reset_cause 初始化，再读回 WDT_CFG_REG 确认时钟与优先级设置生效。状态机视角（R06-RF-07-020）：PWM/看门狗/低功耗唤醒时序 的 看门狗参数与复位源表 要覆盖创建、就绪、阻塞、恢复四类事件，WDT_RESET 只是可观测表象之一。

- 平台事实（R06-RF-07-020）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-07-020）：PWM/看门狗/低功耗唤醒时序 须同时核对 CURRENT_TP、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-07-020）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B。

- R06-RF-07-020 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-07-020 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-020） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×16 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-07-020 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：PWM/看门狗/低功耗唤醒时序跨平台对照与选型

若把 PWM/看门狗/低功耗唤醒时序 迁移到其他平台，R06-RF-07-020 要求复用同一组 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 用例，比较 CURRENT_TP 时序与 WDT_RESET 处理差异。在 R06-RF-07-020 的资源预算中，PWM/看门狗/低功耗唤醒时序 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-07-020 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、EXTI_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-020 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 回归 read_reset_cause 与 WDT_RESET。

- 兼容提醒（R06-RF-07-020）：核对 CURRENT_TP 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从WDT_CFG_REG到read_reset_cause：PWM/看门狗/低功耗唤醒时序配置

为避免把配置错误误判为硬件故障，R06-RF-07-020 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 CURRENT_TP 波形。面向 PWM/看门狗/低功耗唤醒时序 的 看门狗参数与复位源表，R06-RF-07-020 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-07-020）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-020 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按 R06-RF-07-020 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-020）。

- 主代码示例（R06-RF-07-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-07-020 | PWM/看门狗/低功耗唤醒时序 | 看门狗参数与复位源表 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WDT_RESET 记录到 PWR_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-020 reg=WDT_CFG_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-07-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-020 台架/跟踪检查：PWM/看门狗/低功耗唤醒时序 / 看门狗参数与复位源表
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；WDT_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-RF-07-020 batch=RF-07 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-07-020：低功耗 验证中 PWM/看门狗/低功耗唤醒时序 触发“WDT_RESET”；现场先量 3.3 V 与 CURRENT_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 EXTI_IRQ 与日志，读回 WDT_CFG_REG 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz。

## 交叉链接（R06-RF-07-020）

> 以下链接把 R06-RF-07-020 中的 PWM/看门狗/低功耗唤醒时序 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核共享内存与内存屏障：总线锁与共享外设隔离（量产）](/docs/hardware/r06-hw04-multicore-ipc/019-concurrency-11-14-bus-lock-isolation)（硬件开发 · HW-04）
- [深化：Python 调度仿真：堆/内存池与静态分配（优先级）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-002)（软件编程 · SW-09）
- [栈溢出与 HardFault 路线：中英术语与文档阅读（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/039-rtos-kernel-02-19-bilingual-datasheet-terms)（课程路线 · CR-09）
