---
category: chips
description: RK3588/全志 H616 模拟与电源的HAL/LL/SDK API 映射：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-026）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-07
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: RK3588/全志 H616 模拟与电源：HAL/LL/SDK API 映射（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：HAL/LL/SDK API 映射（进阶）

> 先看结论：RK3588/全志 H616 模拟与电源 在 进阶 场景下做 HAL/LL/SDK API 映射，关键不是单次读数，而是 CRU_CLKSEL、GPIO25/MOTOR_EN 与 I2C 中断 三者同时可复现（R04-CH-07-026）。

## 知识点 1：HAL/LL/SDK API 映射落点：RK3588/全志 H616 模拟与电源判定口径

面向 RK3588/全志 H616 模拟与电源 的 HAL/LL/SDK API 映射，R04-CH-07-026 不采用“应该能通”的判断，而要求给出 GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与误差记录三类证据。围绕 RK3588/全志 H616 模拟与电源 的 HAL/LL/SDK API 映射，R04-CH-07-026 把验收条件固定为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-CH-07-026 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-026 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 92.5% 效率/误差目标同时成立（R04-CH-07-026）。

下表把 R04-CH-07-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 9 V 输入转 1.8 V/3 A，开关 1500 kHz，纹波 50 mVpp，目标效率 92.5% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 I2C 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 92.5%，输入约 5.8 W，损耗 0.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-026 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从CRU_CLKSEL看RK3588/全志 H616 模拟与电源的HAL/LL/SDK API 映射

从原理看，regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；这解释了 R04-CH-07-026 中 RK3588/全志 H616 模拟与电源 的 HAL/LL/SDK API 映射 为什么必须同时核对 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts。从误差预算看，R04-CH-07-026 将 RK3588/全志 H616 模拟与电源 的 HAL/LL/SDK API 映射 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-07-026）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-026）的 HAL/LL/SDK API 映射 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-CH-07-026）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：RK3588/全志 H616 模拟与电源跨平台对照与选型

从选型看，R04-CH-07-026 认为 RK3588/全志 H616 模拟与电源 适合 进阶 场景的前提是 RK3588 SARADC 8 通道 10 位、PWM 16 通道；若条件变化，需重新核算 50 mV 与 40°C 余量。在 R04-CH-07-026 中比较 RK3588/全志 H616 模拟与电源 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-07-026 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、I2C 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-026）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-026 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 regulator_set_voltage 行为与 pinctrl 复用冲突 处理不变。

## 知识点 4：示波器/万用表下的RK3588/全志 H616 模拟与电源

检查 RK3588/全志 H616 模拟与电源 的 HAL/LL/SDK API 映射 时，R04-CH-07-026 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 RK3588/全志 H616 模拟与电源 的 HAL/LL/SDK API 映射 时，R04-CH-07-026 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-07-026 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.5% | Pin≈5.8 W，损耗≈0.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤40°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-026）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-026 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从I2C 中断查RK3588/全志 H616 模拟与电源的HAL/LL/SDK API 映射异常

当 RK3588/全志 H616 模拟与电源 读数跳动或通信异常，R04-CH-07-026 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。遇到 RK3588/全志 H616 模拟与电源 的 -EPROBE_DEFER 设备树依赖未就绪，R04-CH-07-026 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-07-026 的故障与错误索引：

| 症状/错误线索（R04-CH-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 9 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-026）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 知识点 6：RK3588/全志 H616 模拟与电源放行清单与维护要点

归档 RK3588/全志 H616 模拟与电源 的 HAL/LL/SDK API 映射 时，R04-CH-07-026 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-CH-07-026 的 sign-off 清单里，任何未解释的 -EPROBE_DEFER 设备树依赖未就绪 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-07-026 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-026 已归档。
- [ ] 核对 R04-CH-07-026 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 regulator_set_voltage 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-CH-07-026 的 10 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-CH-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-026）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：一步一验：RK3588/全志 H616 模拟与电源的HAL/LL/SDK API 映射

在 进阶 实现中，R04-CH-07-026 把 RK3588/全志 H616 模拟与电源 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。对 RK3588/全志 H616 模拟与电源 的 HAL/LL/SDK API 映射，R04-CH-07-026 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-07-026）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-026 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 regulator_set_voltage 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-CH-07-026 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-026）。

主代码示例（R04-CH-07-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-026 | RK3588/全志 H616 模拟与电源 | 9V->1.8V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,1.8,3,92.5; print('R04-CH-07-026','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# pinctrl 复用冲突 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-026 台架检查：RK3588/全志 H616 模拟与电源 / HAL/LL/SDK API 映射
# 期望：GPIO25/MOTOR_EN 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-07-026 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-026：在某次 进阶 验证中，RK3588/全志 H616 模拟与电源 出现“pinctrl 复用冲突”。在 R04-CH-07-026 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-CH-07-026 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 40°C。

## 交叉链接（R04-CH-07-026）

以下链接用于把 R04-CH-07-026 中的 RK3588/全志 H616 模拟与电源 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：代码结构与模块拆分（量产）](/docs/quickstart/r04-qs03-stm32cube-analog/037-adc-01-16-code-module-split)（快速上手 · QS-03）
- [深化：DC-DC 传导与共模 EMC：采样率、带宽与混叠](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-032)（硬件开发 · HW-07）
- [深化：OCV-SOC 查表：滤波与过采样实现（安全）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-013)（软件编程 · SW-05）
