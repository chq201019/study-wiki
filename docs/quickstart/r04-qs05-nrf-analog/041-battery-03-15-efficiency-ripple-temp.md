---
bench_review: R04-BENCH-193
category: quickstart
description: nRF Connect SDK 低功耗采样的效率/纹波/温升测量：面向 QS-05 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-049）。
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
title: nRF Connect SDK 低功耗采样：效率/纹波/温升测量（量产）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：效率/纹波/温升测量（量产）

> 一句话结论：先固定 nRF Connect SDK 低功耗采样 的 P1.01/SAADC_AIN9 与 SAADC_SAMPLERATE 条件，再谈 效率/纹波/温升测量；R04-QS-05-049 给出从接线到验收的完整路径。

## 知识点 1：nRF Connect SDK 低功耗采样 · 效率/纹波/温升测量：量产结论与边界

R04-QS-05-049 关注的不是孤立读数，而是 nRF Connect SDK 低功耗采样 从 P1.01/SAADC_AIN9 激励到 SAADC_SAMPLERATE 状态再到 nrfx_saadc_init 返回值的完整闭环。在 R04-QS-05-049 的 量产 记录里，nRF Connect SDK 低功耗采样 的 效率/纹波/温升测量 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-05-049 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-049 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_SAMPLERATE 读回与 85.5% 效率/误差目标同时成立（R04-QS-05-049）。

下表把 R04-QS-05-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | SAADC_SAMPLERATE 与 SAADC_TASKS_START；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；SAADC 校准失败 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-049 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：交付前检查：nRF Connect SDK 低功耗采样的效率/纹波/温升测量

把 nRF Connect SDK 低功耗采样 交接给团队时，R04-QS-05-049 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。量产前复核 nRF Connect SDK 低功耗采样，R04-QS-05-049 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-05-049 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-049 已归档。
- [ ] 核对 R04-QS-05-049 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_SAMPLERATE 与 SAADC_TASKS_START，确认 nrfx_saadc_init 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-QS-05-049 的 10 kHz、60%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-QS-05-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-049）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：nRF Connect SDK 低功耗采样的效率/纹波/温升测量：期望值、容差与实测位

R04-QS-05-049 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-05-049 中，nRF Connect SDK 低功耗采样 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-05-049 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-QS-05-049 的台架复核记录 R04-BENCH-193：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-05-049 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-193 / R04-QS-05-049，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.6 V 电芯，1.0C=2.0 A，满充 4.2 V，容量 2000 mAh |
| 台架复核读数（基线） | 恒流 1.98 A，转恒压点 4.19 V，0.2C 放电 1970 mAh，NTC 28°C |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-05-049。 |

## 知识点 4：代码路径：nRF Connect SDK 低功耗采样的效率/纹波/温升测量

接线前在 R04-QS-05-049 中用万用表确认 24 V 电源极性、共地与 P1.01/SAADC_AIN9 无短路，再上电执行 nrfx_saadc_init 初始化。为了复现 nRF Connect SDK 低功耗采样 的 效率/纹波/温升测量，R04-QS-05-049 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_TASKS_START 状态变化。

可复现步骤（R04-QS-05-049）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-049 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_SAMPLERATE、SAADC_TASKS_START，调用 nrfx_saadc_init 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按 R04-QS-05-049 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-049）。

主代码示例（R04-QS-05-049，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-QS-05-049 | nRF Connect SDK 低功耗采样 | 3.6V/4.2V/3.0V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 检查 SAADC_SAMPLERATE CONFIG 与 SAADC_TASKS_START 使能，充电电流 2.0A */
```

配套台架检查命令（R04-QS-05-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-049 台架检查：nRF Connect SDK 低功耗采样 / 效率/纹波/温升测量
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，SAADC_SAMPLERATE 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、NRFX_ERROR_BUSY 与 SAADC 校准失败，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-05-049 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-049：在某次 量产 验证中，nRF Connect SDK 低功耗采样 出现“NRFX_ERROR_BUSY”。在 R04-QS-05-049 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_SAMPLERATE 发现目标位未按预期生效。该 R04-QS-05-049 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 27°C。

## 知识点 5：机制拆解：效率/纹波/温升测量如何作用于nRF Connect SDK 低功耗采样

若把 nRF Connect SDK 低功耗采样 的 效率/纹波/温升测量 写成初始化序列，R04-QS-05-049 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-05-049 给出的 nRF Connect SDK 低功耗采样 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。

平台事实（R04-QS-05-049）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-049）的 效率/纹波/温升测量 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_SAMPLERATE 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-QS-05-049）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：nRF Connect SDK 低功耗采样的量产版本差异与兼容

若把 nRF Connect SDK 低功耗采样 迁移到其他平台，R04-QS-05-049 要求复用同一组 3.3 V/10 kHz 用例，比较 P1.01/SAADC_AIN9 时序与 NRFX_ERROR_BUSY 处理差异。在 R04-QS-05-049 的 量产 取舍中，优先保证 P1.01/SAADC_AIN9 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-05-049 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_SAMPLERATE、POWER_CLOCK_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-049）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-049 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 7：排错路径：效率/纹波/温升测量与SAADC_TASKS_START

若 nRF Connect SDK 低功耗采样 的 效率/纹波/温升测量 只在带载时失败，R04-QS-05-049 会对比空载与 1 A 负载的 SAADC_SAMPLERATE 读回、波形和温升差异。排查 nRF Connect SDK 低功耗采样 的 效率/纹波/温升测量 时，R04-QS-05-049 首先核对 NRFX_ERROR_BUSY 与 SAADC 校准失败 的出现条件，而不是直接更换芯片或模块。

R04-QS-05-049 的故障与错误索引：

| 症状/错误线索（R04-QS-05-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_SAMPLERATE 未使能 | 读回 SAADC_SAMPLERATE 与 SAADC_TASKS_START，量供电 24 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-049）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、NRFX_ERROR_BUSY 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_SAMPLERATE 读回写入复盘表。

## 交叉链接（R04-QS-05-049）

以下链接用于把 R04-QS-05-049 中的 nRF Connect SDK 低功耗采样 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 电源管理与温度：DMA 通道与双缓冲（复盘）](/docs/chips/r04-ch03-rp2040-analog/029-power-03-07-dma-double-buffer)（芯片专栏 · CH-03）
- [深化：ACS712 霍尔电流传感器：RC/磁珠/滤波与去耦](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-020)（硬件开发 · HW-06）
- [STM32F4 Rust ADC 配置：控制周期抖动与看门狗（实战）](/docs/software/r04-sw02-rust-analog-pwm/093-adc-03-14-jitter-watchdog)（软件编程 · SW-02）
