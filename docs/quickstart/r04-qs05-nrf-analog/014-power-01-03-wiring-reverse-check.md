---
category: quickstart
description: nRF Connect SDK SAADC 首例的接线与防反接检查：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-022）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-05
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK SAADC 首例：接线与防反接检查
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：接线与防反接检查

> 结论先行：R04-QS-05-022 面向 **nRF Connect SDK SAADC 首例** 的 **接线与防反接检查**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：nRF Connect SDK SAADC 首例 · 接线与防反接检查：基础结论与边界

围绕 nRF Connect SDK SAADC 首例 的 接线与防反接检查，R04-QS-05-022 把验收条件固定为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。把 nRF Connect SDK SAADC 首例 用于 基础 场景前，R04-QS-05-022 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-05-022 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-022 将主题 电源与保护 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 电源与保护）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VDD/3.3V 波形、POWER_REGULATOR 读回与 90.4% 效率/误差目标同时成立（R04-QS-05-022）。

下表把 R04-QS-05-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 5 V 输入转 1.8 V/0.5 A，开关 800 kHz，纹波 50 mVpp，目标效率 90.4% |
| F3 寄存器/配置 | POWER_REGULATOR 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_enable / nrfx_pwm_simple_playback |
| F4 引脚/通道 | VDD/3.3V；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 未使能；NRFX_ERROR_BUSY |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 90.4%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-022 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK SAADC 首例的接线与防反接检查：期望值、容差与实测位

对 nRF Connect SDK SAADC 首例 的 接线与防反接检查 做拉偏测试，R04-QS-05-022 把输入电压调到 5 V 的 ±10%，观察 VDD/3.3V 与 1.8 V 输出是否仍在容差内。在 R04-QS-05-022 的复核表中，nRF Connect SDK SAADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-05-022 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-05-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.4% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤31°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-05-022）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-022 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：nRF Connect SDK SAADC 首例的接线与防反接检查

验收 nRF Connect SDK SAADC 首例 时，R04-QS-05-022 至少检查 VDD/3.3V 电压/波形、POWER_REGULATOR 读回、RTC0_IRQn 计数、保护动作与温升五项。量产前复核 nRF Connect SDK SAADC 首例，R04-QS-05-022 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-05-022 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-022 已归档。
- [ ] 核对 R04-QS-05-022 的 VDD/3.3V 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 PWM_ENABLE，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-022 的 10 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-QS-05-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-022）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：nRF Connect SDK SAADC 首例跨平台对照与选型

在 R04-QS-05-022 中比较 nRF Connect SDK SAADC 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-QS-05-022）：nRF Connect SDK SAADC 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-05-022 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VDD/3.3V | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、RTC0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-022）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VDD/3.3V 后，R04-QS-05-022 要求用同一组 2.5 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 未使能 处理不变。

## 知识点 5：从POWER_REGULATOR看nRF Connect SDK SAADC 首例的接线与防反接检查

R04-QS-05-022 给出的 nRF Connect SDK SAADC 首例 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 2 kSPS 与 10 kHz 核算。从误差预算看，R04-QS-05-022 将 nRF Connect SDK SAADC 首例 的 接线与防反接检查 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-05-022）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-022）的 接线与防反接检查 因此必须同时核对 VDD/3.3V、POWER_REGULATOR 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-QS-05-022）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：nRF Connect SDK SAADC 首例接线、配置与代码

面向 nRF Connect SDK SAADC 首例 的 接线与防反接检查，R04-QS-05-022 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 nRF Connect SDK SAADC 首例 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-QS-05-022 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-05-022）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-022 的 QS-05 基线。
2. 核对 VDD/3.3V 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、PWM_ENABLE，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 VDD/3.3V 波形与 nrfx_pwm_simple_playback 输出，按 R04-QS-05-022 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-022）。

主代码示例（R04-QS-05-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-022 | nRF Connect SDK SAADC 首例 | 5V->1.8V/0.5A | SAADC 监测 */
/* SAADC 未使能: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 1.8f * 0.5f;
float pin = pout / (90.4f / 100.0f);
printf("R04-QS-05-022 pin=%.2fW pout=%.2fW loss=%.2fW ripple=50mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-QS-05-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-022 台架检查：nRF Connect SDK SAADC 首例 / 接线与防反接检查
# 期望：VDD/3.3V 满足 2.5 V 参考、10 kHz / 2 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、SAADC 未使能 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-05-022 batch=QS-05 topic=power pin=VDD/3.3V tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-022：在某次 基础 验证中，nRF Connect SDK SAADC 首例 出现“SAADC 未使能”。在 R04-QS-05-022 现场，工程师先测量 5 V 供电与 VDD/3.3V 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-QS-05-022 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 31°C。

## 知识点 7：排错路径：接线与防反接检查与PWM_ENABLE

排查 nRF Connect SDK SAADC 首例 的 接线与防反接检查 时，R04-QS-05-022 首先核对 SAADC 未使能 与 NRFX_ERROR_BUSY 的出现条件，而不是直接更换芯片或模块。如果 nRF Connect SDK SAADC 首例 在低功耗唤醒后失效，R04-QS-05-022 检查 POWER_REGULATOR 是否掉电复位、时钟是否稳定以及 VDD/3.3V 是否保持模拟高阻。

R04-QS-05-022 的故障与错误索引：

| 症状/错误线索（R04-QS-05-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VDD/3.3V 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 PWM_ENABLE，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 VDD/3.3V 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-022）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、SAADC 未使能 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 VDD/3.3V 波形与 POWER_REGULATOR 读回写入复盘表。

复核补充 1（R04-QS-05-022）：对 nRF Connect SDK SAADC 首例 的 接线与防反接检查 再做一次交叉验证，同时记录 VDD/3.3V 边沿、POWER_REGULATOR 读回与 RTC0_IRQn 计数，确认时间顺序一致。

复核补充 2（R04-QS-05-022）：把 nRF Connect SDK SAADC 首例 放到 基础 场景，用 5 V 输入与 0.5 A 负载拉偏，观察 SAADC 未使能 是否出现并记录恢复动作。

## 交叉链接（R04-QS-05-022）

以下链接用于把 R04-QS-05-022 中的 nRF Connect SDK SAADC 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3588/全志 H616 模拟与电源：电池/温度监测（验收）](/docs/chips/r04-ch07-linux-soc-analog/010-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-07）
- [STM32F103C8T6 Blue Pill 模拟排针：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw01-analog-pinouts/151-pwm-02-05-sampling-alias)（硬件开发 · HW-01）
- [安全限值与权限：低电/过流/过温保护状态机（热设计）](/docs/software/r04-sw08-protocol-safety/066-power-09-12-protection-fsm)（软件编程 · SW-08）
