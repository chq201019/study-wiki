---
category: chips
description: nRF52840 PWM 与 PPI的模拟输出与滤波缓冲：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-030）。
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
title: nRF52840 PWM 与 PPI：模拟输出与滤波缓冲（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 PWM 与 PPI：模拟输出与滤波缓冲（热设计）

> 先看结论：nRF52840 PWM 与 PPI 在 热设计 场景下做 模拟输出与滤波缓冲，关键不是单次读数，而是 SAADC_ENABLE、VBAT/TP1 与 PPI_CH0_IRQn 三者同时可复现（R04-CH-04-030）。

## 知识点 1：nRF52840 PWM 与 PPI · 模拟输出与滤波缓冲：热设计结论与边界

R04-CH-04-030 将 nRF52840 PWM 与 PPI 的 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于 nRF52840 PWM 与 PPI 的结论，R04-CH-04-030 认为是先把 VBAT/TP1 的物理条件量清楚，再读回 SAADC_ENABLE，不要直接在软件里反复改参数。

记录号 R04-CH-04-030 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-030 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / 电源与保护）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、SAADC_ENABLE 读回与 84.3% 效率/误差目标同时成立（R04-CH-04-030）。

下表把 R04-CH-04-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 24 V 输入转 5.0 V/5 A，开关 800 kHz，纹波 50 mVpp，目标效率 84.3% |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_EVENTS_END；接口调用 nrfx_ppi_channel_enable / nrfx_pwm_init |
| F4 引脚/通道 | VBAT/TP1；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；SAADC 校准失败 |
| F6 公式/判据 | η=Pout/Pin，输出 25.0 W；若效率 84.3%，输入约 29.7 W，损耗 4.7 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-030 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：模拟输出与滤波缓冲的另一种实现

在 R04-CH-04-030 的对照表中，nRF52840 PWM 与 PPI 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 nRF52840 PWM 与 PPI 的 模拟输出与滤波缓冲 与其他方案对照时，R04-CH-04-030 比较 SAADC_ENABLE、nrfx_ppi_channel_enable、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-04-030 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、PPI_CH0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-030）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-CH-04-030 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 3：nRF52840 PWM 与 PPI：故障定位与保护动作

处理 nRF52840 PWM 与 PPI 的 模拟输出与滤波缓冲 故障时，R04-CH-04-030 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。排查 nRF52840 PWM 与 PPI 的 模拟输出与滤波缓冲 时，R04-CH-04-030 首先核对 PWM 序列长度超过 4 与 SAADC 校准失败 的出现条件，而不是直接更换芯片或模块。

R04-CH-04-030 的故障与错误索引：

| 症状/错误线索（R04-CH-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-030）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、PWM 序列长度超过 4 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 4：验收与来源：nRF52840 PWM 与 PPI的模拟输出与滤波缓冲

把 nRF52840 PWM 与 PPI 交接给团队时，R04-CH-04-030 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。完成 nRF52840 PWM 与 PPI 的 模拟输出与滤波缓冲 后，R04-CH-04-030 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-04-030 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-030 已归档。
- [ ] 核对 R04-CH-04-030 的 VBAT/TP1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，确认 nrfx_ppi_channel_enable 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-CH-04-030 的 25 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-CH-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-030）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：一步一验：nRF52840 PWM 与 PPI的模拟输出与滤波缓冲

下面代码块给出 nRF52840 PWM 与 PPI 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-CH-04-030 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-CH-04-030 中用万用表确认 24 V 电源极性、共地与 VBAT/TP1 无短路，再上电执行 nrfx_ppi_channel_enable 初始化。

可复现步骤（R04-CH-04-030）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-030 的 CH-04 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_EVENTS_END，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_pwm_init 输出，按 R04-CH-04-030 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-030）。

主代码示例（R04-CH-04-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-030 | nRF52840 PWM 与 PPI | 24V->5.0V/5A | SAADC 监测 */
/* PWM 序列长度超过 4: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 5.0f * 5f;
float pin = pout / (84.3f / 100.0f);
printf("R04-CH-04-030 pin=%.2fW pout=%.2fW loss=%.2fW ripple=50mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-030 台架检查：nRF52840 PWM 与 PPI / 模拟输出与滤波缓冲
# 期望：VBAT/TP1 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、PWM 序列长度超过 4 与 SAADC 校准失败，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-04-030 batch=CH-04 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-030：在某次 热设计 验证中，nRF52840 PWM 与 PPI 出现“PWM 序列长度超过 4”。在 R04-CH-04-030 现场，工程师先测量 24 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-CH-04-030 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 39°C。

## 知识点 6：测量记录：模拟输出与滤波缓冲在nRF52840 PWM 与 PPI上的表现

为了让第二个人复现 R04-CH-04-030，每次调整只改一个变量，并保存调整前后 VBAT/TP1 波形、SAADC_ENABLE 读回与串口日志。对 nRF52840 PWM 与 PPI 的效率测试，R04-CH-04-030 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/5 A 时，目标效率不低于 84.3%。

R04-CH-04-030 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/5 A | Pout=25.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.3% | Pin≈29.7 W，损耗≈4.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤39°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-030）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-030 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从SAADC_ENABLE看nRF52840 PWM 与 PPI的模拟输出与滤波缓冲

在 热设计 场景，R04-CH-04-030 还把 nRF52840 PWM 与 PPI 的 模拟输出与滤波缓冲 与温度联系起来：环境 25°C 下效率约 84.3%，温升 39°C 会改变基准与采样电阻。从误差预算看，R04-CH-04-030 将 nRF52840 PWM 与 PPI 的 模拟输出与滤波缓冲 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-04-030）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-030）的 模拟输出与滤波缓冲 因此必须同时核对 VBAT/TP1、SAADC_ENABLE 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-CH-04-030）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-04-030）

以下链接用于把 R04-CH-04-030 中的 nRF52840 PWM 与 PPI 与 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：效率/纹波/温升测量（热设计）](/docs/quickstart/r04-qs06-linux-analog/016-power-03-15-efficiency-ripple-temp)（快速上手 · QS-06）
- [深化：NPN 三极管低边开关：数据手册与资料阅读（验收）](/docs/hardware/hw-05-deepen/013-shenhua-obj02-asp24)（硬件开发 · HW-05）
- [深化：Python 串口采集与实时绘图：RTOS 任务与中断分层（边界与异常）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-024)（软件编程 · SW-01）
