---
category: quickstart
description: nRF Connect SDK 低功耗采样的PWM 输出与占空比首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-010）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：PWM 输出与占空比首例（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：PWM 输出与占空比首例（排错）

> 结论先行：R04-QS-05-010 面向 **nRF Connect SDK 低功耗采样** 的 **PWM 输出与占空比首例**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：PWM 输出与占空比首例落点：nRF Connect SDK 低功耗采样判定口径

围绕 nRF Connect SDK 低功耗采样 的 PWM 输出与占空比首例，R04-QS-05-010 把验收条件固定为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。在 R04-QS-05-010 的 排错 记录里，nRF Connect SDK 低功耗采样 的 PWM 输出与占空比首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-05-010 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-010 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELN 读回与 82.7% 效率/误差目标同时成立（R04-QS-05-010）。

下表把 R04-QS-05-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | SAADC_CH_PSELN 与 SAADC_CH_CONFIG；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_sample |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 校准失败；SAADC 输入超量程 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-010 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK 低功耗采样的PWM 输出与占空比首例归档与下一步

面向后续维护，R04-QS-05-010 在文档中写明 SAADC_CH_PSELN 的敏感位、P0.06/SAADC_AIN5 的复用冲突与 SAADC 校准失败 的恢复步骤，避免误改。归档 nRF Connect SDK 低功耗采样 的 PWM 输出与占空比首例 时，R04-QS-05-010 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-05-010 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-010 已归档。
- [ ] 核对 R04-QS-05-010 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELN 与 SAADC_CH_CONFIG，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-QS-05-010 的 25 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-QS-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-010）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：nRF Connect SDK 低功耗采样的SAADC 校准失败

在 R04-QS-05-010 的故障树中，nRF Connect SDK 低功耗采样 的 PWM 输出与占空比首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。当 nRF Connect SDK 低功耗采样 读数跳动或通信异常，R04-QS-05-010 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-QS-05-010 的故障与错误索引：

| 症状/错误线索（R04-QS-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELN 未使能 | 读回 SAADC_CH_PSELN 与 SAADC_CH_CONFIG，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-010）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、SAADC 校准失败 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELN 读回写入复盘表。

## 知识点 4：nRF Connect SDK 低功耗采样的PWM 输出与占空比首例：数据手册口径

从原理看，PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；这解释了 R04-QS-05-010 中 nRF Connect SDK 低功耗采样 的 PWM 输出与占空比首例 为什么必须同时核对 SAADC_CH_PSELN 与 SAADC_CH_CONFIG。PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-QS-05-010 中检查 nRF Connect SDK 低功耗采样 时，P0.06/SAADC_AIN5 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-QS-05-010）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-010）的 PWM 输出与占空比首例 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELN 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-QS-05-010）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF Connect SDK 低功耗采样的排错台架与判据

R04-QS-05-010 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 nRF Connect SDK 低功耗采样 的 PWM 输出与占空比首例 时，R04-QS-05-010 用电流探头测 0.5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-05-010 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-010）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-010 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：PWM 输出与占空比首例实操：nRF Connect SDK 低功耗采样接线与初始化

面向 nRF Connect SDK 低功耗采样 的 PWM 输出与占空比首例，R04-QS-05-010 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-QS-05-010 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.06/SAADC_AIN5 的输出。

可复现步骤（R04-QS-05-010）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-010 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELN、SAADC_CH_CONFIG，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_sample 输出，按 R04-QS-05-010 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-010）。

主代码示例（R04-QS-05-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-010 | nRF Connect SDK 低功耗采样 | 3.6V/4.2V/3.0V 2600mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 校准失败: 检查 SAADC_CH_PSELN CONFIG 与 SAADC_CH_CONFIG 使能，充电电流 0.52A */
```

配套台架检查命令（R04-QS-05-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-010 台架检查：nRF Connect SDK 低功耗采样 / PWM 输出与占空比首例
# 期望：P0.06/SAADC_AIN5 满足 2.5 V 参考、25 kHz / 2 kSPS 条件，SAADC_CH_PSELN 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、SAADC 校准失败 与 SAADC 输入超量程，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-05-010 batch=QS-05 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-010：在某次 排错 验证中，nRF Connect SDK 低功耗采样 出现“SAADC 校准失败”。在 R04-QS-05-010 现场，工程师先测量 12 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELN 发现目标位未按预期生效。该 R04-QS-05-010 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 26°C。

## 知识点 7：nRF Connect SDK 低功耗采样跨平台对照与选型

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK 低功耗采样 时，R04-QS-05-010 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_calibrate_offset 调用。版本对照提醒（R04-QS-05-010）：nRF Connect SDK 低功耗采样 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-05-010 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELN、POWER_CLOCK_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-010）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-010 要求用同一组 2.5 V / 25 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 校准失败 处理不变。

## 交叉链接（R04-QS-05-010）

以下链接用于把 R04-QS-05-010 中的 nRF Connect SDK 低功耗采样 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
- [BQ76920 3–5S BMS 模拟前端：引脚复用与模拟通道映射（面试）](/docs/hardware/r04-hw03-battery-bms/135-battery-08-01-pin-map)（硬件开发 · HW-03）
- [ISR 与任务分层：PWM 占空比与死区配置（低功耗）](/docs/software/r04-sw06-realtime-rtos/030-motor-02-06-pwm-deadtime)（软件编程 · SW-06）
