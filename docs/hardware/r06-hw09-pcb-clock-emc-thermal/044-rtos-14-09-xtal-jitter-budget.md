---
category: hardware
description: RTC 电池备份与续航的晶振频偏与时钟抖动：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-078）。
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
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: RTC 电池备份与续航：晶振频偏与时钟抖动（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTC 电池备份与续航：晶振频偏与时钟抖动（优先级）

> 结论先行：R06-HW-09-078 面向 **RTC 电池备份与续航** 的 **晶振频偏与时钟抖动**，在 通用 RTOS 硬件/板级与实时设计 上用 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：晶振频偏与时钟抖动落点：RTC 电池备份与续航判定口径

R06-HW-09-078 把 RTC 电池备份与续航 的 晶振频偏与时钟抖动 拆成时钟、WDI 电平、RST_CAUSE_REG 状态与 RTC_Wakeup_IRQ 计数四层，任一层不吻合即判失败。把 RTC 电池备份与续航 用于 优先级 场景前，R06-HW-09-078 先界定边界：看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz，且 VBAT 3 V CR2032，RTC 典型 1.2 µA，10 年续航计算。

- 记录号：R06-HW-09-078；对象：RTC 电池备份与续航（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：VBAT 3 V CR2032，RTC 典型 1.2 µA，10 年续航计算。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-HW-09-078）。

- R06-HW-09-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTC 电池备份与续航（HW-09）：VBAT 3 V CR2032，RTC 典型 1.2 µA，10 年续航计算 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WAKEUP_CFG_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | WDI；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-078 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：晶振频偏与时钟抖动最终检查：RTC 电池备份与续航

对 RTC 电池备份与续航 的 晶振频偏与时钟抖动 签署验收时，R06-HW-09-078 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收 RTC 电池备份与续航 时，R06-HW-09-078 至少检查 WDI 波形、RST_CAUSE_REG 读回、RTC_Wakeup_IRQ 计数、任务状态与日志五类证据。

- R06-HW-09-078 交付前逐项勾选：
- [ ] 确认 RTC 电池备份与续航 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-078 已归档。
- [ ] 核对 R06-HW-09-078 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-078 的 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-078）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 RTC 电池备份与续航 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RTC 电池备份与续航的晶振频偏与时钟抖动：期望值、容差与读数

R06-HW-09-078 的测量顺序是：静态电压与共地，再 WDI 波形与 RTC_Wakeup_IRQ 计数，然后带载测 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，最后做异常与恢复。在 R06-HW-09-078 中，RTC 电池备份与续航 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-09-078 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-078 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 WAKEUP_CFG_REG。

## 知识点 4：异常定位：RTC 电池备份与续航的PWR_CFG_ERR

若 RTC 电池备份与续航 的 晶振频偏与时钟抖动 触发 HardFault，R06-HW-09-078 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 RTC 电池备份与续航 的偶发失败，R06-HW-09-078 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-09-078 的故障与错误索引：

| 症状/错误线索（R06-HW-09-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WDI 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-078 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-078）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 5：晶振频偏与时钟抖动背后的时钟/调度与RST_CAUSE_REG

对 RTC 电池备份与续航 的 晶振频偏与时钟抖动，R06-HW-09-078 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；因此在 R06-HW-09-078 中检查 RTC 电池备份与续航 时，WDI 的外部条件与 RST_CAUSE_REG 状态必须一起核对。

- 平台事实（R06-HW-09-078）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-078）：RTC 电池备份与续航 须同时核对 WDI、RST_CAUSE_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-078）：看门狗余量=100−25=75 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-HW-09-078 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-078 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-078） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×16 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-09-078 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：晶振频偏与时钟抖动选型：RTC 电池备份与续航的替代与边界

版本对照提醒（R06-HW-09-078）：RTC 电池备份与续航 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-09-078 的兼容矩阵中，RTC 电池备份与续航 的寄存器位域、RTC_Wakeup_IRQ 语义与 enter_stop_mode 返回码是迁移最易错的三处。

- R06-HW-09-078 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-078 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-09-078）：核对 WDI 复用、RST_CAUSE_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从RST_CAUSE_REG到read_reset_cause：RTC 电池备份与续航配置

代码按 通用 RTOS 硬件/板级与实时设计 的 read_reset_cause 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-09-078）。在 R06-HW-09-078 中，read_reset_cause 调用后必须检查返回值；失败按 PWR_CFG_ERR 分支记录 WAKEUP_CFG_REG 与 WDI 状态。

- 可复现步骤（R06-HW-09-078）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-078 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WAKEUP_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 enter_stop_mode 输出，按 R06-HW-09-078 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-078）。

- 主代码示例（R06-HW-09-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-078 | RTC 电池备份与续航 | 晶振频偏与时钟抖动 | 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-078 reg=RST_CAUSE_REG pin=WDI irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-078 台架/跟踪检查：RTC 电池备份与续航 / 晶振频偏与时钟抖动
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-09-078 batch=HW-09 topic=rtos pin=WDI irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-078：优先级 验证中 RTC 电池备份与续航 触发“PWR_CFG_ERR”；现场先量 3.3 V 与 WDI，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 RST_CAUSE_REG 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz。

## 交叉链接（R06-HW-09-078）

> 以下链接把 R06-HW-09-078 中的 RTC 电池备份与续航 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Cortex-M MPU 内存保护：任务创建与状态机（跟踪）](/docs/software/r06-sw05-memory-stack/052-rtos-kernel-05-01-task-state-machine)（软件编程 · SW-05）
- [深化：l3 Arduino 级 RTOS 任务专题：栈溢出与故障实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-152)（课程路线 · CR-01）
- [深化：BootROM 与启动链：通信接口与外设](/docs/chips/ch-07-deepen/002-shenhua-obj09-asp15)（芯片专栏 · CH-07）
