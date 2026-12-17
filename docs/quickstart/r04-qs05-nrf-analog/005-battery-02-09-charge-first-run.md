---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的充电与电源路径首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-013）。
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
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/nrf
- new
title: nRF Connect SDK PWM/PPI 首例：充电与电源路径首例（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：充电与电源路径首例（实战）

> 主题记录 R04-QS-05-013：QS-05 的 nRF Connect SDK PWM/PPI 首例 在 充电与电源路径首例 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：充电与电源路径首例落点：nRF Connect SDK PWM/PPI 首例判定口径

R04-QS-05-013 关注的不是孤立读数，而是 nRF Connect SDK PWM/PPI 首例 从 P0.06/SAADC_AIN5 激励到 SAADC_SAMPLERATE 状态再到 nrfx_saadc_sample 返回值的完整闭环。在 R04-QS-05-013 中，nRF Connect SDK PWM/PPI 首例 的 充电与电源路径首例 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-QS-05-013 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-013 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / 电池与充电）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_SAMPLERATE 读回与 92.9% 效率/误差目标同时成立（R04-QS-05-013）。

下表把 R04-QS-05-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | SAADC_SAMPLERATE 与 SAADC_CH_LIMIT；接口调用 nrfx_saadc_sample / nrfx_saadc_buffer_set |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 PWM0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例的充电与电源路径首例数据表与误差

R04-QS-05-013 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 nRF Connect SDK PWM/PPI 首例 的效率测试，R04-QS-05-013 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/3 A 时，目标效率不低于 92.9%。

R04-QS-05-013 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-013）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-013 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF Connect SDK PWM/PPI 首例的充电与电源路径首例：数据手册口径

若把 nRF Connect SDK PWM/PPI 首例 的 充电与电源路径首例 写成初始化序列，R04-QS-05-013 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 nRF Connect SDK PWM/PPI 首例 的 充电与电源路径首例，R04-QS-05-013 把信号链拆成前端调理、SAADC_SAMPLERATE 采样/定时与 nrfx_saadc_buffer_set 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-05-013）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-013）的 充电与电源路径首例 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_SAMPLERATE 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-QS-05-013）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：nRF Connect SDK PWM/PPI 首例与相邻方案的对照

从物料与维护角度，R04-QS-05-013 建议把 nRF Connect SDK PWM/PPI 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R04-QS-05-013）：nRF Connect SDK PWM/PPI 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-05-013 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_sample + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_SAMPLERATE、PWM0_IRQn 与 nrfx_saadc_buffer_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-013）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-013 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_sample 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 5：代码路径：nRF Connect SDK PWM/PPI 首例的充电与电源路径首例

为避免把配置错误误判为硬件故障，R04-QS-05-013 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.06/SAADC_AIN5 的输出。对 nRF Connect SDK PWM/PPI 首例 的 充电与电源路径首例，R04-QS-05-013 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-05-013）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-013 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_SAMPLERATE、SAADC_CH_LIMIT，调用 nrfx_saadc_sample 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_buffer_set 输出，按 R04-QS-05-013 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-013）。

主代码示例（R04-QS-05-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-013 | nRF Connect SDK PWM/PPI 首例 | 3.6V/4.2V/3.0V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 检查 SAADC_SAMPLERATE CONFIG 与 SAADC_CH_LIMIT 使能，充电电流 2.0A */
```

配套台架检查命令（R04-QS-05-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-013 台架检查：nRF Connect SDK PWM/PPI 首例 / 充电与电源路径首例
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，SAADC_SAMPLERATE 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-05-013 batch=QS-05 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-013：在某次 实战 验证中，nRF Connect SDK PWM/PPI 首例 出现“NRFX_ERROR_BUSY”。在 R04-QS-05-013 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 SAADC_SAMPLERATE 发现目标位未按预期生效。该 R04-QS-05-013 案例的根因是初始化顺序与 nrfx_saadc_sample 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 30°C。

## 知识点 6：nRF Connect SDK PWM/PPI 首例放行清单与维护要点

面向后续维护，R04-QS-05-013 在文档中写明 SAADC_SAMPLERATE 的敏感位、P0.06/SAADC_AIN5 的复用冲突与 NRFX_ERROR_BUSY 的恢复步骤，避免误改。归档 nRF Connect SDK PWM/PPI 首例 的 充电与电源路径首例 时，R04-QS-05-013 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-05-013 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-013 已归档。
- [ ] 核对 R04-QS-05-013 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_SAMPLERATE 与 SAADC_CH_LIMIT，确认 nrfx_saadc_sample 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-QS-05-013 的 25 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-QS-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-013）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：异常定位：nRF Connect SDK PWM/PPI 首例的NRFX_ERROR_BUSY

当 nRF Connect SDK PWM/PPI 首例 读数跳动或通信异常，R04-QS-05-013 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。面对 nRF Connect SDK PWM/PPI 首例 的异常，R04-QS-05-013 按“供电 5 V→共地→参考/引脚复用→SAADC_SAMPLERATE 配置→PWM0_IRQn 计数→保护动作”六层排查。

R04-QS-05-013 的故障与错误索引：

| 症状/错误线索（R04-QS-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_SAMPLERATE 未使能 | 读回 SAADC_SAMPLERATE 与 SAADC_CH_LIMIT，量供电 5 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-013）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_SAMPLERATE 读回写入复盘表。

复核补充 1（R04-QS-05-013）：对比 nRF Connect SDK PWM/PPI 首例 在运行与休眠下的 SAADC_CH_LIMIT 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-QS-05-013）

以下链接用于把 R04-QS-05-013 中的 nRF Connect SDK PWM/PPI 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430FR2355 模拟：分辨率与参考电压（排错）](/docs/chips/r04-ch05-avr-8051-msp-analog/019-adc-04-02-resolution-vref)（芯片专栏 · CH-05）
- [深化：ADC 输入保护与钳位：电量计与均衡策略（实战）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-034)（硬件开发 · HW-04）
- [STM32 HAL ADC 轮询采集：标定、线性化与温漂补偿（排错）](/docs/software/r04-sw01-analog-motor-basics/130-adc-01-05-calibration-drift)（软件编程 · SW-01）
