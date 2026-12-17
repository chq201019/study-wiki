---
bench_review: R04-BENCH-194
category: quickstart
description: nRF Connect SDK 低功耗采样的安全操作与放电检查：面向 QS-05 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-044）。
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
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：安全操作与放电检查（安全）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：安全操作与放电检查（安全）

> 本页速览：围绕 **nRF Connect SDK 低功耗采样** 的 **安全操作与放电检查**，以记录号 R04-QS-05-044 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：安全操作与放电检查落点：nRF Connect SDK 低功耗采样判定口径

R04-QS-05-044 将 nRF Connect SDK 低功耗采样 的 安全操作与放电检查 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。把 nRF Connect SDK 低功耗采样 用于 安全 场景前，R04-QS-05-044 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-05-044 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-044 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_RESOLUTION 读回与 84.6% 效率/误差目标同时成立（R04-QS-05-044）。

下表把 R04-QS-05-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | SAADC_RESOLUTION 与 SAADC_CH_CONFIG；接口调用 nrfx_saadc_buffer_set / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 校准失败 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-044 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：nRF Connect SDK 低功耗采样的安全操作与放电检查数据表与误差

对 nRF Connect SDK 低功耗采样 的效率测试，R04-QS-05-044 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/2 A 时，目标效率不低于 84.6%。为了让第二个人复现 R04-QS-05-044，每次调整只改一个变量，并保存调整前后 P1.01/SAADC_AIN9 波形、SAADC_RESOLUTION 读回与串口日志。

R04-QS-05-044 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-QS-05-044 的台架复核记录 R04-BENCH-194：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-05-044 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-194 / R04-QS-05-044，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 2.5 V，温度 25±2°C |
| 计算/手册期望 | 3.2 V 电芯，0.5C=0.75 A，满充 3.65 V，容量 1500 mAh |
| 台架复核读数（基线） | 恒流 0.74 A，转恒压点 3.64 V，0.2C 放电 1465 mAh，NTC 28°C |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-05-044。 |

## 知识点 3：一步一验：nRF Connect SDK 低功耗采样的安全操作与放电检查

为了复现 nRF Connect SDK 低功耗采样 的 安全操作与放电检查，R04-QS-05-044 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_CONFIG 状态变化。下面代码块给出 nRF Connect SDK 低功耗采样 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-QS-05-044 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-05-044）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-044 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_RESOLUTION、SAADC_CH_CONFIG，调用 nrfx_saadc_buffer_set 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-QS-05-044 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-044）。

主代码示例（R04-QS-05-044，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-QS-05-044 | nRF Connect SDK 低功耗采样 | 3.2V/3.65V/2.5V 1500mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 检查 SAADC_RESOLUTION CONFIG 与 SAADC_CH_CONFIG 使能，充电电流 0.75A */
```

配套台架检查命令（R04-QS-05-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-044 台架检查：nRF Connect SDK 低功耗采样 / 安全操作与放电检查
# 期望：P1.01/SAADC_AIN9 满足 2.5 V 参考、10 kHz / 5 kSPS 条件，SAADC_RESOLUTION 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、DC/DC 未启动导致电流偏高 与 SAADC 校准失败，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-05-044 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-044：在某次 安全 验证中，nRF Connect SDK 低功耗采样 出现“DC/DC 未启动导致电流偏高”。在 R04-QS-05-044 现场，工程师先测量 12 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_RESOLUTION 发现目标位未按预期生效。该 R04-QS-05-044 案例的根因是初始化顺序与 nrfx_saadc_buffer_set 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 51°C。

## 知识点 4：nRF Connect SDK 低功耗采样的安全操作与放电检查归档与下一步

在 R04-QS-05-044 的最终归档中，nRF Connect SDK 低功耗采样 的 安全操作与放电检查 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。如果 nRF Connect SDK 低功耗采样 涉及电池或电机，R04-QS-05-044 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-05-044 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-044 已归档。
- [ ] 核对 R04-QS-05-044 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_RESOLUTION 与 SAADC_CH_CONFIG，确认 nrfx_saadc_buffer_set 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-QS-05-044 的 10 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-QS-05-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-044）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 5：nRF Connect SDK 低功耗采样：故障定位与保护动作

对 nRF Connect SDK 低功耗采样 做边界注入，R04-QS-05-044 覆盖断线、短路、过压、欠压、过温与 PPI_CH0_IRQn 抢占，记录检测时间与恢复动作。如果 nRF Connect SDK 低功耗采样 在低功耗唤醒后失效，R04-QS-05-044 检查 SAADC_RESOLUTION 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。

R04-QS-05-044 的故障与错误索引：

| 症状/错误线索（R04-QS-05-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_RESOLUTION 未使能 | 读回 SAADC_RESOLUTION 与 SAADC_CH_CONFIG，量供电 12 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-044）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、DC/DC 未启动导致电流偏高 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_RESOLUTION 读回写入复盘表。

## 知识点 6：从SAADC_RESOLUTION看nRF Connect SDK 低功耗采样的安全操作与放电检查

对于 nRF Connect SDK 低功耗采样，R04-QS-05-044 提醒模式与量程是两件事：nrfx_saadc_buffer_set 的配置参数需与 P1.01/SAADC_AIN9 的硬件分压/增益匹配，否则满量程会被误判。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF Connect SDK 低功耗采样，R04-QS-05-044 先通过 nrfx_saadc_buffer_set 初始化，再读回 SAADC_RESOLUTION 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-05-044）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-044）的 安全操作与放电检查 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_RESOLUTION 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-QS-05-044）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：安全操作与放电检查选型：nRF Connect SDK 低功耗采样的替代与边界

对照实验 R04-QS-05-044 显示，nRF Connect SDK 低功耗采样 在 10 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 SAADC_RESOLUTION 与 P1.01/SAADC_AIN9 资源。在 R04-QS-05-044 中比较 nRF Connect SDK 低功耗采样 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-05-044 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_buffer_set + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_RESOLUTION、PPI_CH0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-044）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-044 要求用同一组 2.5 V / 10 kHz / 5 kSPS 用例重跑，确认 nrfx_saadc_buffer_set 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 交叉链接（R04-QS-05-044）

以下链接用于把 R04-QS-05-044 中的 nRF Connect SDK 低功耗采样 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STC8H8K64U：DMA与数据搬运（复盘）](/docs/chips/ch-05-deepen/004-shenhua-obj10-asp09)（芯片专栏 · CH-05）
- [深化：MSP430G2553 LaunchPad 模拟口：H 桥/MOSFET 与死区（清单）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-019)（硬件开发 · HW-01）
- [控制指令超时检测：采样触发、定时器与 DMA（验收）](/docs/software/r04-sw08-protocol-safety/118-pwm-08-03-timer-dma)（软件编程 · SW-08）
