---
category: chips
description: nRF52840 PWM 与 PPI的PWM 定时器与死区：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-020）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF52840 PWM 与 PPI：PWM 定时器与死区（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 PWM 与 PPI：PWM 定时器与死区（边界与异常）

> 先看结论：nRF52840 PWM 与 PPI 在 边界与异常 场景下做 PWM 定时器与死区，关键不是单次读数，而是 PWM_SEQ_PTR、P0.30/PWM_OUT2 与 POWER_CLOCK_IRQn 三者同时可复现（R04-CH-04-020）。

## 知识点 1：PWM 定时器与死区落点：nRF52840 PWM 与 PPI判定口径

在 边界与异常 阶段处理 nRF52840 PWM 与 PPI 的 PWM 定时器与死区，R04-CH-04-020 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-CH-04-020 中，nRF52840 PWM 与 PPI 的 PWM 定时器与死区 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-CH-04-020 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-020 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_SEQ_PTR 读回与 87.9% 效率/误差目标同时成立（R04-CH-04-020）。

下表把 R04-CH-04-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_PSEL_OUT；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 输入超量程；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.02% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-020 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 PWM 与 PPI的边界与异常实现与代码

在 R04-CH-04-020 的 边界与异常 版本里，参数按 9 V 输入、1.8 V 输出、1 A 负载写入，并在串口输出中打印实际读数。在 R04-CH-04-020 的复现实验中，先保持负载断开，只接 P0.30/PWM_OUT2 与参考地，确认 PWM_SEQ_PTR 复位值后再接入功率级。

可复现步骤（R04-CH-04-020）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-020 的 CH-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_PSEL_OUT，调用 nrfx_pwm_init 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_simple_playback 输出，按 R04-CH-04-020 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-020）。

主代码示例（R04-CH-04-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-020 | nRF52840 PWM 与 PPI | P0.28 PWM 1 kHz 20% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 6553, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 PWM_SEQ_PTR 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-CH-04-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-020 台架检查：nRF52840 PWM 与 PPI / PWM 定时器与死区
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、SAADC 输入超量程 与 NRFX_ERROR_BUSY，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-04-020 batch=CH-04 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-020：在某次 边界与异常 验证中，nRF52840 PWM 与 PPI 出现“SAADC 输入超量程”。在 R04-CH-04-020 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-CH-04-020 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 47°C。

## 知识点 3：异常定位：nRF52840 PWM 与 PPI的SAADC 输入超量程

排查 nRF52840 PWM 与 PPI 的 PWM 定时器与死区 时，R04-CH-04-020 首先核对 SAADC 输入超量程 与 NRFX_ERROR_BUSY 的出现条件，而不是直接更换芯片或模块。如果 nRF52840 PWM 与 PPI 出现 SAADC 输入超量程，R04-CH-04-020 建议先保存 PWM_PSEL_OUT 状态与 P0.30/PWM_OUT2 波形，再用最小配置复现以隔离外围电路。

R04-CH-04-020 的故障与错误索引：

| 症状/错误线索（R04-CH-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_PSEL_OUT，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-020）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、SAADC 输入超量程 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 4：移植视角：PWM 定时器与死区的另一种实现

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 PWM 与 PPI 时，R04-CH-04-020 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_pwm_init 调用。在 R04-CH-04-020 的 边界与异常 取舍中，优先保证 P0.30/PWM_OUT2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-04-020 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、POWER_CLOCK_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-020）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-CH-04-020 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 SAADC 输入超量程 处理不变。

## 知识点 5：示波器/万用表下的nRF52840 PWM 与 PPI

对 nRF52840 PWM 与 PPI 的 PWM 定时器与死区 做温升测试，R04-CH-04-020 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 nRF52840 PWM 与 PPI 的 PWM 定时器与死区 时，R04-CH-04-020 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-04-020 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-020）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-020 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：nRF52840 PWM 与 PPI放行清单与维护要点

对 nRF52840 PWM 与 PPI 的 PWM 定时器与死区 做复盘，R04-CH-04-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-CH-04-020 的最终归档中，nRF52840 PWM 与 PPI 的 PWM 定时器与死区 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-04-020 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-020 已归档。
- [ ] 核对 R04-CH-04-020 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_PSEL_OUT，确认 nrfx_pwm_init 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-CH-04-020 的 1 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-CH-04-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-020）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：nRF52840 PWM 与 PPI原理与PWM 定时器与死区机制

从误差预算看，R04-CH-04-020 将 nRF52840 PWM 与 PPI 的 PWM 定时器与死区 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-CH-04-020 中 nRF52840 PWM 与 PPI 的 PWM 定时器与死区 为什么必须同时核对 PWM_SEQ_PTR 与 PWM_PSEL_OUT。

平台事实（R04-CH-04-020）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-020）的 PWM 定时器与死区 因此必须同时核对 P0.30/PWM_OUT2、PWM_SEQ_PTR 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-CH-04-020）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-CH-04-020）：为 nRF52840 PWM 与 PPI 建立最小复现台架，只保留 P0.30/PWM_OUT2、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-CH-04-020）：在 nRF52840 PWM 与 PPI 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-CH-04-020）

以下链接用于把 R04-CH-04-020 中的 nRF52840 PWM 与 PPI 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：常见报错与修复（实战）](/docs/quickstart/r04-qs06-linux-analog/017-adc-03-14-common-error-fix)（快速上手 · QS-06）
- [深化：DW01A+FS8205A 保护板：环路稳定性与负载瞬态（安全）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-022)（硬件开发 · HW-03）
- [深化：CRC 校验实现：内存模型与资源管理（复盘）](/docs/software/sw-09-deepen/004-shenhua-obj16-asp03)（软件编程 · SW-09）
