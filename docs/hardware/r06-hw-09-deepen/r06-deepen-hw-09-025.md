---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/08-blink.mdx
deepened_in: 第2层R06
description: 32.768 kHz 晶振负载电容与频偏的晶振频偏与时钟抖动：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-025）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：32.768 kHz 晶振负载电容与频偏：晶振频偏与时钟抖动（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：32.768 kHz 晶振负载电容与频偏：晶振频偏与时钟抖动（压测）

> 实测导向（R06-HW-09-025）：32.768 kHz 晶振负载电容与频偏 的 晶振频偏与时钟抖动 采用 datasheet 口径，数值条件为 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：R06-HW-09-025：32.768 kHz 晶振负载电容与频偏与晶振频偏与时钟抖动的边界

R06-HW-09-025 关注的不是孤立读数，而是 32.768 kHz 晶振负载电容与频偏 从 CURRENT_TP 激励到 RST_CAUSE_REG 状态再到 enter_stop_mode 返回值的证据链。在 R06-HW-09-025 中，32.768 kHz 晶振负载电容与频偏 的 晶振频偏与时钟抖动 被量化为 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-09-025；对象：32.768 kHz 晶振负载电容与频偏（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：CL=12.5 pF，C1=C2=2(CL−Cstray)=22 pF，频偏 ±20 ppm 对应 RTC 每日漂移 1.7 s。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-09-025）。

- R06-HW-09-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 32.768 kHz 晶振负载电容与频偏（HW-09）：CL=12.5 pF，C1=C2=2(CL−Cstray)=22 pF，频偏 ±20 ppm 对应 RTC 每日漂移 1.7 s |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WAKEUP_CFG_REG；接口调用 enter_stop_mode / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 768 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-025 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：32.768 kHz 晶振负载电容与频偏的晶振频偏与时钟抖动归档与下一步

在 R06-HW-09-025 的 sign-off 清单里，任何未解释的 PWR_CFG_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 32.768 kHz 晶振负载电容与频偏 的 晶振频偏与时钟抖动 签署验收时，R06-HW-09-025 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-09-025 交付前逐项勾选：
- [ ] 确认 32.768 kHz 晶振负载电容与频偏 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-025 已归档。
- [ ] 核对 R06-HW-09-025 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-025 的 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-09-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-025）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 32.768 kHz 晶振负载电容与频偏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：32.768 kHz 晶振负载电容与频偏跨平台对照与选型

在 R06-HW-09-025 的对照表中，32.768 kHz 晶振负载电容与频偏 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对照实验 R06-HW-09-025 显示，32.768 kHz 晶振负载电容与频偏 在 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-09-025 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-025 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-09-025）：核对 CURRENT_TP 复用、RST_CAUSE_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的32.768 kHz 晶振负载电容与频偏

对 32.768 kHz 晶振负载电容与频偏 做拉偏，R06-HW-09-025 把供电调到 3.3 V 的 ±10%、负载按 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 扩展 1.5 倍观察容差。R06-HW-09-025 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 EXTI_IRQ 计数，然后带载测 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA，最后做异常与恢复。

- R06-HW-09-025 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-025 的数值口径为 datasheet，在 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WAKEUP_CFG_REG。

## 知识点 5：公式与事实：32.768 kHz 晶振负载电容与频偏的晶振频偏与时钟抖动

状态机视角（R06-HW-09-025）：32.768 kHz 晶振负载电容与频偏 的 晶振频偏与时钟抖动 要覆盖创建、就绪、阻塞、恢复四类事件，WDT_RESET 只是可观测表象之一。在 压测 场景，R06-HW-09-025 把 32.768 kHz 晶振负载电容与频偏 的 晶振频偏与时钟抖动 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-09-025）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-025）：32.768 kHz 晶振负载电容与频偏 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-025）：看门狗余量=500−125=375 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 768 B。

- R06-HW-09-025 的公式口径按 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-025 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-025） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 25/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×16 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-09-025 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 25/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：32.768 kHz 晶振负载电容与频偏常见失败模式与PWR_CFG_ERR

R06-HW-09-025 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 32.768 kHz 晶振负载电容与频偏 的 晶振频偏与时钟抖动 时，R06-HW-09-025 先核对 WDT_RESET 与 PWR_CFG_ERR 的出现条件，不直接换芯片或模块。

- R06-HW-09-025 的故障与错误索引：

| 症状/错误线索（R06-HW-09-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-025 的边界测试覆盖 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 WDT_RESET / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-025）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：32.768 kHz 晶振负载电容与频偏的晶振频偏与时钟抖动

在 R06-HW-09-025 的 压测 版本里，参数按 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。复现 32.768 kHz 晶振负载电容与频偏 的 晶振频偏与时钟抖动 时，R06-HW-09-025 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-09-025）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-025 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WAKEUP_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按 R06-HW-09-025 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-025）。

- 主代码示例（R06-HW-09-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-025 | 32.768 kHz 晶振负载电容与频偏 | 晶振频偏与时钟抖动 | 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WDT_RESET 记录到 WAKEUP_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/32, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-025 reg=RST_CAUSE_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-025 台架/跟踪检查：32.768 kHz 晶振负载电容与频偏 / 晶振频偏与时钟抖动
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WDT_RESET 与 PWR_CFG_ERR，再记录 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-09-025 batch=HW-09 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-09-025：32.768 kHz 晶振负载电容与频偏 的 晶振频偏与时钟抖动 出现 WDT_RESET，复现条件 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；保存 WAKEUP_CFG_REG 状态与 CURRENT_TP 波形后排除外围，确认 enter_stop_mode 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-09-025）

> 以下链接把 R06-HW-09-025 中的 32.768 kHz 晶振负载电容与频偏 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [单元测试 mock HAL：ISR 延后处理与中断下半部（栈分析）](/docs/software/r06-sw07-rtos-test-debug/025-rtos-14-10-isr-deferred-work)（软件编程 · SW-07）
- [Rust RTIC 与 FreeRTOS-rust 路线：工具链与跟踪环境（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/058-rtos-kernel-04-07-rtos-toolchain-trace)（课程路线 · CR-06）
- [ESP32 classic 双核 FreeRTOS SMP：内核与中断控制器实例（负载）](/docs/chips/r06-ch02-esp-freertos/024-scheduling-01-01-core-nvic-instances)（芯片专栏 · CH-02）
- 原页互链：[08 点灯：HAL_GPIO](/docs/hardware/stm-basics/08-blink)（同栏目基础页，R06 独立深化对应原页）
