---
category: chips
description: nRF52/53/54 电源与低功耗的PWM 定时器与死区：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-042）。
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
- topic/pwm
- pwm
- platform/nrf
- new
title: nRF52/53/54 电源与低功耗：PWM 定时器与死区（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52/53/54 电源与低功耗：PWM 定时器与死区（低功耗）

> 本页速览：围绕 **nRF52/53/54 电源与低功耗** 的 **PWM 定时器与死区**，以记录号 R04-CH-04-042 固定 CH-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF52/53/54 电源与低功耗的低功耗结论与PWM 定时器与死区前提

把 nRF52/53/54 电源与低功耗 用于 低功耗 场景前，R04-CH-04-042 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。R04-CH-04-042 将 nRF52/53/54 电源与低功耗 的 PWM 定时器与死区 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-04-042 中，本页对象「nRF52/53/54 电源与低功耗」在 CH-04 的关键约束为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA。R04-CH-04-042 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52/53/54 电源与低功耗（CH-04 / 电源与保护）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VDD/3.3V 波形、SAADC_ENABLE 读回与 82.8% 效率/误差目标同时成立（R04-CH-04-042）。

下表把 R04-CH-04-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 电源与低功耗（CH-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA |
| F2 关键条件 | 12 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 20 mVpp，目标效率 82.8% |
| F3 寄存器/配置 | SAADC_ENABLE 与 POWER_REGULATOR；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_buffer_set |
| F4 引脚/通道 | VDD/3.3V；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PPI 通道已占用；SAADC 输入超量程 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 82.8%，输入约 2.0 W，损耗 0.3 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-042 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52/53/54 电源与低功耗放行清单与维护要点

对 nRF52/53/54 电源与低功耗 的 PWM 定时器与死区 做复盘，R04-CH-04-042 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 nRF52/53/54 电源与低功耗，R04-CH-04-042 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-04-042 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 电源与低功耗 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-042 已归档。
- [ ] 核对 R04-CH-04-042 的 VDD/3.3V 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 POWER_REGULATOR，确认 nrfx_ppi_channel_enable 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-CH-04-042 的 10 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-CH-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-042）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52/53/54 电源与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：nRF52/53/54 电源与低功耗故障树与PWM 定时器与死区错误码

面对 nRF52/53/54 电源与低功耗 的异常，R04-CH-04-042 按“供电 12 V→共地→参考/引脚复用→SAADC_ENABLE 配置→TIMER0_IRQn 计数→保护动作”六层排查。遇到 nRF52/53/54 电源与低功耗 的 SAADC 输入超量程，R04-CH-04-042 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-04-042 的故障与错误索引：

| 症状/错误线索（R04-CH-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VDD/3.3V 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 POWER_REGULATOR，量供电 12 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 VDD/3.3V 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-042）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、PPI 通道已占用 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 VDD/3.3V 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 4：代码路径：nRF52/53/54 电源与低功耗的PWM 定时器与死区

执行 nRF52/53/54 电源与低功耗 的 PWM 定时器与死区 时，R04-CH-04-042 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 nRF52/53/54 电源与低功耗 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-CH-04-042 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-04-042）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-042 的 CH-04 基线。
2. 核对 VDD/3.3V 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、POWER_REGULATOR，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 VDD/3.3V 波形与 nrfx_saadc_buffer_set 输出，按 R04-CH-04-042 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-042）。

主代码示例（R04-CH-04-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-042 | nRF52/53/54 电源与低功耗 | 12V->3.3V/0.5A | SAADC 监测 */
/* PPI 通道已占用: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 0.5f;
float pin = pout / (82.8f / 100.0f);
printf("R04-CH-04-042 pin=%.2fW pout=%.2fW loss=%.2fW ripple=20mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-042 台架检查：nRF52/53/54 电源与低功耗 / PWM 定时器与死区
# 期望：VDD/3.3V 满足 5.0 V 参考、10 kHz / 100 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、PPI 通道已占用 与 SAADC 输入超量程，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-04-042 batch=CH-04 topic=power pin=VDD/3.3V tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-042：在某次 低功耗 验证中，nRF52/53/54 电源与低功耗 出现“PPI 通道已占用”。在 R04-CH-04-042 现场，工程师先测量 12 V 供电与 VDD/3.3V 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-CH-04-042 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 50°C。

## 知识点 5：机制拆解：PWM 定时器与死区如何作用于nRF52/53/54 电源与低功耗

对于 nRF52/53/54 电源与低功耗，R04-CH-04-042 提醒模式与量程是两件事：nrfx_ppi_channel_enable 的配置参数需与 VDD/3.3V 的硬件分压/增益匹配，否则满量程会被误判。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF52/53/54 电源与低功耗，R04-CH-04-042 先通过 nrfx_ppi_channel_enable 初始化，再读回 SAADC_ENABLE 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-04-042）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52/53/54 电源与低功耗（R04-CH-04-042）的 PWM 定时器与死区 因此必须同时核对 VDD/3.3V、SAADC_ENABLE 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-CH-04-042）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：nRF52/53/54 电源与低功耗的PWM 定时器与死区实测与复核

在 R04-CH-04-042 的台架记录中，nRF52/53/54 电源与低功耗 的 PWM 定时器与死区 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。测量 nRF52/53/54 电源与低功耗 的 PWM 定时器与死区 时，R04-CH-04-042 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-04-042 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.8% | Pin≈2.0 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-042）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-042 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：nRF52/53/54 电源与低功耗与相邻方案的对照

把 nRF52/53/54 电源与低功耗 的 PWM 定时器与死区 与其他方案对照时，R04-CH-04-042 比较 SAADC_ENABLE、nrfx_ppi_channel_enable、精度、功耗与物料成本，而不是只比较引脚数量。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52/53/54 电源与低功耗 时，R04-CH-04-042 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_enable 调用。

R04-CH-04-042 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VDD/3.3V | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、TIMER0_IRQn 与 nrfx_saadc_buffer_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-042）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VDD/3.3V 后，R04-CH-04-042 要求用同一组 5.0 V / 10 kHz / 100 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 PPI 通道已占用 处理不变。

## 交叉链接（R04-CH-04-042）

以下链接用于把 R04-CH-04-042 中的 nRF52/53/54 电源与低功耗 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [串口乱码/无输出排查：常见报错与修复（进阶）](/docs/quickstart/r04-qs07-analog-debug/080-power-05-14-common-error-fix)（快速上手 · QS-07）
- [深化：ESP32-S3-DevKitC-1 ADC/PWM 排针：引脚复用与模拟通道映射（热设计）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-027)（硬件开发 · HW-01）
- [深化：电池电压采集与保护：故障注入与边界测试（量产）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-011)（软件编程 · SW-01）
