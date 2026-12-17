---
category: chips
description: nRF52840 电池与 NFC的模拟前端与阈值监测：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-013）。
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
- new
title: nRF52840 电池与 NFC：模拟前端与阈值监测（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 电池与 NFC：模拟前端与阈值监测（复盘）

> 主题记录 R04-CH-04-013：CH-04 的 nRF52840 电池与 NFC 在 模拟前端与阈值监测 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF52840 电池与 NFC的复盘结论与模拟前端与阈值监测前提

在 R04-CH-04-013 中，nRF52840 电池与 NFC 的 模拟前端与阈值监测 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 20 mV 级纹波预算。R04-CH-04-013 关注的不是孤立读数，而是 nRF52840 电池与 NFC 从 P1.01/SAADC_AIN9 激励到 SAADC_ENABLE 状态再到 nrfx_saadc_sample 返回值的完整闭环。

记录号 R04-CH-04-013 中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。R04-CH-04-013 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_ENABLE 读回与 93.5% 效率/误差目标同时成立（R04-CH-04-013）。

下表把 R04-CH-04-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_TASKS_START；接口调用 nrfx_saadc_sample / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 RTC0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；PPI 通道已占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：nRF52840 电池与 NFC的模拟前端与阈值监测

为了复现 nRF52840 电池与 NFC 的 模拟前端与阈值监测，R04-CH-04-013 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_TASKS_START 状态变化。面向 nRF52840 电池与 NFC 的 模拟前端与阈值监测，R04-CH-04-013 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-04-013）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-013 的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_TASKS_START，调用 nrfx_saadc_sample 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按 R04-CH-04-013 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-013）。

主代码示例（R04-CH-04-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-013 | nRF52840 电池与 NFC | 3.7V/4.2V/3.0V 3000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* EasyDMA 缓冲区不在 RAM: 检查 SAADC_ENABLE CONFIG 与 SAADC_TASKS_START 使能，充电电流 1.5A */
```

配套台架检查命令（R04-CH-04-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-013 台架检查：nRF52840 电池与 NFC / 模拟前端与阈值监测
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、EasyDMA 缓冲区不在 RAM 与 PPI 通道已占用，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-04-013 batch=CH-04 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-013：在某次 复盘 验证中，nRF52840 电池与 NFC 出现“EasyDMA 缓冲区不在 RAM”。在 R04-CH-04-013 现场，工程师先测量 5 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-CH-04-013 案例的根因是初始化顺序与 nrfx_saadc_sample 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 52°C。

## 知识点 3：从RTC0_IRQn查nRF52840 电池与 NFC的模拟前端与阈值监测异常

如果 nRF52840 电池与 NFC 在低功耗唤醒后失效，R04-CH-04-013 检查 SAADC_ENABLE 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。遇到 nRF52840 电池与 NFC 的 PPI 通道已占用，R04-CH-04-013 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-04-013 的故障与错误索引：

| 症状/错误线索（R04-CH-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_TASKS_START，量供电 5 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-013）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、EasyDMA 缓冲区不在 RAM 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 4：nRF52840 电池与 NFC的模拟前端与阈值监测归档与下一步

量产前复核 nRF52840 电池与 NFC，R04-CH-04-013 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-CH-04-013 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-04-013 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-013 已归档。
- [ ] 核对 R04-CH-04-013 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_TASKS_START，确认 nrfx_saadc_sample 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-CH-04-013 的 10 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-CH-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-013）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：nRF52840 电池与 NFC的模拟前端与阈值监测：期望值、容差与实测位

验收 nRF52840 电池与 NFC 的 模拟前端与阈值监测 时，R04-CH-04-013 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-CH-04-013 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-04-013 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-04-013）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-013 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：机制拆解：模拟前端与阈值监测如何作用于nRF52840 电池与 NFC

从原理看，nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA；这解释了 R04-CH-04-013 中 nRF52840 电池与 NFC 的 模拟前端与阈值监测 为什么必须同时核对 SAADC_ENABLE 与 SAADC_TASKS_START。对于 nRF52840 电池与 NFC，R04-CH-04-013 提醒模式与量程是两件事：nrfx_saadc_sample 的配置参数需与 P1.01/SAADC_AIN9 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-04-013）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52840 电池与 NFC（R04-CH-04-013）的 模拟前端与阈值监测 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_ENABLE 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-CH-04-013）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：模拟前端与阈值监测的另一种实现

把 nRF52840 电池与 NFC 的 模拟前端与阈值监测 与其他方案对照时，R04-CH-04-013 比较 SAADC_ENABLE、nrfx_saadc_sample、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-CH-04-013 中比较 nRF52840 电池与 NFC 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-04-013 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_sample + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、RTC0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-013）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-CH-04-013 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_sample 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 交叉链接（R04-CH-04-013）

以下链接用于把 R04-CH-04-013 中的 nRF52840 电池与 NFC 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：效率/纹波/温升测量（安全）](/docs/quickstart/r04-qs01-esp-idf-analog/063-motor-03-15-efficiency-ripple-temp)（快速上手 · QS-01）
- [TPS5430 非同步 Buck：运放缓冲与共模范围（排错）](/docs/hardware/r04-hw02-power-topologies/108-motor-06-07-opamp-buffer)（硬件开发 · HW-02）
- [Embassy STM32 异步 ADC：滤波与过采样实现（验收）](/docs/software/r04-sw02-rust-analog-pwm/106-adc-04-04-filter-oversample)（软件编程 · SW-02）
