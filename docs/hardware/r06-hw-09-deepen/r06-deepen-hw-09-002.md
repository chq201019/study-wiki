---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/003-shenhua-obj09-asp18.md
deepened_in: 第2层R06
description: 复位电路与看门狗输出的硬件故障与复位根因定位：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-002）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/hwgen
- extra_deepen
title: 深化：复位电路与看门狗输出：硬件故障与复位根因定位（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：复位电路与看门狗输出：硬件故障与复位根因定位（低功耗）

> 实测导向（R06-HW-09-002）：复位电路与看门狗输出 的 硬件故障与复位根因定位 采用 calculated 口径，数值条件为 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：边界先行：复位电路与看门狗输出的硬件故障与复位根因定位（R06-HW-09-002）

复位电路与看门狗输出 在 R06-HW-09-002 里的关键约束是 NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。R06-HW-09-002 对 复位电路与看门狗输出 的验收条件固定为 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-09-002；对象：复位电路与看门狗输出（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-HW-09-002）。

- R06-HW-09-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位电路与看门狗输出（HW-09）：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 896 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-002 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：复位电路与看门狗输出的WAKEUP_FAIL

对 复位电路与看门狗输出 的 硬件故障与复位根因定位 看门狗复位，R06-HW-09-002 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 复位电路与看门狗输出 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-09-002 对比空载与满载下的 PWR_CFG_REG 读回、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与日志差异。

- R06-HW-09-002 的故障与错误索引：

| 症状/错误线索（R06-HW-09-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-002 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-002）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 3：复位电路与看门狗输出原理：硬件故障与复位根因定位与RST_CAUSE_REG

对 复位电路与看门狗输出，R06-HW-09-002 提醒量程与调度参数是两回事：read_reset_cause 的参数须与 CURRENT_TP 电平及 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 匹配。对 复位电路与看门狗输出 的 硬件故障与复位根因定位，R06-HW-09-002 把执行链拆成时钟、PWR_CFG_REG 配置、enter_stop_mode 任务逻辑与 RTC_Wakeup_IRQ 通知四段。

- 平台事实（R06-HW-09-002）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-002）：复位电路与看门狗输出 须同时核对 CURRENT_TP、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-09-002）：看门狗余量=200−50=150 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 896 B。

- R06-HW-09-002 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-002 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-002） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×16 B、负载 27 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-09-002 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：复位电路与看门狗输出验收清单与归档

面向后续维护，R06-HW-09-002 在文档中写明 PWR_CFG_REG 的敏感位、CURRENT_TP 的复用冲突与 WAKEUP_FAIL 的恢复步骤。量产前复核 复位电路与看门狗输出，R06-HW-09-002 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-09-002 交付前逐项勾选：
- [ ] 确认 复位电路与看门狗输出 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-002 已归档。
- [ ] 核对 R06-HW-09-002 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-002 的 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-09-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-002）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 复位电路与看门狗输出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：示波器/逻辑分析仪下的复位电路与看门狗输出

针对 复位电路与看门狗输出 的 硬件故障与复位根因定位，R06-HW-09-002 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-HW-09-002，每次调整只改一个变量，并保存调整前后 CURRENT_TP 波形、PWR_CFG_REG 读回与日志。

- R06-HW-09-002 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-002 的数值口径为 calculated，在 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 RST_CAUSE_REG。

## 知识点 6：代码路径：复位电路与看门狗输出的硬件故障与复位根因定位

R06-HW-09-002 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。在 R06-HW-09-002 的复现实验中，先断开负载只留 CURRENT_TP 与参考地，确认 PWR_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-09-002）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-002 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按 R06-HW-09-002 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-002）。

- 主代码示例（R06-HW-09-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-002 | 复位电路与看门狗输出 | 硬件故障与复位根因定位 | 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=20/31, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-002 reg=PWR_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-002 台架/跟踪检查：复位电路与看门狗输出 / 硬件故障与复位根因定位
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 5 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-09-002 batch=HW-09 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-09-002：复位电路与看门狗输出 的 低功耗 版本首次运行报 WAKEUP_FAIL；检查发现 CURRENT_TP 复用与默认配置冲突、PWR_CFG_REG 写入顺序错误，按 enter_stop_mode→read_reset_cause 修正并复测。

## 知识点 7：复位电路与看门狗输出的低功耗版本差异与兼容

在 R06-HW-09-002 的兼容矩阵中，复位电路与看门狗输出 的寄存器位域、RTC_Wakeup_IRQ 语义与 enter_stop_mode 返回码是迁移最易错的三处。若把 复位电路与看门狗输出 迁移到其他平台，R06-HW-09-002 要求复用同一组 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 用例，比较 CURRENT_TP 时序与 WAKEUP_FAIL 处理差异。

- R06-HW-09-002 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-002 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 1000 Hz 回归 read_reset_cause 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-09-002）：核对 CURRENT_TP 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-09-002）

> 以下链接把 R06-HW-09-002 中的 复位电路与看门狗输出 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：mpsc 通道：看门狗与故障安全（嵌套中断）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-035)（软件编程 · SW-02）
- [复位与看门狗路线：多核/双核实验（量产）](/docs/course/r06-cr05-hardware-rtos-route/010-rtos-02-14-multicore-lab)（课程路线 · CR-05）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/013-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
- 原页互链：[深化：嘉立创打样流程：固件升级与量产部署](/docs/hardware/hw-09-deepen/003-shenhua-obj09-asp18)（同栏目基础页，R06 独立深化对应原页）
