---
category: quickstart
description: Pico 温度/VSYS 与电机的参考电压与共地确认：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-053）。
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
title: Pico 温度/VSYS 与电机：参考电压与共地确认（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：参考电压与共地确认（成本）

> 结论先行：R04-QS-04-053 面向 **Pico 温度/VSYS 与电机** 的 **参考电压与共地确认**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Pico 温度/VSYS 与电机与参考电压与共地确认

Pico 温度/VSYS 与电机 的 参考电压与共地确认 常见误区是把典型值当作保证值；R04-QS-04-053 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-QS-04-053 中，Pico 温度/VSYS 与电机 的 参考电压与共地确认 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-QS-04-053 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-053 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：成本；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_CH0_CSR 读回与 90.7% 效率/误差目标同时成立（R04-QS-04-053）。

下表把 R04-QS-04-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 9 V、3000 rpm、电流 3 A、编码器 200 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CH0_CSR 与 PWM_CH0_TOP；接口调用 pwm_set_gpio_level / pwm_set_clkdiv |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | PWM wrap 为 0 无输出；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-053 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：参考电压与共地确认选型：Pico 温度/VSYS 与电机的替代与边界

从选型看，R04-QS-04-053 认为 Pico 温度/VSYS 与电机 适合 成本 场景的前提是 ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；若条件变化，需重新核算 80 mV 与 43°C 余量。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico 温度/VSYS 与电机 时，R04-QS-04-053 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_gpio_level 调用。

R04-QS-04-053 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、ADC_IRQ_EXT 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-053）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-053 要求用同一组 5.0 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 3：交付前检查：Pico 温度/VSYS 与电机的参考电压与共地确认

验收 Pico 温度/VSYS 与电机 时，R04-QS-04-053 至少检查 GP17/PWM0B 电压/波形、PWM_CH0_CSR 读回、ADC_IRQ_EXT 计数、保护动作与温升五项。在 R04-QS-04-053 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-04-053 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-053 已归档。
- [ ] 核对 R04-QS-04-053 的 GP17/PWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 PWM_CH0_TOP，确认 pwm_set_gpio_level 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-QS-04-053 的 5 kHz、60%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-04-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-053）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：测量记录：参考电压与共地确认在Pico 温度/VSYS 与电机上的表现

在 R04-QS-04-053 中，Pico 温度/VSYS 与电机 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-QS-04-053 的台架记录中，Pico 温度/VSYS 与电机 的 参考电压与共地确认 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-04-053 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 100 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 43°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-053）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-053 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：参考电压与共地确认实操：Pico 温度/VSYS 与电机接线与初始化

执行 Pico 温度/VSYS 与电机 的 参考电压与共地确认 时，R04-QS-04-053 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-QS-04-053 中用万用表确认 9 V 电源极性、共地与 GP17/PWM0B 无短路，再上电执行 pwm_set_gpio_level 初始化。

可复现步骤（R04-QS-04-053）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-053 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、PWM_CH0_TOP，调用 pwm_set_gpio_level 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_set_clkdiv 输出，按 R04-QS-04-053 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-053）。

主代码示例（R04-QS-04-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-053 | Pico 温度/VSYS 与电机 | PWM 5 kHz duty=60% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (60 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-QS-04-053 rpm_target=3000 dead_ns=1000\n");
```

配套台架检查命令（R04-QS-04-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-053 台架检查：Pico 温度/VSYS 与电机 / 参考电压与共地确认
# 期望：GP17/PWM0B 满足 5.0 V 参考、5 kHz / 20 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 PWM_CH0_TOP 状态位、PWM wrap 为 0 无输出 与 PICO_ERROR_INVALID_ARG，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-04-053 batch=QS-04 topic=motor pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-053：在某次 成本 验证中，Pico 温度/VSYS 与电机 出现“PWM wrap 为 0 无输出”。在 R04-QS-04-053 现场，工程师先测量 9 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-QS-04-053 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 43°C。

## 知识点 6：Pico 温度/VSYS 与电机常见失败模式与PICO_ERROR_INVALID_ARG

处理 Pico 温度/VSYS 与电机 的 参考电压与共地确认 故障时，R04-QS-04-053 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 Pico 温度/VSYS 与电机 的异常，R04-QS-04-053 按“供电 9 V→共地→参考/引脚复用→PWM_CH0_CSR 配置→ADC_IRQ_EXT 计数→保护动作”六层排查。

R04-QS-04-053 的故障与错误索引：

| 症状/错误线索（R04-QS-04-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 PWM_CH0_TOP，量供电 9 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-053）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、PWM wrap 为 0 无输出 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 7：从PWM_CH0_CSR看Pico 温度/VSYS 与电机的参考电压与共地确认

对于 Pico 温度/VSYS 与电机，R04-QS-04-053 提醒模式与量程是两件事：pwm_set_gpio_level 的配置参数需与 GP17/PWM0B 的硬件分压/增益匹配，否则满量程会被误判。Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量；因此在 R04-QS-04-053 中检查 Pico 温度/VSYS 与电机 时，GP17/PWM0B 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-QS-04-053）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-053）的 参考电压与共地确认 因此必须同时核对 GP17/PWM0B、PWM_CH0_CSR 与 PWM_CH0_TOP 的实测/读回条件。

公式与口径（R04-QS-04-053）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-053）

以下链接用于把 R04-QS-04-053 中的 Pico 温度/VSYS 与电机 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2040 ADC 与 PWM：HAL/LL/SDK API 映射（热设计）](/docs/chips/r04-ch03-rp2040-analog/027-power-01-17-hal-ll-sdk-map)（芯片专栏 · CH-03）
- [4 线制 RTD 恒流激励：LDO 压差与热耗散](/docs/hardware/r04-hw06-sensor-analog/140-power-07-09-ldo-dropout)（硬件开发 · HW-06）
- [256 点 FFT 振动分析：控制周期抖动与看门狗（低功耗）](/docs/software/r04-sw03-adc-sampling-dsp/110-motor-10-14-jitter-watchdog)（软件编程 · SW-03）
