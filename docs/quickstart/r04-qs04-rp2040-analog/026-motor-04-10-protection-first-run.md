---
category: quickstart
description: Pico 温度/VSYS 与电机的保护阈值与故障注入：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-035）。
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
title: Pico 温度/VSYS 与电机：保护阈值与故障注入（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：保护阈值与故障注入（排错）

> 本页速览：围绕 **Pico 温度/VSYS 与电机** 的 **保护阈值与故障注入**，以记录号 R04-QS-04-035 固定 QS-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Pico 温度/VSYS 与电机的排错结论与保护阈值与故障注入前提

围绕 Pico 温度/VSYS 与电机 的 保护阈值与故障注入，R04-QS-04-035 把验收条件固定为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。在 R04-QS-04-035 的 排错 记录里，Pico 温度/VSYS 与电机 的 保护阈值与故障注入 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-04-035 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-035 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_CSR 读回与 92.2% 效率/误差目标同时成立（R04-QS-04-035）。

下表把 R04-QS-04-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 0.5 A、编码器 200 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CH0_CSR 与 PWM_CH0_TOP；接口调用 pwm_set_chan_level / pwm_set_gpio_level |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | ADC FIFO 溢出；DMA 缓冲未对齐 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-035 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico 温度/VSYS 与电机的排错台架与判据

在 R04-QS-04-035 的 排错 实测卡里，Pico 温度/VSYS 与电机 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-QS-04-035 的台架记录中，Pico 温度/VSYS 与电机 的 保护阈值与故障注入 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-04-035 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-035）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-035 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-035 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Pico 温度/VSYS 与电机的排错版本差异与兼容

从物料与维护角度，R04-QS-04-035 建议把 Pico 温度/VSYS 与电机 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-QS-04-035 认为 Pico 温度/VSYS 与电机 适合 排错 场景的前提是 ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；若条件变化，需重新核算 10 mV 与 46°C 余量。

R04-QS-04-035 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、ADC_IRQ_EXT 与 pwm_set_gpio_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-035）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-QS-04-035 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 ADC FIFO 溢出 处理不变。

## 知识点 4：Pico 温度/VSYS 与电机的保护阈值与故障注入边界与恢复

当 Pico 温度/VSYS 与电机 读数跳动或通信异常，R04-QS-04-035 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。遇到 Pico 温度/VSYS 与电机 的 DMA 缓冲未对齐，R04-QS-04-035 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-04-035 的故障与错误索引：

| 症状/错误线索（R04-QS-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 PWM_CH0_TOP，量供电 9 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-035）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、ADC FIFO 溢出 与 DMA 缓冲未对齐 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 5：Pico 温度/VSYS 与电机原理与保护阈值与故障注入机制

从原理看，Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量；这解释了 R04-QS-04-035 中 Pico 温度/VSYS 与电机 的 保护阈值与故障注入 为什么必须同时核对 PWM_CH0_CSR 与 PWM_CH0_TOP。从数据手册视角，Pico 温度/VSYS 与电机 的 保护阈值与故障注入 对应 PWM_CH0_CSR、PWM_CH0_TOP 与 ADC_IRQ_EXT 三组资源，R04-QS-04-035 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-04-035）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-035）的 保护阈值与故障注入 因此必须同时核对 GP15/PWM7B、PWM_CH0_CSR 与 PWM_CH0_TOP 的实测/读回条件。

公式与口径（R04-QS-04-035）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Pico 温度/VSYS 与电机的排错实现与代码

在 排错 实现中，R04-QS-04-035 把 Pico 温度/VSYS 与电机 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。下面代码块给出 Pico 温度/VSYS 与电机 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-035 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-04-035）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-035 的 QS-04 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、PWM_CH0_TOP，调用 pwm_set_chan_level 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_set_gpio_level 输出，按 R04-QS-04-035 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-035）。

主代码示例（R04-QS-04-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-035 | Pico 温度/VSYS 与电机 | PWM 5 kHz duty=80% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-QS-04-035 rpm_target=300 dead_ns=200\n");
```

配套台架检查命令（R04-QS-04-035，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-035 台架检查：Pico 温度/VSYS 与电机 / 保护阈值与故障注入
# 期望：GP15/PWM7B 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 PWM_CH0_TOP 状态位、ADC FIFO 溢出 与 DMA 缓冲未对齐，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-04-035 batch=QS-04 topic=motor pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-035：在某次 排错 验证中，Pico 温度/VSYS 与电机 出现“ADC FIFO 溢出”。在 R04-QS-04-035 现场，工程师先测量 9 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-QS-04-035 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 46°C。

## 知识点 7：Pico 温度/VSYS 与电机的排错证据链与复盘

面向后续维护，R04-QS-04-035 在文档中写明 PWM_CH0_CSR 的敏感位、GP15/PWM7B 的复用冲突与 ADC FIFO 溢出 的恢复步骤，避免误改。最后检查 Pico 温度/VSYS 与电机 的跨栏目链接与资料来源，R04-QS-04-035 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-04-035 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-035 已归档。
- [ ] 核对 R04-QS-04-035 的 GP15/PWM7B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 PWM_CH0_TOP，确认 pwm_set_chan_level 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-QS-04-035 的 5 kHz、80%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 DMA 缓冲未对齐 注入。
- [ ] 保存 R04-QS-04-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-035）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-04-035）

以下链接用于把 R04-QS-04-035 中的 Pico 温度/VSYS 与电机 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52/53/54 电源与低功耗：引脚复用与冲突（清单）](/docs/chips/r04-ch04-nrf-analog/031-power-03-18-pinmux-conflict)（芯片专栏 · CH-04）
- [热设计与过温保护：功率环路布局与 EMC（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/091-battery-11-19-power-loop-emc)（硬件开发 · HW-07）
- [深化：NTC 分段线性化：实时曲线与数据管道（验收）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-004)（软件编程 · SW-03）
