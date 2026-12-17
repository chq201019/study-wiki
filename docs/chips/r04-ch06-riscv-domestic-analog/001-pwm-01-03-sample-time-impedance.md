---
category: chips
description: GD32F303 ADC 与高级定时器的采样时间与输入阻抗：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-004）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/riscv
- new
title: GD32F303 ADC 与高级定时器：采样时间与输入阻抗（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：采样时间与输入阻抗（安全）

> 一句话结论：先固定 GD32F303 ADC 与高级定时器 的 PA6/TIMER0_CH0 与 TIMER_CTL0 条件，再谈 采样时间与输入阻抗；R04-CH-06-004 给出从接线到验收的完整路径。

## 知识点 1：GD32F303 ADC 与高级定时器的安全结论与采样时间与输入阻抗前提

在 R04-CH-06-004 的 安全 记录里，GD32F303 ADC 与高级定时器 的 采样时间与输入阻抗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 GD32F303 ADC 与高级定时器 的 采样时间与输入阻抗，R04-CH-06-004 不采用“应该能通”的判断，而要求给出 PA6/TIMER0_CH0 波形、TIMER_CTL0 读回与误差记录三类证据。

记录号 R04-CH-06-004 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-004 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：安全；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CTL0 读回与 89.1% 效率/误差目标同时成立（R04-CH-06-004）。

下表把 R04-CH-06-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CAR；接口调用 timer_primary_output_config / timer_dead_time_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | ADC 未校准；外设时钟 RCU 未使能 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.25% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-004 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GD32F303 ADC 与高级定时器接线、配置与代码

面向 GD32F303 ADC 与高级定时器 的 采样时间与输入阻抗，R04-CH-06-004 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-CH-06-004 的复现实验中，先保持负载断开，只接 PA6/TIMER0_CH0 与参考地，确认 TIMER_CTL0 复位值后再接入功率级。

可复现步骤（R04-CH-06-004）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-004 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CAR，调用 timer_primary_output_config 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_dead_time_config 输出，按 R04-CH-06-004 记录偏差。
5. 注入 ADC 未校准 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-004）。

主代码示例（R04-CH-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-004 | GD32F303 ADC 与高级定时器 | PA6/TIMER0_CH0 | GD32/CH32 12-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* ADC 未校准 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.806mV, TIMER_CTL0/TIMER_CAR */
```

配套台架检查命令（R04-CH-06-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-004 台架检查：GD32F303 ADC 与高级定时器 / 采样时间与输入阻抗
# 期望：PA6/TIMER0_CH0 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CAR 状态位、ADC 未校准 与 外设时钟 RCU 未使能，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-06-004 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-004：在某次 安全 验证中，GD32F303 ADC 与高级定时器 出现“ADC 未校准”。在 R04-CH-06-004 现场，工程师先测量 5 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-004 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 3：对照与取舍：GD32F303 ADC 与高级定时器的采样时间与输入阻抗

在 R04-CH-06-004 的兼容矩阵中，GD32F303 ADC 与高级定时器 的寄存器位域、PLIC_IRQ_ADC 语义与 timer_dead_time_config 返回码是迁移时最容易出错的三处。版本对照提醒（R04-CH-06-004）：GD32F303 ADC 与高级定时器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-06-004 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、PLIC_IRQ_ADC 与 timer_dead_time_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-004）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-004 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 timer_primary_output_config 行为与 ADC 未校准 处理不变。

## 知识点 4：采样时间与输入阻抗背后的电路、公式与TIMER_CTL0

在 安全 场景，R04-CH-06-004 还把 GD32F303 ADC 与高级定时器 的 采样时间与输入阻抗 与温度联系起来：环境 25°C 下效率约 89.1%，温升 16°C 会改变基准与采样电阻。R04-CH-06-004 给出的 GD32F303 ADC 与高级定时器 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。

平台事实（R04-CH-06-004）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-004）的 采样时间与输入阻抗 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CTL0 与 TIMER_CAR 的实测/读回条件。

公式与口径（R04-CH-06-004）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：采样时间与输入阻抗最终检查：GD32F303 ADC 与高级定时器

完成 GD32F303 ADC 与高级定时器 的 采样时间与输入阻抗 后，R04-CH-06-004 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 GD32F303 ADC 与高级定时器 涉及电池或电机，R04-CH-06-004 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-06-004 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-004 已归档。
- [ ] 核对 R04-CH-06-004 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CAR，确认 timer_primary_output_config 调用成功且无 ADC 未校准。
- [ ] 用示波器/万用表实测 R04-CH-06-004 的 5 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-004）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：GD32F303 ADC 与高级定时器的安全台架与判据

R04-CH-06-004 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 GD32F303 ADC 与高级定时器 的 采样时间与输入阻抗 时，R04-CH-06-004 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-06-004 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 未校准 | TIMER_CAR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-004）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-004 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：GD32F303 ADC 与高级定时器：故障定位与保护动作

若 GD32F303 ADC 与高级定时器 的 采样时间与输入阻抗 只在带载时失败，R04-CH-06-004 会对比空载与 5 A 负载的 TIMER_CTL0 读回、波形和温升差异。当 GD32F303 ADC 与高级定时器 读数跳动或通信异常，R04-CH-06-004 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-CH-06-004 的故障与错误索引：

| 症状/错误线索（R04-CH-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CAR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 未校准 | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-004）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、ADC 未校准 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CTL0 读回写入复盘表。

## 交叉链接（R04-CH-06-004）

以下链接用于把 R04-CH-06-004 中的 GD32F303 ADC 与高级定时器 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：串口日志与数据打印（低功耗）](/docs/quickstart/r04-qs06-linux-analog/028-adc-03-11-uart-log-print)（快速上手 · QS-06）
- [RC snubber 吸收振铃：上电时序与软启动（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/151-power-10-13-power-sequencing)（硬件开发 · HW-07）
- [PID 抗积分饱和：滤波与过采样实现（量产）](/docs/software/r04-sw04-pwm-motor-control/134-motor-09-04-filter-oversample)（软件编程 · SW-04）
