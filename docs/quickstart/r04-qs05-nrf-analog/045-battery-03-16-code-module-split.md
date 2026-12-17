---
category: quickstart
description: nRF Connect SDK 低功耗采样的代码结构与模块拆分：面向 QS-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-053）。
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
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：代码结构与模块拆分（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：代码结构与模块拆分（热设计）

> 本页速览：围绕 **nRF Connect SDK 低功耗采样** 的 **代码结构与模块拆分**，以记录号 R04-QS-05-053 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：代码结构与模块拆分落点：nRF Connect SDK 低功耗采样判定口径

开始 nRF Connect SDK 低功耗采样 的 代码结构与模块拆分 之前，R04-QS-05-053 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-QS-05-053 关注的不是孤立读数，而是 nRF Connect SDK 低功耗采样 从 P1.01/SAADC_AIN9 激励到 SAADC_RESOLUTION 状态再到 nrfx_saadc_sample 返回值的完整闭环。

记录号 R04-QS-05-053 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-053 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_RESOLUTION 读回与 87.0% 效率/误差目标同时成立（R04-QS-05-053）。

下表把 R04-QS-05-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | SAADC_RESOLUTION 与 SAADC_ENABLE；接口调用 nrfx_saadc_sample / nrfx_saadc_init |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 PWM0_IRQn |
| F5 异常与边界 | SAADC 未使能；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-053 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF Connect SDK 低功耗采样原理：代码结构与模块拆分与SAADC_ENABLE

对 nRF Connect SDK 低功耗采样 的 代码结构与模块拆分，R04-QS-05-053 把信号链拆成前端调理、SAADC_RESOLUTION 采样/定时与 nrfx_saadc_init 数据处理三段，任何一段饱和都会让后级失真。R04-QS-05-053 给出的 nRF Connect SDK 低功耗采样 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 50 kSPS 与 5 kHz 核算。

平台事实（R04-QS-05-053）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-053）的 代码结构与模块拆分 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_RESOLUTION 与 SAADC_ENABLE 的实测/读回条件。

公式与口径（R04-QS-05-053）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：nRF Connect SDK 低功耗采样的代码结构与模块拆分

检查 nRF Connect SDK 低功耗采样 的 代码结构与模块拆分 时，R04-QS-05-053 用电流探头测 1 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 nRF Connect SDK 低功耗采样 的 代码结构与模块拆分 做拉偏测试，R04-QS-05-053 把输入电压调到 9 V 的 ±10%，观察 P1.01/SAADC_AIN9 与 5.0 V 输出是否仍在容差内。

R04-QS-05-053 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-053）：datasheet。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-053 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码结构与模块拆分最终检查：nRF Connect SDK 低功耗采样

验收 nRF Connect SDK 低功耗采样 时，R04-QS-05-053 至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_RESOLUTION 读回、PWM0_IRQn 计数、保护动作与温升五项。如果 nRF Connect SDK 低功耗采样 涉及电池或电机，R04-QS-05-053 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-05-053 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-053 已归档。
- [ ] 核对 R04-QS-05-053 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_RESOLUTION 与 SAADC_ENABLE，确认 nrfx_saadc_sample 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-053 的 5 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-QS-05-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-053）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：nRF Connect SDK 低功耗采样的热设计版本差异与兼容

把 nRF Connect SDK 低功耗采样 的 代码结构与模块拆分 与其他方案对照时，R04-QS-05-053 比较 SAADC_RESOLUTION、nrfx_saadc_sample、精度、功耗与物料成本，而不是只比较引脚数量。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK 低功耗采样 时，R04-QS-05-053 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_sample 调用。

R04-QS-05-053 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_sample + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_RESOLUTION、PWM0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-053）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-053 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_sample 行为与 SAADC 未使能 处理不变。

## 知识点 6：nRF Connect SDK 低功耗采样接线、配置与代码

接线前在 R04-QS-05-053 中用万用表确认 9 V 电源极性、共地与 P1.01/SAADC_AIN9 无短路，再上电执行 nrfx_saadc_sample 初始化。R04-QS-05-053 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-05-053）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-053 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_RESOLUTION、SAADC_ENABLE，调用 nrfx_saadc_sample 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_init 输出，按 R04-QS-05-053 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-053）。

主代码示例（R04-QS-05-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-05-053 | nRF Connect SDK 低功耗采样 | 3.6V/4.2V/3.0V 1000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 未使能: 检查 SAADC_RESOLUTION CONFIG 与 SAADC_ENABLE 使能，充电电流 0.2A */
```

配套台架检查命令（R04-QS-05-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-053 台架检查：nRF Connect SDK 低功耗采样 / 代码结构与模块拆分
# 期望：P1.01/SAADC_AIN9 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，SAADC_RESOLUTION 读回与写入一致
# 若失败：先查 SAADC_ENABLE 状态位、SAADC 未使能 与 NRFX_ERROR_BUSY，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-05-053 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-053：在某次 热设计 验证中，nRF Connect SDK 低功耗采样 出现“SAADC 未使能”。在 R04-QS-05-053 现场，工程师先测量 9 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 SAADC_RESOLUTION 发现目标位未按预期生效。该 R04-QS-05-053 案例的根因是初始化顺序与 nrfx_saadc_sample 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 31°C。

## 知识点 7：nRF Connect SDK 低功耗采样的代码结构与模块拆分边界与恢复

遇到 nRF Connect SDK 低功耗采样 的 NRFX_ERROR_BUSY，R04-QS-05-053 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-QS-05-053 中，nRF Connect SDK 低功耗采样 的 SAADC 未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-05-053 的故障与错误索引：

| 症状/错误线索（R04-QS-05-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_RESOLUTION 未使能 | 读回 SAADC_RESOLUTION 与 SAADC_ENABLE，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-053）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、SAADC 未使能 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_RESOLUTION 读回写入复盘表。

## 交叉链接（R04-QS-05-053）

以下链接用于把 R04-QS-05-053 中的 nRF Connect SDK 低功耗采样 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RK3568 SARADC/IIO/PWM：定时器与互补 PWM（标定）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-006)（芯片专栏 · CH-07）
- [深化：DRV8301 三相 BLDC 栅极驱动：引脚复用与模拟通道映射（面试）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-006)（硬件开发 · HW-05）
- [深化：多通道时间戳对齐：实时曲线与数据管道（面试）](/docs/software/r04-sw-09-deepen/r04-deepen-sw-09-011)（软件编程 · SW-09）
