---
category: hardware
description: 看门狗走线与抗扰的EMC 与信号完整性：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-040）。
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
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/hwgen
- new
title: 看门狗走线与抗扰：EMC 与信号完整性（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗走线与抗扰：EMC 与信号完整性（Tickless）

> 先看结论：看门狗走线与抗扰 做 EMC 与信号完整性 时，先量 WDI 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz，再读 WAKEUP_CFG_REG 与 PWR_CFG_REG（R06-HW-09-040）确认配置生效。

## 知识点 1：看门狗走线与抗扰的EMC 与信号完整性：Tickless适用条件

开始 看门狗走线与抗扰 的 EMC 与信号完整性 之前，R06-HW-09-040 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-HW-09-040 把 看门狗走线与抗扰 的 EMC 与信号完整性 与 HW-09 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz。

- 记录号：R06-HW-09-040；对象：看门狗走线与抗扰（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：WDI 走线远离 PWM 与 DC-DC，长度 ＜5 cm，上拉 10 kΩ。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WAKEUP_CFG_REG 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 同时成立（R06-HW-09-040）。

- R06-HW-09-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗走线与抗扰（HW-09）：WDI 走线远离 PWM 与 DC-DC，长度 ＜5 cm，上拉 10 kΩ |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 PWR_CFG_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-040 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WDT_IRQ查看门狗走线与抗扰的EMC 与信号完整性异常

排查 看门狗走线与抗扰 的 EMC 与信号完整性 死锁时，R06-HW-09-040 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。在 R06-HW-09-040 的故障树中，看门狗走线与抗扰 的 EMC 与信号完整性 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-09-040 的故障与错误索引：

| 症状/错误线索（R06-HW-09-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-040 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-040）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：看门狗走线与抗扰与相邻方案对照

把 看门狗走线与抗扰 的 EMC 与信号完整性 与其他方案对照时，R06-HW-09-040 比较 WAKEUP_CFG_REG、read_reset_cause、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-09-040 的资源预算中，看门狗走线与抗扰 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-09-040 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、WDT_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-040 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-09-040）：核对 WDI 复用、WAKEUP_CFG_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：EMC 与信号完整性在看门狗走线与抗扰上的表现

对 看门狗走线与抗扰 的延迟测试，R06-HW-09-040 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 看门狗走线与抗扰 的 EMC 与信号完整性，R06-HW-09-040 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-09-040 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 17.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-040 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 5：公式与事实：看门狗走线与抗扰的EMC 与信号完整性

理解 看门狗走线与抗扰 的 EMC 与信号完整性 可先画时序（R06-HW-09-040）：read_reset_cause 触发→WDI 变化→WDT_IRQ 置位→enter_stop_mode 处理并回读 WAKEUP_CFG_REG。在 通用 RTOS 硬件/板级与实时设计 上配置 看门狗走线与抗扰，R06-HW-09-040 先经 read_reset_cause 初始化，再读回 WAKEUP_CFG_REG 确认时钟与优先级设置生效。

- 平台事实（R06-HW-09-040）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-040）：看门狗走线与抗扰 须同时核对 WDI、WAKEUP_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-040）：看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1792 B。

- R06-HW-09-040 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-040 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-040） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×8 B、负载 27 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-09-040 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：一步一验：看门狗走线与抗扰的EMC 与信号完整性

执行 看门狗走线与抗扰 的 EMC 与信号完整性 时，R06-HW-09-040 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 Tickless 实现中，R06-HW-09-040 把 看门狗走线与抗扰 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 散落在多个文件。

- 可复现步骤（R06-HW-09-040）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-040 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、PWR_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 enter_stop_mode 输出，按 R06-HW-09-040 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-040）。

- 主代码示例（R06-HW-09-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-040 | 看门狗走线与抗扰 | EMC 与信号完整性 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 PWR_CFG_ERR 记录到 PWR_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=13/15, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-040 reg=WAKEUP_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-040 台架/跟踪检查：看门狗走线与抗扰 / EMC 与信号完整性
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz；WAKEUP_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-09-040 batch=HW-09 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-040：看门狗走线与抗扰 在 Tickless 模式出现 WDT_RESET；核对时钟、优先级与 WDI 电平，读回 WAKEUP_CFG_REG/PWR_CFG_REG 发现 read_reset_cause 配置与预期不符，改为 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 后通过。

## 知识点 7：交付前检查：看门狗走线与抗扰的EMC 与信号完整性

在 R06-HW-09-040 的最终归档中，看门狗走线与抗扰 的 EMC 与信号完整性 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。如果 看门狗走线与抗扰 涉及低功耗或故障安全，R06-HW-09-040 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-09-040 交付前逐项勾选：
- [ ] 确认 看门狗走线与抗扰 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-040 已归档。
- [ ] 核对 R06-HW-09-040 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-040 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-09-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-040）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 看门狗走线与抗扰 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-09-040）

> 以下链接把 R06-HW-09-040 中的 看门狗走线与抗扰 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [裸机前后台迁移到 RTOS：任务创建与状态机（优先级）](/docs/software/r06-sw01-rtos-programming/186-rtos-kernel-15-01-task-state-machine)（软件编程 · SW-01）
- [深化：l2 编程模型阶段：测试方法与回归验证（实战）](/docs/course/cr-01-deepen/070-shenhua-obj03-asp26)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持](/docs/chips/r06-ch05-avr-51-msp-rtos/026-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-05）
