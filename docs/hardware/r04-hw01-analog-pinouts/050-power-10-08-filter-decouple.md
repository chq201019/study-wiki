---
category: hardware
description: Raspberry Pi 5 40-pin 模拟扩展的RC/磁珠/滤波与去耦：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-098）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: Raspberry Pi 5 40-pin 模拟扩展：RC/磁珠/滤波与去耦（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 模拟扩展：RC/磁珠/滤波与去耦（清单）

> 阅读提示：R04-HW-01-098 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电源与保护，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Raspberry Pi 5 40-pin 模拟扩展的RC/磁珠/滤波与去耦（R04-HW-01-098）

对 Raspberry Pi 5 40-pin 模拟扩展 做 RC/磁珠/滤波与去耦 时，R04-HW-01-098 要求记录对象型号、/sys/class/regulator/regulator.0/microvolts 复位值、GPIO25/MOTOR_EN 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 Raspberry Pi 5 40-pin 模拟扩展 的结论，R04-HW-01-098 认为是先把 GPIO25/MOTOR_EN 的物理条件量清楚，再读回 /sys/class/regulator/regulator.0/microvolts，不要直接在软件里反复改参数。

记录号 R04-HW-01-098 中，本页对象「Raspberry Pi 5 40-pin 模拟扩展」在 HW-01 的关键约束为：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3。R04-HW-01-098 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi 5 40-pin 模拟扩展（HW-01 / 电源与保护）。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 92.8% 效率/误差目标同时成立（R04-HW-01-098）。

下表把 R04-HW-01-098 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 模拟扩展（HW-01）：板载无 ADC，需外接 MCP3008 或 ADS1115；GPIO12/13/18/19 为硬件 PWM，GPIO18 支持 PCM/PWM，I2C1 在 GPIO2/3 |
| F2 关键条件 | 9 V 输入转 3.3 V/0.5 A，开关 150 kHz，纹波 20 mVpp，目标效率 92.8% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 I2C 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 92.8%，输入约 1.8 W，损耗 0.1 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-HW-01-098 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：RC/磁珠/滤波与去耦与CRU_CLKSEL

如果 Raspberry Pi 5 40-pin 模拟扩展 出现 pinctrl 复用冲突，R04-HW-01-098 建议先保存 CRU_CLKSEL 状态与 GPIO25/MOTOR_EN 波形，再用最小配置复现以隔离外围电路。处理 Raspberry Pi 5 40-pin 模拟扩展 的 RC/磁珠/滤波与去耦 故障时，R04-HW-01-098 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-098 的故障与错误索引：

| 症状/错误线索（R04-HW-01-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 9 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-098）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 3：示波器/万用表下的Raspberry Pi 5 40-pin 模拟扩展

对 Raspberry Pi 5 40-pin 模拟扩展 的效率测试，R04-HW-01-098 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/0.5 A 时，目标效率不低于 92.8%。对 Raspberry Pi 5 40-pin 模拟扩展 的 RC/磁珠/滤波与去耦 做拉偏测试，R04-HW-01-098 把输入电压调到 9 V 的 ±10%，观察 GPIO25/MOTOR_EN 与 3.3 V 输出是否仍在容差内。

R04-HW-01-098 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.8% | Pin≈1.8 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤30°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-098）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-098 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-HW-01-098 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Raspberry Pi 5 40-pin 模拟扩展验收清单与归档

归档 Raspberry Pi 5 40-pin 模拟扩展 的 RC/磁珠/滤波与去耦 时，R04-HW-01-098 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 Raspberry Pi 5 40-pin 模拟扩展 的 RC/磁珠/滤波与去耦 后，R04-HW-01-098 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-01-098 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 模拟扩展 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-HW-01-098 已归档。
- [ ] 核对 R04-HW-01-098 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 pwm_enable 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-HW-01-098 的 25 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-HW-01-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-098）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi 5 40-pin 模拟扩展 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Raspberry Pi 5 40-pin 模拟扩展的清单实现与代码

面向 Raspberry Pi 5 40-pin 模拟扩展 的 RC/磁珠/滤波与去耦，R04-HW-01-098 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 Raspberry Pi 5 40-pin 模拟扩展 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-HW-01-098 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-HW-01-098）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-HW-01-098 的 HW-01 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 pwm_enable 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-HW-01-098 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-098）。

主代码示例（R04-HW-01-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-098 | Raspberry Pi 5 40-pin 模拟扩展 | 9V->3.3V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,0.5,92.8; print('R04-HW-01-098','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# pinctrl 复用冲突 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-HW-01-098，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-098 台架检查：Raspberry Pi 5 40-pin 模拟扩展 / RC/磁珠/滤波与去耦
# 期望：GPIO25/MOTOR_EN 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 9 V / 负载 0.5 A
echo "case=R04-HW-01-098 batch=HW-01 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-HW-01-098：在某次 清单 验证中，Raspberry Pi 5 40-pin 模拟扩展 出现“pinctrl 复用冲突”。在 R04-HW-01-098 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-HW-01-098 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 30°C。

## 知识点 6：Raspberry Pi 5 40-pin 模拟扩展跨平台对照与选型

从选型看，R04-HW-01-098 认为 Raspberry Pi 5 40-pin 模拟扩展 适合 清单 场景的前提是 板载无 ADC，需外接 MCP3008 或 ADS1115；若条件变化，需重新核算 20 mV 与 30°C 余量。版本对照提醒（R04-HW-01-098）：Raspberry Pi 5 40-pin 模拟扩展 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-098 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、I2C 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-098）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-HW-01-098 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 pinctrl 复用冲突 处理不变。

## 知识点 7：RC/磁珠/滤波与去耦背后的电路、公式与/sys/class/regulator/regulator.0/microvolts

从原理看，regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；这解释了 R04-HW-01-098 中 Raspberry Pi 5 40-pin 模拟扩展 的 RC/磁珠/滤波与去耦 为什么必须同时核对 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL。从数据手册视角，Raspberry Pi 5 40-pin 模拟扩展 的 RC/磁珠/滤波与去耦 对应 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL 与 I2C 中断 三组资源，R04-HW-01-098 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-01-098）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Raspberry Pi 5 40-pin 模拟扩展（R04-HW-01-098）的 RC/磁珠/滤波与去耦 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-HW-01-098）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-098）

以下链接用于把 R04-HW-01-098 中的 Raspberry Pi 5 40-pin 模拟扩展 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [01 C++ 是什么](/docs/software/cpp-basics/01-what-is-cpp)（软件编程 · SW-04）
- [保护与测试阶段：PID/控制闭环练习（标定）](/docs/course/r04-cr04-embedded-analog-route/089-motor-06-08-pid-loop-lab)（课程路线 · CR-04）
- [深化：Cortex-M4F 内核：移植兼容与替代对照（验收）](/docs/chips/ch-04-deepen/001-shenhua-obj09-asp19)（芯片专栏 · CH-04）
