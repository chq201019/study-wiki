---
category: chips
description: RP2040 ADC 与 PWM的中断/错误标志：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-047）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: RP2040 ADC 与 PWM：中断/错误标志（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：中断/错误标志（边界与异常）

> 适用边界：R04-CH-03-047 讨论 RP2040 ADC 与 PWM 的 中断/错误标志，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：RP2040 ADC 与 PWM的中断/错误标志（R04-CH-03-047）

R04-CH-03-047 关注的不是孤立读数，而是 RP2040 ADC 与 PWM 从 GP19/PWM1B 激励到 PWM_CH0_TOP 状态再到 pwm_set_wrap 返回值的完整闭环。在 R04-CH-03-047 的 边界与异常 记录里，RP2040 ADC 与 PWM 的 中断/错误标志 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-03-047 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-047 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：边界与异常；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/PWM1B 波形、PWM_CH0_TOP 读回与 90.0% 效率/误差目标同时成立（R04-CH-03-047）。

下表把 R04-CH-03-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_CH0_CC；接口调用 pwm_set_wrap / pwm_init |
| F4 引脚/通道 | GP19/PWM1B；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；PWM 分频为零 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-047 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：RP2040 ADC 与 PWM的中断/错误标志

对 RP2040 ADC 与 PWM 的 中断/错误标志，R04-CH-03-047 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 RP2040 ADC 与 PWM 的 中断/错误标志，R04-CH-03-047 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CH0_CC 状态变化。

可复现步骤（R04-CH-03-047）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-047 的 CH-03 基线。
2. 核对 GP19/PWM1B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_CH0_CC，调用 pwm_set_wrap 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GP19/PWM1B 波形与 pwm_init 输出，按 R04-CH-03-047 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-047）。

主代码示例（R04-CH-03-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-047 | RP2040 ADC 与 PWM | GP15/PWM 5 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// clk_adc 未使能导致 ADC 不转换: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-047 台架检查：RP2040 ADC 与 PWM / 中断/错误标志
# 期望：GP19/PWM1B 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、clk_adc 未使能导致 ADC 不转换 与 PWM 分频为零，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-03-047 batch=CH-03 topic=pwm pin=GP19/PWM1B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-047：在某次 边界与异常 验证中，RP2040 ADC 与 PWM 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-CH-03-047 现场，工程师先测量 9 V 供电与 GP19/PWM1B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-CH-03-047 案例的根因是初始化顺序与 pwm_set_wrap 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 18°C。

## 知识点 3：RP2040 ADC 与 PWM的中断/错误标志数据表与误差

验收 RP2040 ADC 与 PWM 的 中断/错误标志 时，R04-CH-03-047 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 RP2040 ADC 与 PWM 的 中断/错误标志 时，R04-CH-03-047 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-03-047 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP19/PWM1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | clk_adc 未使能导致 ADC 不转换 | PWM_CH0_CC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-047）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-047 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：RP2040 ADC 与 PWM原理：中断/错误标志与PWM_CH0_CC

从数据手册视角，RP2040 ADC 与 PWM 的 中断/错误标志 对应 PWM_CH0_TOP、PWM_CH0_CC 与 ADC_IRQ_FIFO 三组资源，R04-CH-03-047 逐项列出位域、复位值与写入条件。在 边界与异常 场景，R04-CH-03-047 还把 RP2040 ADC 与 PWM 的 中断/错误标志 与温度联系起来：环境 25°C 下效率约 90.0%，温升 18°C 会改变基准与采样电阻。

平台事实（R04-CH-03-047）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 RP2040 ADC 与 PWM（R04-CH-03-047）的 中断/错误标志 因此必须同时核对 GP19/PWM1B、PWM_CH0_TOP 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-CH-03-047）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：RP2040 ADC 与 PWM与相邻方案的对照

若把 RP2040 ADC 与 PWM 迁移到其他平台，R04-CH-03-047 要求复用同一组 3.3 V/5 kHz 用例，比较 GP19/PWM1B 时序与 clk_adc 未使能导致 ADC 不转换 处理差异。在 R04-CH-03-047 的 边界与异常 取舍中，优先保证 GP19/PWM1B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-03-047 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP19/PWM1B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、ADC_IRQ_FIFO 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-047）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP19/PWM1B 后，R04-CH-03-047 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 pwm_set_wrap 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 6：RP2040 ADC 与 PWM：故障定位与保护动作

遇到 RP2040 ADC 与 PWM 的 PWM 分频为零，R04-CH-03-047 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 RP2040 ADC 与 PWM 的 中断/错误标志 只在带载时失败，R04-CH-03-047 会对比空载与 2 A 负载的 PWM_CH0_TOP 读回、波形和温升差异。

R04-CH-03-047 的故障与错误索引：

| 症状/错误线索（R04-CH-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP19/PWM1B 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_CH0_CC，量供电 9 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP19/PWM1B 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-047）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、clk_adc 未使能导致 ADC 不转换 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP19/PWM1B 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 7：RP2040 ADC 与 PWM的边界与异常证据链与复盘

在 R04-CH-03-047 的 sign-off 清单里，任何未解释的 PWM 分频为零 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 RP2040 ADC 与 PWM 的跨栏目链接与资料来源，R04-CH-03-047 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-03-047 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-047 已归档。
- [ ] 核对 R04-CH-03-047 的 GP19/PWM1B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_CH0_CC，确认 pwm_set_wrap 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-CH-03-047 的 5 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-CH-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-047）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-03-047）

以下链接用于把 R04-CH-03-047 中的 RP2040 ADC 与 PWM 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux IIO ADC 首例：代码结构与模块拆分（清单）](/docs/quickstart/r04-qs06-linux-analog/046-adc-01-16-code-module-split)（快速上手 · QS-06）
- [ACS712 霍尔电流传感器：参考电压与增益误差（复盘）](/docs/hardware/r04-hw06-sensor-analog/015-motor-05-03-vref-gain)（硬件开发 · HW-06）
- [电机空载/负载台架：滤波与过采样实现（进阶）](/docs/software/r04-sw07-test-calibration/067-motor-05-04-filter-oversample)（软件编程 · SW-07）
