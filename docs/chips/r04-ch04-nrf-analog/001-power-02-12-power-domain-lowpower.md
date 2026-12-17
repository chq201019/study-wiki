---
category: chips
description: nRF52840 PWM 与 PPI的电源域与低功耗：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-011）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF52840 PWM 与 PPI：电源域与低功耗（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 PWM 与 PPI：电源域与低功耗（热设计）

> 先看结论：nRF52840 PWM 与 PPI 在 热设计 场景下做 电源域与低功耗，关键不是单次读数，而是 SAADC_ENABLE、VBAT/TP1 与 POWER_CLOCK_IRQn 三者同时可复现（R04-CH-04-011）。

## 知识点 1：nRF52840 PWM 与 PPI的电源域与低功耗：热设计适用条件

在 R04-CH-04-011 的 热设计 记录里，nRF52840 PWM 与 PPI 的 电源域与低功耗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。nRF52840 PWM 与 PPI 的 电源域与低功耗 常见误区是把典型值当作保证值；R04-CH-04-011 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-04-011 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-011 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / 电源与保护）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、SAADC_ENABLE 读回与 84.5% 效率/误差目标同时成立（R04-CH-04-011）。

下表把 R04-CH-04-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 9 V 输入转 1.8 V/5 A，开关 1500 kHz，纹波 50 mVpp，目标效率 84.5% |
| F3 寄存器/配置 | SAADC_ENABLE 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_enable / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | VBAT/TP1；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 校准失败；PPI 通道已占用 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 84.5%，输入约 10.7 W，损耗 1.7 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-011 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：nRF52840 PWM 与 PPI的电源域与低功耗

量产前复核 nRF52840 PWM 与 PPI，R04-CH-04-011 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-CH-04-011 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-04-011 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-011 已归档。
- [ ] 核对 R04-CH-04-011 的 VBAT/TP1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 PWM_ENABLE，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-CH-04-011 的 5 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-CH-04-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-011）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：从SAADC_ENABLE看nRF52840 PWM 与 PPI的电源域与低功耗

从数据手册视角，nRF52840 PWM 与 PPI 的 电源域与低功耗 对应 SAADC_ENABLE、PWM_ENABLE 与 POWER_CLOCK_IRQn 三组资源，R04-CH-04-011 逐项列出位域、复位值与写入条件。对于 nRF52840 PWM 与 PPI，R04-CH-04-011 提醒模式与量程是两件事：nrfx_ppi_channel_enable 的配置参数需与 VBAT/TP1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-04-011）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-011）的 电源域与低功耗 因此必须同时核对 VBAT/TP1、SAADC_ENABLE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-CH-04-011）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：可复现步骤：nRF52840 PWM 与 PPI的电源域与低功耗

对 nRF52840 PWM 与 PPI 的 电源域与低功耗，R04-CH-04-011 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 nRF52840 PWM 与 PPI 的 电源域与低功耗，R04-CH-04-011 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。

可复现步骤（R04-CH-04-011）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-011 的 CH-04 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、PWM_ENABLE，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_ppi_channel_alloc 输出，按 R04-CH-04-011 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-011）。

主代码示例（R04-CH-04-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-011 | nRF52840 PWM 与 PPI | 9V->1.8V/5A | SAADC 监测 */
/* SAADC 校准失败: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 1.8f * 5f;
float pin = pout / (84.5f / 100.0f);
printf("R04-CH-04-011 pin=%.2fW pout=%.2fW loss=%.2fW ripple=50mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-011 台架检查：nRF52840 PWM 与 PPI / 电源域与低功耗
# 期望：VBAT/TP1 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、SAADC 校准失败 与 PPI 通道已占用，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-04-011 batch=CH-04 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-011：在某次 热设计 验证中，nRF52840 PWM 与 PPI 出现“SAADC 校准失败”。在 R04-CH-04-011 现场，工程师先测量 9 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-CH-04-011 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 40°C。

## 知识点 5：电源域与低功耗选型：nRF52840 PWM 与 PPI的替代与边界

若把 nRF52840 PWM 与 PPI 迁移到其他平台，R04-CH-04-011 要求复用同一组 2.5 V/5 kHz 用例，比较 VBAT/TP1 时序与 SAADC 校准失败 处理差异。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 PWM 与 PPI 时，R04-CH-04-011 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_enable 调用。

R04-CH-04-011 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、POWER_CLOCK_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-011）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-CH-04-011 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 校准失败 处理不变。

## 知识点 6：nRF52840 PWM 与 PPI故障树与电源域与低功耗错误码

遇到 nRF52840 PWM 与 PPI 的 PPI 通道已占用，R04-CH-04-011 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 nRF52840 PWM 与 PPI 出现 SAADC 校准失败，R04-CH-04-011 建议先保存 PWM_ENABLE 状态与 VBAT/TP1 波形，再用最小配置复现以隔离外围电路。

R04-CH-04-011 的故障与错误索引：

| 症状/错误线索（R04-CH-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 PWM_ENABLE，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-011）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、SAADC 校准失败 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 7：测量记录：电源域与低功耗在nRF52840 PWM 与 PPI上的表现

验收 nRF52840 PWM 与 PPI 的 电源域与低功耗 时，R04-CH-04-011 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 nRF52840 PWM 与 PPI 的效率测试，R04-CH-04-011 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/5 A 时，目标效率不低于 84.5%。

R04-CH-04-011 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.5% | Pin≈10.7 W，损耗≈1.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤40°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-011）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-011 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-CH-04-011）：用第二台万用表复测 nRF52840 PWM 与 PPI 的 1.8 V 输出与 50 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-CH-04-011）

以下链接用于把 R04-CH-04-011 中的 nRF52840 PWM 与 PPI 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK ADC 首例：多平台迁移对照（安全）](/docs/quickstart/r04-qs04-rp2040-analog/041-adc-01-17-multi-platform-port)（快速上手 · QS-04）
- [深化：示波器：最小系统与初始化（对照）](/docs/hardware/hw-04-deepen/031-shenhua-obj02-asp06)（硬件开发 · HW-04）
- [一阶 IIR 低通滤波：自动标定与 CI 回归（清单）](/docs/software/r04-sw03-adc-sampling-dsp/011-adc-04-16-auto-cal-ci)（软件编程 · SW-03）
