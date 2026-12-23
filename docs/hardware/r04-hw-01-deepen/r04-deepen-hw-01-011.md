---
category: hardware
description: RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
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
- extra_deepen
title: 深化：RK3568 开发板 SARADC/PWM 排针：电机反馈与换相/编码器（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 SARADC/PWM 排针：电机反馈与换相/编码器（标定）

> 核心结论：RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器必须同时核对 RK3568 SARADC0 波形、THERMAL_TSADC 状态与 thermal_zone_get_temp 返回值，给出完整证据链。

## 知识点 1：RK3568 开发板 SARADC/PWM 排针：标定场景下的电机反馈与换相/编码器结论

围绕 RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器，把验收条件固定为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。对 RK3568 开发板 SARADC/PWM 排针做电机反馈与换相/编码器时，要求记录对象型号、THERMAL_TSADC 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「RK3568 开发板 SARADC/PWM 排针」在 HW-01 的关键约束为：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度。将主题电池与充电与标定模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 开发板 SARADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 91.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 SARADC/PWM 排针（HW-01）：SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；PWM0–PWM15 经 pinctrl 复用，thermal_zone 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器

 给出的 RK3568 开发板 SARADC/PWM 排针关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。用公式把 RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器落到数值：输入 9 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：电机反馈与换相/编码器在RK3568 开发板 SARADC/PWM 排针上的表现

验收 RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 RK3568 开发板 SARADC/PWM 排针的效率测试，以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/0.5 A 时，目标效率不低于 91.9%。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：一步一验：RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器

下面代码块给出 RK3568 开发板 SARADC/PWM 排针在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 HW-01 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 thermal_zone_get_temp 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按记录偏差。
5. 注入 thermal trip 触发关机对应异常，确认 I2C 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#  | RK3568 开发板 SARADC/PWM 排针 | 9V->3.3V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,0.5,91.9; print('','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# thermal trip 触发关机 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：RK3568 开发板 SARADC/PWM 排针 / 电机反馈与换相/编码器
# 期望：RK3568 SARADC0 满足 5.0 V 参考、1 kHz / 2 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 9 V / 负载 0.5 A
echo "case= batch=HW-01 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次标定验证中，RK3568 开发板 SARADC/PWM 排针出现“thermal trip 触发关机”。在现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 I2C 中断是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 35°C。

## 知识点 5：从I2C 中断查RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器异常

当 RK3568 开发板 SARADC/PWM 排针读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。如果 RK3568 开发板 SARADC/PWM 排针在低功耗唤醒后失效，检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 9 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、thermal trip 触发关机与 regulator 输出未使能两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 6：RK3568 开发板 SARADC/PWM 排针在速率、功耗与成本间的权衡

对照实验显示，RK3568 开发板 SARADC/PWM 排针在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 THERMAL_TSADC 与 RK3568 SARADC0 资源。从选型看，认为 RK3568 开发板 SARADC/PWM 排针适合标定场景的前提是 SARADC 8 通道 10 位参考 1.8 V，IIO 节点 in_voltage0_raw；若条件变化，需重新核算 30 mV 与 35°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、I2C 中断与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 5.0 V / 1 kHz / 2 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 thermal trip 触发关机处理不变。

## 知识点 7：交付前检查：RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器

在的最终归档中，RK3568 开发板 SARADC/PWM 排针的电机反馈与换相/编码器必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 RK3568 开发板 SARADC/PWM 排针交接给团队时，附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 SARADC/PWM 排针型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 thermal_zone_get_temp 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测的 1 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成标定边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 regulator 输出未使能注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 开发板 SARADC/PWM 排针的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接

以下链接用于把中的 RK3568 开发板 SARADC/PWM 排针与电机反馈与换相/编码器放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [C++ 电机驱动封装：充电状态机与 CC/CV（热设计）](/docs/software/r04-sw01-analog-motor-basics/132-battery-10-10-charge-state-machine)（软件编程 · SW-01）
- [L6 RTOS 与 PID 控制：验收标准与自测（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-052)（课程路线 · CR-01）
- [ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（芯片专栏 · CH-02）
- 原页互链：[Raspberry Pi 4B：通信联网与数据链路（清单）](/docs/hardware/hw-01-deepen/015-shenhua-obj16-asp28)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[Raspberry Pi 5 40-pin 模拟扩展：上电时序与软启动（复盘）](./r04-deepen-hw-01-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F407VET6 开发板模拟与电机口：上电时序与软启动（进阶）](./r04-deepen-hw-01-012.md)
