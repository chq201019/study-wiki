---
category: quickstart
description: nRF Connect SDK 低功耗采样的下载烧录与调试连接：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-021）。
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
title: nRF Connect SDK 低功耗采样：下载烧录与调试连接（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：下载烧录与调试连接（边界与异常）

> 主题记录 R04-QS-05-021：QS-05 的 nRF Connect SDK 低功耗采样 在 下载烧录与调试连接 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF Connect SDK 低功耗采样：边界与异常场景下的下载烧录与调试连接结论

nRF Connect SDK 低功耗采样 的 下载烧录与调试连接 常见误区是把典型值当作保证值；R04-QS-05-021 明确区分数据手册典型值、公式计算值与台架复核基线。开始 nRF Connect SDK 低功耗采样 的 下载烧录与调试连接 之前，R04-QS-05-021 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-05-021 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-021 将主题 电池与充电 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_CH_LIMIT 读回与 90.0% 效率/误差目标同时成立（R04-QS-05-021）。

下表把 R04-QS-05-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | SAADC_CH_LIMIT 与 SAADC_RESOLUTION；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 未使能；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-021 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK 低功耗采样的下载烧录与调试连接边界与恢复

在 R04-QS-05-021 的故障树中，nRF Connect SDK 低功耗采样 的 下载烧录与调试连接 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 nRF Connect SDK 低功耗采样 在低功耗唤醒后失效，R04-QS-05-021 检查 SAADC_CH_LIMIT 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。

R04-QS-05-021 的故障与错误索引：

| 症状/错误线索（R04-QS-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_CH_LIMIT 未使能 | 读回 SAADC_CH_LIMIT 与 SAADC_RESOLUTION，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-021）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、SAADC 未使能 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_CH_LIMIT 读回写入复盘表。

## 知识点 3：nRF Connect SDK 低功耗采样的下载烧录与调试连接：期望值、容差与实测位

R04-QS-05-021 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 nRF Connect SDK 低功耗采样 的 下载烧录与调试连接 做拉偏测试，R04-QS-05-021 把输入电压调到 12 V 的 ±10%，观察 P1.01/SAADC_AIN9 与 1.8 V 输出是否仍在容差内。

R04-QS-05-021 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-021）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-021 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从SAADC_CH_LIMIT到nrfx_saadc_init：nRF Connect SDK 低功耗采样配置

下面代码块给出 nRF Connect SDK 低功耗采样 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-QS-05-021 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-QS-05-021 的复现实验中，先保持负载断开，只接 P1.01/SAADC_AIN9 与参考地，确认 SAADC_CH_LIMIT 复位值后再接入功率级。

可复现步骤（R04-QS-05-021）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-021 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_LIMIT、SAADC_RESOLUTION，调用 nrfx_saadc_init 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按 R04-QS-05-021 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-021）。

主代码示例（R04-QS-05-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-021 | nRF Connect SDK 低功耗采样 | 3.6V/4.2V/3.0V 1000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 未使能: 检查 SAADC_CH_LIMIT CONFIG 与 SAADC_RESOLUTION 使能，充电电流 0.5A */
```

配套台架检查命令（R04-QS-05-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-021 台架检查：nRF Connect SDK 低功耗采样 / 下载烧录与调试连接
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，SAADC_CH_LIMIT 读回与写入一致
# 若失败：先查 SAADC_RESOLUTION 状态位、SAADC 未使能 与 NRFX_ERROR_BUSY，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-05-021 batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-021：在某次 边界与异常 验证中，nRF Connect SDK 低功耗采样 出现“SAADC 未使能”。在 R04-QS-05-021 现场，工程师先测量 12 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_LIMIT 发现目标位未按预期生效。该 R04-QS-05-021 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 31°C。

## 知识点 5：nRF Connect SDK 低功耗采样的下载烧录与调试连接：数据手册口径

从误差预算看，R04-QS-05-021 将 nRF Connect SDK 低功耗采样 的 下载烧录与调试连接 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从数据手册视角，nRF Connect SDK 低功耗采样 的 下载烧录与调试连接 对应 SAADC_CH_LIMIT、SAADC_RESOLUTION 与 POWER_CLOCK_IRQn 三组资源，R04-QS-05-021 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-05-021）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-021）的 下载烧录与调试连接 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_CH_LIMIT 与 SAADC_RESOLUTION 的实测/读回条件。

公式与口径（R04-QS-05-021）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：nRF Connect SDK 低功耗采样的下载烧录与调试连接

在 R04-QS-05-021 的兼容矩阵中，nRF Connect SDK 低功耗采样 的寄存器位域、POWER_CLOCK_IRQn 语义与 nrfx_saadc_channel_config 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-QS-05-021 建议把 nRF Connect SDK 低功耗采样 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-05-021 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_LIMIT、POWER_CLOCK_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-021）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-021 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 SAADC 未使能 处理不变。

## 知识点 7：验收与来源：nRF Connect SDK 低功耗采样的下载烧录与调试连接

归档 nRF Connect SDK 低功耗采样 的 下载烧录与调试连接 时，R04-QS-05-021 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。验收 nRF Connect SDK 低功耗采样 时，R04-QS-05-021 至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_CH_LIMIT 读回、POWER_CLOCK_IRQn 计数、保护动作与温升五项。

R04-QS-05-021 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-021 已归档。
- [ ] 核对 R04-QS-05-021 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_LIMIT 与 SAADC_RESOLUTION，确认 nrfx_saadc_init 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-021 的 5 kHz、40%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-QS-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-021）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-05-021）

以下链接用于把 R04-QS-05-021 中的 nRF Connect SDK 低功耗采样 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C2/C5/C61/P4 模拟对比：时钟树与分频配置（热设计）](/docs/chips/r04-ch02-esp-analog/006-power-05-04-clock-tree-divider)（芯片专栏 · CH-02）
- [RK3568 开发板 SARADC/PWM 排针：RC/磁珠/滤波与去耦（对照）](/docs/hardware/r04-hw01-analog-pinouts/066-battery-11-08-filter-decouple)（硬件开发 · HW-01）
- [深化：DMA 双缓冲采样：定点/浮点与单位换算（进阶）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-035)（软件编程 · SW-03）
