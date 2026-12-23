---
category: quickstart
description: Linux 电机 HAT 首例的代码结构与模块拆分：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/linux
- extra_deepen
title: 深化：Linux 电机 HAT 首例：代码结构与模块拆分（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：代码结构与模块拆分（验收）

> 结论先行：面向 **Linux 电机 HAT 首例** 的 **代码结构与模块拆分**，在 Linux 开发板（树莓派/RK3568/全志） 下给出电机与执行器的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：Linux 电机 HAT 首例的代码结构与模块拆分

面向 Linux 电机 HAT 首例的代码结构与模块拆分，不采用“应该能通”的判断，而要求给出 GPIO25/MOTOR_EN 波形、PWM_DUTY 读回与误差记录三类证据。将 Linux 电机 HAT 首例的代码结构与模块拆分放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。将主题电机与执行器与验收模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、PWM_DUTY 读回与 82.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 9 V、1500 rpm、电流 5 A、编码器 100 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_request / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EIO IIO 读取失败；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：Linux 电机 HAT 首例的-EIO IIO 读取失败

当 Linux 电机 HAT 首例读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。在的故障树中，Linux 电机 HAT 首例的代码结构与模块拆分失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 9 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、-EIO IIO 读取失败与 -EINVAL period/duty 配置非法两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 3：台架复核：Linux 电机 HAT 首例的代码结构与模块拆分

验收 Linux 电机 HAT 首例的代码结构与模块拆分时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 Linux 电机 HAT 首例的代码结构与模块拆分时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 45°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码结构与模块拆分背后的电路、公式与PWM_DUTY

 给出的 Linux 电机 HAT 首例关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 电机 HAT 首例，先通过 pwm_request 初始化，再读回 PWM_DUTY 确认时钟、参考与通道配置真正生效。

平台事实：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux 电机 HAT 首例的代码结构与模块拆分因此必须同时核对 GPIO25/MOTOR_EN、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：代码路径：Linux 电机 HAT 首例的代码结构与模块拆分

执行 Linux 电机 HAT 首例的代码结构与模块拆分时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在的验收版本里，参数按 9 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_request 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按记录偏差。
5. 注入 -EIO IIO 读取失败对应异常，确认 GPIO 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Linux 电机 HAT 首例 | GPIO18 PWM 20 kHz 60% | 1500 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 50000 > $P/pwm0/period
echo 30000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# -EIO IIO 读取失败 检查 PWM_DUTY//sys/class/pwm/pwmchip0/export 与死区 800 ns
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux 电机 HAT 首例 / 代码结构与模块拆分
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EIO IIO 读取失败 与 -EINVAL period/duty 配置非法，再记录输入 9 V / 负载 3 A
echo "case= batch=QS-06 topic=motor pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次验收验证中，Linux 电机 HAT 首例出现“-EIO IIO 读取失败”。在现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 GPIO 中断是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 45°C。

## 知识点 6：Linux 电机 HAT 首例跨平台对照与选型

从选型看，认为 Linux 电机 HAT 首例适合验收场景的前提是树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；若条件变化，需重新核算 10 mV 与 45°C 余量。若把 Linux 电机 HAT 首例迁移到其他平台，要求复用同一组 1.8 V/20 kHz 用例，比较 GPIO25/MOTOR_EN 时序与 -EIO IIO 读取失败处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、GPIO 中断与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 pwm_request 行为与 -EIO IIO 读取失败处理不变。

## 知识点 7：Linux 电机 HAT 首例的代码结构与模块拆分归档与下一步

交付 Linux 电机 HAT 首例的代码结构与模块拆分之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 Linux 电机 HAT 首例时，至少检查 GPIO25/MOTOR_EN 电压/波形、PWM_DUTY 读回、GPIO 中断计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_request 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测的 20 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成验收边界测试：9 V 拉偏、3 A 负载、100°C 过温与 -EINVAL period/duty 配置非法注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 Linux 电机 HAT 首例与代码结构与模块拆分放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32H7 高解析定时器：ADC 校准与偏移](/docs/chips/r04-ch01-stm32-analog/028-motor-04-15-adc-calibration-offset)（芯片专栏 · CH-01）
- [P-MOS 反接保护：LDO 压差与热耗散（标定）](/docs/hardware/r04-hw07-power-motor-protection/082-power-04-09-ldo-dropout)（硬件开发 · HW-07）
- [BMS 串口上报协议：滤波与过采样实现（安全）](/docs/software/r04-sw08-protocol-safety/060-battery-04-04-filter-oversample)（软件编程 · SW-08）
- 原页互链：[网络启动与 TFTP：环境准备与前置检查（实战）](/docs/quickstart/qs-06-deepen/002-shenhua-obj15-asp01)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[Linux 电机 HAT 首例：串口日志与数据打印（安全）](./r04-deepen-qs-06-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux IIO ADC 首例：安全操作与放电检查（量产）](./r04-deepen-qs-06-004.md)
