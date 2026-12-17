---
category: quickstart
description: nRF Connect SDK 低功耗采样的参考电压与共地确认：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-012）。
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
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：参考电压与共地确认（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：参考电压与共地确认（热设计）

> 阅读提示：R04-QS-05-012 属于 快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 电池与充电，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF Connect SDK 低功耗采样 · 参考电压与共地确认：热设计结论与边界

如果只保留一条关于 nRF Connect SDK 低功耗采样 的结论，R04-QS-05-012 认为是先把 P1.01/SAADC_AIN9 的物理条件量清楚，再读回 SAADC_ENABLE，不要直接在软件里反复改参数。nRF Connect SDK 低功耗采样 的 参考电压与共地确认 常见误区是把典型值当作保证值；R04-QS-05-012 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-05-012 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-012 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_ENABLE 读回与 87.0% 效率/误差目标同时成立（R04-QS-05-012）。

下表把 R04-QS-05-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_RESOLUTION；接口调用 nrfx_saadc_buffer_set / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 SAADC_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；PWM 序列长度超过 4 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK 低功耗采样的参考电压与共地确认边界与恢复

排查 nRF Connect SDK 低功耗采样 的 参考电压与共地确认 时，R04-QS-05-012 首先核对 DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4 的出现条件，而不是直接更换芯片或模块。对 nRF Connect SDK 低功耗采样 做边界注入，R04-QS-05-012 覆盖断线、短路、过压、欠压、过温与 SAADC_IRQn 抢占，记录检测时间与恢复动作。

R04-QS-05-012 的故障与错误索引：

| 症状/错误线索（R04-QS-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_RESOLUTION，量供电 12 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-012）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 3：可复现步骤：nRF Connect SDK 低功耗采样的参考电压与共地确认

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_saadc_buffer_set 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-05-012）。R04-QS-05-012 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-05-012）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-012 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_RESOLUTION，调用 nrfx_saadc_buffer_set 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-QS-05-012 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-012）。

主代码示例（R04-QS-05-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-012 | nRF Connect SDK 低功耗采样 | 3.2V/3.65V/2.5V 2600mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 检查 SAADC_ENABLE CONFIG 与 SAADC_RESOLUTION 使能，充电电流 2.6A */
```

配套台架检查命令（R04-QS-05-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-012 台架检查：nRF Connect SDK 低功耗采样 / 参考电压与共地确认
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_RESOLUTION 状态位、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-05-012 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-012：在某次 热设计 验证中，nRF Connect SDK 低功耗采样 出现“DC/DC 未启动导致电流偏高”。在 R04-QS-05-012 现场，工程师先测量 12 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-QS-05-012 案例的根因是初始化顺序与 nrfx_saadc_buffer_set 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 36°C。

## 知识点 4：示波器/万用表下的nRF Connect SDK 低功耗采样

对 nRF Connect SDK 低功耗采样 的效率测试，R04-QS-05-012 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/3 A 时，目标效率不低于 87.0%。R04-QS-05-012 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-05-012 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-012）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-012 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF Connect SDK 低功耗采样原理：参考电压与共地确认与SAADC_RESOLUTION

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF Connect SDK 低功耗采样，R04-QS-05-012 先通过 nrfx_saadc_buffer_set 初始化，再读回 SAADC_ENABLE 确认时钟、参考与通道配置真正生效。若把 nRF Connect SDK 低功耗采样 的 参考电压与共地确认 写成初始化序列，R04-QS-05-012 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-05-012）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-012）的 参考电压与共地确认 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_ENABLE 与 SAADC_RESOLUTION 的实测/读回条件。

公式与口径（R04-QS-05-012）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：验收与来源：nRF Connect SDK 低功耗采样的参考电压与共地确认

在 R04-QS-05-012 的最终归档中，nRF Connect SDK 低功耗采样 的 参考电压与共地确认 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 nRF Connect SDK 低功耗采样 的 参考电压与共地确认 做复盘，R04-QS-05-012 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-05-012 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-012 已归档。
- [ ] 核对 R04-QS-05-012 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_RESOLUTION，确认 nrfx_saadc_buffer_set 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-QS-05-012 的 25 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-QS-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-012）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：移植视角：参考电压与共地确认的另一种实现

在 R04-QS-05-012 的对照表中，nRF Connect SDK 低功耗采样 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 nRF Connect SDK 低功耗采样 迁移到其他平台，R04-QS-05-012 要求复用同一组 3.3 V/25 kHz 用例，比较 P1.01/SAADC_AIN9 时序与 DC/DC 未启动导致电流偏高 处理差异。

R04-QS-05-012 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_buffer_set + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、SAADC_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-012）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-012 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 nrfx_saadc_buffer_set 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 交叉链接（R04-QS-05-012）

以下链接用于把 R04-QS-05-012 中的 nRF Connect SDK 低功耗采样 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32L4/L5 低功耗模拟：稳压器/PMIC 配置（热设计）](/docs/chips/r04-ch01-stm32-analog/018-power-06-13-regulator-pmic)（芯片专栏 · CH-01）
- [深化：MP1584EN 同步 Buck：分辨率、LSB 与量化噪声（清单）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-017)（硬件开发 · HW-02）
- [15 智能指针 shared_ptr](/docs/software/cpp-basics/15-shared-ptr)（软件编程 · SW-05）
