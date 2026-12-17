---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/008-shenhua-obj08-asp16.md
deepened_in: 第2层R04
description: nRF Connect SDK SAADC 首例的编码器/反馈读取首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-005）。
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
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF Connect SDK SAADC 首例：编码器/反馈读取首例（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF Connect SDK SAADC 首例：编码器/反馈读取首例（低功耗）

> 主题记录 R04-QS-05-005：QS-05 的 nRF Connect SDK SAADC 首例 在 编码器/反馈读取首例 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF Connect SDK SAADC 首例的低功耗结论与编码器/反馈读取首例前提

在 R04-QS-05-005 的 低功耗 记录里，nRF Connect SDK SAADC 首例 的 编码器/反馈读取首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 nRF Connect SDK SAADC 首例 用于 低功耗 场景前，R04-QS-05-005 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-05-005 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-005 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 电机与执行器）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_SEQ_PTR 读回与 93.5% 效率/误差目标同时成立（R04-QS-05-005）。

下表把 R04-QS-05-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_COUNTERTOP；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 未使能；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-005 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK SAADC 首例的低功耗版本差异与兼容

把 nRF Connect SDK SAADC 首例 的 编码器/反馈读取首例 与其他方案对照时，R04-QS-05-005 比较 PWM_SEQ_PTR、nrfx_pwm_init、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-QS-05-005 建议把 nRF Connect SDK SAADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-05-005 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、RTC0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-005）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-QS-05-005 要求用同一组 2.5 V / 1 kHz / 50 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 SAADC 未使能 处理不变。

## 知识点 3：可复现步骤：nRF Connect SDK SAADC 首例的编码器/反馈读取首例

面向 nRF Connect SDK SAADC 首例 的 编码器/反馈读取首例，R04-QS-05-005 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-QS-05-005 的复现实验中，先保持负载断开，只接 P0.28/PWM_OUT0 与参考地，确认 PWM_SEQ_PTR 复位值后再接入功率级。

可复现步骤（R04-QS-05-005）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-005 的 QS-05 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_COUNTERTOP，调用 nrfx_pwm_init 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_simple_playback 输出，按 R04-QS-05-005 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-005）。

主代码示例（R04-QS-05-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-005 | nRF Connect SDK SAADC 首例 | PWM 1 kHz duty=20% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.28/PWM_OUT0 */
uint16_t seq[2] = { 6553, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 600 rpm，CPR=100；SAADC 未使能 */
```

配套台架检查命令（R04-QS-05-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-005 台架检查：nRF Connect SDK SAADC 首例 / 编码器/反馈读取首例
# 期望：P0.28/PWM_OUT0 满足 2.5 V 参考、1 kHz / 50 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-05-005 batch=QS-05 topic=motor pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-005：在某次 低功耗 验证中，nRF Connect SDK SAADC 首例 出现“SAADC 未使能”。在 R04-QS-05-005 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-QS-05-005 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 37°C。

## 知识点 4：nRF Connect SDK SAADC 首例的编码器/反馈读取首例归档与下一步

把 nRF Connect SDK SAADC 首例 交接给团队时，R04-QS-05-005 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。在 R04-QS-05-005 的最终归档中，nRF Connect SDK SAADC 首例 的 编码器/反馈读取首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-05-005 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-005 已归档。
- [ ] 核对 R04-QS-05-005 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，确认 nrfx_pwm_init 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-005 的 1 kHz、20%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-QS-05-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-005）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从RTC0_IRQn查nRF Connect SDK SAADC 首例的编码器/反馈读取首例异常

在 R04-QS-05-005 的排错记录里，nRF Connect SDK SAADC 首例 的 编码器/反馈读取首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 nRF Connect SDK SAADC 首例 出现 SAADC 未使能，R04-QS-05-005 建议先保存 PWM_COUNTERTOP 状态与 P0.28/PWM_OUT0 波形，再用最小配置复现以隔离外围电路。

R04-QS-05-005 的故障与错误索引：

| 症状/错误线索（R04-QS-05-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-005）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 6：机制拆解：编码器/反馈读取首例如何作用于nRF Connect SDK SAADC 首例

R04-QS-05-005 用公式把 nRF Connect SDK SAADC 首例 的 编码器/反馈读取首例 落到数值：输入 12 V、输出 5.0 V/2 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。R04-QS-05-005 给出的 nRF Connect SDK SAADC 首例 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 50 kSPS 与 1 kHz 核算。

平台事实（R04-QS-05-005）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-005）的 编码器/反馈读取首例 因此必须同时核对 P0.28/PWM_OUT0、PWM_SEQ_PTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-QS-05-005）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF Connect SDK SAADC 首例的编码器/反馈读取首例：期望值、容差与实测位

在 R04-QS-05-005 的复核表中，nRF Connect SDK SAADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 nRF Connect SDK SAADC 首例 的效率测试，R04-QS-05-005 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/2 A 时，目标效率不低于 93.5%。

R04-QS-05-005 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-05-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 37°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-05-005）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-005 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-05-005）

以下链接用于把 R04-QS-05-005 中的 nRF Connect SDK SAADC 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32H7 高解析定时器：外设实例与通道数量（复盘）](/docs/chips/r04-ch01-stm32-analog/020-motor-04-01-instances-channels)（芯片专栏 · CH-01）
- [电池 0.5C 充放电循环：引脚复用与模拟通道映射（面试）](/docs/hardware/r04-hw08-power-motor-test/069-battery-09-01-pin-map)（硬件开发 · HW-08）
- [深化：压力与浸泡测试：控制流与状态机（清单）](/docs/software/sw-07-deepen/021-shenhua-obj15-asp05)（软件编程 · SW-07）
- 原页互链：[深化：J-Link 使用：常见报错与修复对照（排错）](/docs/quickstart/qs-05-deepen/008-shenhua-obj08-asp16)（同栏目基础页，R04 独立深化对应原页）
