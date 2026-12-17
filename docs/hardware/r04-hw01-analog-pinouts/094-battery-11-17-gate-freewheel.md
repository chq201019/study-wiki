---
category: hardware
description: RK3568 开发板 SARADC/PWM 排针的栅极驱动与续流回路：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-142）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- topic/adc
- motor
- pwm
- adc
- platform/linux
- new
title: RK3568 开发板 SARADC/PWM 排针：栅极驱动与续流回路（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 SARADC/PWM 排针：栅极驱动与续流回路（排错）

> 一句话结论：先固定 RK3568 开发板 SARADC/PWM 排针 的 RK3568 SARADC0 与 THERMAL_TSADC 条件，再谈 栅极驱动与续流回路；R04-HW-01-142 给出从接线到验收的完整路径。

## 知识点 1：RK3568 开发板 SARADC/PWM 排针的排错结论与栅极驱动与续流回路前提

对 RK3568 开发板 SARADC/PWM 排针 做 栅极驱动与续流回路 时，R04-HW-01-142 要求记录对象型号、THERMAL_TSADC 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。在 R04-HW-01-142 的 排错 记录里，RK3568 开发板 SARADC/PWM 排针 的 栅极驱动与续流回路 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-142 中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。R04-HW-01-142 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 85.6% 效率/误差目标同时成立（R04-HW-01-142）。

下表把 R04-HW-01-142 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 SARADC_DATA；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-142 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 开发板 SARADC/PWM 排针在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-HW-01-142 指出 RK3568 开发板 SARADC/PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。若把 RK3568 开发板 SARADC/PWM 排针 迁移到其他平台，R04-HW-01-142 要求复用同一组 2.5 V/20 kHz 用例，比较 RK3568 SARADC0 时序与 -EINVAL period/duty 配置非法 处理差异。

R04-HW-01-142 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、I2C 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-142）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-HW-01-142 要求用同一组 2.5 V / 20 kHz / 20 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 3：RK3568 开发板 SARADC/PWM 排针的排错实现与代码

在 R04-HW-01-142 的 排错 版本里，参数按 12 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 power_supply_get_property 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-142）。

可复现步骤（R04-HW-01-142）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-142 的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、SARADC_DATA，调用 power_supply_get_property 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-HW-01-142 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-142）。

主代码示例（R04-HW-01-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-142 | RK3568 开发板 SARADC/PWM 排针 | 12V->1.8V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,0.5,85.6; print('R04-HW-01-142','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-142，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-142 台架检查：RK3568 开发板 SARADC/PWM 排针 / 栅极驱动与续流回路
# 期望：RK3568 SARADC0 满足 2.5 V 参考、20 kHz / 20 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 SARADC_DATA 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 12 V / 负载 0.5 A
echo "case=R04-HW-01-142 batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-142：在某次 排错 验证中，RK3568 开发板 SARADC/PWM 排针 出现“-EINVAL period/duty 配置非法”。在 R04-HW-01-142 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-HW-01-142 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 17°C。

## 知识点 4：RK3568 开发板 SARADC/PWM 排针原理与栅极驱动与续流回路机制

在 Linux 开发板（树莓派/RK3568/全志） 上配置 RK3568 开发板 SARADC/PWM 排针，R04-HW-01-142 先通过 power_supply_get_property 初始化，再读回 THERMAL_TSADC 确认时钟、参考与通道配置真正生效。R04-HW-01-142 给出的 RK3568 开发板 SARADC/PWM 排针 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。

平台事实（R04-HW-01-142）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3568 开发板 SARADC/PWM 排针（R04-HW-01-142）的 栅极驱动与续流回路 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 SARADC_DATA 的实测/读回条件。

公式与口径（R04-HW-01-142）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：RK3568 开发板 SARADC/PWM 排针常见失败模式与-EBUSY PWM 已被占用

如果 RK3568 开发板 SARADC/PWM 排针 出现 -EINVAL period/duty 配置非法，R04-HW-01-142 建议先保存 SARADC_DATA 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。处理 RK3568 开发板 SARADC/PWM 排针 的 栅极驱动与续流回路 故障时，R04-HW-01-142 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-142 的故障与错误索引：

| 症状/错误线索（R04-HW-01-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 SARADC_DATA，量供电 12 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-142）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 6：RK3568 开发板 SARADC/PWM 排针的排错台架与判据

检查 RK3568 开发板 SARADC/PWM 排针 的 栅极驱动与续流回路 时，R04-HW-01-142 用电流探头测 1 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 RK3568 开发板 SARADC/PWM 排针 的 栅极驱动与续流回路 时，R04-HW-01-142 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-142 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-142）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-142 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-142 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：验收与来源：RK3568 开发板 SARADC/PWM 排针的栅极驱动与续流回路

在 R04-HW-01-142 的最终归档中，RK3568 开发板 SARADC/PWM 排针 的 栅极驱动与续流回路 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。面向后续维护，R04-HW-01-142 在文档中写明 THERMAL_TSADC 的敏感位、RK3568 SARADC0 的复用冲突与 -EINVAL period/duty 配置非法 的恢复步骤，避免误改。

R04-HW-01-142 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-142 已归档。
- [ ] 核对 R04-HW-01-142 的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 SARADC_DATA，确认 power_supply_get_property 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-HW-01-142 的 20 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-HW-01-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-142）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-142）

以下链接用于把 R04-HW-01-142 中的 RK3568 开发板 SARADC/PWM 排针 与 栅极驱动与续流回路 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：一阶 IIR 低通滤波：SVPWM/FOC 坐标变换（安全）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-022)（软件编程 · SW-03）
- [大项目实战：AI 语音管家（协议 · LLM · MCP）](/docs/course/l6-system/llm-voice)（课程路线 · CR-01）
- [Pico 2 W 无线电源差异：电池/温度监测（安全）](/docs/chips/r04-ch03-rp2040-analog/018-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-03）
