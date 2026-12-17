---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stepper/02-motion-stall.mdx
deepened_in: 第2层R06
description: 地回流与 ADC 采样的电机/PWM 同步触发与中断：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-018）。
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
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：地回流与 ADC 采样：电机/PWM 同步触发与中断
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：地回流与 ADC 采样：电机/PWM 同步触发与中断

> 一句话结论：固定 地回流与 ADC 采样 的时钟与优先级，再谈 电机/PWM 同步触发与中断；R06-HW-09-018 给出配置、测量与回归步骤。

## 知识点 1：地回流与 ADC 采样：基础场景下的电机/PWM 同步触发与中断结论

地回流与 ADC 采样 在 R06-HW-09-018 里的关键约束是 ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚；该约束决定了 电机/PWM 同步触发与中断 的可行边界与测量方法。R06-HW-09-018 关注的不是孤立读数，而是 地回流与 ADC 采样 从 WDI 激励到 PWR_CFG_REG 状态再到 wdt_feed 返回值的证据链。

- 记录号：R06-HW-09-018；对象：地回流与 ADC 采样（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、PWR_CFG_REG 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-HW-09-018）。

- R06-HW-09-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 地回流与 ADC 采样（HW-09）：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-018 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：电机/PWM 同步触发与中断最终检查：地回流与 ADC 采样

维护窗口内复核 地回流与 ADC 采样 的 电机/PWM 同步触发与中断，R06-HW-09-018 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-HW-09-018 在文档中写明 PWR_CFG_REG 的敏感位、WDI 的复用冲突与 WAKEUP_FAIL 的恢复步骤。

- R06-HW-09-018 交付前逐项勾选：
- [ ] 确认 地回流与 ADC 采样 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-018 已归档。
- [ ] 核对 R06-HW-09-018 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-018 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 63% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-09-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-018）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 地回流与 ADC 采样 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的地回流与 ADC 采样

在 R06-HW-09-018 中，地回流与 ADC 采样 的 电机/PWM 同步触发与中断 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz。对 地回流与 ADC 采样 的 电机/PWM 同步触发与中断 做稳定性测试，R06-HW-09-018 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-09-018 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-018 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 RST_CAUSE_REG。

## 知识点 4：地回流与 ADC 采样故障树与电机/PWM 同步触发与中断错误码

遇到 地回流与 ADC 采样 的 WDT_RESET，R06-HW-09-018 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 地回流与 ADC 采样 的 电机/PWM 同步触发与中断 触发 HardFault，R06-HW-09-018 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-09-018 的故障与错误索引：

| 症状/错误线索（R06-HW-09-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-018 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-018）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：从PWR_CFG_REG到wdt_feed：地回流与 ADC 采样配置

复现步骤里 R06-HW-09-018 固定使用 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。面向 地回流与 ADC 采样 的 电机/PWM 同步触发与中断，R06-HW-09-018 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-09-018）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-018 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 wakeup_source_enable 输出，按 R06-HW-09-018 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-018）。

- 主代码示例（R06-HW-09-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-018 | 地回流与 ADC 采样 | 电机/PWM 同步触发与中断 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-018 reg=PWR_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-018 台架/跟踪检查：地回流与 ADC 采样 / 电机/PWM 同步触发与中断
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；PWR_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 4 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-09-018 batch=HW-09 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-018：基础 验证中 地回流与 ADC 采样 触发“WAKEUP_FAIL”；现场先量 5.0 V 与 WDI，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 WDT_IRQ 与日志，读回 PWR_CFG_REG 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz。

## 知识点 6：地回流与 ADC 采样的电机/PWM 同步触发与中断：手册口径

从手册视角，地回流与 ADC 采样 的 电机/PWM 同步触发与中断 对应 PWR_CFG_REG、RST_CAUSE_REG 与 WDT_IRQ 三组资源，R06-HW-09-018 逐项核对位域与复位值。从误差预算看，R06-HW-09-018 将 地回流与 ADC 采样 的 电机/PWM 同步触发与中断 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-09-018）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-018）：地回流与 ADC 采样 须同时核对 WDI、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-09-018）：看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B。

- R06-HW-09-018 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-018 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-018） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 16/31、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×4 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-09-018 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 16/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：地回流与 ADC 采样与相邻方案对照

从维护角度，R06-HW-09-018 建议把 地回流与 ADC 采样 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-09-018 的资源预算中，地回流与 ADC 采样 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-09-018 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、WDT_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-018 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-09-018）：核对 WDI 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-09-018）

> 以下链接把 R06-HW-09-018 中的 地回流与 ADC 采样 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 协作与中断优先级：优先级与抢占配置（双核）](/docs/software/r06-sw02-rust-concurrency-rtos/120-scheduling-10-02-priority-preempt-cfg)（软件编程 · SW-02）
- [优先级反转排障路线：优先级反转复现（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/048-scheduling-01-10-prio-inversion-lab)（课程路线 · CR-09）
- [16 FreeRTOS 同步机制](/docs/chips/stm32/freertos-sync)（芯片专栏 · CH-02）
- 原页互链：[运动与失步：加减速、共振与无感归零](/docs/hardware/stepper/02-motion-stall)（同栏目基础页，R06 独立深化对应原页）
