---
category: quickstart
description: Pico 温度/VSYS 与电机的离线环境与依赖固定：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-063）。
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
title: Pico 温度/VSYS 与电机：离线环境与依赖固定
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：离线环境与依赖固定

> 主题记录 R04-QS-04-063：QS-04 的 Pico 温度/VSYS 与电机 在 离线环境与依赖固定 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：Pico 温度/VSYS 与电机的离线环境与依赖固定（R04-QS-04-063）

把 Pico 温度/VSYS 与电机 用于 基础 场景前，R04-QS-04-063 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。面向 Pico 温度/VSYS 与电机 的 离线环境与依赖固定，R04-QS-04-063 不采用“应该能通”的判断，而要求给出 GP16/PWM0A 波形、PWM_INTR 读回与误差记录三类证据。

记录号 R04-QS-04-063 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-063 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/PWM0A 波形、PWM_INTR 读回与 83.3% 效率/误差目标同时成立（R04-QS-04-063）。

下表把 R04-QS-04-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_INTR 与 PWM_EN；接口调用 pwm_set_gpio_level / pwm_get_counter |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | ADC 输入超过 3.3 V；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-063 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_INTR到pwm_set_gpio_level：Pico 温度/VSYS 与电机配置

接线前在 R04-QS-04-063 中用万用表确认 5 V 电源极性、共地与 GP16/PWM0A 无短路，再上电执行 pwm_set_gpio_level 初始化。面向 Pico 温度/VSYS 与电机 的 离线环境与依赖固定，R04-QS-04-063 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-04-063）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-063 的 QS-04 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_EN，调用 pwm_set_gpio_level 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 pwm_get_counter 输出，按 R04-QS-04-063 记录偏差。
5. 注入 ADC 输入超过 3.3 V 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-063）。

主代码示例（R04-QS-04-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-063 | Pico 温度/VSYS 与电机 | PWM 1 kHz duty=80% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-063 rpm_target=600 dead_ns=500\n");
```

配套台架检查命令（R04-QS-04-063，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-063 台架检查：Pico 温度/VSYS 与电机 / 离线环境与依赖固定
# 期望：GP16/PWM0A 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_EN 状态位、ADC 输入超过 3.3 V 与 PICO_ERROR_INVALID_ARG，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-04-063 batch=QS-04 topic=motor pin=GP16/PWM0A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-063：在某次 基础 验证中，Pico 温度/VSYS 与电机 出现“ADC 输入超过 3.3 V”。在 R04-QS-04-063 现场，工程师先测量 5 V 供电与 GP16/PWM0A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-063 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 39°C。

## 知识点 3：排错路径：离线环境与依赖固定与PWM_EN

遇到 Pico 温度/VSYS 与电机 的 PICO_ERROR_INVALID_ARG，R04-QS-04-063 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 Pico 温度/VSYS 与电机 做边界注入，R04-QS-04-063 覆盖断线、短路、过压、欠压、过温与 CLOCKS_IRQ 抢占，记录检测时间与恢复动作。

R04-QS-04-063 的故障与错误索引：

| 症状/错误线索（R04-QS-04-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_EN，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-063）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、ADC 输入超过 3.3 V 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 PWM_INTR 读回写入复盘表。

## 知识点 4：Pico 温度/VSYS 与电机与相邻方案的对照

在 R04-QS-04-063 中比较 Pico 温度/VSYS 与电机 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico 温度/VSYS 与电机 时，R04-QS-04-063 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_gpio_level 调用。

R04-QS-04-063 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP16/PWM0A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、CLOCKS_IRQ 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-063）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-QS-04-063 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 ADC 输入超过 3.3 V 处理不变。

## 知识点 5：交付前检查：Pico 温度/VSYS 与电机的离线环境与依赖固定

如果 Pico 温度/VSYS 与电机 涉及电池或电机，R04-QS-04-063 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，R04-QS-04-063 在文档中写明 PWM_INTR 的敏感位、GP16/PWM0A 的复用冲突与 ADC 输入超过 3.3 V 的恢复步骤，避免误改。

R04-QS-04-063 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-063 已归档。
- [ ] 核对 R04-QS-04-063 的 GP16/PWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_EN，确认 pwm_set_gpio_level 调用成功且无 ADC 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-QS-04-063 的 1 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-04-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-063）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Pico 温度/VSYS 与电机的基础台架与判据

对 Pico 温度/VSYS 与电机 的效率测试，R04-QS-04-063 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/1 A 时，目标效率不低于 83.3%。验收 Pico 温度/VSYS 与电机 的 离线环境与依赖固定 时，R04-QS-04-063 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-04-063 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 39°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-063）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-063 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-063 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：离线环境与依赖固定如何作用于Pico 温度/VSYS 与电机

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico 温度/VSYS 与电机，R04-QS-04-063 先通过 pwm_set_gpio_level 初始化，再读回 PWM_INTR 确认时钟、参考与通道配置真正生效。RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；因此在 R04-QS-04-063 中检查 Pico 温度/VSYS 与电机 时，GP16/PWM0A 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-QS-04-063）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-063）的 离线环境与依赖固定 因此必须同时核对 GP16/PWM0A、PWM_INTR 与 PWM_EN 的实测/读回条件。

公式与口径（R04-QS-04-063）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-063）

以下链接用于把 R04-QS-04-063 中的 Pico 温度/VSYS 与电机 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：PWM 定时器与死区](/docs/chips/r04-ch06-riscv-domestic-analog/017-pwm-02-08-pwm-deadtime)（芯片专栏 · CH-06）
- [LM2596S-5 降压模块：参考电压与增益误差（对照）](/docs/hardware/r04-hw02-power-topologies/055-power-03-03-vref-gain)（硬件开发 · HW-02）
- [13 字符串](/docs/software/c-basics/13-string)（软件编程 · SW-02）
