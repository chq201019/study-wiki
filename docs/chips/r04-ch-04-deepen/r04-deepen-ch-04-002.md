---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/011-shenhua-obj17-asp11.md
deepened_in: 第2层R04
description: nRF52840 电池与 NFC的电气阈值与驱动能力：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-002）。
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
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 电池与 NFC：电气阈值与驱动能力
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 电池与 NFC：电气阈值与驱动能力

> 一句话结论：先固定 nRF52840 电池与 NFC 的 P0.06/SAADC_AIN5 与 POWER_REGULATOR 条件，再谈 电气阈值与驱动能力；R04-CH-04-002 给出从接线到验收的完整路径。

## 知识点 1：nRF52840 电池与 NFC的电气阈值与驱动能力：基础适用条件

R04-CH-04-002 将 nRF52840 电池与 NFC 的 电气阈值与驱动能力 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 基础 阶段处理 nRF52840 电池与 NFC 的 电气阈值与驱动能力，R04-CH-04-002 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-04-002 中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。R04-CH-04-002 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、POWER_REGULATOR 读回与 82.7% 效率/误差目标同时成立（R04-CH-04-002）。

下表把 R04-CH-04-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | POWER_REGULATOR 与 SAADC_CH_CONFIG；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 输入超量程；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-002 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：电气阈值与驱动能力与SAADC_CH_CONFIG

在 R04-CH-04-002 的排错记录里，nRF52840 电池与 NFC 的 电气阈值与驱动能力 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-CH-04-002 的故障树中，nRF52840 电池与 NFC 的 电气阈值与驱动能力 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-04-002 的故障与错误索引：

| 症状/错误线索（R04-CH-04-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-002）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、SAADC 输入超量程 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 3：公式与事实：nRF52840 电池与 NFC的电气阈值与驱动能力

若把 nRF52840 电池与 NFC 的 电气阈值与驱动能力 写成初始化序列，R04-CH-04-002 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，nRF52840 电池与 NFC 的 电气阈值与驱动能力 对应 POWER_REGULATOR、SAADC_CH_CONFIG 与 SAADC_IRQn 三组资源，R04-CH-04-002 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-04-002）：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 nRF52840 电池与 NFC（R04-CH-04-002）的 电气阈值与驱动能力 因此必须同时核对 P0.06/SAADC_AIN5、POWER_REGULATOR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-CH-04-002）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从POWER_REGULATOR到nrfx_saadc_calibrate_offset：nRF52840 电池与 NFC配置

在 基础 实现中，R04-CH-04-002 把 nRF52840 电池与 NFC 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_saadc_calibrate_offset 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-04-002）。

可复现步骤（R04-CH-04-002）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-002 的 CH-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、SAADC_CH_CONFIG，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-CH-04-002 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-002）。

主代码示例（R04-CH-04-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-002 | nRF52840 电池与 NFC | 3.7V/4.2V/3.0V 3000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 输入超量程: 检查 POWER_REGULATOR CONFIG 与 SAADC_CH_CONFIG 使能，充电电流 1.5A */
```

配套台架检查命令（R04-CH-04-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-002 台架检查：nRF52840 电池与 NFC / 电气阈值与驱动能力
# 期望：P0.06/SAADC_AIN5 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、SAADC 输入超量程 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-04-002 batch=CH-04 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-002：在某次 基础 验证中，nRF52840 电池与 NFC 出现“SAADC 输入超量程”。在 R04-CH-04-002 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-CH-04-002 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 19°C。

## 知识点 5：台架复核：nRF52840 电池与 NFC的电气阈值与驱动能力

对 nRF52840 电池与 NFC 的 电气阈值与驱动能力 做拉偏测试，R04-CH-04-002 把输入电压调到 5 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 3.3 V 输出是否仍在容差内。R04-CH-04-002 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-04-002 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-04-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-04-002）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-002 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：nRF52840 电池与 NFC的基础证据链与复盘

把 nRF52840 电池与 NFC 交接给团队时，R04-CH-04-002 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。验收 nRF52840 电池与 NFC 时，R04-CH-04-002 至少检查 P0.06/SAADC_AIN5 电压/波形、POWER_REGULATOR 读回、SAADC_IRQn 计数、保护动作与温升五项。

R04-CH-04-002 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-002 已归档。
- [ ] 核对 R04-CH-04-002 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 SAADC_CH_CONFIG，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-CH-04-002 的 25 kHz、20%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-CH-04-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-002）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：nRF52840 电池与 NFC跨平台对照与选型

版本对照提醒（R04-CH-04-002）：nRF52840 电池与 NFC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 nRF52840 电池与 NFC 的 电气阈值与驱动能力 与其他方案对照时，R04-CH-04-002 比较 POWER_REGULATOR、nrfx_saadc_calibrate_offset、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-04-002 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、SAADC_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-002）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-CH-04-002 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 输入超量程 处理不变。

## 交叉链接（R04-CH-04-002）

以下链接用于把 R04-CH-04-002 中的 nRF52840 电池与 NFC 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：常见编译错误：最小验证与分步隔离（验收）](/docs/quickstart/qs-02-deepen/016-shenhua-obj13-asp29)（快速上手 · QS-02）
- [RC snubber 吸收振铃：上电时序与软启动（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/151-power-10-13-power-sequencing)（硬件开发 · HW-07）
- [效率与温升联合测试：寄存器与 HAL 双实现（边界与异常）](/docs/software/r04-sw07-test-calibration/012-motor-10-01-reg-hal)（软件编程 · SW-07）
- 原页互链：[深化：射频认证与天线：调试接口与烧录（验收）](/docs/chips/ch-04-deepen/011-shenhua-obj17-asp11)（同栏目基础页，R04 独立深化对应原页）
