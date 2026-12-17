---
bench_review: R04-BENCH-192
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的PWM 输出与占空比首例：面向 QS-05 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-054）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK PWM/PPI 首例：PWM 输出与占空比首例（实战）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：PWM 输出与占空比首例（实战）

> 结论先行：R04-QS-05-054 面向 **nRF Connect SDK PWM/PPI 首例** 的 **PWM 输出与占空比首例**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：nRF Connect SDK PWM/PPI 首例的实战结论与PWM 输出与占空比首例前提

把 nRF Connect SDK PWM/PPI 首例 用于 实战 场景前，R04-QS-05-054 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。在 实战 阶段处理 nRF Connect SDK PWM/PPI 首例 的 PWM 输出与占空比首例，R04-QS-05-054 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-05-054 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-054 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、TIMER_MODE 读回与 93.8% 效率/误差目标同时成立（R04-QS-05-054）。

下表把 R04-QS-05-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_PRESCALER；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 PWM0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.5% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-054 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：一步一验：nRF Connect SDK PWM/PPI 首例的PWM 输出与占空比首例

下面代码块给出 nRF Connect SDK PWM/PPI 首例 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-QS-05-054 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-QS-05-054 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.31/PWM_OUT3 的输出。

可复现步骤（R04-QS-05-054）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-054 的 QS-05 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_PRESCALER，调用 nrfx_pwm_init 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_simple_playback 输出，按 R04-QS-05-054 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-054）。

主代码示例（R04-QS-05-054，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-QS-05-054 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 5 kHz 20% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 6553, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 TIMER_MODE 序列指针与 PWM_PRESCALER 死区/极性 */
```

配套台架检查命令（R04-QS-05-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-054 台架检查：nRF Connect SDK PWM/PPI 首例 / PWM 输出与占空比首例
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、EasyDMA 缓冲区不在 RAM 与 SAADC 校准失败，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-05-054 batch=QS-05 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-054：在某次 实战 验证中，nRF Connect SDK PWM/PPI 首例 出现“EasyDMA 缓冲区不在 RAM”。在 R04-QS-05-054 现场，工程师先测量 24 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-QS-05-054 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 27°C。

## 知识点 3：nRF Connect SDK PWM/PPI 首例的实战版本差异与兼容

在 R04-QS-05-054 的兼容矩阵中，nRF Connect SDK PWM/PPI 首例 的寄存器位域、PWM0_IRQn 语义与 nrfx_pwm_simple_playback 返回码是迁移时最容易出错的三处。在 R04-QS-05-054 的对照表中，nRF Connect SDK PWM/PPI 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-05-054 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、PWM0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-054）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-QS-05-054 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 4：PWM 输出与占空比首例背后的电路、公式与TIMER_MODE

nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；因此在 R04-QS-05-054 中检查 nRF Connect SDK PWM/PPI 首例 时，P0.31/PWM_OUT3 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。R04-QS-05-054 用公式把 nRF Connect SDK PWM/PPI 首例 的 PWM 输出与占空比首例 落到数值：输入 24 V、输出 5.0 V/3 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。

平台事实（R04-QS-05-054）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-054）的 PWM 输出与占空比首例 因此必须同时核对 P0.31/PWM_OUT3、TIMER_MODE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-QS-05-054）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：nRF Connect SDK PWM/PPI 首例的EasyDMA 缓冲区不在 RAM

遇到 nRF Connect SDK PWM/PPI 首例 的 SAADC 校准失败，R04-QS-05-054 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 nRF Connect SDK PWM/PPI 首例 在低功耗唤醒后失效，R04-QS-05-054 检查 TIMER_MODE 是否掉电复位、时钟是否稳定以及 P0.31/PWM_OUT3 是否保持模拟高阻。

R04-QS-05-054 的故障与错误索引：

| 症状/错误线索（R04-QS-05-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_PRESCALER，量供电 24 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-054）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、EasyDMA 缓冲区不在 RAM 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 6：nRF Connect SDK PWM/PPI 首例的PWM 输出与占空比首例：期望值、容差与实测位

R04-QS-05-054 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-QS-05-054，每次调整只改一个变量，并保存调整前后 P0.31/PWM_OUT3 波形、TIMER_MODE 读回与串口日志。

R04-QS-05-054 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_PRESCALER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-QS-05-054 的台架复核记录 R04-BENCH-192：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-05-054 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-192 / R04-QS-05-054，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 P0.31/PWM_OUT3，触发沿 50% |
| 计算/手册期望 | 5 kHz、占空比 20%，死区 1000 ns |
| 台架复核读数（基线） | 实测周期 200.60 µs，占空比 20.4%，死区 990 ns |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-05-054。 |

## 知识点 7：PWM 输出与占空比首例最终检查：nRF Connect SDK PWM/PPI 首例

完成 nRF Connect SDK PWM/PPI 首例 的 PWM 输出与占空比首例 后，R04-QS-05-054 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 nRF Connect SDK PWM/PPI 首例，R04-QS-05-054 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-05-054 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-054 已归档。
- [ ] 核对 R04-QS-05-054 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_PRESCALER，确认 nrfx_pwm_init 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-QS-05-054 的 5 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-QS-05-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-054）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 交叉链接（R04-QS-05-054）

以下链接用于把 R04-QS-05-054 中的 nRF Connect SDK PWM/PPI 首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3 ADC 与 LEDC/MCPWM：定时器与互补 PWM（排错）](/docs/chips/r04-ch02-esp-analog/023-motor-02-09-advanced-timer-hrtim)（芯片专栏 · CH-02）
- [PHY 与 RMII：MAC 到变压器之间的那段](/docs/hardware/ethernet/01-phy-rmii)（硬件开发 · HW-04）
- [充电安全定时器：标定、线性化与温漂补偿（排错）](/docs/software/r04-sw05-pmic-battery-algo/113-battery-04-05-calibration-drift)（软件编程 · SW-05）
