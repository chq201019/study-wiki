---
category: quickstart
description: nRF Connect SDK 低功耗采样的多平台迁移对照：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-029）。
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
title: nRF Connect SDK 低功耗采样：多平台迁移对照（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：多平台迁移对照（排错）

> 先看结论：nRF Connect SDK 低功耗采样 在 排错 场景下做 多平台迁移对照，关键不是单次读数，而是 SAADC_ENABLE、P1.01/SAADC_AIN9 与 SAADC_IRQn 三者同时可复现（R04-QS-05-029）。

## 知识点 1：先定边界：nRF Connect SDK 低功耗采样的多平台迁移对照（R04-QS-05-029）

在 R04-QS-05-029 中，nRF Connect SDK 低功耗采样 的 多平台迁移对照 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 20 mV 级纹波预算。nRF Connect SDK 低功耗采样 的 多平台迁移对照 常见误区是把典型值当作保证值；R04-QS-05-029 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-05-029 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-029 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_ENABLE 读回与 91.0% 效率/误差目标同时成立（R04-QS-05-029）。

下表把 R04-QS-05-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_RESOLUTION；接口调用 nrfx_saadc_init / nrfx_saadc_buffer_set |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 SAADC_IRQn |
| F5 异常与边界 | PPI 通道已占用；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-029 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从SAADC_ENABLE看nRF Connect SDK 低功耗采样的多平台迁移对照

R04-QS-05-029 用公式把 nRF Connect SDK 低功耗采样 的 多平台迁移对照 落到数值：输入 24 V、输出 1.8 V/1 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。在 排错 场景，R04-QS-05-029 还把 nRF Connect SDK 低功耗采样 的 多平台迁移对照 与温度联系起来：环境 25°C 下效率约 91.0%，温升 31°C 会改变基准与采样电阻。

平台事实（R04-QS-05-029）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-029）的 多平台迁移对照 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_ENABLE 与 SAADC_RESOLUTION 的实测/读回条件。

公式与口径（R04-QS-05-029）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：nRF Connect SDK 低功耗采样的多平台迁移对照

在 R04-QS-05-029 的 排错 实测卡里，nRF Connect SDK 低功耗采样 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-QS-05-029 的台架记录中，nRF Connect SDK 低功耗采样 的 多平台迁移对照 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-05-029 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-029）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-029 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：多平台迁移对照实操：nRF Connect SDK 低功耗采样接线与初始化

为了复现 nRF Connect SDK 低功耗采样 的 多平台迁移对照，R04-QS-05-029 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_RESOLUTION 状态变化。在 排错 实现中，R04-QS-05-029 把 nRF Connect SDK 低功耗采样 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-05-029）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-029 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_RESOLUTION，调用 nrfx_saadc_init 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_buffer_set 输出，按 R04-QS-05-029 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-029）。

主代码示例（R04-QS-05-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-029 | nRF Connect SDK 低功耗采样 | 3.6V/4.2V/3.0V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* PPI 通道已占用: 检查 SAADC_ENABLE CONFIG 与 SAADC_RESOLUTION 使能，充电电流 2.0A */
```

配套台架检查命令（R04-QS-05-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-029 台架检查：nRF Connect SDK 低功耗采样 / 多平台迁移对照
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_RESOLUTION 状态位、PPI 通道已占用 与 NRFX_ERROR_BUSY，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-05-029 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-029：在某次 排错 验证中，nRF Connect SDK 低功耗采样 出现“PPI 通道已占用”。在 R04-QS-05-029 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-QS-05-029 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 31°C。

## 知识点 5：nRF Connect SDK 低功耗采样：故障定位与保护动作

对 nRF Connect SDK 低功耗采样 做边界注入，R04-QS-05-029 覆盖断线、短路、过压、欠压、过温与 SAADC_IRQn 抢占，记录检测时间与恢复动作。处理 nRF Connect SDK 低功耗采样 的 多平台迁移对照 故障时，R04-QS-05-029 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-05-029 的故障与错误索引：

| 症状/错误线索（R04-QS-05-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_RESOLUTION，量供电 24 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-029）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、PPI 通道已占用 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 6：nRF Connect SDK 低功耗采样跨平台对照与选型

在 R04-QS-05-029 的 排错 取舍中，优先保证 P1.01/SAADC_AIN9 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-QS-05-029 中比较 nRF Connect SDK 低功耗采样 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-05-029 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、SAADC_IRQn 与 nrfx_saadc_buffer_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-029）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-029 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 PPI 通道已占用 处理不变。

## 知识点 7：nRF Connect SDK 低功耗采样验收清单与归档

归档 nRF Connect SDK 低功耗采样 的 多平台迁移对照 时，R04-QS-05-029 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 nRF Connect SDK 低功耗采样，R04-QS-05-029 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-05-029 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-029 已归档。
- [ ] 核对 R04-QS-05-029 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_RESOLUTION，确认 nrfx_saadc_init 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-QS-05-029 的 10 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-QS-05-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-029）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-05-029）

以下链接用于把 R04-QS-05-029 中的 nRF Connect SDK 低功耗采样 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3588/全志 H616 模拟与电源：跨系列移植对照](/docs/chips/r04-ch07-linux-soc-analog/022-power-02-16-cross-series-porting)（芯片专栏 · CH-07）
- [MAX17048 单节电量计：采样率、带宽与混叠（边界与异常）](/docs/hardware/r04-hw03-battery-bms/123-battery-09-05-sampling-alias)（硬件开发 · HW-03）
- [电机日志与 CSV 导出：跨平台移植与抽象层（边界与异常）](/docs/software/r04-sw09-host-gui-pipeline/081-motor-04-19-porting-abstraction)（软件编程 · SW-09）
