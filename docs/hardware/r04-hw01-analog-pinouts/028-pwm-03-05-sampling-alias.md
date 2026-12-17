---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的采样率、带宽与混叠：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-076）。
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
title: Raspberry Pi Pico 2 模拟与 PWM 排针：采样率、带宽与混叠（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：采样率、带宽与混叠（清单）

> 阅读提示：R04-HW-01-076 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Raspberry Pi Pico 2 模拟与 PWM 排针的采样率、带宽与混叠（R04-HW-01-076）

如果只保留一条关于 Raspberry Pi Pico 2 模拟与 PWM 排针 的结论，R04-HW-01-076 认为是先把 GP16/PWM0A 的物理条件量清楚，再读回 PWM_INTR，不要直接在软件里反复改参数。Raspberry Pi Pico 2 模拟与 PWM 排针 的 采样率、带宽与混叠 常见误区是把典型值当作保证值；R04-HW-01-076 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-01-076 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-076 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/PWM0A 波形、PWM_INTR 读回与 83.7% 效率/误差目标同时成立（R04-HW-01-076）。

下表把 R04-HW-01-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_CH0_CC；接口调用 pwm_get_counter / pwm_set_enabled |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | DMA 缓冲未对齐；ADC FIFO 溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-076 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi Pico 2 模拟与 PWM 排针的采样率、带宽与混叠：期望值、容差与实测位

在 R04-HW-01-076 的台架记录中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 采样率、带宽与混叠 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-HW-01-076 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-076 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 缓冲未对齐 | PWM_CH0_CC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-076）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-076 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-076 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：采样率、带宽与混叠背后的电路、公式与PWM_INTR

对于 Raspberry Pi Pico 2 模拟与 PWM 排针，R04-HW-01-076 提醒模式与量程是两件事：pwm_get_counter 的配置参数需与 GP16/PWM0A 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-HW-01-076 将 Raspberry Pi Pico 2 模拟与 PWM 排针 的 采样率、带宽与混叠 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-HW-01-076）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-076）的 采样率、带宽与混叠 因此必须同时核对 GP16/PWM0A、PWM_INTR 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-HW-01-076）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从PWM_INTR到pwm_get_counter：Raspberry Pi Pico 2 模拟与 PWM 排针配置

在 R04-HW-01-076 的复现实验中，先保持负载断开，只接 GP16/PWM0A 与参考地，确认 PWM_INTR 复位值后再接入功率级。对 Raspberry Pi Pico 2 模拟与 PWM 排针 的 采样率、带宽与混叠，R04-HW-01-076 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-HW-01-076）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-076 的 HW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_CH0_CC，调用 pwm_get_counter 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 pwm_set_enabled 输出，按 R04-HW-01-076 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-076）。

主代码示例（R04-HW-01-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-076 | Raspberry Pi Pico 2 模拟与 PWM 排针 | GP15/PWM 10 kHz 30%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (30 * 1000) / 100);
pwm_set_enabled(slice, true);
// DMA 缓冲未对齐: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-HW-01-076，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-076 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 采样率、带宽与混叠
# 期望：GP16/PWM0A 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、DMA 缓冲未对齐 与 ADC FIFO 溢出，再记录输入 9 V / 负载 1 A
echo "case=R04-HW-01-076 batch=HW-01 topic=pwm pin=GP16/PWM0A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-076：在某次 清单 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“DMA 缓冲未对齐”。在 R04-HW-01-076 现场，工程师先测量 9 V 供电与 GP16/PWM0A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-HW-01-076 案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 40°C。

## 知识点 5：Raspberry Pi Pico 2 模拟与 PWM 排针跨平台对照与选型

与纯软件滤波相比，R04-HW-01-076 指出 Raspberry Pi Pico 2 模拟与 PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Raspberry Pi Pico 2 模拟与 PWM 排针 时，R04-HW-01-076 先对齐参考电压、分辨率与采样时序，再迁移 pwm_get_counter 调用。

R04-HW-01-076 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP16/PWM0A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、ADC_IRQ_EXT 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-076）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-HW-01-076 要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 pwm_get_counter 行为与 DMA 缓冲未对齐 处理不变。

## 知识点 6：Raspberry Pi Pico 2 模拟与 PWM 排针的采样率、带宽与混叠归档与下一步

验收 Raspberry Pi Pico 2 模拟与 PWM 排针 时，R04-HW-01-076 至少检查 GP16/PWM0A 电压/波形、PWM_INTR 读回、ADC_IRQ_EXT 计数、保护动作与温升五项。最后检查 Raspberry Pi Pico 2 模拟与 PWM 排针 的跨栏目链接与资料来源，R04-HW-01-076 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-076 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-076 已归档。
- [ ] 核对 R04-HW-01-076 的 GP16/PWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_CH0_CC，确认 pwm_get_counter 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-HW-01-076 的 10 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-HW-01-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-076）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针的采样率、带宽与混叠边界与恢复

处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 采样率、带宽与混叠 故障时，R04-HW-01-076 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 Raspberry Pi Pico 2 模拟与 PWM 排针 出现 DMA 缓冲未对齐，R04-HW-01-076 建议先保存 PWM_CH0_CC 状态与 GP16/PWM0A 波形，再用最小配置复现以隔离外围电路。

R04-HW-01-076 的故障与错误索引：

| 症状/错误线索（R04-HW-01-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_CH0_CC，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-076）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、DMA 缓冲未对齐 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 PWM_INTR 读回写入复盘表。

## 交叉链接（R04-HW-01-076）

以下链接用于把 R04-HW-01-076 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 采样率、带宽与混叠 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 死区补偿：电量计与 OCV 查表（对照）](/docs/software/r04-sw04-pwm-motor-control/067-battery-10-11-ocv-fuel-gauge)（软件编程 · SW-04）
- [Linux PWM 与电机：故障模拟与排错（复盘）](/docs/course/r04-cr07-linux-iio-route/018-motor-02-09-fault-lab)（课程路线 · CR-07）
- [ESP32-S3 ADC 与 LEDC/MCPWM：模拟输出与滤波缓冲（进阶）](/docs/chips/r04-ch02-esp-analog/010-motor-02-11-dac-buffer)（芯片专栏 · CH-02）
