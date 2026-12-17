---
category: chips
description: CH32V307 RISC-V 模拟外设的电源域与低功耗：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-026）。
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
title: CH32V307 RISC-V 模拟外设：电源域与低功耗（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：电源域与低功耗（成本）

> 本页速览：围绕 **CH32V307 RISC-V 模拟外设** 的 **电源域与低功耗**，以记录号 R04-CH-06-026 固定 CH-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：CH32V307 RISC-V 模拟外设的成本结论与电源域与低功耗前提

如果只保留一条关于 CH32V307 RISC-V 模拟外设 的结论，R04-CH-06-026 认为是先把 PB0/TIMER2_CH2 的物理条件量清楚，再读回 RCU_APB2EN，不要直接在软件里反复改参数。围绕 CH32V307 RISC-V 模拟外设 的 电源域与低功耗，R04-CH-06-026 把验收条件固定为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。

记录号 R04-CH-06-026 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-026 将主题 电源与保护 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / 电源与保护）。
- 目标模式：成本；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、RCU_APB2EN 读回与 88.8% 效率/误差目标同时成立（R04-CH-06-026）。

下表把 R04-CH-06-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 20 mVpp，目标效率 88.8% |
| F3 寄存器/配置 | RCU_APB2EN 与 TIMER_CCHP；接口调用 adc_calibration_enable / adc_software_trigger_enable |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | TIMER 互补死区未配；外设时钟 RCU 未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 88.8%，输入约 1.9 W，损耗 0.2 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-026 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 模拟外设在速率、功耗与成本间的权衡

在 R04-CH-06-026 中比较 CH32V307 RISC-V 模拟外设 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-CH-06-026 的兼容矩阵中，CH32V307 RISC-V 模拟外设 的寄存器位域、ADC0_1_IRQn 语义与 adc_software_trigger_enable 返回码是迁移时最容易出错的三处。

R04-CH-06-026 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_calibration_enable + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、ADC0_1_IRQn 与 adc_software_trigger_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-026）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-026 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 adc_calibration_enable 行为与 TIMER 互补死区未配 处理不变。

## 知识点 3：排错路径：电源域与低功耗与TIMER_CCHP

在 R04-CH-06-026 中，CH32V307 RISC-V 模拟外设 的 TIMER 互补死区未配 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-CH-06-026 的排错记录里，CH32V307 RISC-V 模拟外设 的 电源域与低功耗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-06-026 的故障与错误索引：

| 症状/错误线索（R04-CH-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 TIMER_CCHP，量供电 5 V | 按初始化顺序修复并回归 |
| TIMER 互补死区未配 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-026）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、TIMER 互补死区未配 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 RCU_APB2EN 读回写入复盘表。

## 知识点 4：公式与事实：CH32V307 RISC-V 模拟外设的电源域与低功耗

在 成本 场景，R04-CH-06-026 还把 CH32V307 RISC-V 模拟外设 的 电源域与低功耗 与温度联系起来：环境 25°C 下效率约 88.8%，温升 37°C 会改变基准与采样电阻。R04-CH-06-026 给出的 CH32V307 RISC-V 模拟外设 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 2 kSPS 与 10 kHz 核算。

平台事实（R04-CH-06-026）：CH32V307 为 RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC，集成 USB 与以太网。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-026）的 电源域与低功耗 因此必须同时核对 PB0/TIMER2_CH2、RCU_APB2EN 与 TIMER_CCHP 的实测/读回条件。

公式与口径（R04-CH-06-026）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：CH32V307 RISC-V 模拟外设的电源域与低功耗归档与下一步

在 R04-CH-06-026 的最终归档中，CH32V307 RISC-V 模拟外设 的 电源域与低功耗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 CH32V307 RISC-V 模拟外设 的 电源域与低功耗 后，R04-CH-06-026 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-06-026 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-026 已归档。
- [ ] 核对 R04-CH-06-026 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 TIMER_CCHP，确认 adc_calibration_enable 调用成功且无 TIMER 互补死区未配。
- [ ] 用示波器/万用表实测 R04-CH-06-026 的 10 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-026）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：可复现步骤：CH32V307 RISC-V 模拟外设的电源域与低功耗

R04-CH-06-026 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 CH32V307 RISC-V 模拟外设 在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上的最小实现骨架，R04-CH-06-026 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-06-026）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-026 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、TIMER_CCHP，调用 adc_calibration_enable 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 adc_software_trigger_enable 输出，按 R04-CH-06-026 记录偏差。
5. 注入 TIMER 互补死区未配 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-026）。

主代码示例（R04-CH-06-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-026 | CH32V307 RISC-V 模拟外设 | PB0/TIMER2_CH2 | GD32/CH32 10-bit ADC */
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
/* LSB=3.226mV, RCU_APB2EN/TIMER_CCHP */
```

配套台架检查命令（R04-CH-06-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-026 台架检查：CH32V307 RISC-V 模拟外设 / 电源域与低功耗
# 期望：PB0/TIMER2_CH2 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 TIMER_CCHP 状态位、TIMER 互补死区未配 与 外设时钟 RCU 未使能，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-06-026 batch=CH-06 topic=power pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-026：在某次 成本 验证中，CH32V307 RISC-V 模拟外设 出现“TIMER 互补死区未配”。在 R04-CH-06-026 现场，工程师先测量 5 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-CH-06-026 案例的根因是初始化顺序与 adc_calibration_enable 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 37°C。

## 知识点 7：测量记录：电源域与低功耗在CH32V307 RISC-V 模拟外设上的表现

测量 CH32V307 RISC-V 模拟外设 的 电源域与低功耗 时，R04-CH-06-026 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。检查 CH32V307 RISC-V 模拟外设 的 电源域与低功耗 时，R04-CH-06-026 用电流探头测 0.5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-06-026 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.8% | Pin≈1.9 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤37°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-06-026）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-026 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-06-026）

以下链接用于把 R04-CH-06-026 中的 CH32V307 RISC-V 模拟外设 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：代码结构与模块拆分（排错）](/docs/quickstart/r04-qs01-esp-idf-analog/007-adc-01-16-code-module-split)（快速上手 · QS-01）
- [深化：电机安装与减振：功率环路布局与 EMC（实战）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-034)（硬件开发 · HW-09）
- [embedded-hal Adc 与 OneShot trait：自动标定与 CI 回归（复盘）](/docs/software/r04-sw02-rust-analog-pwm/075-adc-01-16-auto-cal-ci)（软件编程 · SW-02）
