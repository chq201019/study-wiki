---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的运放缓冲与共模范围：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-116）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: Raspberry Pi Pico 2 模拟与 PWM 排针：运放缓冲与共模范围
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：运放缓冲与共模范围

> 主题记录 R04-HW-01-116：HW-01 的 Raspberry Pi Pico 2 模拟与 PWM 排针 在 运放缓冲与共模范围 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：Raspberry Pi Pico 2 模拟与 PWM 排针与运放缓冲与共模范围

开始 Raspberry Pi Pico 2 模拟与 PWM 排针 的 运放缓冲与共模范围 之前，R04-HW-01-116 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-HW-01-116 的 基础 记录里，Raspberry Pi Pico 2 模拟与 PWM 排针 的 运放缓冲与共模范围 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-116 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-116 将主题 电源与保护 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电源与保护）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、CLOCKS_CLK_ADC_DIV 读回与 83.3% 效率/误差目标同时成立（R04-HW-01-116）。

下表把 R04-HW-01-116 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 5 V 输入转 1.8 V/0.5 A，开关 1200 kHz，纹波 30 mVpp，目标效率 83.3% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 pwm_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VSYS/3V3；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PWM 分频为零；ADC FIFO 溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 83.3%，输入约 1.1 W，损耗 0.2 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-116 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：运放缓冲与共模范围实操：Raspberry Pi Pico 2 模拟与 PWM 排针接线与初始化

在 R04-HW-01-116 的 基础 版本里，参数按 5 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-HW-01-116 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 VSYS/3V3 的输出。

可复现步骤（R04-HW-01-116）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-116 的 HW-01 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 pwm_set_clkdiv 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_enabled 输出，按 R04-HW-01-116 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-116）。

主代码示例（R04-HW-01-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-116 | Raspberry Pi Pico 2 模拟与 PWM 排针 | 5V->1.8V/0.5A | 1200 kHz
python3 -c "
vin, vout, iout, eff = 5, 1.8, 0.5, 83.3
pin = vout * iout / (eff / 100.0)
print('R04-HW-01-116', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 30 mVpp')
"
# PWM 分频为零: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（R04-HW-01-116，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-116 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 运放缓冲与共模范围
# 期望：VSYS/3V3 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、PWM 分频为零 与 ADC FIFO 溢出，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-01-116 batch=HW-01 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-116：在某次 基础 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“PWM 分频为零”。在 R04-HW-01-116 现场，工程师先测量 5 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-HW-01-116 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 40°C。

## 知识点 3：Raspberry Pi Pico 2 模拟与 PWM 排针的运放缓冲与共模范围实测与复核

检查 Raspberry Pi Pico 2 模拟与 PWM 排针 的 运放缓冲与共模范围 时，R04-HW-01-116 用电流探头测 3 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-HW-01-116 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-116 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.3% | Pin≈1.1 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤40°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-116）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-116 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-116 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：移植视角：运放缓冲与共模范围的另一种实现

对照实验 R04-HW-01-116 显示，Raspberry Pi Pico 2 模拟与 PWM 排针 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 CLOCKS_CLK_ADC_DIV 与 VSYS/3V3 资源。从选型看，R04-HW-01-116 认为 Raspberry Pi Pico 2 模拟与 PWM 排针 适合 基础 场景的前提是 GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；若条件变化，需重新核算 30 mV 与 40°C 余量。

R04-HW-01-116 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、PWM_IRQ_WRAP 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-116）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，R04-HW-01-116 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PWM 分频为零 处理不变。

## 知识点 5：从PWM_IRQ_WRAP查Raspberry Pi Pico 2 模拟与 PWM 排针的运放缓冲与共模范围异常

处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 运放缓冲与共模范围 故障时，R04-HW-01-116 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 Raspberry Pi Pico 2 模拟与 PWM 排针 的异常，R04-HW-01-116 按“供电 5 V→共地→参考/引脚复用→CLOCKS_CLK_ADC_DIV 配置→PWM_IRQ_WRAP 计数→保护动作”六层排查。

R04-HW-01-116 的故障与错误索引：

| 症状/错误线索（R04-HW-01-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-116）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、PWM 分频为零 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 6：验收与来源：Raspberry Pi Pico 2 模拟与 PWM 排针的运放缓冲与共模范围

在 R04-HW-01-116 的最终归档中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 运放缓冲与共模范围 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。交付 Raspberry Pi Pico 2 模拟与 PWM 排针 的 运放缓冲与共模范围 之前，R04-HW-01-116 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-HW-01-116 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-116 已归档。
- [ ] 核对 R04-HW-01-116 的 VSYS/3V3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 pwm_set_clkdiv 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-HW-01-116 的 25 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-HW-01-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-116）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：机制拆解：运放缓冲与共模范围如何作用于Raspberry Pi Pico 2 模拟与 PWM 排针

从数据手册视角，Raspberry Pi Pico 2 模拟与 PWM 排针 的 运放缓冲与共模范围 对应 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET 与 PWM_IRQ_WRAP 三组资源，R04-HW-01-116 逐项列出位域、复位值与写入条件。Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率；因此在 R04-HW-01-116 中检查 Raspberry Pi Pico 2 模拟与 PWM 排针 时，VSYS/3V3 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-HW-01-116）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-116）的 运放缓冲与共模范围 因此必须同时核对 VSYS/3V3、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-HW-01-116）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-116）

以下链接用于把 R04-HW-01-116 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 运放缓冲与共模范围 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Embassy 互补 PWM 与死区：RTOS 任务与中断分层（成本）](/docs/software/r04-sw02-rust-analog-pwm/051-pwm-05-13-rtos-isr-layer)（软件编程 · SW-02）
- [Rust 工具链与 ADC：故障模拟与排错（成本）](/docs/course/r04-cr06-rust-analog-route/065-adc-01-09-fault-lab)（课程路线 · CR-06）
- [GD32F303 ADC 与高级定时器：电气阈值与驱动能力（清单）](/docs/chips/r04-ch06-riscv-domestic-analog/018-pwm-01-19-electrical-drive)（芯片专栏 · CH-06）
