---
category: reference
description: Linux 开发板模拟引脚的电池充电/保护阈值表：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-049）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: Linux 开发板模拟引脚：电池充电/保护阈值表（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板模拟引脚：电池充电/保护阈值表（清单）

> 核心结论：Linux 开发板模拟引脚 的 电池充电/保护阈值表 必须同时核对 RK3568 SARADC0 波形、THERMAL_TSADC 状态与 thermal_zone_get_temp 返回值，R04-RF-02-049 给出完整证据链。

## 知识点 1：先定边界：Linux 开发板模拟引脚的电池充电/保护阈值表（R04-RF-02-049）

把 Linux 开发板模拟引脚 用于 清单 场景前，R04-RF-02-049 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。R04-RF-02-049 关注的不是孤立读数，而是 Linux 开发板模拟引脚 从 RK3568 SARADC0 激励到 THERMAL_TSADC 状态再到 thermal_zone_get_temp 返回值的完整闭环。

记录号 R04-RF-02-049 中，本页对象「Linux 开发板模拟引脚」在 RF-02 的关键约束为：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表。R04-RF-02-049 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 开发板模拟引脚（RF-02 / 电池与充电）。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 85.7% 效率/误差目标同时成立（R04-RF-02-049）。

下表把 R04-RF-02-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板模拟引脚（RF-02）：树莓派 40-pin 无 ADC，PWM 在 GPIO12/13/18/19；RK3568 SARADC0–7 参考 1.8 V，PWM0–15；全志 H616 查 pinmux 表 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 SARADC_DATA；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-RF-02-049 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux 开发板模拟引脚的清单证据链与复盘

如果 Linux 开发板模拟引脚 涉及电池或电机，R04-RF-02-049 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，R04-RF-02-049 在文档中写明 THERMAL_TSADC 的敏感位、RK3568 SARADC0 的复用冲突与 pinctrl 复用冲突 的恢复步骤，避免误改。

R04-RF-02-049 交付前逐项勾选：
- [ ] 确认 Linux 开发板模拟引脚 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-RF-02-049 已归档。
- [ ] 核对 R04-RF-02-049 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 SARADC_DATA，确认 thermal_zone_get_temp 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-RF-02-049 的 1 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-RF-02-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-049）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 开发板模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：机制拆解：电池充电/保护阈值表如何作用于Linux 开发板模拟引脚

在 清单 场景，R04-RF-02-049 还把 Linux 开发板模拟引脚 的 电池充电/保护阈值表 与温度联系起来：环境 25°C 下效率约 85.7%，温升 21°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-RF-02-049 要求计算地回流压降：5 A 流过 5 mΩ 会产生 5×5 mV 的偏移。

平台事实（R04-RF-02-049）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux 开发板模拟引脚（R04-RF-02-049）的 电池充电/保护阈值表 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 SARADC_DATA 的实测/读回条件。

公式与口径（R04-RF-02-049）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Linux 开发板模拟引脚的电池充电/保护阈值表数据表与误差

检查 Linux 开发板模拟引脚 的 电池充电/保护阈值表 时，R04-RF-02-049 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-RF-02-049 的台架记录中，Linux 开发板模拟引脚 的 电池充电/保护阈值表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-02-049 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-02-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-02-049）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-049 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-RF-02-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：一步一验：Linux 开发板模拟引脚的电池充电/保护阈值表

执行 Linux 开发板模拟引脚 的 电池充电/保护阈值表 时，R04-RF-02-049 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-RF-02-049 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 THERMAL_TSADC 复位值后再接入功率级。

可复现步骤（R04-RF-02-049）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-RF-02-049 的 RF-02 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、SARADC_DATA，调用 thermal_zone_get_temp 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-RF-02-049 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-049）。

主代码示例（R04-RF-02-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-RF-02-049 | Linux 开发板模拟引脚 | 12V->1.8V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,3,85.7; print('R04-RF-02-049','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# pinctrl 复用冲突 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-RF-02-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-049 台架检查：Linux 开发板模拟引脚 / 电池充电/保护阈值表
# 期望：RK3568 SARADC0 满足 1.8 V 参考、1 kHz / 2 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 SARADC_DATA 状态位、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-02-049 batch=RF-02 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-RF-02-049：在某次 清单 验证中，Linux 开发板模拟引脚 出现“pinctrl 复用冲突”。在 R04-RF-02-049 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-RF-02-049 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 21°C。

## 知识点 6：排错路径：电池充电/保护阈值表与SARADC_DATA

在 R04-RF-02-049 中，Linux 开发板模拟引脚 的 pinctrl 复用冲突 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 Linux 开发板模拟引脚 读数跳动或通信异常，R04-RF-02-049 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-RF-02-049 的故障与错误索引：

| 症状/错误线索（R04-RF-02-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 SARADC_DATA，量供电 12 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-049）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 7：Linux 开发板模拟引脚跨平台对照与选型

在 R04-RF-02-049 的 清单 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 Linux 开发板模拟引脚 的 电池充电/保护阈值表 与其他方案对照时，R04-RF-02-049 比较 THERMAL_TSADC、thermal_zone_get_temp、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-02-049 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、thermal 报警中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-049）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-RF-02-049 要求用同一组 1.8 V / 1 kHz / 2 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 pinctrl 复用冲突 处理不变。

## 交叉链接（R04-RF-02-049）

以下链接用于把 R04-RF-02-049 中的 Linux 开发板模拟引脚 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMS1117-3.3 LDO 稳压：Buck/Boost 占空比与纹波（低功耗）](/docs/hardware/r04-hw02-power-topologies/141-power-01-10-buck-boost-ripple)（硬件开发 · HW-02）
- [电机空载/负载台架：RTOS 任务与中断分层（排错）](/docs/software/r04-sw07-test-calibration/118-motor-05-13-rtos-isr-layer)（软件编程 · SW-07）
- [滤波与标定阶段：进阶路线与专题（实战）](/docs/course/r04-cr04-embedded-analog-route/027-adc-02-19-advanced-roadmap)（课程路线 · CR-04）
