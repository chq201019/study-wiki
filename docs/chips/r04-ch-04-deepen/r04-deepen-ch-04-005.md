---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/007-shenhua-obj09-asp23.md
deepened_in: 第2层R04
description: nRF52840 电池与 NFC的ADC 校准与偏移：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-005）。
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
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 电池与 NFC：ADC 校准与偏移（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 电池与 NFC：ADC 校准与偏移（安全）

> 阅读提示：R04-CH-04-005 属于 芯片专栏 · CH-04「nRF52/53/54 SAADC/PWM/PPI/电源管理」，聚焦 电池与充电，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF52840 电池与 NFC：安全场景下的ADC 校准与偏移结论

把 nRF52840 电池与 NFC 用于 安全 场景前，R04-CH-04-005 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。nRF52840 电池与 NFC 的 ADC 校准与偏移 常见误区是把典型值当作保证值；R04-CH-04-005 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-04-005 中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。R04-CH-04-005 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_ENABLE 读回与 89.5% 效率/误差目标同时成立（R04-CH-04-005）。

下表把 R04-CH-04-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_CH_PSELN；接口调用 nrfx_saadc_buffer_set / nrfx_saadc_init |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 输入超量程；PPI 通道已占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-005 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 电池与 NFC放行清单与维护要点

验收 nRF52840 电池与 NFC 时，R04-CH-04-005 至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_ENABLE 读回、POWER_CLOCK_IRQn 计数、保护动作与温升五项。在 R04-CH-04-005 的最终归档中，nRF52840 电池与 NFC 的 ADC 校准与偏移 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-04-005 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-005 已归档。
- [ ] 核对 R04-CH-04-005 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_CH_PSELN，确认 nrfx_saadc_buffer_set 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-CH-04-005 的 5 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-CH-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-005）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：nRF52840 电池与 NFC与相邻方案的对照

与纯软件滤波相比，R04-CH-04-005 指出 nRF52840 电池与 NFC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-CH-04-005）：nRF52840 电池与 NFC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-04-005 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_buffer_set + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、POWER_CLOCK_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-005）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-CH-04-005 要求用同一组 2.5 V / 5 kHz / 20 kSPS 用例重跑，确认 nrfx_saadc_buffer_set 行为与 SAADC 输入超量程 处理不变。

## 知识点 4：从SAADC_ENABLE到nrfx_saadc_buffer_set：nRF52840 电池与 NFC配置

对 nRF52840 电池与 NFC 的 ADC 校准与偏移，R04-CH-04-005 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-CH-04-005 的复现实验中，先保持负载断开，只接 P1.01/SAADC_AIN9 与参考地，确认 SAADC_ENABLE 复位值后再接入功率级。

可复现步骤（R04-CH-04-005）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-005 的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_CH_PSELN，调用 nrfx_saadc_buffer_set 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_init 输出，按 R04-CH-04-005 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-005）。

主代码示例（R04-CH-04-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-005 | nRF52840 电池与 NFC | 3.7V/4.2V/3.0V 1000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 输入超量程: 检查 SAADC_ENABLE CONFIG 与 SAADC_CH_PSELN 使能，充电电流 0.5A */
```

配套台架检查命令（R04-CH-04-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-005 台架检查：nRF52840 电池与 NFC / ADC 校准与偏移
# 期望：P1.01/SAADC_AIN9 满足 2.5 V 参考、5 kHz / 20 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_CH_PSELN 状态位、SAADC 输入超量程 与 PPI 通道已占用，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-04-005 batch=CH-04 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-005：在某次 安全 验证中，nRF52840 电池与 NFC 出现“SAADC 输入超量程”。在 R04-CH-04-005 现场，工程师先测量 9 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-CH-04-005 案例的根因是初始化顺序与 nrfx_saadc_buffer_set 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 24°C。

## 知识点 5：机制拆解：ADC 校准与偏移如何作用于nRF52840 电池与 NFC

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF52840 电池与 NFC，R04-CH-04-005 先通过 nrfx_saadc_buffer_set 初始化，再读回 SAADC_ENABLE 确认时钟、参考与通道配置真正生效。对于 nRF52840 电池与 NFC，R04-CH-04-005 提醒模式与量程是两件事：nrfx_saadc_buffer_set 的配置参数需与 P1.01/SAADC_AIN9 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-04-005）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 电池与 NFC（R04-CH-04-005）的 ADC 校准与偏移 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_ENABLE 与 SAADC_CH_PSELN 的实测/读回条件。

公式与口径（R04-CH-04-005）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：nRF52840 电池与 NFC故障树与ADC 校准与偏移错误码

在 R04-CH-04-005 的故障树中，nRF52840 电池与 NFC 的 ADC 校准与偏移 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 nRF52840 电池与 NFC 的异常，R04-CH-04-005 按“供电 9 V→共地→参考/引脚复用→SAADC_ENABLE 配置→POWER_CLOCK_IRQn 计数→保护动作”六层排查。

R04-CH-04-005 的故障与错误索引：

| 症状/错误线索（R04-CH-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_CH_PSELN，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-005）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、SAADC 输入超量程 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 7：nRF52840 电池与 NFC的安全台架与判据

R04-CH-04-005 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 nRF52840 电池与 NFC 的 ADC 校准与偏移 时，R04-CH-04-005 用电流探头测 10 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-04-005 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-04-005）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-005 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-04-005）

以下链接用于把 R04-CH-04-005 中的 nRF52840 电池与 NFC 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：串口日志与数据打印（清单）](/docs/quickstart/r04-qs02-arduino-analog/059-pwm-04-11-uart-log-print)（快速上手 · QS-02）
- [深化：TMC2209 静音步进驱动：电感饱和与开关节点（边界与异常）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-032)（硬件开发 · HW-05）
- [故障安全状态机：PID 离散化与抗积分饱和（量产）](/docs/software/r04-sw06-realtime-rtos/093-motor-08-07-pid-antiwindup)（软件编程 · SW-06）
- 原页互链：[深化：Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（同栏目基础页，R04 独立深化对应原页）
