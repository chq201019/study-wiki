---
category: quickstart
description: Pico 温度/VSYS 与电机的接线与防反接检查：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-013）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/rp
- new
title: Pico 温度/VSYS 与电机：接线与防反接检查（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：接线与防反接检查（排错）

> 一句话结论：先固定 Pico 温度/VSYS 与电机 的 GP17/PWM0B 与 PWM_EN 条件，再谈 接线与防反接检查；R04-QS-04-013 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Pico 温度/VSYS 与电机的接线与防反接检查（R04-QS-04-013）

在 排错 阶段处理 Pico 温度/VSYS 与电机 的 接线与防反接检查，R04-QS-04-013 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-QS-04-013 将 Pico 温度/VSYS 与电机 的 接线与防反接检查 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-04-013 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-013 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_EN 读回与 89.5% 效率/误差目标同时成立（R04-QS-04-013）。

下表把 R04-QS-04-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 3 A、编码器 200 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_EN 与 PWM_CH0_CC；接口调用 pwm_set_enabled / pwm_set_gpio_level |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | DMA 缓冲未对齐；ADC 输入超过 3.3 V |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-013 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico 温度/VSYS 与电机的接线与防反接检查边界与恢复

在 R04-QS-04-013 的故障树中，Pico 温度/VSYS 与电机 的 接线与防反接检查 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。遇到 Pico 温度/VSYS 与电机 的 ADC 输入超过 3.3 V，R04-QS-04-013 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-04-013 的故障与错误索引：

| 症状/错误线索（R04-QS-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 PWM_CH0_CC，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-013）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、DMA 缓冲未对齐 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_EN 读回写入复盘表。

## 知识点 3：接线与防反接检查实操：Pico 温度/VSYS 与电机接线与初始化

面向 Pico 温度/VSYS 与电机 的 接线与防反接检查，R04-QS-04-013 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-QS-04-013 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP17/PWM0B 的输出。

可复现步骤（R04-QS-04-013）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-013 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、PWM_CH0_CC，调用 pwm_set_enabled 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_set_gpio_level 输出，按 R04-QS-04-013 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-013）。

主代码示例（R04-QS-04-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-013 | Pico 温度/VSYS 与电机 | PWM 1 kHz duty=80% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-QS-04-013 rpm_target=600 dead_ns=800\n");
```

配套台架检查命令（R04-QS-04-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-013 台架检查：Pico 温度/VSYS 与电机 / 接线与防反接检查
# 期望：GP17/PWM0B 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、DMA 缓冲未对齐 与 ADC 输入超过 3.3 V，再记录输入 24 V / 负载 0.5 A
echo "case=R04-QS-04-013 batch=QS-04 topic=motor pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-013：在某次 排错 验证中，Pico 温度/VSYS 与电机 出现“DMA 缓冲未对齐”。在 R04-QS-04-013 现场，工程师先测量 24 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-QS-04-013 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 29°C。

## 知识点 4：Pico 温度/VSYS 与电机的排错证据链与复盘

归档 Pico 温度/VSYS 与电机 的 接线与防反接检查 时，R04-QS-04-013 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 Pico 温度/VSYS 与电机 的跨栏目链接与资料来源，R04-QS-04-013 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-04-013 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-013 已归档。
- [ ] 核对 R04-QS-04-013 的 GP17/PWM0B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 PWM_CH0_CC，确认 pwm_set_enabled 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-QS-04-013 的 1 kHz、80%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-013）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Pico 温度/VSYS 与电机跨平台对照与选型

在 R04-QS-04-013 的兼容矩阵中，Pico 温度/VSYS 与电机 的寄存器位域、ADC_IRQ_FIFO 语义与 pwm_set_gpio_level 返回码是迁移时最容易出错的三处。从选型看，R04-QS-04-013 认为 Pico 温度/VSYS 与电机 适合 排错 场景的前提是 ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；若条件变化，需重新核算 80 mV 与 29°C 余量。

R04-QS-04-013 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、ADC_IRQ_FIFO 与 pwm_set_gpio_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-013）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-013 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 pwm_set_enabled 行为与 DMA 缓冲未对齐 处理不变。

## 知识点 6：台架复核：Pico 温度/VSYS 与电机的接线与防反接检查

对 Pico 温度/VSYS 与电机 的 接线与防反接检查 做温升测试，R04-QS-04-013 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 Pico 温度/VSYS 与电机 的效率测试，R04-QS-04-013 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/0.5 A 时，目标效率不低于 89.5%。

R04-QS-04-013 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 29°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-013）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-013 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Pico 温度/VSYS 与电机的接线与防反接检查：数据手册口径

若把 Pico 温度/VSYS 与电机 的 接线与防反接检查 写成初始化序列，R04-QS-04-013 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于 Pico 温度/VSYS 与电机，R04-QS-04-013 提醒模式与量程是两件事：pwm_set_enabled 的配置参数需与 GP17/PWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-013）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-013）的 接线与防反接检查 因此必须同时核对 GP17/PWM0B、PWM_EN 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-QS-04-013）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-013）

以下链接用于把 R04-QS-04-013 中的 Pico 温度/VSYS 与电机 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RISC-V 中断与调试：定时器与PWM输出（对照）](/docs/chips/ch-06-deepen/003-shenhua-obj18-asp13)（芯片专栏 · CH-06）
- [半桥死区与直通保护：电量计与均衡策略（清单）](/docs/hardware/r04-hw05-motor-actuator/136-battery-09-15-fuel-gauge-balance)（硬件开发 · HW-05）
- [低功耗与唤醒抖动：寄存器与 HAL 双实现（热设计）](/docs/software/r04-sw06-realtime-rtos/021-power-11-01-reg-hal)（软件编程 · SW-06）
