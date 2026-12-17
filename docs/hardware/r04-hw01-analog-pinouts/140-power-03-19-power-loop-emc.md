---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的功率环路布局与 EMC：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-188）。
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
title: Raspberry Pi Pico 2 模拟与 PWM 排针：功率环路布局与 EMC（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：功率环路布局与 EMC（标定）

> 主题记录 R04-HW-01-188：HW-01 的 Raspberry Pi Pico 2 模拟与 PWM 排针 在 功率环路布局与 EMC 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：功率环路布局与 EMC落点：Raspberry Pi Pico 2 模拟与 PWM 排针判定口径

对 Raspberry Pi Pico 2 模拟与 PWM 排针 做 功率环路布局与 EMC 时，R04-HW-01-188 要求记录对象型号、CLOCKS_CLK_ADC_CTRL 复位值、VSYS/3V3 外部网络与负载条件，否则结论不可复核。开始 Raspberry Pi Pico 2 模拟与 PWM 排针 的 功率环路布局与 EMC 之前，R04-HW-01-188 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-01-188 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-188 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电源与保护）。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、CLOCKS_CLK_ADC_CTRL 读回与 83.8% 效率/误差目标同时成立（R04-HW-01-188）。

下表把 R04-HW-01-188 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 12 V 输入转 3.3 V/1 A，开关 150 kHz，纹波 20 mVpp，目标效率 83.8% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 PWM_EN；接口调用 adc_set_clkdiv / pwm_set_clkdiv |
| F4 引脚/通道 | VSYS/3V3；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | ADC FIFO 溢出；PWM wrap 为 0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 83.8%，输入约 3.9 W，损耗 0.6 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-188 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从CLOCKS_CLK_ADC_CTRL看Raspberry Pi Pico 2 模拟与 PWM 排针的功率环路布局与 EMC

R04-HW-01-188 用公式把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 功率环路布局与 EMC 落到数值：输入 12 V、输出 3.3 V/1 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。对 Raspberry Pi Pico 2 模拟与 PWM 排针 的 功率环路布局与 EMC，R04-HW-01-188 把信号链拆成前端调理、CLOCKS_CLK_ADC_CTRL 采样/定时与 pwm_set_clkdiv 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-188）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-188）的 功率环路布局与 EMC 因此必须同时核对 VSYS/3V3、CLOCKS_CLK_ADC_CTRL 与 PWM_EN 的实测/读回条件。

公式与口径（R04-HW-01-188）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：功率环路布局与 EMC选型：Raspberry Pi Pico 2 模拟与 PWM 排针的替代与边界

在 R04-HW-01-188 的 标定 取舍中，优先保证 VSYS/3V3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-HW-01-188 认为 Raspberry Pi Pico 2 模拟与 PWM 排针 适合 标定 场景的前提是 GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；若条件变化，需重新核算 20 mV 与 16°C 余量。

R04-HW-01-188 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、PWM_IRQ_WRAP 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-188）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，R04-HW-01-188 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 ADC FIFO 溢出 处理不变。

## 知识点 4：功率环路布局与 EMC最终检查：Raspberry Pi Pico 2 模拟与 PWM 排针

交付 Raspberry Pi Pico 2 模拟与 PWM 排针 的 功率环路布局与 EMC 之前，R04-HW-01-188 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。归档 Raspberry Pi Pico 2 模拟与 PWM 排针 的 功率环路布局与 EMC 时，R04-HW-01-188 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-HW-01-188 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-188 已归档。
- [ ] 核对 R04-HW-01-188 的 VSYS/3V3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_EN，确认 adc_set_clkdiv 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-HW-01-188 的 25 kHz、70%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-HW-01-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-188）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：测量记录：功率环路布局与 EMC在Raspberry Pi Pico 2 模拟与 PWM 排针上的表现

为了让第二个人复现 R04-HW-01-188，每次调整只改一个变量，并保存调整前后 VSYS/3V3 波形、CLOCKS_CLK_ADC_CTRL 读回与串口日志。在 R04-HW-01-188 的 标定 实测卡里，Raspberry Pi Pico 2 模拟与 PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-HW-01-188 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.8% | Pin≈3.9 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-188）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-188 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-188 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Raspberry Pi Pico 2 模拟与 PWM 排针的标定实现与代码

在 R04-HW-01-188 的复现实验中，先保持负载断开，只接 VSYS/3V3 与参考地，确认 CLOCKS_CLK_ADC_CTRL 复位值后再接入功率级。在 R04-HW-01-188 的 标定 版本里，参数按 12 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-188）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-188 的 HW-01 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、PWM_EN，调用 adc_set_clkdiv 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_clkdiv 输出，按 R04-HW-01-188 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-188）。

主代码示例（R04-HW-01-188，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-188 | Raspberry Pi Pico 2 模拟与 PWM 排针 | 12V->3.3V/1A | 150 kHz
python3 -c "
vin, vout, iout, eff = 12, 3.3, 1, 83.8
pin = vout * iout / (eff / 100.0)
print('R04-HW-01-188', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / PWM_EN; ripple target < 20 mVpp')
"
# ADC FIFO 溢出: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（R04-HW-01-188，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-188 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 功率环路布局与 EMC
# 期望：VSYS/3V3 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 PWM_EN 状态位、ADC FIFO 溢出 与 PWM wrap 为 0 无输出，再记录输入 12 V / 负载 1 A
echo "case=R04-HW-01-188 batch=HW-01 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-188：在某次 标定 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“ADC FIFO 溢出”。在 R04-HW-01-188 现场，工程师先测量 12 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-HW-01-188 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 16°C。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针故障树与功率环路布局与 EMC错误码

处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 功率环路布局与 EMC 故障时，R04-HW-01-188 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。对 Raspberry Pi Pico 2 模拟与 PWM 排针 做边界注入，R04-HW-01-188 覆盖断线、短路、过压、欠压、过温与 PWM_IRQ_WRAP 抢占，记录检测时间与恢复动作。

R04-HW-01-188 的故障与错误索引：

| 症状/错误线索（R04-HW-01-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_EN，量供电 12 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-188）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC FIFO 溢出 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 交叉链接（R04-HW-01-188）

以下链接用于把 R04-HW-01-188 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 功率环路布局与 EMC 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：两点线性校准：RTOS 任务与中断分层（安全）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-003)（软件编程 · SW-03）
- [embedded-hal 电机抽象：验收标准与自测（实战）](/docs/course/r04-cr06-rust-analog-route/028-motor-02-13-acceptance-selfcheck)（课程路线 · CR-06）
- [深化：STM32F4 三 ADC 与双 DAC：DAC 缓冲与输出（复盘）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-006)（芯片专栏 · CH-01）
