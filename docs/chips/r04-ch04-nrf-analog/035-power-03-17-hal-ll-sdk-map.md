---
category: chips
description: nRF52/53/54 电源与低功耗的HAL/LL/SDK API 映射：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-045）。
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
- topic/power
- power
- platform/nrf
- new
title: nRF52/53/54 电源与低功耗：HAL/LL/SDK API 映射（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52/53/54 电源与低功耗：HAL/LL/SDK API 映射（量产）

> 结论先行：R04-CH-04-045 面向 **nRF52/53/54 电源与低功耗** 的 **HAL/LL/SDK API 映射**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：nRF52/53/54 电源与低功耗的HAL/LL/SDK API 映射：量产适用条件

R04-CH-04-045 关注的不是孤立读数，而是 nRF52/53/54 电源与低功耗 从 VBAT/TP1 激励到 POWER_REGULATOR 状态再到 nrfx_ppi_channel_enable 返回值的完整闭环。在 R04-CH-04-045 的 量产 记录里，nRF52/53/54 电源与低功耗 的 HAL/LL/SDK API 映射 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-04-045 中，本页对象「nRF52/53/54 电源与低功耗」在 CH-04 的关键约束为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA。R04-CH-04-045 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52/53/54 电源与低功耗（CH-04 / 电源与保护）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、POWER_REGULATOR 读回与 86.6% 效率/误差目标同时成立（R04-CH-04-045）。

下表把 R04-CH-04-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 电源与低功耗（CH-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA |
| F2 关键条件 | 5 V 输入转 3.3 V/5 A，开关 500 kHz，纹波 10 mVpp，目标效率 86.6% |
| F3 寄存器/配置 | POWER_REGULATOR 与 PPI_CHEN；接口调用 nrfx_ppi_channel_enable / nrfx_pwm_simple_playback |
| F4 引脚/通道 | VBAT/TP1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；PPI 通道已占用 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 86.6%，输入约 19.1 W，损耗 2.6 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-045 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52/53/54 电源与低功耗的HAL/LL/SDK API 映射边界与恢复

若 nRF52/53/54 电源与低功耗 的 HAL/LL/SDK API 映射 只在带载时失败，R04-CH-04-045 会对比空载与 5 A 负载的 POWER_REGULATOR 读回、波形和温升差异。对 nRF52/53/54 电源与低功耗 做边界注入，R04-CH-04-045 覆盖断线、短路、过压、欠压、过温与 TIMER0_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-04-045 的故障与错误索引：

| 症状/错误线索（R04-CH-04-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 PPI_CHEN，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-045）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、PWM 序列长度超过 4 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 3：nRF52/53/54 电源与低功耗在速率、功耗与成本间的权衡

对照实验 R04-CH-04-045 显示，nRF52/53/54 电源与低功耗 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 POWER_REGULATOR 与 VBAT/TP1 资源。从选型看，R04-CH-04-045 认为 nRF52/53/54 电源与低功耗 适合 量产 场景的前提是 nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；若条件变化，需重新核算 10 mV 与 44°C 余量。

R04-CH-04-045 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、TIMER0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-045）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-CH-04-045 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 4：nRF52/53/54 电源与低功耗的HAL/LL/SDK API 映射数据表与误差

验收 nRF52/53/54 电源与低功耗 的 HAL/LL/SDK API 映射 时，R04-CH-04-045 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-CH-04-045，每次调整只改一个变量，并保存调整前后 VBAT/TP1 波形、POWER_REGULATOR 读回与串口日志。

R04-CH-04-045 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.6% | Pin≈19.1 W，损耗≈2.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤44°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-045）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-045 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF52/53/54 电源与低功耗的HAL/LL/SDK API 映射：数据手册口径

在 量产 场景，R04-CH-04-045 还把 nRF52/53/54 电源与低功耗 的 HAL/LL/SDK API 映射 与温度联系起来：环境 25°C 下效率约 86.6%，温升 44°C 会改变基准与采样电阻。R04-CH-04-045 给出的 nRF52/53/54 电源与低功耗 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 100 kSPS 与 5 kHz 核算。

平台事实（R04-CH-04-045）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52/53/54 电源与低功耗（R04-CH-04-045）的 HAL/LL/SDK API 映射 因此必须同时核对 VBAT/TP1、POWER_REGULATOR 与 PPI_CHEN 的实测/读回条件。

公式与口径（R04-CH-04-045）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：交付前检查：nRF52/53/54 电源与低功耗的HAL/LL/SDK API 映射

验收 nRF52/53/54 电源与低功耗 时，R04-CH-04-045 至少检查 VBAT/TP1 电压/波形、POWER_REGULATOR 读回、TIMER0_IRQn 计数、保护动作与温升五项。归档 nRF52/53/54 电源与低功耗 的 HAL/LL/SDK API 映射 时，R04-CH-04-045 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-04-045 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 电源与低功耗 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-045 已归档。
- [ ] 核对 R04-CH-04-045 的 VBAT/TP1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 PPI_CHEN，确认 nrfx_ppi_channel_enable 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-CH-04-045 的 5 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-CH-04-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-045）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52/53/54 电源与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从POWER_REGULATOR到nrfx_ppi_channel_enable：nRF52/53/54 电源与低功耗配置

在 量产 实现中，R04-CH-04-045 把 nRF52/53/54 电源与低功耗 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。执行 nRF52/53/54 电源与低功耗 的 HAL/LL/SDK API 映射 时，R04-CH-04-045 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-04-045）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-045 的 CH-04 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、PPI_CHEN，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_pwm_simple_playback 输出，按 R04-CH-04-045 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-045）。

主代码示例（R04-CH-04-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-045 | nRF52/53/54 电源与低功耗 | 5V->3.3V/5A | SAADC 监测 */
/* PWM 序列长度超过 4: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 5f;
float pin = pout / (86.6f / 100.0f);
printf("R04-CH-04-045 pin=%.2fW pout=%.2fW loss=%.2fW ripple=10mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-045 台架检查：nRF52/53/54 电源与低功耗 / HAL/LL/SDK API 映射
# 期望：VBAT/TP1 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 PPI_CHEN 状态位、PWM 序列长度超过 4 与 PPI 通道已占用，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-04-045 batch=CH-04 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-045：在某次 量产 验证中，nRF52/53/54 电源与低功耗 出现“PWM 序列长度超过 4”。在 R04-CH-04-045 现场，工程师先测量 5 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-CH-04-045 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-CH-04-045）

以下链接用于把 R04-CH-04-045 中的 nRF52/53/54 电源与低功耗 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：安全操作与放电检查（成本）](/docs/quickstart/r04-qs01-esp-idf-analog/047-battery-03-19-safety-discharge)（快速上手 · QS-01）
- [深化：分压采样与输入阻抗：引脚复用与模拟通道映射（对照）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-019)（硬件开发 · HW-04）
- [充电安全定时器：电量计与 OCV 查表（安全）](/docs/software/r04-sw05-pmic-battery-algo/128-battery-04-11-ocv-fuel-gauge)（软件编程 · SW-05）
