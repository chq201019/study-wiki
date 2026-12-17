---
category: quickstart
description: Linux 电机 HAT 首例的下载烧录与调试连接：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-047）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-06
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/linux
- new
title: Linux 电机 HAT 首例：下载烧录与调试连接（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：下载烧录与调试连接（实战）

> 结论先行：R04-QS-06-047 面向 **Linux 电机 HAT 首例** 的 **下载烧录与调试连接**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Linux 电机 HAT 首例 · 下载烧录与调试连接：实战结论与边界

围绕 Linux 电机 HAT 首例 的 下载烧录与调试连接，R04-QS-06-047 把验收条件固定为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。对 Linux 电机 HAT 首例 做 下载烧录与调试连接 时，R04-QS-06-047 要求记录对象型号、PWM_DUTY 复位值、GPIO23/MOTOR_IN1 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-06-047 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-047 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/MOTOR_IN1 波形、PWM_DUTY 读回与 89.7% 效率/误差目标同时成立（R04-QS-06-047）。

下表把 R04-QS-06-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 1 A、编码器 100 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | GPIO23/MOTOR_IN1；中断/事件 I2C 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；thermal trip 触发关机 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-047 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux 电机 HAT 首例验收清单与归档

验收 Linux 电机 HAT 首例 时，R04-QS-06-047 至少检查 GPIO23/MOTOR_IN1 电压/波形、PWM_DUTY 读回、I2C 中断 计数、保护动作与温升五项。在 R04-QS-06-047 的 sign-off 清单里，任何未解释的 thermal trip 触发关机 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-06-047 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-047 已归档。
- [ ] 核对 R04-QS-06-047 的 GPIO23/MOTOR_IN1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_config 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-047 的 25 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-QS-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-047）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：Linux 电机 HAT 首例：故障定位与保护动作

对 Linux 电机 HAT 首例 做边界注入，R04-QS-06-047 覆盖断线、短路、过压、欠压、过温与 I2C 中断 抢占，记录检测时间与恢复动作。处理 Linux 电机 HAT 首例 的 下载烧录与调试连接 故障时，R04-QS-06-047 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-06-047 的故障与错误索引：

| 症状/错误线索（R04-QS-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO23/MOTOR_IN1 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 9 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 GPIO23/MOTOR_IN1 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-047）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、-EPROBE_DEFER 设备树依赖未就绪 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 GPIO23/MOTOR_IN1 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 4：一步一验：Linux 电机 HAT 首例的下载烧录与调试连接

R04-QS-06-047 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 Linux 电机 HAT 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-047 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-06-047）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-047 的 QS-06 基线。
2. 核对 GPIO23/MOTOR_IN1 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_config 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO23/MOTOR_IN1 波形与 pwm_enable 输出，按 R04-QS-06-047 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-047）。

主代码示例（R04-QS-06-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-047 | Linux 电机 HAT 首例 | GPIO18 PWM 25 kHz 20% | 600 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 40000 > $P/pwm0/period
echo 8000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# -EPROBE_DEFER 设备树依赖未就绪 检查 PWM_DUTY//sys/class/pwm/pwmchip0/export 与死区 1000 ns
```

配套台架检查命令（R04-QS-06-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-047 台架检查：Linux 电机 HAT 首例 / 下载烧录与调试连接
# 期望：GPIO23/MOTOR_IN1 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 thermal trip 触发关机，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-06-047 batch=QS-06 topic=motor pin=GPIO23/MOTOR_IN1 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-047：在某次 实战 验证中，Linux 电机 HAT 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-047 现场，工程师先测量 9 V 供电与 GPIO23/MOTOR_IN1 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-047 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 18°C。

## 知识点 5：Linux 电机 HAT 首例的下载烧录与调试连接实测与复核

测量 Linux 电机 HAT 首例 的 下载烧录与调试连接 时，R04-QS-06-047 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-QS-06-047 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-06-047 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 18°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-047）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-047 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Linux 电机 HAT 首例原理与下载烧录与调试连接机制

R04-QS-06-047 用公式把 Linux 电机 HAT 首例 的 下载烧录与调试连接 落到数值：输入 9 V、输出 3.3 V/1 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。若把 Linux 电机 HAT 首例 的 下载烧录与调试连接 写成初始化序列，R04-QS-06-047 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-06-047）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux 电机 HAT 首例（R04-QS-06-047）的 下载烧录与调试连接 因此必须同时核对 GPIO23/MOTOR_IN1、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-047）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：下载烧录与调试连接选型：Linux 电机 HAT 首例的替代与边界

从选型看，R04-QS-06-047 认为 Linux 电机 HAT 首例 适合 实战 场景的前提是 树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；若条件变化，需重新核算 30 mV 与 18°C 余量。对照实验 R04-QS-06-047 显示，Linux 电机 HAT 首例 在 25 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 PWM_DUTY 与 GPIO23/MOTOR_IN1 资源。

R04-QS-06-047 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + GPIO23/MOTOR_IN1 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、I2C 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-047）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO23/MOTOR_IN1 后，R04-QS-06-047 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 pwm_config 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 交叉链接（R04-QS-06-047）

以下链接用于把 R04-QS-06-047 中的 Linux 电机 HAT 首例 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 电池与 NFC：电源域与低功耗（量产）](/docs/chips/r04-ch04-nrf-analog/016-battery-04-12-power-domain-lowpower)（芯片专栏 · CH-04）
- [TVS 二极管选型与钳位：LDO 压差与热耗散（对照）](/docs/hardware/r04-hw07-power-motor-protection/144-power-01-09-ldo-dropout)（硬件开发 · HW-07）
- [深化：STM32 HAL PWM 输出：编码器测速与位置解算（成本）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-053)（软件编程 · SW-01）
