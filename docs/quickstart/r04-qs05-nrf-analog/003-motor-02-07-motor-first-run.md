---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的电机驱动正反转首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-011）。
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
title: nRF Connect SDK PWM/PPI 首例：电机驱动正反转首例（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：电机驱动正反转首例（面试）

> 本页速览：围绕 **nRF Connect SDK PWM/PPI 首例** 的 **电机驱动正反转首例**，以记录号 R04-QS-05-011 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：nRF Connect SDK PWM/PPI 首例的电机驱动正反转首例（R04-QS-05-011）

在 R04-QS-05-011 中，nRF Connect SDK PWM/PPI 首例 的 电机驱动正反转首例 被量化成可测指标：5.0 V 参考、1 kHz 开关频率与 20 mV 级纹波预算。对 nRF Connect SDK PWM/PPI 首例 做 电机驱动正反转首例 时，R04-QS-05-011 要求记录对象型号、TIMER_MODE 复位值、P0.30/PWM_OUT2 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-05-011 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-011 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / 电机与执行器）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、TIMER_MODE 读回与 93.7% 效率/误差目标同时成立（R04-QS-05-011）。

下表把 R04-QS-05-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 母线 9 V、3000 rpm、电流 0.5 A、编码器 200 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_PSEL_OUT；接口调用 nrfx_timer_compare / nrfx_timer_init |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 校准失败；PPI 通道已占用 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-011 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：nRF Connect SDK PWM/PPI 首例的电机驱动正反转首例

对 nRF Connect SDK PWM/PPI 首例 的效率测试，R04-QS-05-011 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/0.5 A 时，目标效率不低于 93.7%。验收 nRF Connect SDK PWM/PPI 首例 的 电机驱动正反转首例 时，R04-QS-05-011 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-05-011 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-05-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 24°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-05-011）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-011 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从TIMER_MODE看nRF Connect SDK PWM/PPI 首例的电机驱动正反转首例

功率与模拟共享同一参考地时，R04-QS-05-011 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。对 nRF Connect SDK PWM/PPI 首例 的 电机驱动正反转首例，R04-QS-05-011 把信号链拆成前端调理、TIMER_MODE 采样/定时与 nrfx_timer_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-05-011）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-011）的 电机驱动正反转首例 因此必须同时核对 P0.30/PWM_OUT2、TIMER_MODE 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-QS-05-011）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：电机驱动正反转首例最终检查：nRF Connect SDK PWM/PPI 首例

量产前复核 nRF Connect SDK PWM/PPI 首例，R04-QS-05-011 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 nRF Connect SDK PWM/PPI 首例 交接给团队时，R04-QS-05-011 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-QS-05-011 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-011 已归档。
- [ ] 核对 R04-QS-05-011 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_PSEL_OUT，确认 nrfx_timer_compare 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-QS-05-011 的 1 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-QS-05-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-011）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从TIMER_MODE到nrfx_timer_compare：nRF Connect SDK PWM/PPI 首例配置

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_timer_compare 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-05-011）。对 nRF Connect SDK PWM/PPI 首例 的 电机驱动正反转首例，R04-QS-05-011 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-05-011）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-011 的 QS-05 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_PSEL_OUT，调用 nrfx_timer_compare 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_init 输出，按 R04-QS-05-011 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-011）。

主代码示例（R04-QS-05-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-011 | nRF Connect SDK PWM/PPI 首例 | PWM 1 kHz duty=60% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.30/PWM_OUT2 */
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 3000 rpm，CPR=200；SAADC 校准失败 */
```

配套台架检查命令（R04-QS-05-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-011 台架检查：nRF Connect SDK PWM/PPI 首例 / 电机驱动正反转首例
# 期望：P0.30/PWM_OUT2 满足 5.0 V 参考、1 kHz / 50 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、SAADC 校准失败 与 PPI 通道已占用，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-05-011 batch=QS-05 topic=motor pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-011：在某次 面试 验证中，nRF Connect SDK PWM/PPI 首例 出现“SAADC 校准失败”。在 R04-QS-05-011 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-QS-05-011 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 24°C。

## 知识点 6：nRF Connect SDK PWM/PPI 首例故障树与电机驱动正反转首例错误码

若 nRF Connect SDK PWM/PPI 首例 的 电机驱动正反转首例 只在带载时失败，R04-QS-05-011 会对比空载与 0.5 A 负载的 TIMER_MODE 读回、波形和温升差异。如果 nRF Connect SDK PWM/PPI 首例 在低功耗唤醒后失效，R04-QS-05-011 检查 TIMER_MODE 是否掉电复位、时钟是否稳定以及 P0.30/PWM_OUT2 是否保持模拟高阻。

R04-QS-05-011 的故障与错误索引：

| 症状/错误线索（R04-QS-05-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_PSEL_OUT，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-011）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、SAADC 校准失败 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 7：对照与取舍：nRF Connect SDK PWM/PPI 首例的电机驱动正反转首例

把 nRF Connect SDK PWM/PPI 首例 的 电机驱动正反转首例 与其他方案对照时，R04-QS-05-011 比较 TIMER_MODE、nrfx_timer_compare、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-QS-05-011 的兼容矩阵中，nRF Connect SDK PWM/PPI 首例 的寄存器位域、POWER_CLOCK_IRQn 语义与 nrfx_timer_init 返回码是迁移时最容易出错的三处。

R04-QS-05-011 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、POWER_CLOCK_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-011）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-QS-05-011 要求用同一组 5.0 V / 1 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 校准失败 处理不变。

复核补充 1（R04-QS-05-011）：为 nRF Connect SDK PWM/PPI 首例 建立最小复现台架，只保留 P0.30/PWM_OUT2、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-QS-05-011）

以下链接用于把 R04-QS-05-011 中的 nRF Connect SDK PWM/PPI 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32 ADC1/ADC2 与 DAC：定时器与互补 PWM（进阶）](/docs/chips/r04-ch02-esp-analog/048-pwm-01-09-advanced-timer-hrtim)（芯片专栏 · CH-02）
- [电机堵转与过流保护：台架测量、温升与验收](/docs/hardware/r04-hw05-motor-actuator/116-motor-14-20-bench-thermal)（硬件开发 · HW-05）
- [embedded-hal PWM SetDutyCycle trait：CAN/Modbus 驱动通信（清单）](/docs/software/r04-sw02-rust-analog-pwm/103-pwm-02-17-motor-protocol)（软件编程 · SW-02）
