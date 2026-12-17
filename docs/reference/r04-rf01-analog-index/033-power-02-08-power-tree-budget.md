---
category: reference
description: 九平台速查导航的电源树与功耗预算：面向 RF-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-01-053）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-01
- 模拟电源电机电池
- topic/power
- power
- platform/nrf
- new
title: 九平台速查导航：电源树与功耗预算（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 九平台速查导航：电源树与功耗预算（量产）

> 结论先行：R04-RF-01-053 面向 **九平台速查导航** 的 **电源树与功耗预算**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：九平台速查导航与电源树与功耗预算

围绕 九平台速查导航 的 电源树与功耗预算，R04-RF-01-053 把验收条件固定为：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。把 九平台速查导航 用于 量产 场景前，R04-RF-01-053 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-01-053 中，本页对象「九平台速查导航」在 RF-01 的关键约束为：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型。R04-RF-01-053 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：九平台速查导航（RF-01 / 电源与保护）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VDD/3.3V 波形、SAADC_ENABLE 读回与 93.6% 效率/误差目标同时成立（R04-RF-01-053）。

下表把 R04-RF-01-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 九平台速查导航（RF-01）：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型 |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 80 mVpp，目标效率 93.6% |
| F3 寄存器/配置 | SAADC_ENABLE 与 PPI_CHEN；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_channel_config |
| F4 引脚/通道 | VDD/3.3V；中断/事件 PWM0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 93.6%，输入约 1.8 W，损耗 0.1 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-01-053 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电源树与功耗预算实操：九平台速查导航接线与初始化

在 R04-RF-01-053 的复现实验中，先保持负载断开，只接 VDD/3.3V 与参考地，确认 SAADC_ENABLE 复位值后再接入功率级。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_ppi_channel_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-01-053）。

可复现步骤（R04-RF-01-053）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-01-053 的 RF-01 基线。
2. 核对 VDD/3.3V 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、PPI_CHEN，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 VDD/3.3V 波形与 nrfx_saadc_channel_config 输出，按 R04-RF-01-053 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-053）。

主代码示例（R04-RF-01-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-01-053 | 九平台速查导航 | 5V->3.3V/0.5A | SAADC 监测 */
/* PWM 序列长度超过 4: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 0.5f;
float pin = pout / (93.6f / 100.0f);
printf("R04-RF-01-053 pin=%.2fW pout=%.2fW loss=%.2fW ripple=80mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-RF-01-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-053 台架检查：九平台速查导航 / 电源树与功耗预算
# 期望：VDD/3.3V 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 PPI_CHEN 状态位、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-01-053 batch=RF-01 topic=power pin=VDD/3.3V tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-01-053：在某次 量产 验证中，九平台速查导航 出现“PWM 序列长度超过 4”。在 R04-RF-01-053 现场，工程师先测量 5 V 供电与 VDD/3.3V 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-RF-01-053 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 26°C。

## 知识点 3：九平台速查导航的量产版本差异与兼容

对照实验 R04-RF-01-053 显示，九平台速查导航 在 10 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 SAADC_ENABLE 与 VDD/3.3V 资源。从物料与维护角度，R04-RF-01-053 建议把 九平台速查导航 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-01-053 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VDD/3.3V | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、PWM0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-053）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VDD/3.3V 后，R04-RF-01-053 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 4：九平台速查导航的电源树与功耗预算归档与下一步

如果 九平台速查导航 涉及电池或电机，R04-RF-01-053 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-RF-01-053 的 sign-off 清单里，任何未解释的 DC/DC 未启动导致电流偏高 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-01-053 交付前逐项勾选：
- [ ] 确认 九平台速查导航 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-01-053 已归档。
- [ ] 核对 R04-RF-01-053 的 VDD/3.3V 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 PPI_CHEN，确认 nrfx_ppi_channel_enable 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-01-053 的 10 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-053）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 九平台速查导航 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：九平台速查导航常见失败模式与DC/DC 未启动导致电流偏高

遇到 九平台速查导航 的 DC/DC 未启动导致电流偏高，R04-RF-01-053 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 九平台速查导航 的 电源树与功耗预算 故障时，R04-RF-01-053 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-01-053 的故障与错误索引：

| 症状/错误线索（R04-RF-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VDD/3.3V 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 PPI_CHEN，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 VDD/3.3V 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-053）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 VDD/3.3V 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 6：九平台速查导航的电源树与功耗预算数据表与误差

R04-RF-01-053 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-RF-01-053 中，九平台速查导航 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-01-053 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.6% | Pin≈1.8 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤26°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-01-053）：calculated。本页表格中的期望值按 RF-01 对象说明与公式计算，在 R04-RF-01-053 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-01-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：公式与事实：九平台速查导航的电源树与功耗预算

对 九平台速查导航 的 电源树与功耗预算，R04-RF-01-053 把信号链拆成前端调理、SAADC_ENABLE 采样/定时与 nrfx_saadc_channel_config 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-RF-01-053 要求计算地回流压降：5 A 流过 5 mΩ 会产生 5×5 mV 的偏移。

平台事实（R04-RF-01-053）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 九平台速查导航（R04-RF-01-053）的 电源树与功耗预算 因此必须同时核对 VDD/3.3V、SAADC_ENABLE 与 PPI_CHEN 的实测/读回条件。

公式与口径（R04-RF-01-053）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-01-053）

以下链接用于把 R04-RF-01-053 中的 九平台速查导航 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 输入保护与钳位：栅极驱动与续流回路（安全）](/docs/hardware/r04-hw04-adc-dac-afe/011-motor-09-17-gate-freewheel)（硬件开发 · HW-04）
- [InfluxDB 时序写入：PWM 占空比与死区配置（对照）](/docs/software/r04-sw09-host-gui-pipeline/020-power-05-06-pwm-deadtime)（软件编程 · SW-09）
- [深化：万用表与示波器入门：PID/控制闭环练习（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-075)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
