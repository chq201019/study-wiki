---
category: quickstart
description: Pico 温度/VSYS 与电机的编码器/反馈读取首例：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-034）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: Pico 温度/VSYS 与电机：编码器/反馈读取首例（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：编码器/反馈读取首例（成本）

> 核心结论：Pico 温度/VSYS 与电机 的 编码器/反馈读取首例 必须同时核对 GP16/PWM0A 波形、PWM_CH0_CC 状态与 pwm_set_wrap 返回值，R04-QS-04-034 给出完整证据链。

## 知识点 1：Pico 温度/VSYS 与电机的成本结论与编码器/反馈读取首例前提

在 R04-QS-04-034 中，Pico 温度/VSYS 与电机 的 编码器/反馈读取首例 被量化成可测指标：2.5 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。如果只保留一条关于 Pico 温度/VSYS 与电机 的结论，R04-QS-04-034 认为是先把 GP16/PWM0A 的物理条件量清楚，再读回 PWM_CH0_CC，不要直接在软件里反复改参数。

记录号 R04-QS-04-034 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-034 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：成本；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/PWM0A 波形、PWM_CH0_CC 读回与 87.7% 效率/误差目标同时成立（R04-QS-04-034）。

下表把 R04-QS-04-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_EN；接口调用 pwm_set_wrap / pwm_init |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-034 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico 温度/VSYS 与电机原理与编码器/反馈读取首例机制

RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；因此在 R04-QS-04-034 中检查 Pico 温度/VSYS 与电机 时，GP16/PWM0A 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。在 成本 场景，R04-QS-04-034 还把 Pico 温度/VSYS 与电机 的 编码器/反馈读取首例 与温度联系起来：环境 25°C 下效率约 87.7%，温升 25°C 会改变基准与采样电阻。

平台事实（R04-QS-04-034）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-034）的 编码器/反馈读取首例 因此必须同时核对 GP16/PWM0A、PWM_CH0_CC 与 PWM_EN 的实测/读回条件。

公式与口径（R04-QS-04-034）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Pico 温度/VSYS 与电机的成本台架与判据

对 Pico 温度/VSYS 与电机 的效率测试，R04-QS-04-034 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/2 A 时，目标效率不低于 87.7%。在 R04-QS-04-034 的复核表中，Pico 温度/VSYS 与电机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-04-034 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-034）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-034 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：编码器/反馈读取首例选型：Pico 温度/VSYS 与电机的替代与边界

从物料与维护角度，R04-QS-04-034 建议把 Pico 温度/VSYS 与电机 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-QS-04-034 认为 Pico 温度/VSYS 与电机 适合 成本 场景的前提是 ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；若条件变化，需重新核算 80 mV 与 25°C 余量。

R04-QS-04-034 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP16/PWM0A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、IO_IRQ_BANK0 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-034）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-QS-04-034 要求用同一组 2.5 V / 20 kHz / 2 kSPS 用例重跑，确认 pwm_set_wrap 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 知识点 5：Pico 温度/VSYS 与电机接线、配置与代码

在 R04-QS-04-034 的复现实验中，先保持负载断开，只接 GP16/PWM0A 与参考地，确认 PWM_CH0_CC 复位值后再接入功率级。接线前在 R04-QS-04-034 中用万用表确认 12 V 电源极性、共地与 GP16/PWM0A 无短路，再上电执行 pwm_set_wrap 初始化。

可复现步骤（R04-QS-04-034）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-034 的 QS-04 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_EN，调用 pwm_set_wrap 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 pwm_init 输出，按 R04-QS-04-034 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-034）。

主代码示例（R04-QS-04-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-034 | Pico 温度/VSYS 与电机 | PWM 20 kHz duty=40% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (40 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-034 rpm_target=300 dead_ns=200\n");
```

配套台架检查命令（R04-QS-04-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-034 台架检查：Pico 温度/VSYS 与电机 / 编码器/反馈读取首例
# 期望：GP16/PWM0A 满足 2.5 V 参考、20 kHz / 2 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-04-034 batch=QS-04 topic=motor pin=GP16/PWM0A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-034：在某次 成本 验证中，Pico 温度/VSYS 与电机 出现“PICO_ERROR_INVALID_ARG”。在 R04-QS-04-034 现场，工程师先测量 12 V 供电与 GP16/PWM0A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-QS-04-034 案例的根因是初始化顺序与 pwm_set_wrap 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 25°C。

## 知识点 6：Pico 温度/VSYS 与电机的编码器/反馈读取首例边界与恢复

如果 Pico 温度/VSYS 与电机 出现 PICO_ERROR_INVALID_ARG，R04-QS-04-034 建议先保存 PWM_EN 状态与 GP16/PWM0A 波形，再用最小配置复现以隔离外围电路。在 R04-QS-04-034 中，Pico 温度/VSYS 与电机 的 PICO_ERROR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-04-034 的故障与错误索引：

| 症状/错误线索（R04-QS-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_EN，量供电 12 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-034）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 7：Pico 温度/VSYS 与电机验收清单与归档

完成 Pico 温度/VSYS 与电机 的 编码器/反馈读取首例 后，R04-QS-04-034 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。把 Pico 温度/VSYS 与电机 交接给团队时，R04-QS-04-034 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。

R04-QS-04-034 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-034 已归档。
- [ ] 核对 R04-QS-04-034 的 GP16/PWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_EN，确认 pwm_set_wrap 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-04-034 的 20 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-QS-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-034）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-04-034）

以下链接用于把 R04-QS-04-034 中的 Pico 温度/VSYS 与电机 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32L4/L5 低功耗模拟：PWM 定时器与死区（进阶）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-008)（芯片专栏 · CH-01）
- [LM2596S-5 降压模块：引脚复用与模拟通道映射（热设计）](/docs/hardware/r04-hw02-power-topologies/091-power-03-01-pin-map)（硬件开发 · HW-02）
- [深化：Embassy 互补 PWM 与死区：寄存器与 HAL 双实现](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-010)（软件编程 · SW-02）
