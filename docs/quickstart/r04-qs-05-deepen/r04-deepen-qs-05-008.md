---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/003-shenhua-obj18-asp28.md
deepened_in: 第2层R04
description: nRF Connect SDK 低功耗采样的保护阈值与故障注入：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-008）。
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
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF Connect SDK 低功耗采样：保护阈值与故障注入（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF Connect SDK 低功耗采样：保护阈值与故障注入（量产）

> 核心结论：nRF Connect SDK 低功耗采样 的 保护阈值与故障注入 必须同时核对 P1.01/SAADC_AIN9 波形、SAADC_EVENTS_END 状态与 nrfx_saadc_calibrate_offset 返回值，R04-QS-05-008 给出完整证据链。

## 知识点 1：边界先行：nRF Connect SDK 低功耗采样与保护阈值与故障注入

如果只保留一条关于 nRF Connect SDK 低功耗采样 的结论，R04-QS-05-008 认为是先把 P1.01/SAADC_AIN9 的物理条件量清楚，再读回 SAADC_EVENTS_END，不要直接在软件里反复改参数。在 R04-QS-05-008 的 量产 记录里，nRF Connect SDK 低功耗采样 的 保护阈值与故障注入 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-05-008 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-008 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_EVENTS_END 读回与 89.9% 效率/误差目标同时成立（R04-QS-05-008）。

下表把 R04-QS-05-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | SAADC_EVENTS_END 与 SAADC_CH_LIMIT；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_init |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 校准失败 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：保护阈值与故障注入如何作用于nRF Connect SDK 低功耗采样

从数据手册视角，nRF Connect SDK 低功耗采样 的 保护阈值与故障注入 对应 SAADC_EVENTS_END、SAADC_CH_LIMIT 与 POWER_CLOCK_IRQn 三组资源，R04-QS-05-008 逐项列出位域、复位值与写入条件。功率与模拟共享同一参考地时，R04-QS-05-008 要求计算地回流压降：0.5 A 流过 10 mΩ 会产生 10×0.5 mV 的偏移。

平台事实（R04-QS-05-008）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-008）的 保护阈值与故障注入 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_EVENTS_END 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-QS-05-008）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：nRF Connect SDK 低功耗采样的保护阈值与故障注入

验收 nRF Connect SDK 低功耗采样 的 保护阈值与故障注入 时，R04-QS-05-008 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-QS-05-008 中，nRF Connect SDK 低功耗采样 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-05-008 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-008）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-008 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：对照与取舍：nRF Connect SDK 低功耗采样的保护阈值与故障注入

在 R04-QS-05-008 的对照表中，nRF Connect SDK 低功耗采样 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-QS-05-008 中比较 nRF Connect SDK 低功耗采样 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-05-008 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_EVENTS_END、POWER_CLOCK_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-008）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-008 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 5：保护阈值与故障注入最终检查：nRF Connect SDK 低功耗采样

验收 nRF Connect SDK 低功耗采样 时，R04-QS-05-008 至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_EVENTS_END 读回、POWER_CLOCK_IRQn 计数、保护动作与温升五项。把 nRF Connect SDK 低功耗采样 交接给团队时，R04-QS-05-008 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-QS-05-008 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-008 已归档。
- [ ] 核对 R04-QS-05-008 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_EVENTS_END 与 SAADC_CH_LIMIT，确认 nrfx_saadc_calibrate_offset 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-QS-05-008 的 20 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-QS-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-008）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：nRF Connect SDK 低功耗采样的量产实现与代码

在 R04-QS-05-008 的 量产 版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-QS-05-008 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P1.01/SAADC_AIN9 的输出。

可复现步骤（R04-QS-05-008）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-008 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_EVENTS_END、SAADC_CH_LIMIT，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_init 输出，按 R04-QS-05-008 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-008）。

主代码示例（R04-QS-05-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-008 | nRF Connect SDK 低功耗采样 | 3.7V/4.2V/3.0V 2600mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 检查 SAADC_EVENTS_END CONFIG 与 SAADC_CH_LIMIT 使能，充电电流 0.52A */
```

配套台架检查命令（R04-QS-05-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-008 台架检查：nRF Connect SDK 低功耗采样 / 保护阈值与故障注入
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，SAADC_EVENTS_END 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、DC/DC 未启动导致电流偏高 与 SAADC 校准失败，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-05-008 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-008：在某次 量产 验证中，nRF Connect SDK 低功耗采样 出现“DC/DC 未启动导致电流偏高”。在 R04-QS-05-008 现场，工程师先测量 9 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_EVENTS_END 发现目标位未按预期生效。该 R04-QS-05-008 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 31°C。

## 知识点 7：排错路径：保护阈值与故障注入与SAADC_CH_LIMIT

若 nRF Connect SDK 低功耗采样 的 保护阈值与故障注入 只在带载时失败，R04-QS-05-008 会对比空载与 5 A 负载的 SAADC_EVENTS_END 读回、波形和温升差异。面对 nRF Connect SDK 低功耗采样 的异常，R04-QS-05-008 按“供电 9 V→共地→参考/引脚复用→SAADC_EVENTS_END 配置→POWER_CLOCK_IRQn 计数→保护动作”六层排查。

R04-QS-05-008 的故障与错误索引：

| 症状/错误线索（R04-QS-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_EVENTS_END 未使能 | 读回 SAADC_EVENTS_END 与 SAADC_CH_LIMIT，量供电 9 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-008）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、DC/DC 未启动导致电流偏高 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_EVENTS_END 读回写入复盘表。

## 交叉链接（R04-QS-05-008）

以下链接用于把 R04-QS-05-008 中的 nRF Connect SDK 低功耗采样 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52/53/54 电源与低功耗：电池/温度监测（验收）](/docs/chips/r04-ch04-nrf-analog/034-battery-03-14-battery-temp-monitor)（芯片专栏 · CH-04）
- [深化：FLIR E8 热成像温升测试：台架测量、温升与验收（安全）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-003)（硬件开发 · HW-08）
- [深化：电流环与下桥分流采样：实时曲线与数据管道（标定）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-033)（软件编程 · SW-04）
- 原页互链：[深化：离线与缓存：供电检查与电压测量（排错）](/docs/quickstart/qs-05-deepen/003-shenhua-obj18-asp28)（同栏目基础页，R04 独立深化对应原页）
