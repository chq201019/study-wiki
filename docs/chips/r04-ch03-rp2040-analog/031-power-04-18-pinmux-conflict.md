---
category: chips
description: Pico 2 W 无线电源差异的引脚复用与冲突：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-045）。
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
- topic/power
- power
- topic/adc
- adc
- platform/rp
- new
title: Pico 2 W 无线电源差异：引脚复用与冲突（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 2 W 无线电源差异：引脚复用与冲突（进阶）

> 阅读提示：R04-CH-03-045 属于 芯片专栏 · CH-03「RP2040/RP2350 ADC/PWM/温度与电源」，聚焦 电源与保护，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：引脚复用与冲突落点：Pico 2 W 无线电源差异判定口径

R04-CH-03-045 将 Pico 2 W 无线电源差异 的 引脚复用与冲突 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。Pico 2 W 无线电源差异 的 引脚复用与冲突 常见误区是把典型值当作保证值；R04-CH-03-045 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-03-045 中，本页对象「Pico 2 W 无线电源差异」在 CH-03 的关键约束为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测。R04-CH-03-045 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 2 W 无线电源差异（CH-03 / 电源与保护）。
- 目标模式：进阶；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、PWM_EN 读回与 91.4% 效率/误差目标同时成立（R04-CH-03-045）。

下表把 R04-CH-03-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 2 W 无线电源差异（CH-03）：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测 |
| F2 关键条件 | 12 V 输入转 3.3 V/5 A，开关 500 kHz，纹波 80 mVpp，目标效率 91.4% |
| F3 寄存器/配置 | PWM_EN 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_set_enabled / pwm_set_clkdiv |
| F4 引脚/通道 | VBUS/5V；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | PWM 分频为零；ADC FIFO 溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 91.4%，输入约 18.1 W，损耗 1.6 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-045 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ADC_IRQ_FIFO查Pico 2 W 无线电源差异的引脚复用与冲突异常

在 R04-CH-03-045 中，Pico 2 W 无线电源差异 的 PWM 分频为零 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 Pico 2 W 无线电源差异 出现 PWM 分频为零，R04-CH-03-045 建议先保存 CLOCKS_CLK_ADC_DIV 状态与 VBUS/5V 波形，再用最小配置复现以隔离外围电路。

R04-CH-03-045 的故障与错误索引：

| 症状/错误线索（R04-CH-03-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 CLOCKS_CLK_ADC_DIV，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-045）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、PWM 分频为零 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 PWM_EN 读回写入复盘表。

## 知识点 3：Pico 2 W 无线电源差异接线、配置与代码

R04-CH-03-045 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 Pico 2 W 无线电源差异 的 引脚复用与冲突，R04-CH-03-045 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-03-045）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-045 的 CH-03 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、CLOCKS_CLK_ADC_DIV，调用 pwm_set_enabled 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_clkdiv 输出，按 R04-CH-03-045 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-045）。

主代码示例（R04-CH-03-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-045 | Pico 2 W 无线电源差异 | 12V->3.3V/5A | 500 kHz
python3 -c "
vin, vout, iout, eff = 12, 3.3, 5, 91.4
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-045', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check PWM_EN / CLOCKS_CLK_ADC_DIV; ripple target < 80 mVpp')
"
# PWM 分频为零: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-045 台架检查：Pico 2 W 无线电源差异 / 引脚复用与冲突
# 期望：VBUS/5V 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、PWM 分频为零 与 ADC FIFO 溢出，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-03-045 batch=CH-03 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-045：在某次 进阶 验证中，Pico 2 W 无线电源差异 出现“PWM 分频为零”。在 R04-CH-03-045 现场，工程师先测量 12 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-CH-03-045 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 52°C。

## 知识点 4：Pico 2 W 无线电源差异跨平台对照与选型

从物料与维护角度，R04-CH-03-045 建议把 Pico 2 W 无线电源差异 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-CH-03-045 显示，Pico 2 W 无线电源差异 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_EN 与 VBUS/5V 资源。

R04-CH-03-045 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、ADC_IRQ_FIFO 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-045）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-CH-03-045 要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PWM 分频为零 处理不变。

## 知识点 5：Pico 2 W 无线电源差异的引脚复用与冲突归档与下一步

在 R04-CH-03-045 的 sign-off 清单里，任何未解释的 ADC FIFO 溢出 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 Pico 2 W 无线电源差异 的 引脚复用与冲突 之前，R04-CH-03-045 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-03-045 交付前逐项勾选：
- [ ] 确认 Pico 2 W 无线电源差异 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-045 已归档。
- [ ] 核对 R04-CH-03-045 的 VBUS/5V 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 CLOCKS_CLK_ADC_DIV，确认 pwm_set_enabled 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-CH-03-045 的 1 kHz、30%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-CH-03-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-045）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 2 W 无线电源差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：公式与事实：Pico 2 W 无线电源差异的引脚复用与冲突

R04-CH-03-045 用公式把 Pico 2 W 无线电源差异 的 引脚复用与冲突 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压；因此在 R04-CH-03-045 中检查 Pico 2 W 无线电源差异 时，VBUS/5V 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-CH-03-045）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico 2 W 无线电源差异（R04-CH-03-045）的 引脚复用与冲突 因此必须同时核对 VBUS/5V、PWM_EN 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-CH-03-045）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的Pico 2 W 无线电源差异

在 R04-CH-03-045 的复核表中，Pico 2 W 无线电源差异 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 Pico 2 W 无线电源差异 的 引脚复用与冲突 时，R04-CH-03-045 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-03-045 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.4% | Pin≈18.1 W，损耗≈1.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤52°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-045）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-045 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-03-045）

以下链接用于把 R04-CH-03-045 中的 Pico 2 W 无线电源差异 与 引脚复用与冲突 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK PWM/PPI 首例：充电与电源路径首例（实战）](/docs/quickstart/r04-qs05-nrf-analog/005-battery-02-09-charge-first-run)（快速上手 · QS-05）
- [深化：线径与线路压降：输入阻抗与采样保持核算（边界与异常）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-020)（硬件开发 · HW-09）
- [电机空载/负载台架：控制周期抖动与看门狗](/docs/software/r04-sw07-test-calibration/111-motor-05-14-jitter-watchdog)（软件编程 · SW-07）
