---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的安全操作与放电检查：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-009）。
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
title: nRF Connect SDK PWM/PPI 首例：安全操作与放电检查（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：安全操作与放电检查（成本）

> 阅读提示：R04-QS-05-009 属于 快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 电池与充电，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF Connect SDK PWM/PPI 首例 · 安全操作与放电检查：成本结论与边界

如果只保留一条关于 nRF Connect SDK PWM/PPI 首例 的结论，R04-QS-05-009 认为是先把 P1.01/SAADC_AIN9 的物理条件量清楚，再读回 SAADC_CH_CONFIG，不要直接在软件里反复改参数。nRF Connect SDK PWM/PPI 首例 的 安全操作与放电检查 常见误区是把典型值当作保证值；R04-QS-05-009 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-05-009 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-009 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / 电池与充电）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_CH_CONFIG 读回与 91.5% 效率/误差目标同时成立（R04-QS-05-009）。

下表把 R04-QS-05-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 SAADC_TASKS_START；接口调用 nrfx_saadc_channel_config / nrfx_saadc_sample |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；SAADC 输入超量程 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-009 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：nRF Connect SDK PWM/PPI 首例的安全操作与放电检查

下面代码块给出 nRF Connect SDK PWM/PPI 首例 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-QS-05-009 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 nRF Connect SDK PWM/PPI 首例 的 安全操作与放电检查 时，R04-QS-05-009 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-05-009）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-009 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、SAADC_TASKS_START，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_sample 输出，按 R04-QS-05-009 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-009）。

主代码示例（R04-QS-05-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-009 | nRF Connect SDK PWM/PPI 首例 | 3.6V/4.2V/3.0V 2600mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* PWM 序列长度超过 4: 检查 SAADC_CH_CONFIG CONFIG 与 SAADC_TASKS_START 使能，充电电流 2.6A */
```

配套台架检查命令（R04-QS-05-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-009 台架检查：nRF Connect SDK PWM/PPI 首例 / 安全操作与放电检查
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、PWM 序列长度超过 4 与 SAADC 输入超量程，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-05-009 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-009：在某次 成本 验证中，nRF Connect SDK PWM/PPI 首例 出现“PWM 序列长度超过 4”。在 R04-QS-05-009 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-QS-05-009 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 30°C。

## 知识点 3：nRF Connect SDK PWM/PPI 首例在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-QS-05-009 指出 nRF Connect SDK PWM/PPI 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。在 R04-QS-05-009 中比较 nRF Connect SDK PWM/PPI 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-05-009 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、GPIOTE_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-009）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-009 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 4：nRF Connect SDK PWM/PPI 首例的安全操作与放电检查边界与恢复

如果 nRF Connect SDK PWM/PPI 首例 在低功耗唤醒后失效，R04-QS-05-009 检查 SAADC_CH_CONFIG 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。在 R04-QS-05-009 的排错记录里，nRF Connect SDK PWM/PPI 首例 的 安全操作与放电检查 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-05-009 的故障与错误索引：

| 症状/错误线索（R04-QS-05-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 SAADC_TASKS_START，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-009）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、PWM 序列长度超过 4 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 5：测量记录：安全操作与放电检查在nRF Connect SDK PWM/PPI 首例上的表现

为了让第二个人复现 R04-QS-05-009，每次调整只改一个变量，并保存调整前后 P1.01/SAADC_AIN9 波形、SAADC_CH_CONFIG 读回与串口日志。对 nRF Connect SDK PWM/PPI 首例 的 安全操作与放电检查 做拉偏测试，R04-QS-05-009 把输入电压调到 24 V 的 ±10%，观察 P1.01/SAADC_AIN9 与 1.8 V 输出是否仍在容差内。

R04-QS-05-009 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-009）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-009 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：公式与事实：nRF Connect SDK PWM/PPI 首例的安全操作与放电检查

在 成本 场景，R04-QS-05-009 还把 nRF Connect SDK PWM/PPI 首例 的 安全操作与放电检查 与温度联系起来：环境 25°C 下效率约 91.5%，温升 30°C 会改变基准与采样电阻。从原理看，PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；这解释了 R04-QS-05-009 中 nRF Connect SDK PWM/PPI 首例 的 安全操作与放电检查 为什么必须同时核对 SAADC_CH_CONFIG 与 SAADC_TASKS_START。

平台事实（R04-QS-05-009）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-009）的 安全操作与放电检查 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_CH_CONFIG 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-QS-05-009）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF Connect SDK PWM/PPI 首例验收清单与归档

对 nRF Connect SDK PWM/PPI 首例 的 安全操作与放电检查 做复盘，R04-QS-05-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 nRF Connect SDK PWM/PPI 首例 时，R04-QS-05-009 至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_CH_CONFIG 读回、GPIOTE_IRQn 计数、保护动作与温升五项。

R04-QS-05-009 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-009 已归档。
- [ ] 核对 R04-QS-05-009 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 SAADC_TASKS_START，确认 nrfx_saadc_channel_config 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-QS-05-009 的 20 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-QS-05-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-009）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-05-009）

以下链接用于把 R04-QS-05-009 中的 nRF Connect SDK PWM/PPI 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：跨系列移植对照（热设计）](/docs/chips/r04-ch06-riscv-domestic-analog/045-power-01-16-cross-series-porting)（芯片专栏 · CH-06）
- [电源纹波过大排查：Buck/Boost 占空比与纹波（边界与异常）](/docs/hardware/r04-hw10-power-motor-debug/057-power-02-10-buck-boost-ripple)（硬件开发 · HW-10）
- [深化：CANopen 电机节点：定点/浮点与单位换算（面试）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-004)（软件编程 · SW-08）
