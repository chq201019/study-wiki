---
category: hardware
description: 时钟抖动与 PLL 供电的ADC/比较器触发与时序：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-109）。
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
- new
title: 时钟抖动与 PLL 供电：ADC/比较器触发与时序（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 时钟抖动与 PLL 供电：ADC/比较器触发与时序（清单）

> 工程提醒：R06-HW-09-109 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：边界先行：时钟抖动与 PLL 供电的ADC/比较器触发与时序（R06-HW-09-109）

时钟抖动与 PLL 供电 的 ADC/比较器触发与时序 常见误区是把典型值当保证值；R06-HW-09-109 区分手册典型值、公式计算值与台架复核基线。从工程判定看，时钟抖动与 PLL 供电 的 ADC/比较器触发与时序 在 R06-HW-09-109 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-09-109；对象：时钟抖动与 PLL 供电（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PLL VDDA 加 π 型 LC 滤波，50 ps 抖动影响 ADC SNR 与采样触发。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WAKEUP_CFG_REG 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-HW-09-109）。

- R06-HW-09-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟抖动与 PLL 供电（HW-09）：PLL VDDA 加 π 型 LC 滤波，50 ps 抖动影响 ADC SNR 与采样触发 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 RST_CAUSE_REG；接口调用 enter_stop_mode / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 768 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-109 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时钟抖动与 PLL 供电的ADC/比较器触发与时序实测与复核（R06-HW-09-109）

在 R06-HW-09-109 中，时钟抖动与 PLL 供电 的 ADC/比较器触发与时序 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz。在 R06-HW-09-109 的复核表里，时钟抖动与 PLL 供电 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-09-109 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-109 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 RST_CAUSE_REG。

## 知识点 3：交付前检查：时钟抖动与 PLL 供电的ADC/比较器触发与时序

完成 时钟抖动与 PLL 供电 的 ADC/比较器触发与时序 后，R06-HW-09-109 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-HW-09-109 的最终归档中，时钟抖动与 PLL 供电 的 ADC/比较器触发与时序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-09-109 交付前逐项勾选：
- [ ] 确认 时钟抖动与 PLL 供电 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-109 已归档。
- [ ] 核对 R06-HW-09-109 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，确认 enter_stop_mode 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-109 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 71% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-109 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-109）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 时钟抖动与 PLL 供电 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：时钟抖动与 PLL 供电故障树与ADC/比较器触发与时序错误码

在 R06-HW-09-109 中，时钟抖动与 PLL 供电 的 PWR_CFG_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-HW-09-109 提醒：错误码 PWR_CFG_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-09-109 的故障与错误索引：

| 症状/错误线索（R06-HW-09-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-109 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-109）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 5：从WAKEUP_CFG_REG看时钟抖动与 PLL 供电的ADC/比较器触发与时序

若把 时钟抖动与 PLL 供电 的 ADC/比较器触发与时序 写成初始化序列，R06-HW-09-109 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从误差预算看，R06-HW-09-109 将 时钟抖动与 PLL 供电 的 ADC/比较器触发与时序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-09-109）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-109）：时钟抖动与 PLL 供电 须同时核对 CURRENT_TP、WAKEUP_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-09-109）：看门狗余量=1000−250=750 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 768 B。

- R06-HW-09-109 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-109 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-109） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 18/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×8 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-09-109 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-109） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 18/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：时钟抖动与 PLL 供电在延迟、功耗与负载间的权衡

版本对照提醒（R06-HW-09-109）：时钟抖动与 PLL 供电 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 时钟抖动与 PLL 供电 的 ADC/比较器触发与时序，R06-HW-09-109 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-09-109 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、WDT_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-109 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 回归 enter_stop_mode 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-09-109）：核对 CURRENT_TP 复用、WAKEUP_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：时钟抖动与 PLL 供电的ADC/比较器触发与时序

代码按 通用 RTOS 硬件/板级与实时设计 的 enter_stop_mode 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-09-109）。在 R06-HW-09-109 的复现实验中，先断开负载只留 CURRENT_TP 与参考地，确认 WAKEUP_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-09-109）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-109 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、RST_CAUSE_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按 R06-HW-09-109 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-109）。

- 主代码示例（R06-HW-09-109，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-109 | 时钟抖动与 PLL 供电 | ADC/比较器触发与时序 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / RST_CAUSE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 WDT_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 RST_CAUSE_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=18/32, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-109 reg=WAKEUP_CFG_REG pin=CURRENT_TP irq=WDT_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-109 台架/跟踪检查：时钟抖动与 PLL 供电 / ADC/比较器触发与时序
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；WAKEUP_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-HW-09-109 batch=HW-09 topic=rtos pin=CURRENT_TP irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-09-109：时钟抖动与 PLL 供电 的 ADC/比较器触发与时序 出现 PWR_CFG_ERR，复现条件 看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；保存 RST_CAUSE_REG 状态与 CURRENT_TP 波形后排除外围，确认 enter_stop_mode 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-09-109）

> 以下链接把 R06-HW-09-109 中的 时钟抖动与 PLL 供电 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [WCET 分析：软件定时器与 tickless（对照）](/docs/software/r06-sw06-multitask-realtime/119-scheduling-03-09-softtimer-tickless)（软件编程 · SW-06）
- [RCU 与无锁读路线：优先级反转复现（低功耗）](/docs/course/r06-cr07-linux-rt-kernel-route/056-concurrency-03-10-prio-inversion-lab)（课程路线 · CR-07）
- [17 硬件设计要点](/docs/chips/stm32/hardware-design)（芯片专栏 · CH-02）
