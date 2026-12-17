---
category: chips
description: nRF52/53/54 电源与低功耗的跨系列移植对照：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-015）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-04
- 模拟电源电机电池
- topic/power
- power
- platform/nrf
- new
title: nRF52/53/54 电源与低功耗：跨系列移植对照（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52/53/54 电源与低功耗：跨系列移植对照（进阶）

> 先看结论：nRF52/53/54 电源与低功耗 在 进阶 场景下做 跨系列移植对照，关键不是单次读数，而是 PWM_ENABLE、P0.18/RESET 与 POWER_CLOCK_IRQn 三者同时可复现（R04-CH-04-015）。

## 知识点 1：nRF52/53/54 电源与低功耗 · 跨系列移植对照：进阶结论与边界

对 nRF52/53/54 电源与低功耗 做 跨系列移植对照 时，R04-CH-04-015 要求记录对象型号、PWM_ENABLE 复位值、P0.18/RESET 外部网络与负载条件，否则结论不可复核。开始 nRF52/53/54 电源与低功耗 的 跨系列移植对照 之前，R04-CH-04-015 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-04-015 中，本页对象「nRF52/53/54 电源与低功耗」在 CH-04 的关键约束为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA。R04-CH-04-015 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52/53/54 电源与低功耗（CH-04 / 电源与保护）。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、PWM_ENABLE 读回与 90.4% 效率/误差目标同时成立（R04-CH-04-015）。

下表把 R04-CH-04-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 电源与低功耗（CH-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA |
| F2 关键条件 | 24 V 输入转 5.0 V/2 A，开关 500 kHz，纹波 30 mVpp，目标效率 90.4% |
| F3 寄存器/配置 | PWM_ENABLE 与 PPI_CHEN；接口调用 nrfx_ppi_channel_enable / nrfx_timer_init |
| F4 引脚/通道 | P0.18/RESET；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；PWM 序列长度超过 4 |
| F6 公式/判据 | η=Pout/Pin，输出 10.0 W；若效率 90.4%，输入约 11.1 W，损耗 1.1 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-015 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52/53/54 电源与低功耗：故障定位与保护动作

当 nRF52/53/54 电源与低功耗 读数跳动或通信异常，R04-CH-04-015 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。遇到 nRF52/53/54 电源与低功耗 的 PWM 序列长度超过 4，R04-CH-04-015 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-04-015 的故障与错误索引：

| 症状/错误线索（R04-CH-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PPI_CHEN，量供电 24 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-015）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 3：跨系列移植对照最终检查：nRF52/53/54 电源与低功耗

对 nRF52/53/54 电源与低功耗 的 跨系列移植对照 做复盘，R04-CH-04-015 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 nRF52/53/54 电源与低功耗 涉及电池或电机，R04-CH-04-015 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-04-015 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 电源与低功耗 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-015 已归档。
- [ ] 核对 R04-CH-04-015 的 P0.18/RESET 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PPI_CHEN，确认 nrfx_ppi_channel_enable 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-CH-04-015 的 1 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-CH-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-015）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52/53/54 电源与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：nRF52/53/54 电源与低功耗的跨系列移植对照：数据手册口径

从误差预算看，R04-CH-04-015 将 nRF52/53/54 电源与低功耗 的 跨系列移植对照 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-CH-04-015 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。

平台事实（R04-CH-04-015）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52/53/54 电源与低功耗（R04-CH-04-015）的 跨系列移植对照 因此必须同时核对 P0.18/RESET、PWM_ENABLE 与 PPI_CHEN 的实测/读回条件。

公式与口径（R04-CH-04-015）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF52/53/54 电源与低功耗跨平台对照与选型

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52/53/54 电源与低功耗 时，R04-CH-04-015 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_enable 调用。版本对照提醒（R04-CH-04-015）：nRF52/53/54 电源与低功耗 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-04-015 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、POWER_CLOCK_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-015）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-CH-04-015 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 6：测量记录：跨系列移植对照在nRF52/53/54 电源与低功耗上的表现

在 R04-CH-04-015 的台架记录中，nRF52/53/54 电源与低功耗 的 跨系列移植对照 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 nRF52/53/54 电源与低功耗 的 跨系列移植对照 时，R04-CH-04-015 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-04-015 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/2 A | Pout=10.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.4% | Pin≈11.1 W，损耗≈1.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤44°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-015）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-015 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从PWM_ENABLE到nrfx_ppi_channel_enable：nRF52/53/54 电源与低功耗配置

在 R04-CH-04-015 的 进阶 版本里，参数按 24 V 输入、5.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-CH-04-015 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.18/RESET 的输出。

可复现步骤（R04-CH-04-015）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-015 的 CH-04 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PPI_CHEN，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_timer_init 输出，按 R04-CH-04-015 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-015）。

主代码示例（R04-CH-04-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-015 | nRF52/53/54 电源与低功耗 | 24V->5.0V/2A | SAADC 监测 */
/* DC/DC 未启动导致电流偏高: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 5.0f * 2f;
float pin = pout / (90.4f / 100.0f);
printf("R04-CH-04-015 pin=%.2fW pout=%.2fW loss=%.2fW ripple=30mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-015 台架检查：nRF52/53/54 电源与低功耗 / 跨系列移植对照
# 期望：P0.18/RESET 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PPI_CHEN 状态位、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-04-015 batch=CH-04 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-015：在某次 进阶 验证中，nRF52/53/54 电源与低功耗 出现“DC/DC 未启动导致电流偏高”。在 R04-CH-04-015 现场，工程师先测量 24 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-CH-04-015 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-CH-04-015）

以下链接用于把 R04-CH-04-015 中的 nRF52/53/54 电源与低功耗 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 互补死区首例：最小 ADC 采集首例（清单）](/docs/quickstart/r04-qs03-stm32cube-analog/049-pwm-04-05-adc-first-run)（快速上手 · QS-03）
- [Keysight 34465A 直流电压测量：电池充放电与保护阈值（量产）](/docs/hardware/r04-hw08-power-motor-test/123-battery-01-14-battery-threshold)（硬件开发 · HW-08）
- [看门狗与任务心跳：定点/浮点与单位换算（对照）](/docs/software/r04-sw06-realtime-rtos/124-pwm-07-02-fixed-point-units)（软件编程 · SW-06）
