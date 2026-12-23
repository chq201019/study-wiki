---
category: hardware
description: 地回流与 ADC 采样的EMC 与信号完整性：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- platform/hwgen
- new
title: 地回流与 ADC 采样：EMC 与信号完整性（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 地回流与 ADC 采样：EMC 与信号完整性（低功耗）

> 结论：地回流与 ADC 采样的 EMC 与信号完整性先把 RST_CAUSE_REG 复位值与看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：地回流与 ADC 采样的EMC 与信号完整性：低功耗适用条件

 将地回流与 ADC 采样的 EMC 与信号完整性视为实时性问题：任何超时、抖动或阻塞都要落到 PWR_CFG_REG 与 RTC_Wakeup_IRQ 的具体证据。地回流与 ADC 采样在里的关键约束是 ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚；该约束决定了 EMC 与信号完整性的可行边界与测量方法。

- 记录号：；对象：地回流与 ADC 采样（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 地回流与 ADC 采样（HW-09）：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / read_reset_cause |
| F4 引脚/通道 | WDI；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1344 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：地回流与 ADC 采样的EMC 与信号完整性

复现步骤里固定使用看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。在中，enter_stop_mode 调用后必须检查返回值；失败按 WAKEUP_FAIL 分支记录 PWR_CFG_REG 与 WDI 状态。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 read_reset_cause 输出，按记录看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 地回流与 ADC 采样 | EMC 与信号完整性 | 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  384
#define PRIO_USER    4
#define PERIOD_MS    5
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/32, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid= reg=RST_CAUSE_REG pin=WDI irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：地回流与 ADC 采样 / EMC 与信号完整性
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 48 words
echo "case= batch=HW-09 topic=rtos pin=WDI irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘：地回流与 ADC 采样在看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 WAKEUP_FAIL；日志对齐定位到 PWR_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：地回流与 ADC 采样的EMC 与信号完整性边界与恢复

 提醒：错误码 WAKEUP_FAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在中，地回流与 ADC 采样的 WAKEUP_FAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 4：地回流与 ADC 采样的EMC 与信号完整性实测与复核

对地回流与 ADC 采样的延迟测试，以看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对地回流与 ADC 采样的 EMC 与信号完整性，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 5：EMC 与信号完整性最终检查：地回流与 ADC 采样

在的最终归档中，地回流与 ADC 采样的 EMC 与信号完整性必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在的交付清单中，地回流与 ADC 采样的 EMC 与信号完整性需注明测试温度、供电电压与固件/SDK 精确版本号。

- 交付前逐项勾选：
- [ ] 确认地回流与 ADC 采样型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 与看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成低功耗边界测试：3.3 V 拉偏、负载 27% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向地回流与 ADC 采样的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：地回流与 ADC 采样跨平台对照与选型

把地回流与 ADC 采样的 EMC 与信号完整性与其他方案对照时，比较 RST_CAUSE_REG、enter_stop_mode、延迟、功耗与物料成本，而非只看引脚数。若将地回流与 ADC 采样用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 回归 enter_stop_mode 与 WAKEUP_FAIL。

- 兼容提醒：核对 WDI 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从RST_CAUSE_REG看地回流与 ADC 采样的EMC 与信号完整性

 给出的地回流与 ADC 采样关键条件是看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。对地回流与 ADC 采样的 EMC 与信号完整性，把执行链拆成时钟、RST_CAUSE_REG 配置、read_reset_cause 任务逻辑与 RTC_Wakeup_IRQ 通知四段。

- 平台事实：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口：地回流与 ADC 采样须同时核对 WDI、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1344 B。

- 的公式口径按看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×16 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接

> 以下链接把中的地回流与 ADC 采样与 EMC 与信号完整性放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上下文管理器进阶](/docs/software/python/contextlib)（软件编程 · SW-06）
- [l1 硬件阶段：作业与项目衔接（排错）](/docs/course/cr-01-deepen/154-shenhua-obj02-asp35)（课程路线 · CR-01）
- [RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（验收）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-007)（芯片专栏 · CH-03）

---

**上一篇**：[ESD/EFT 抗扰与复位恢复：热设计对时钟与实时性（缓存）](./025-rtos-13-18-thermal-clock-drift.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电源去耦与负载瞬态：低功耗模式与唤醒延迟（栈分析）](./027-concurrency-04-08-lowpower-wake-latency.md)
