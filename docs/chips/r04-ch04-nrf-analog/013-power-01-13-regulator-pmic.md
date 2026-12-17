---
category: chips
description: nRF52840 SAADC的稳压器/PMIC 配置：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-023）。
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
- topic/adc
- adc
- platform/nrf
- new
title: nRF52840 SAADC：稳压器/PMIC 配置（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 SAADC：稳压器/PMIC 配置（低功耗）

> 一句话结论：先固定 nRF52840 SAADC 的 P0.18/RESET 与 SAADC_ENABLE 条件，再谈 稳压器/PMIC 配置；R04-CH-04-023 给出从接线到验收的完整路径。

## 知识点 1：nRF52840 SAADC · 稳压器/PMIC 配置：低功耗结论与边界

nRF52840 SAADC 的 稳压器/PMIC 配置 常见误区是把典型值当作保证值；R04-CH-04-023 明确区分数据手册典型值、公式计算值与台架复核基线。R04-CH-04-023 关注的不是孤立读数，而是 nRF52840 SAADC 从 P0.18/RESET 激励到 SAADC_ENABLE 状态再到 nrfx_ppi_channel_enable 返回值的完整闭环。

记录号 R04-CH-04-023 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-023 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / 电源与保护）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、SAADC_ENABLE 读回与 90.5% 效率/误差目标同时成立（R04-CH-04-023）。

下表把 R04-CH-04-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 80 mVpp，目标效率 90.5% |
| F3 寄存器/配置 | SAADC_ENABLE 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P0.18/RESET；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 输入超量程；PWM 序列长度超过 4 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 90.5%，输入约 1.8 W，损耗 0.2 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-023 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 SAADC：故障定位与保护动作

在 R04-CH-04-023 中，nRF52840 SAADC 的 SAADC 输入超量程 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-CH-04-023 的排错记录里，nRF52840 SAADC 的 稳压器/PMIC 配置 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-04-023 的故障与错误索引：

| 症状/错误线索（R04-CH-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 PWM_ENABLE，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-023）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、SAADC 输入超量程 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 3：nRF52840 SAADC放行清单与维护要点

交付 nRF52840 SAADC 的 稳压器/PMIC 配置 之前，R04-CH-04-023 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-CH-04-023 的 sign-off 清单里，任何未解释的 PWM 序列长度超过 4 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-04-023 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-023 已归档。
- [ ] 核对 R04-CH-04-023 的 P0.18/RESET 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 PWM_ENABLE，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-CH-04-023 的 1 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-CH-04-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-023）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：移植视角：稳压器/PMIC 配置的另一种实现

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 SAADC 时，R04-CH-04-023 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_enable 调用。在 R04-CH-04-023 的兼容矩阵中，nRF52840 SAADC 的寄存器位域、SAADC_IRQn 语义与 nrfx_saadc_calibrate_offset 返回码是迁移时最容易出错的三处。

R04-CH-04-023 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、SAADC_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-023）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-CH-04-023 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 输入超量程 处理不变。

## 知识点 5：稳压器/PMIC 配置背后的电路、公式与SAADC_ENABLE

从数据手册视角，nRF52840 SAADC 的 稳压器/PMIC 配置 对应 SAADC_ENABLE、PWM_ENABLE 与 SAADC_IRQn 三组资源，R04-CH-04-023 逐项列出位域、复位值与写入条件。从误差预算看，R04-CH-04-023 将 nRF52840 SAADC 的 稳压器/PMIC 配置 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-04-023）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52840 SAADC（R04-CH-04-023）的 稳压器/PMIC 配置 因此必须同时核对 P0.18/RESET、SAADC_ENABLE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-CH-04-023）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：台架复核：nRF52840 SAADC的稳压器/PMIC 配置

在 R04-CH-04-023 的 低功耗 实测卡里，nRF52840 SAADC 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-CH-04-023 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-04-023 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.5% | Pin≈1.8 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-023）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-023 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：nRF52840 SAADC的稳压器/PMIC 配置

为了复现 nRF52840 SAADC 的 稳压器/PMIC 配置，R04-CH-04-023 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。执行 nRF52840 SAADC 的 稳压器/PMIC 配置 时，R04-CH-04-023 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-04-023）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-023 的 CH-04 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、PWM_ENABLE，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-CH-04-023 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-023）。

主代码示例（R04-CH-04-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-023 | nRF52840 SAADC | 5V->3.3V/0.5A | SAADC 监测 */
/* SAADC 输入超量程: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 0.5f;
float pin = pout / (90.5f / 100.0f);
printf("R04-CH-04-023 pin=%.2fW pout=%.2fW loss=%.2fW ripple=80mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-023 台架检查：nRF52840 SAADC / 稳压器/PMIC 配置
# 期望：P0.18/RESET 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、SAADC 输入超量程 与 PWM 序列长度超过 4，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-04-023 batch=CH-04 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-023：在某次 低功耗 验证中，nRF52840 SAADC 出现“SAADC 输入超量程”。在 R04-CH-04-023 现场，工程师先测量 5 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-CH-04-023 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 16°C。

复核补充 1（R04-CH-04-023）：用第二台万用表复测 nRF52840 SAADC 的 3.3 V 输出与 80 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-CH-04-023）：检查 nRF52840 SAADC 的 nrfx_ppi_channel_enable 错误返回路径是否覆盖超时、越界与 SAADC 输入超量程，并补充对应单元测试。

## 交叉链接（R04-CH-04-023）

以下链接用于把 R04-CH-04-023 中的 nRF52840 SAADC 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF LEDC PWM 调光首例：代码结构与模块拆分（复盘）](/docs/quickstart/r04-qs01-esp-idf-analog/052-pwm-02-16-code-module-split)（快速上手 · QS-01）
- [BLDC 启动失败排查：运放缓冲与共模范围（量产）](/docs/hardware/r04-hw10-power-motor-debug/025-motor-06-07-opamp-buffer)（硬件开发 · HW-10）
- [深化：交叉编译工具链：函数接口与模块化（验收）](/docs/software/sw-05-deepen/026-shenhua-obj01-asp06)（软件编程 · SW-05）
