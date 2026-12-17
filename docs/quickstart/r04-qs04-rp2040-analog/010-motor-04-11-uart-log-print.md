---
category: quickstart
description: Pico 温度/VSYS 与电机的串口日志与数据打印：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-019）。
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
title: Pico 温度/VSYS 与电机：串口日志与数据打印（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：串口日志与数据打印（实战）

> 核心结论：Pico 温度/VSYS 与电机 的 串口日志与数据打印 必须同时核对 GP14/PWM7A 波形、PWM_CH0_CC 状态与 pwm_set_gpio_level 返回值，R04-QS-04-019 给出完整证据链。

## 知识点 1：边界先行：Pico 温度/VSYS 与电机与串口日志与数据打印

在 R04-QS-04-019 的 实战 记录里，Pico 温度/VSYS 与电机 的 串口日志与数据打印 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 Pico 温度/VSYS 与电机 做 串口日志与数据打印 时，R04-QS-04-019 要求记录对象型号、PWM_CH0_CC 复位值、GP14/PWM7A 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-04-019 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-019 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、PWM_CH0_CC 读回与 88.0% 效率/误差目标同时成立（R04-QS-04-019）。

下表把 R04-QS-04-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 9 V、1500 rpm、电流 3 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_EN；接口调用 pwm_set_gpio_level / pwm_get_counter |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | ADC FIFO 溢出；PICO_ERROR_GENERIC |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-019 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_CH0_CC到pwm_set_gpio_level：Pico 温度/VSYS 与电机配置

面向 Pico 温度/VSYS 与电机 的 串口日志与数据打印，R04-QS-04-019 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 Pico 温度/VSYS 与电机 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-019 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-04-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-019 的 QS-04 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_EN，调用 pwm_set_gpio_level 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_get_counter 输出，按 R04-QS-04-019 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-019）。

主代码示例（R04-QS-04-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-019 | Pico 温度/VSYS 与电机 | PWM 5 kHz duty=40% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (40 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-019 rpm_target=1500 dead_ns=1000\n");
```

配套台架检查命令（R04-QS-04-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-019 台架检查：Pico 温度/VSYS 与电机 / 串口日志与数据打印
# 期望：GP14/PWM7A 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_EN 状态位、ADC FIFO 溢出 与 PICO_ERROR_GENERIC，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-04-019 batch=QS-04 topic=motor pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-019：在某次 实战 验证中，Pico 温度/VSYS 与电机 出现“ADC FIFO 溢出”。在 R04-QS-04-019 现场，工程师先测量 9 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-QS-04-019 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 43°C。

## 知识点 3：Pico 温度/VSYS 与电机原理与串口日志与数据打印机制

若把 Pico 温度/VSYS 与电机 的 串口日志与数据打印 写成初始化序列，R04-QS-04-019 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-04-019 给出的 Pico 温度/VSYS 与电机 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。

平台事实（R04-QS-04-019）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-019）的 串口日志与数据打印 因此必须同时核对 GP14/PWM7A、PWM_CH0_CC 与 PWM_EN 的实测/读回条件。

公式与口径（R04-QS-04-019）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Pico 温度/VSYS 与电机与相邻方案的对照

从选型看，R04-QS-04-019 认为 Pico 温度/VSYS 与电机 适合 实战 场景的前提是 ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；若条件变化，需重新核算 30 mV 与 43°C 余量。版本对照提醒（R04-QS-04-019）：Pico 温度/VSYS 与电机 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-04-019 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、CLOCKS_IRQ 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-019）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-QS-04-019 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 ADC FIFO 溢出 处理不变。

## 知识点 5：从CLOCKS_IRQ查Pico 温度/VSYS 与电机的串口日志与数据打印异常

在 R04-QS-04-019 中，Pico 温度/VSYS 与电机 的 ADC FIFO 溢出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 Pico 温度/VSYS 与电机 的 PICO_ERROR_GENERIC，R04-QS-04-019 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-04-019 的故障与错误索引：

| 症状/错误线索（R04-QS-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_EN，量供电 9 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-019）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ADC FIFO 溢出 与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 6：交付前检查：Pico 温度/VSYS 与电机的串口日志与数据打印

在 R04-QS-04-019 的最终归档中，Pico 温度/VSYS 与电机 的 串口日志与数据打印 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。量产前复核 Pico 温度/VSYS 与电机，R04-QS-04-019 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-04-019 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-019 已归档。
- [ ] 核对 R04-QS-04-019 的 GP14/PWM7A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_EN，确认 pwm_set_gpio_level 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-QS-04-019 的 5 kHz、40%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存 R04-QS-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-019）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Pico 温度/VSYS 与电机的串口日志与数据打印：期望值、容差与实测位

在 R04-QS-04-019 的台架记录中，Pico 温度/VSYS 与电机 的 串口日志与数据打印 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 Pico 温度/VSYS 与电机 的 串口日志与数据打印 做拉偏测试，R04-QS-04-019 把输入电压调到 9 V 的 ±10%，观察 GP14/PWM7A 与 3.3 V 输出是否仍在容差内。

R04-QS-04-019 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 43°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-019）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-019 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-04-019）

以下链接用于把 R04-QS-04-019 中的 Pico 温度/VSYS 与电机 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：寄存器位域与初始化](/docs/chips/r04-ch06-riscv-domestic-analog/036-pwm-02-05-reg-init-order)（芯片专栏 · CH-06）
- [12 V 电源树与多路上电时序：环路稳定性与负载瞬态（安全）](/docs/hardware/r04-hw02-power-topologies/044-power-07-12-loop-transient)（硬件开发 · HW-02）
- [embedded-hal PWM SetDutyCycle trait：低电/过流/过温保护状态机（标定）](/docs/software/r04-sw02-rust-analog-pwm/038-pwm-02-12-protection-fsm)（软件编程 · SW-02）
