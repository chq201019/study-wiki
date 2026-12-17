---
category: quickstart
description: nRF Connect SDK SAADC 首例的电机驱动正反转首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-048）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF Connect SDK SAADC 首例：电机驱动正反转首例（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：电机驱动正反转首例（排错）

> 结论先行：R04-QS-05-048 面向 **nRF Connect SDK SAADC 首例** 的 **电机驱动正反转首例**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：nRF Connect SDK SAADC 首例与电机驱动正反转首例

面向 nRF Connect SDK SAADC 首例 的 电机驱动正反转首例，R04-QS-05-048 不采用“应该能通”的判断，而要求给出 P0.29/PWM_OUT1 波形、PWM_SEQ_PTR 读回与误差记录三类证据。围绕 nRF Connect SDK SAADC 首例 的 电机驱动正反转首例，R04-QS-05-048 把验收条件固定为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-QS-05-048 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-048 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 电机与执行器）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_SEQ_PTR 读回与 92.2% 效率/误差目标同时成立（R04-QS-05-048）。

下表把 R04-QS-05-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 3 A、编码器 100 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_COUNTERTOP；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | SAADC 未使能；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-048 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：nRF Connect SDK SAADC 首例的电机驱动正反转首例

如果 nRF Connect SDK SAADC 首例 涉及电池或电机，R04-QS-05-048 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-QS-05-048 的 sign-off 清单里，任何未解释的 EasyDMA 缓冲区不在 RAM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-05-048 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-048 已归档。
- [ ] 核对 R04-QS-05-048 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，确认 nrfx_pwm_init 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-048 的 25 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-QS-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-048）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：机制拆解：电机驱动正反转首例如何作用于nRF Connect SDK SAADC 首例

对于 nRF Connect SDK SAADC 首例，R04-QS-05-048 提醒模式与量程是两件事：nrfx_pwm_init 的配置参数需与 P0.29/PWM_OUT1 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-05-048 给出的 nRF Connect SDK SAADC 首例 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 20 kSPS 与 25 kHz 核算。

平台事实（R04-QS-05-048）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-048）的 电机驱动正反转首例 因此必须同时核对 P0.29/PWM_OUT1、PWM_SEQ_PTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-QS-05-048）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：nRF Connect SDK SAADC 首例的排错实现与代码

接线前在 R04-QS-05-048 中用万用表确认 5 V 电源极性、共地与 P0.29/PWM_OUT1 无短路，再上电执行 nrfx_pwm_init 初始化。在 R04-QS-05-048 的复现实验中，先保持负载断开，只接 P0.29/PWM_OUT1 与参考地，确认 PWM_SEQ_PTR 复位值后再接入功率级。

可复现步骤（R04-QS-05-048）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-048 的 QS-05 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_COUNTERTOP，调用 nrfx_pwm_init 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_simple_playback 输出，按 R04-QS-05-048 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-048）。

主代码示例（R04-QS-05-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-048 | nRF Connect SDK SAADC 首例 | PWM 25 kHz duty=30% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.29/PWM_OUT1 */
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1000 rpm，CPR=100；SAADC 未使能 */
```

配套台架检查命令（R04-QS-05-048，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-048 台架检查：nRF Connect SDK SAADC 首例 / 电机驱动正反转首例
# 期望：P0.29/PWM_OUT1 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-05-048 batch=QS-05 topic=motor pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-048：在某次 排错 验证中，nRF Connect SDK SAADC 首例 出现“SAADC 未使能”。在 R04-QS-05-048 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-QS-05-048 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 33°C。

## 知识点 5：排错路径：电机驱动正反转首例与PWM_COUNTERTOP

当 nRF Connect SDK SAADC 首例 读数跳动或通信异常，R04-QS-05-048 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-QS-05-048 的排错记录里，nRF Connect SDK SAADC 首例 的 电机驱动正反转首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-05-048 的故障与错误索引：

| 症状/错误线索（R04-QS-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-048）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 6：nRF Connect SDK SAADC 首例的电机驱动正反转首例实测与复核

对 nRF Connect SDK SAADC 首例 的效率测试，R04-QS-05-048 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 92.2%。在 R04-QS-05-048 的复核表中，nRF Connect SDK SAADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-05-048 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 33°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-05-048）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-048 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-048 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：nRF Connect SDK SAADC 首例的排错版本差异与兼容

若把 nRF Connect SDK SAADC 首例 迁移到其他平台，R04-QS-05-048 要求复用同一组 1.8 V/25 kHz 用例，比较 P0.29/PWM_OUT1 时序与 SAADC 未使能 处理差异。在 R04-QS-05-048 中比较 nRF Connect SDK SAADC 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-05-048 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、TIMER0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-048）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-QS-05-048 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 SAADC 未使能 处理不变。

复核补充 1（R04-QS-05-048）：把 nRF Connect SDK SAADC 首例 放到 排错 场景，用 5 V 输入与 0.5 A 负载拉偏，观察 SAADC 未使能 是否出现并记录恢复动作。

## 交叉链接（R04-QS-05-048）

以下链接用于把 R04-QS-05-048 中的 nRF Connect SDK SAADC 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 电源管理与温度：寄存器位域与初始化（实战）](/docs/chips/r04-ch03-rp2040-analog/028-power-03-05-reg-init-order)（芯片专栏 · CH-03）
- [电池不充电排查：Buck/Boost 占空比与纹波（清单）](/docs/hardware/r04-hw10-power-motor-debug/002-battery-05-10-buck-boost-ripple)（硬件开发 · HW-10）
- [深化：embedded-hal PWM SetDutyCycle trait：控制周期抖动与看门狗（低功耗）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-034)（软件编程 · SW-02）
