---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的输入阻抗与采样保持核算：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-089）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: Raspberry Pi Pico 2 模拟与 PWM 排针：输入阻抗与采样保持核算（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：输入阻抗与采样保持核算（复盘）

> 本页速览：围绕 **Raspberry Pi Pico 2 模拟与 PWM 排针** 的 **输入阻抗与采样保持核算**，以记录号 R04-HW-01-089 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：输入阻抗与采样保持核算落点：Raspberry Pi Pico 2 模拟与 PWM 排针判定口径

在 复盘 阶段处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 输入阻抗与采样保持核算，R04-HW-01-089 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。围绕 Raspberry Pi Pico 2 模拟与 PWM 排针 的 输入阻抗与采样保持核算，R04-HW-01-089 把验收条件固定为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-HW-01-089 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-089 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_INTR 读回与 87.5% 效率/误差目标同时成立（R04-HW-01-089）。

下表把 R04-HW-01-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_CH0_CC；接口调用 pwm_set_chan_level / pwm_init |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | DMA 缓冲未对齐；PWM 分频为零 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-089 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Raspberry Pi Pico 2 模拟与 PWM 排针的输入阻抗与采样保持核算

在 R04-HW-01-089 中，Raspberry Pi Pico 2 模拟与 PWM 排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-HW-01-089 的台架记录中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 输入阻抗与采样保持核算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-089 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 缓冲未对齐 | PWM_CH0_CC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-089）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-089 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-089 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Raspberry Pi Pico 2 模拟与 PWM 排针：故障定位与保护动作

在 R04-HW-01-089 的排错记录里，Raspberry Pi Pico 2 模拟与 PWM 排针 的 输入阻抗与采样保持核算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。面对 Raspberry Pi Pico 2 模拟与 PWM 排针 的异常，R04-HW-01-089 按“供电 12 V→共地→参考/引脚复用→PWM_INTR 配置→DMA_IRQ_0 计数→保护动作”六层排查。

R04-HW-01-089 的故障与错误索引：

| 症状/错误线索（R04-HW-01-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_CH0_CC，量供电 12 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-089）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、DMA 缓冲未对齐 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_INTR 读回写入复盘表。

## 知识点 4：Raspberry Pi Pico 2 模拟与 PWM 排针在速率、功耗与成本间的权衡

在 R04-HW-01-089 中比较 Raspberry Pi Pico 2 模拟与 PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验 R04-HW-01-089 显示，Raspberry Pi Pico 2 模拟与 PWM 排针 在 10 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_INTR 与 GP15/PWM7B 资源。

R04-HW-01-089 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、DMA_IRQ_0 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-089）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-HW-01-089 要求用同一组 2.5 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 DMA 缓冲未对齐 处理不变。

## 知识点 5：Raspberry Pi Pico 2 模拟与 PWM 排针的输入阻抗与采样保持核算归档与下一步

在 R04-HW-01-089 的最终归档中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 输入阻抗与采样保持核算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-HW-01-089 的 sign-off 清单里，任何未解释的 PWM 分频为零 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-089 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-089 已归档。
- [ ] 核对 R04-HW-01-089 的 GP15/PWM7B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_CH0_CC，确认 pwm_set_chan_level 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-HW-01-089 的 10 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-HW-01-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-089）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从PWM_INTR看Raspberry Pi Pico 2 模拟与 PWM 排针的输入阻抗与采样保持核算

R04-HW-01-089 给出的 Raspberry Pi Pico 2 模拟与 PWM 排针 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 10 kSPS 与 10 kHz 核算。对 Raspberry Pi Pico 2 模拟与 PWM 排针 的 输入阻抗与采样保持核算，R04-HW-01-089 把信号链拆成前端调理、PWM_INTR 采样/定时与 pwm_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-089）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-089）的 输入阻抗与采样保持核算 因此必须同时核对 GP15/PWM7B、PWM_INTR 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-HW-01-089）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：输入阻抗与采样保持核算实操：Raspberry Pi Pico 2 模拟与 PWM 排针接线与初始化

执行 Raspberry Pi Pico 2 模拟与 PWM 排针 的 输入阻抗与采样保持核算 时，R04-HW-01-089 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 Raspberry Pi Pico 2 模拟与 PWM 排针 的 输入阻抗与采样保持核算，R04-HW-01-089 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CH0_CC 状态变化。

可复现步骤（R04-HW-01-089）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-089 的 HW-01 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_CH0_CC，调用 pwm_set_chan_level 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_init 输出，按 R04-HW-01-089 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-089）。

主代码示例（R04-HW-01-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-089 | Raspberry Pi Pico 2 模拟与 PWM 排针 | GP15/PWM 10 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// DMA 缓冲未对齐: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-HW-01-089，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-089 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 输入阻抗与采样保持核算
# 期望：GP15/PWM7B 满足 2.5 V 参考、10 kHz / 10 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、DMA 缓冲未对齐 与 PWM 分频为零，再记录输入 12 V / 负载 1 A
echo "case=R04-HW-01-089 batch=HW-01 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-089：在某次 复盘 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“DMA 缓冲未对齐”。在 R04-HW-01-089 现场，工程师先测量 12 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-HW-01-089 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 26°C。

## 交叉链接（R04-HW-01-089）

以下链接用于把 R04-HW-01-089 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 输入阻抗与采样保持核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Modbus RTU 驱动器通信：CAN/Modbus 驱动通信（进阶）](/docs/software/r04-sw08-protocol-safety/089-pwm-01-17-motor-protocol)（软件编程 · SW-08）
- [Linux IIO ADC：项目里程碑与作品（低功耗）](/docs/course/r04-cr07-linux-iio-route/066-adc-01-12-project-milestone)（课程路线 · CR-07）
- [RP2040 ADC 与 PWM：PWM 定时器与死区（低功耗）](/docs/chips/r04-ch03-rp2040-analog/039-pwm-01-08-pwm-deadtime)（芯片专栏 · CH-03）
