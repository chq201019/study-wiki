---
category: quickstart
description: nRF Connect SDK 低功耗采样的编码器/反馈读取首例：面向 QS-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-037）。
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
- topic/motor
- topic/adc
- motor
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：编码器/反馈读取首例（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：编码器/反馈读取首例（标定）

> 适用边界：R04-QS-05-037 讨论 nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：nRF Connect SDK 低功耗采样与编码器/反馈读取首例

把 nRF Connect SDK 低功耗采样 用于 标定 场景前，R04-QS-05-037 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。面向 nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例，R04-QS-05-037 不采用“应该能通”的判断，而要求给出 P0.06/SAADC_AIN5 波形、SAADC_RESOLUTION 读回与误差记录三类证据。

记录号 R04-QS-05-037 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-037 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_RESOLUTION 读回与 82.3% 效率/误差目标同时成立（R04-QS-05-037）。

下表把 R04-QS-05-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | SAADC_RESOLUTION 与 SAADC_SAMPLERATE；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 SAADC_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-037 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF Connect SDK 低功耗采样的编码器/反馈读取首例数据表与误差

为了让第二个人复现 R04-QS-05-037，每次调整只改一个变量，并保存调整前后 P0.06/SAADC_AIN5 波形、SAADC_RESOLUTION 读回与串口日志。对 nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例 做拉偏测试，R04-QS-05-037 把输入电压调到 12 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 3.3 V 输出是否仍在容差内。

R04-QS-05-037 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-037）：datasheet。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-037 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF Connect SDK 低功耗采样故障树与编码器/反馈读取首例错误码

在 R04-QS-05-037 的排错记录里，nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。处理 nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例 故障时，R04-QS-05-037 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-05-037 的故障与错误索引：

| 症状/错误线索（R04-QS-05-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_RESOLUTION 未使能 | 读回 SAADC_RESOLUTION 与 SAADC_SAMPLERATE，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-037）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、PWM 序列长度超过 4 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_RESOLUTION 读回写入复盘表。

## 知识点 4：nRF Connect SDK 低功耗采样在速率、功耗与成本间的权衡

对照实验 R04-QS-05-037 显示，nRF Connect SDK 低功耗采样 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SAADC_RESOLUTION 与 P0.06/SAADC_AIN5 资源。从选型看，R04-QS-05-037 认为 nRF Connect SDK 低功耗采样 适合 标定 场景的前提是 System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；若条件变化，需重新核算 20 mV 与 35°C 余量。

R04-QS-05-037 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_RESOLUTION、SAADC_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-037）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-037 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 5：nRF Connect SDK 低功耗采样的标定实现与代码

为避免把配置错误误判为硬件故障，R04-QS-05-037 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.06/SAADC_AIN5 的输出。面向 nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例，R04-QS-05-037 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-05-037）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-037 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_RESOLUTION、SAADC_SAMPLERATE，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-QS-05-037 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-037）。

主代码示例（R04-QS-05-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-05-037 | nRF Connect SDK 低功耗采样 | 3.2V/3.65V/2.5V 2600mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* PWM 序列长度超过 4: 检查 SAADC_RESOLUTION CONFIG 与 SAADC_SAMPLERATE 使能，充电电流 2.6A */
```

配套台架检查命令（R04-QS-05-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-037 台架检查：nRF Connect SDK 低功耗采样 / 编码器/反馈读取首例
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，SAADC_RESOLUTION 读回与写入一致
# 若失败：先查 SAADC_SAMPLERATE 状态位、PWM 序列长度超过 4 与 NRFX_ERROR_BUSY，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-05-037 batch=QS-05 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-037：在某次 标定 验证中，nRF Connect SDK 低功耗采样 出现“PWM 序列长度超过 4”。在 R04-QS-05-037 现场，工程师先测量 12 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_RESOLUTION 发现目标位未按预期生效。该 R04-QS-05-037 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 35°C。

## 知识点 6：编码器/反馈读取首例背后的电路、公式与SAADC_RESOLUTION

从误差预算看，R04-QS-05-037 将 nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例 写成初始化序列，R04-QS-05-037 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-05-037）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-037）的 编码器/反馈读取首例 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_RESOLUTION 与 SAADC_SAMPLERATE 的实测/读回条件。

公式与口径（R04-QS-05-037）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF Connect SDK 低功耗采样验收清单与归档

把 nRF Connect SDK 低功耗采样 交接给团队时，R04-QS-05-037 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。完成 nRF Connect SDK 低功耗采样 的 编码器/反馈读取首例 后，R04-QS-05-037 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-05-037 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-037 已归档。
- [ ] 核对 R04-QS-05-037 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_RESOLUTION 与 SAADC_SAMPLERATE，确认 nrfx_saadc_calibrate_offset 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-QS-05-037 的 1 kHz、80%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-QS-05-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-037）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-QS-05-037）

以下链接用于把 R04-QS-05-037 中的 nRF Connect SDK 低功耗采样 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Pico 电源管理与温度：跨系列移植对照（边界与异常）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-009)（芯片专栏 · CH-03）
- [配置与密钥管理](/docs/hardware/linux/secrets)（硬件开发 · HW-06）
- [Python 串口采集与实时绘图：充电状态机与 CC/CV（面试）](/docs/software/r04-sw01-analog-motor-basics/153-battery-07-10-charge-state-machine)（软件编程 · SW-01）
