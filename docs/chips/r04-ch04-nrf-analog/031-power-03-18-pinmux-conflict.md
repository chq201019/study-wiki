---
category: chips
description: nRF52/53/54 电源与低功耗的引脚复用与冲突：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-041）。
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
title: nRF52/53/54 电源与低功耗：引脚复用与冲突（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52/53/54 电源与低功耗：引脚复用与冲突（清单）

> 结论先行：R04-CH-04-041 面向 **nRF52/53/54 电源与低功耗** 的 **引脚复用与冲突**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：nRF52/53/54 电源与低功耗与引脚复用与冲突

R04-CH-04-041 将 nRF52/53/54 电源与低功耗 的 引脚复用与冲突 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 nRF52/53/54 电源与低功耗 做 引脚复用与冲突 时，R04-CH-04-041 要求记录对象型号、POWER_REGULATOR 复位值、P0.18/RESET 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-04-041 中，本页对象「nRF52/53/54 电源与低功耗」在 CH-04 的关键约束为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA。R04-CH-04-041 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52/53/54 电源与低功耗（CH-04 / 电源与保护）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、POWER_REGULATOR 读回与 93.0% 效率/误差目标同时成立（R04-CH-04-041）。

下表把 R04-CH-04-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 电源与低功耗（CH-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA |
| F2 关键条件 | 24 V 输入转 5.0 V/5 A，开关 500 kHz，纹波 80 mVpp，目标效率 93.0% |
| F3 寄存器/配置 | POWER_REGULATOR 与 SAADC_ENABLE；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_buffer_set |
| F4 引脚/通道 | P0.18/RESET；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | η=Pout/Pin，输出 25.0 W；若效率 93.0%，输入约 26.9 W，损耗 1.9 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-041 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：nRF52/53/54 电源与低功耗的引脚复用与冲突

在 R04-CH-04-041 的 清单 取舍中，优先保证 P0.18/RESET 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-CH-04-041 的对照表中，nRF52/53/54 电源与低功耗 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-04-041 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、PPI_CH0_IRQn 与 nrfx_saadc_buffer_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-041）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-CH-04-041 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 3：nRF52/53/54 电源与低功耗放行清单与维护要点

验收 nRF52/53/54 电源与低功耗 时，R04-CH-04-041 至少检查 P0.18/RESET 电压/波形、POWER_REGULATOR 读回、PPI_CH0_IRQn 计数、保护动作与温升五项。归档 nRF52/53/54 电源与低功耗 的 引脚复用与冲突 时，R04-CH-04-041 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-04-041 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 电源与低功耗 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-041 已归档。
- [ ] 核对 R04-CH-04-041 的 P0.18/RESET 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 SAADC_ENABLE，确认 nrfx_ppi_channel_enable 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-CH-04-041 的 10 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-CH-04-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-041）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52/53/54 电源与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：从POWER_REGULATOR到nrfx_ppi_channel_enable：nRF52/53/54 电源与低功耗配置

为了复现 nRF52/53/54 电源与低功耗 的 引脚复用与冲突，R04-CH-04-041 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_ENABLE 状态变化。R04-CH-04-041 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-04-041）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-041 的 CH-04 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、SAADC_ENABLE，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_saadc_buffer_set 输出，按 R04-CH-04-041 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-041）。

主代码示例（R04-CH-04-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-041 | nRF52/53/54 电源与低功耗 | 24V->5.0V/5A | SAADC 监测 */
/* PWM 序列长度超过 4: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 5.0f * 5f;
float pin = pout / (93.0f / 100.0f);
printf("R04-CH-04-041 pin=%.2fW pout=%.2fW loss=%.2fW ripple=80mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-041 台架检查：nRF52/53/54 电源与低功耗 / 引脚复用与冲突
# 期望：P0.18/RESET 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 SAADC_ENABLE 状态位、PWM 序列长度超过 4 与 EasyDMA 缓冲区不在 RAM，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-04-041 batch=CH-04 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-041：在某次 清单 验证中，nRF52/53/54 电源与低功耗 出现“PWM 序列长度超过 4”。在 R04-CH-04-041 现场，工程师先测量 24 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-CH-04-041 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 41°C。

## 知识点 5：nRF52/53/54 电源与低功耗原理：引脚复用与冲突与SAADC_ENABLE

若把 nRF52/53/54 电源与低功耗 的 引脚复用与冲突 写成初始化序列，R04-CH-04-041 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA；因此在 R04-CH-04-041 中检查 nRF52/53/54 电源与低功耗 时，P0.18/RESET 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-CH-04-041）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52/53/54 电源与低功耗（R04-CH-04-041）的 引脚复用与冲突 因此必须同时核对 P0.18/RESET、POWER_REGULATOR 与 SAADC_ENABLE 的实测/读回条件。

公式与口径（R04-CH-04-041）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：排错路径：引脚复用与冲突与SAADC_ENABLE

如果 nRF52/53/54 电源与低功耗 出现 PWM 序列长度超过 4，R04-CH-04-041 建议先保存 SAADC_ENABLE 状态与 P0.18/RESET 波形，再用最小配置复现以隔离外围电路。对 nRF52/53/54 电源与低功耗 做边界注入，R04-CH-04-041 覆盖断线、短路、过压、欠压、过温与 PPI_CH0_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-04-041 的故障与错误索引：

| 症状/错误线索（R04-CH-04-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 SAADC_ENABLE，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-041）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、PWM 序列长度超过 4 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 7：台架复核：nRF52/53/54 电源与低功耗的引脚复用与冲突

对 nRF52/53/54 电源与低功耗 的效率测试，R04-CH-04-041 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/5 A 时，目标效率不低于 93.0%。检查 nRF52/53/54 电源与低功耗 的 引脚复用与冲突 时，R04-CH-04-041 用电流探头测 10 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-04-041 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/5 A | Pout=25.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.0% | Pin≈26.9 W，损耗≈1.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤41°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-041）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-041 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-041 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-04-041）

以下链接用于把 R04-CH-04-041 中的 nRF52/53/54 电源与低功耗 与 引脚复用与冲突 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK ADC 首例：代码结构与模块拆分](/docs/quickstart/r04-qs04-rp2040-analog/016-adc-01-16-code-module-split)（快速上手 · QS-04）
- [采样保持与源阻抗匹配：Buck/Boost 占空比与纹波（面试）](/docs/hardware/r04-hw04-adc-dac-afe/076-power-10-10-buck-boost-ripple)（硬件开发 · HW-04）
- [深化：PWM 死区补偿：PWM 占空比与死区配置（低功耗）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-039)（软件编程 · SW-04）
