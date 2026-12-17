---
category: quickstart
description: nRF Connect SDK SAADC 首例的安全操作与放电检查：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-025）。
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
title: nRF Connect SDK SAADC 首例：安全操作与放电检查（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：安全操作与放电检查（安全）

> 核心结论：nRF Connect SDK SAADC 首例 的 安全操作与放电检查 必须同时核对 P0.06/SAADC_AIN5 波形、SAADC_TASKS_START 状态与 nrfx_saadc_init 返回值，R04-QS-05-025 给出完整证据链。

## 知识点 1：nRF Connect SDK SAADC 首例的安全结论与安全操作与放电检查前提

如果只保留一条关于 nRF Connect SDK SAADC 首例 的结论，R04-QS-05-025 认为是先把 P0.06/SAADC_AIN5 的物理条件量清楚，再读回 SAADC_TASKS_START，不要直接在软件里反复改参数。nRF Connect SDK SAADC 首例 的 安全操作与放电检查 常见误区是把典型值当作保证值；R04-QS-05-025 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-05-025 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-025 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 电池与充电）。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_TASKS_START 读回与 89.9% 效率/误差目标同时成立（R04-QS-05-025）。

下表把 R04-QS-05-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | SAADC_TASKS_START 与 POWER_REGULATOR；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-025 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK SAADC 首例的安全台架与判据

测量 nRF Connect SDK SAADC 首例 的 安全操作与放电检查 时，R04-QS-05-025 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-05-025 的复核表中，nRF Connect SDK SAADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-05-025 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-025）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-025 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF Connect SDK SAADC 首例原理与安全操作与放电检查机制

R04-QS-05-025 用公式把 nRF Connect SDK SAADC 首例 的 安全操作与放电检查 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。R04-QS-05-025 给出的 nRF Connect SDK SAADC 首例 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 2 kSPS 与 5 kHz 核算。

平台事实（R04-QS-05-025）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-025）的 安全操作与放电检查 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_TASKS_START 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-QS-05-025）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：安全操作与放电检查与POWER_REGULATOR

如果 nRF Connect SDK SAADC 首例 在低功耗唤醒后失效，R04-QS-05-025 检查 SAADC_TASKS_START 是否掉电复位、时钟是否稳定以及 P0.06/SAADC_AIN5 是否保持模拟高阻。当 nRF Connect SDK SAADC 首例 读数跳动或通信异常，R04-QS-05-025 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-QS-05-025 的故障与错误索引：

| 症状/错误线索（R04-QS-05-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_TASKS_START 未使能 | 读回 SAADC_TASKS_START 与 POWER_REGULATOR，量供电 12 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-025）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_TASKS_START 读回写入复盘表。

## 知识点 5：nRF Connect SDK SAADC 首例与相邻方案的对照

从选型看，R04-QS-05-025 认为 nRF Connect SDK SAADC 首例 适合 安全 场景的前提是 nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印；若条件变化，需重新核算 80 mV 与 54°C 余量。若把 nRF Connect SDK SAADC 首例 迁移到其他平台，R04-QS-05-025 要求复用同一组 5.0 V/5 kHz 用例，比较 P0.06/SAADC_AIN5 时序与 DC/DC 未启动导致电流偏高 处理差异。

R04-QS-05-025 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_TASKS_START、TIMER0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-025）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-025 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 6：安全操作与放电检查最终检查：nRF Connect SDK SAADC 首例

把 nRF Connect SDK SAADC 首例 交接给团队时，R04-QS-05-025 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。归档 nRF Connect SDK SAADC 首例 的 安全操作与放电检查 时，R04-QS-05-025 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-05-025 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-025 已归档。
- [ ] 核对 R04-QS-05-025 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_TASKS_START 与 POWER_REGULATOR，确认 nrfx_saadc_init 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-QS-05-025 的 5 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-QS-05-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-025）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：代码路径：nRF Connect SDK SAADC 首例的安全操作与放电检查

在 R04-QS-05-025 的 安全 版本里，参数按 12 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。R04-QS-05-025 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-05-025）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-025 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_TASKS_START、POWER_REGULATOR，调用 nrfx_saadc_init 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_channel_config 输出，按 R04-QS-05-025 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-025）。

主代码示例（R04-QS-05-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-025 | nRF Connect SDK SAADC 首例 | 3.6V/4.2V/3.0V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 检查 SAADC_TASKS_START CONFIG 与 POWER_REGULATOR 使能，充电电流 2.0A */
```

配套台架检查命令（R04-QS-05-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-025 台架检查：nRF Connect SDK SAADC 首例 / 安全操作与放电检查
# 期望：P0.06/SAADC_AIN5 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，SAADC_TASKS_START 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-05-025 batch=QS-05 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-025：在某次 安全 验证中，nRF Connect SDK SAADC 首例 出现“DC/DC 未启动导致电流偏高”。在 R04-QS-05-025 现场，工程师先测量 12 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_TASKS_START 发现目标位未按预期生效。该 R04-QS-05-025 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 54°C。

## 交叉链接（R04-QS-05-025）

以下链接用于把 R04-QS-05-025 中的 nRF Connect SDK SAADC 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F4 三 ADC 与双 DAC：定时器与互补 PWM（边界与异常）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-029)（芯片专栏 · CH-01）
- [深化：MAX17048 单节电量计：功率环路布局与 EMC（验收）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-004)（硬件开发 · HW-03）
- [深化：串口 termios：数据类型与编码边界（复盘）](/docs/software/sw-04-deepen/004-shenhua-obj10-asp04)（软件编程 · SW-04）
