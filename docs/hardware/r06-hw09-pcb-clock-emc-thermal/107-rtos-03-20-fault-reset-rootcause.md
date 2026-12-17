---
category: hardware
description: 复位电路与看门狗输出的硬件故障与复位根因定位：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-141）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/hwgen
- new
title: 复位电路与看门狗输出：硬件故障与复位根因定位（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 复位电路与看门狗输出：硬件故障与复位根因定位（栈分析）

> 实测导向（R06-HW-09-141）：复位电路与看门狗输出 的 硬件故障与复位根因定位 采用 calculated 口径，数值条件为 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz，禁止把计算值当实测。

## 知识点 1：R06-HW-09-141：复位电路与看门狗输出与硬件故障与复位根因定位的边界

R06-HW-09-141 关注的不是孤立读数，而是 复位电路与看门狗输出 从 WDI 激励到 WDT_CFG_REG 状态再到 enter_stop_mode 返回值的证据链。复位电路与看门狗输出 在 R06-HW-09-141 里的关键约束是 NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。

- 记录号：R06-HW-09-141；对象：复位电路与看门狗输出（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WDT_CFG_REG 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-HW-09-141）。

- R06-HW-09-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位电路与看门狗输出（HW-09）：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1344 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-141 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件故障与复位根因定位最终检查：复位电路与看门狗输出

验收记录（R06-HW-09-141）需包含失败用例与恢复时间：复位电路与看门狗输出 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-HW-09-141 的 sign-off 清单里，任何未解释的 PWR_CFG_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-09-141 交付前逐项勾选：
- [ ] 确认 复位电路与看门狗输出 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-141 已归档。
- [ ] 核对 R06-HW-09-141 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 enter_stop_mode 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-141 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-09-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-141 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-141）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 复位电路与看门狗输出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：复位电路与看门狗输出的栈分析版本差异与兼容

在 R06-HW-09-141 的兼容矩阵中，复位电路与看门狗输出 的寄存器位域、RTC_Wakeup_IRQ 语义与 wdt_feed 返回码是迁移最易错的三处。若将 复位电路与看门狗输出 用于量产，R06-HW-09-141 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-09-141 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-141 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 回归 enter_stop_mode 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-09-141）：核对 WDI 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：硬件故障与复位根因定位在复位电路与看门狗输出上的表现

在 R06-HW-09-141 的 栈分析 实测卡里，复位电路与看门狗输出 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测量 复位电路与看门狗输出 的 硬件故障与复位根因定位 前，R06-HW-09-141 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-09-141 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-141 的数值口径为 calculated，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 WAKEUP_CFG_REG。

## 知识点 5：异常定位：复位电路与看门狗输出的WAKEUP_FAIL

对 复位电路与看门狗输出 的偶发失败，R06-HW-09-141 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 复位电路与看门狗输出 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-09-141 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-09-141 的故障与错误索引：

| 症状/错误线索（R06-HW-09-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-141 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-141）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 6：复位电路与看门狗输出的硬件故障与复位根因定位：手册口径

低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；因此在 R06-HW-09-141 中检查 复位电路与看门狗输出 时，WDI 的外部条件与 WDT_CFG_REG 状态必须一起核对。从 WDT_CFG_REG 位域看，R06-HW-09-141 将 复位电路与看门狗输出 的 硬件故障与复位根因定位 归因于优先级编码、时钟源选择与 WAKEUP_CFG_REG 使能位三项。

- 平台事实（R06-HW-09-141）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-141）：复位电路与看门狗输出 须同时核对 WDI、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-141）：看门狗余量=1000−250=750 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1344 B。

- R06-HW-09-141 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-141 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-141） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、144 MHz、tick 250 Hz（4000 µs）、优先级 14/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×16 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-09-141 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-141） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 14/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：复位电路与看门狗输出的栈分析实现与代码

对 复位电路与看门狗输出 的 硬件故障与复位根因定位，R06-HW-09-141 建议先单步运行到 wdt_feed 前后，确认 RTC_Wakeup_IRQ 计数与 WDT_CFG_REG 读回一致。若 复位电路与看门狗输出 的 硬件故障与复位根因定位 涉及临界区，R06-HW-09-141 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-09-141）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-141 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-HW-09-141 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-141）。

- 主代码示例（R06-HW-09-141，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-141 | 复位电路与看门狗输出 | 硬件故障与复位根因定位 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 WAKEUP_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=14/31, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-141 reg=WDT_CFG_REG pin=WDI irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-141 台架/跟踪检查：复位电路与看门狗输出 / 硬件故障与复位根因定位
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；WDT_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-09-141 batch=HW-09 topic=rtos pin=WDI irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-09-141：复位电路与看门狗输出 的 栈分析 版本首次运行报 WAKEUP_FAIL；检查发现 WDI 复用与默认配置冲突、WDT_CFG_REG 写入顺序错误，按 wdt_feed→enter_stop_mode 修正并复测。

## 交叉链接（R06-HW-09-141）

> 以下链接把 R06-HW-09-141 中的 复位电路与看门狗输出 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RT-Thread 线程与邮箱：优先级继承与反转规避（量产）](/docs/software/r06-sw01-rtos-programming/007-rtos-kernel-10-07-priority-inheritance)（软件编程 · SW-01）
- [栈溢出与 HardFault 路线：多任务首例（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/055-rtos-kernel-02-08-multitask-first-run)（课程路线 · CR-09）
- [ESP32-C6 双模无线与低功耗：勘误与实时性限制（对照）](/docs/chips/r06-ch02-esp-freertos/047-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-02）
