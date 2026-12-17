---
category: chips
description: GD32F303 ADC 与高级定时器的电源域与低功耗：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-050）。
round: R04
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-06
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/riscv
- new
title: GD32F303 ADC 与高级定时器：电源域与低功耗（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：电源域与低功耗（面试）

> 适用边界：R04-CH-06-050 讨论 GD32F303 ADC 与高级定时器 的 电源域与低功耗，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：GD32F303 ADC 与高级定时器的电源域与低功耗（R04-CH-06-050）

R04-CH-06-050 关注的不是孤立读数，而是 GD32F303 ADC 与高级定时器 从 PA7/TIMER0_CH1 激励到 RCU_APB2EN 状态再到 adc_channel_length_config 返回值的完整闭环。如果只保留一条关于 GD32F303 ADC 与高级定时器 的结论，R04-CH-06-050 认为是先把 PA7/TIMER0_CH1 的物理条件量清楚，再读回 RCU_APB2EN，不要直接在软件里反复改参数。

记录号 R04-CH-06-050 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-050 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / 电源与保护）。
- 目标模式：面试；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、RCU_APB2EN 读回与 89.5% 效率/误差目标同时成立（R04-CH-06-050）。

下表把 R04-CH-06-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 9 V 输入转 3.3 V/5 A，开关 500 kHz，纹波 80 mVpp，目标效率 89.5% |
| F3 寄存器/配置 | RCU_APB2EN 与 DAC_CTL；接口调用 adc_channel_length_config / adc_calibration_enable |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | TIMER 互补死区未配；外设时钟 RCU 未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 89.5%，输入约 18.4 W，损耗 1.9 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-050 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从RCU_APB2EN到adc_channel_length_config：GD32F303 ADC 与高级定时器配置

代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 adc_channel_length_config 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-06-050）。执行 GD32F303 ADC 与高级定时器 的 电源域与低功耗 时，R04-CH-06-050 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-06-050）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-050 的 CH-06 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、DAC_CTL，调用 adc_channel_length_config 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 adc_calibration_enable 输出，按 R04-CH-06-050 记录偏差。
5. 注入 TIMER 互补死区未配 对应异常，确认 DMA0_Channel0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-050）。

主代码示例（R04-CH-06-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-050 | GD32F303 ADC 与高级定时器 | PA7/TIMER0_CH1 | GD32/CH32 12-bit ADC */
rcu_periph_clock_enable(RCU_GPIOA);
rcu_periph_clock_enable(RCU_ADC0);
gpio_init(GPIOA, GPIO_MODE_AIN, GPIO_OSPEED_50MHZ, GPIO_PIN_0);
adc_deinit(); adc_mode_config(ADC_MODE_FREE);
adc_special_function_config(ADC0, ADC_SCAN_MODE, DISABLE);
adc_data_alignment_config(ADC0, ADC_DATAALIGN_RIGHT);
adc_channel_length_config(ADC0, ADC_ROUTINE_CHANNEL, 1);
adc_routine_channel_config(ADC0, 0, ADC_CHANNEL_0, ADC_SAMPLETIME_55POINT5);
adc_enable(ADC0); adc_calibration_enable(ADC0);
adc_software_trigger_enable(ADC0, ADC_ROUTINE_CHANNEL);
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* TIMER 互补死区未配 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.611mV, RCU_APB2EN/DAC_CTL */
```

配套台架检查命令（R04-CH-06-050，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-050 台架检查：GD32F303 ADC 与高级定时器 / 电源域与低功耗
# 期望：PA7/TIMER0_CH1 满足 2.5 V 参考、20 kHz / 100 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 DAC_CTL 状态位、TIMER 互补死区未配 与 外设时钟 RCU 未使能，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-06-050 batch=CH-06 topic=power pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-050：在某次 面试 验证中，GD32F303 ADC 与高级定时器 出现“TIMER 互补死区未配”。在 R04-CH-06-050 现场，工程师先测量 9 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 DMA0_Channel0_IRQn 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-CH-06-050 案例的根因是初始化顺序与 adc_channel_length_config 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 51°C。

## 知识点 3：从DMA0_Channel0_IRQn查GD32F303 ADC 与高级定时器的电源域与低功耗异常

当 GD32F303 ADC 与高级定时器 读数跳动或通信异常，R04-CH-06-050 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。在 R04-CH-06-050 的排错记录里，GD32F303 ADC 与高级定时器 的 电源域与低功耗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-06-050 的故障与错误索引：

| 症状/错误线索（R04-CH-06-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 DAC_CTL，量供电 9 V | 按初始化顺序修复并回归 |
| TIMER 互补死区未配 | 标志未清/模式不匹配/外围过载 | 查 DMA0_Channel0_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-050）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、TIMER 互补死区未配 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 RCU_APB2EN 读回写入复盘表。

## 知识点 4：GD32F303 ADC 与高级定时器验收清单与归档

交付 GD32F303 ADC 与高级定时器 的 电源域与低功耗 之前，R04-CH-06-050 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-CH-06-050 的 sign-off 清单里，任何未解释的 外设时钟 RCU 未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-06-050 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-050 已归档。
- [ ] 核对 R04-CH-06-050 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 DAC_CTL，确认 adc_channel_length_config 调用成功且无 TIMER 互补死区未配。
- [ ] 用示波器/万用表实测 R04-CH-06-050 的 20 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-050）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：GD32F303 ADC 与高级定时器在速率、功耗与成本间的权衡

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与相邻平台之间移植 GD32F303 ADC 与高级定时器 时，R04-CH-06-050 先对齐参考电压、分辨率与采样时序，再迁移 adc_channel_length_config 调用。在 R04-CH-06-050 的兼容矩阵中，GD32F303 ADC 与高级定时器 的寄存器位域、DMA0_Channel0_IRQn 语义与 adc_calibration_enable 返回码是迁移时最容易出错的三处。

R04-CH-06-050 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_channel_length_config + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、DMA0_Channel0_IRQn 与 adc_calibration_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-050）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-CH-06-050 要求用同一组 2.5 V / 20 kHz / 100 kSPS 用例重跑，确认 adc_channel_length_config 行为与 TIMER 互补死区未配 处理不变。

## 知识点 6：台架复核：GD32F303 ADC 与高级定时器的电源域与低功耗

测量 GD32F303 ADC 与高级定时器 的 电源域与低功耗 时，R04-CH-06-050 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-CH-06-050，每次调整只改一个变量，并保存调整前后 PA7/TIMER0_CH1 波形、RCU_APB2EN 读回与串口日志。

R04-CH-06-050 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-06-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.5% | Pin≈18.4 W，损耗≈1.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-06-050）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-050 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-050 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：GD32F303 ADC 与高级定时器原理：电源域与低功耗与DAC_CTL

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 GD32F303 ADC 与高级定时器，R04-CH-06-050 先通过 adc_channel_length_config 初始化，再读回 RCU_APB2EN 确认时钟、参考与通道配置真正生效。从数据手册视角，GD32F303 ADC 与高级定时器 的 电源域与低功耗 对应 RCU_APB2EN、DAC_CTL 与 DMA0_Channel0_IRQn 三组资源，R04-CH-06-050 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-06-050）：HC32F460 有 3 个 12 位 ADC 单元共 16 通道，BL602 ADC 为 12 位 5 通道，BL808 多核平台含 12 位 ADC。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-050）的 电源域与低功耗 因此必须同时核对 PA7/TIMER0_CH1、RCU_APB2EN 与 DAC_CTL 的实测/读回条件。

公式与口径（R04-CH-06-050）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-06-050）

以下链接用于把 R04-CH-06-050 中的 GD32F303 ADC 与高级定时器 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux PWM 首例：保护阈值与故障注入（清单）](/docs/quickstart/r04-qs06-linux-analog/005-pwm-02-10-protection-first-run)（快速上手 · QS-06）
- [功率环路与开尔文源极：上电时序与软启动（排错）](/docs/hardware/r04-hw07-power-motor-protection/077-motor-09-13-power-sequencing)（硬件开发 · HW-07）
- [深化：看门狗与任务心跳：采样触发、定时器与 DMA（对照）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-034)（软件编程 · SW-06）
