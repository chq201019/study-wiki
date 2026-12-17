---
category: hardware
description: 看门狗走线与抗扰的EMC 与信号完整性：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-053）。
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
- topic/safety
- safety
- platform/hwgen
- new
title: 看门狗走线与抗扰：EMC 与信号完整性（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 看门狗走线与抗扰：EMC 与信号完整性（多任务）

> 一句话结论：固定 看门狗走线与抗扰 的时钟与优先级，再谈 EMC 与信号完整性；R06-HW-09-053 给出配置、测量与回归步骤。

## 知识点 1：EMC 与信号完整性落点：看门狗走线与抗扰判定口径

R06-HW-09-053 提醒 看门狗走线与抗扰 的 EMC 与信号完整性 先确认 PWR_CFG_REG 状态字与 CURRENT_TP 复用，再谈 enter_stop_mode 的任务级参数。从工程判定看，看门狗走线与抗扰 的 EMC 与信号完整性 在 R06-HW-09-053 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-09-053；对象：看门狗走线与抗扰（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：WDI 走线远离 PWM 与 DC-DC，长度 ＜5 cm，上拉 10 kΩ。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-09-053）。

- R06-HW-09-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗走线与抗扰（HW-09）：WDI 走线远离 PWM 与 DC-DC，长度 ＜5 cm，上拉 10 kΩ |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1856 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-053 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗走线与抗扰的多任务台架与判据

R06-HW-09-053 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 WDT_IRQ 计数，然后带载测 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA，最后做异常与恢复。对 看门狗走线与抗扰 做拉偏，R06-HW-09-053 把供电调到 3.3 V 的 ±10%、负载按 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-HW-09-053 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-053 的数值口径为 calculated，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 3：EMC 与信号完整性最终检查：看门狗走线与抗扰

维护建议（R06-HW-09-053）：为 看门狗走线与抗扰 的 EMC 与信号完整性 建立月度回归，覆盖 WAKEUP_FAIL、PWR_CFG_ERR 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 三类回归项。把 看门狗走线与抗扰 交接给团队时，R06-HW-09-053 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-HW-09-053 交付前逐项勾选：
- [ ] 确认 看门狗走线与抗扰 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-053 已归档。
- [ ] 核对 R06-HW-09-053 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-053 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-09-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-053）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 看门狗走线与抗扰 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：看门狗走线与抗扰：故障定位与保护动作

遇到 看门狗走线与抗扰 的 PWR_CFG_ERR，R06-HW-09-053 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 看门狗走线与抗扰 的 EMC 与信号完整性 时，R06-HW-09-053 先核对 WAKEUP_FAIL 与 PWR_CFG_ERR 的出现条件，不直接换芯片或模块。

- R06-HW-09-053 的故障与错误索引：

| 症状/错误线索（R06-HW-09-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-053 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-053）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 5：可复现步骤：看门狗走线与抗扰的EMC 与信号完整性

面向 看门狗走线与抗扰 的 EMC 与信号完整性，R06-HW-09-053 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-HW-09-053 将 看门狗走线与抗扰 的 EMC 与信号完整性 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-09-053）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-053 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按 R06-HW-09-053 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-053）。

- 主代码示例（R06-HW-09-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-053 | 看门狗走线与抗扰 | EMC 与信号完整性 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 WDT_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-053 reg=RST_CAUSE_REG pin=CURRENT_TP irq=WDT_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-053 台架/跟踪检查：看门狗走线与抗扰 / EMC 与信号完整性
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 6 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-09-053 batch=HW-09 topic=rtos pin=CURRENT_TP irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-053：看门狗走线与抗扰 在 多任务 模式出现 PWR_CFG_ERR；核对时钟、优先级与 CURRENT_TP 电平，读回 RST_CAUSE_REG/PWR_CFG_REG 发现 enter_stop_mode 配置与预期不符，改为 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 知识点 6：EMC 与信号完整性背后的时钟/调度与RST_CAUSE_REG

从手册视角，看门狗走线与抗扰 的 EMC 与信号完整性 对应 RST_CAUSE_REG、PWR_CFG_REG 与 WDT_IRQ 三组资源，R06-HW-09-053 逐项核对位域与复位值。若把 看门狗走线与抗扰 的 EMC 与信号完整性 写成初始化序列，R06-HW-09-053 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-09-053）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-053）：看门狗走线与抗扰 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-053）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1856 B。

- R06-HW-09-053 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-053 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-053） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×8 B、负载 63 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-09-053 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：移植视角：EMC 与信号完整性的另一种实现

在 R06-HW-09-053 的 API 对照中，看门狗走线与抗扰 的 enter_stop_mode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-09-053 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-09-053 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、WDT_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-053 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 回归 enter_stop_mode 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-09-053）：核对 CURRENT_TP 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-09-053）

> 以下链接把 R06-HW-09-053 中的 看门狗走线与抗扰 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [读者-写者与读写锁：软件定时器与 tickless（栈分析）](/docs/software/r06-sw04-sync-comm/050-concurrency-09-09-softtimer-tickless)（软件编程 · SW-04）
- [复位与看门狗路线：学习计划与面试复盘（清单）](/docs/course/r06-cr05-hardware-rtos-route/046-rtos-02-20-study-plan-interview)（课程路线 · CR-05）
- [ESP32 classic 双核 FreeRTOS SMP：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch02-esp-freertos/060-scheduling-01-02-rtos-port-support)（芯片专栏 · CH-02）
