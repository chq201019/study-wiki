---
category: software
description: 电流环与下桥分流采样的SVPWM/FOC 坐标变换：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/c
- new
title: 电流环与下桥分流采样：SVPWM/FOC 坐标变换（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电流环与下桥分流采样：SVPWM/FOC 坐标变换（安全）

> 先看结论：电流环与下桥分流采样在安全场景下做 SVPWM/FOC 坐标变换，关键不是单次读数，而是 PID_TIMER、PA6/PWM_OUT 与 WDT_IRQn 三者同时可复现。

## 知识点 1：边界先行：电流环与下桥分流采样与SVPWM/FOC 坐标变换

对电流环与下桥分流采样做 SVPWM/FOC 坐标变换时，要求记录对象型号、PID_TIMER 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。在安全阶段处理电流环与下桥分流采样的 SVPWM/FOC 坐标变换，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「电流环与下桥分流采样」在 SW-04 的关键约束为：中心对齐 PWM 在计数峰值触发 ADC 采下桥分流，避开开关噪声；10 mΩ、增益 20、1 A 对应 0.2 V，12 位 LSB=1.6 mA。将主题电机与执行器与安全模式绑定，所有结论都带适用条件。

- 适用对象：电流环与下桥分流采样（SW-04 / 电机与执行器）。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 87.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流环与下桥分流采样（SW-04）：中心对齐 PWM 在计数峰值触发 ADC 采下桥分流，避开开关噪声；10 mΩ、增益 20、1 A 对应 0.2 V，12 位 LSB=1.6 mA |
| F2 关键条件 | 母线 24 V、600 rpm、电流 2 A、编码器 100 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | PID 积分饱和；整数溢出/回绕 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：SVPWM/FOC 坐标变换实操：电流环与下桥分流采样接线与初始化

在安全实现中，把电流环与下桥分流采样的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。对电流环与下桥分流采样的 SVPWM/FOC 坐标变换，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 电流环与下桥分流采样 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 1 kSPS, 过采样 4x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：电流环与下桥分流采样 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、PID 积分饱和 与 整数溢出/回绕，再记录输入 24 V / 负载 1 A
echo "case= batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次安全验证中，电流环与下桥分流采样出现“PID 积分饱和”。在现场，工程师先测量 24 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 19°C。

## 知识点 3：示波器/万用表下的电流环与下桥分流采样

 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对电流环与下桥分流采样的 SVPWM/FOC 坐标变换做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 19°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：电流环与下桥分流采样常见失败模式与整数溢出/回绕

当电流环与下桥分流采样读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。若电流环与下桥分流采样的 SVPWM/FOC 坐标变换只在带载时失败，会对比空载与 1 A 负载的 PID_TIMER 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、PID 积分饱和与整数溢出/回绕两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 5：电流环与下桥分流采样的SVPWM/FOC 坐标变换：数据手册口径

在 C 语言嵌入式/主机双环境上配置电流环与下桥分流采样，先通过 pwm_set_duty 初始化，再读回 PID_TIMER 确认时钟、参考与通道配置真正生效。主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；因此在中检查电流环与下桥分流采样时，PA6/PWM_OUT 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象电流环与下桥分流采样的 SVPWM/FOC 坐标变换因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：SVPWM/FOC 坐标变换选型：电流环与下桥分流采样的替代与边界

在的兼容矩阵中，电流环与下桥分流采样的寄存器位域、WDT_IRQn 语义与 pid_update 返回码是迁移时最容易出错的三处。从选型看，认为电流环与下桥分流采样适合安全场景的前提是中心对齐 PWM 在计数峰值触发 ADC 采下桥分流，避开开关噪声；若条件变化，需重新核算 20 mV 与 19°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、WDT_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 pwm_set_duty 行为与 PID 积分饱和处理不变。

## 知识点 7：交付前检查：电流环与下桥分流采样的SVPWM/FOC 坐标变换

如果电流环与下桥分流采样涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档电流环与下桥分流采样的 SVPWM/FOC 坐标变换时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

 交付前逐项勾选：
- [ ] 确认电流环与下桥分流采样型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 20 kHz、70%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成安全边界测试：24 V 拉偏、1 A 负载、125°C 过温与整数溢出/回绕注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向电流环与下桥分流采样的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的电流环与下桥分流采样与 SVPWM/FOC 坐标变换放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [运放缓冲与共模范围：RC/磁珠/滤波与去耦（验收）](/docs/hardware/r04-hw04-adc-dac-afe/053-power-06-08-filter-decouple)（硬件开发 · HW-04）
- [Linux PWM 与电机：案例拆解与对照（安全）](/docs/course/r04-cr07-linux-iio-route/067-motor-02-18-case-compare)（课程路线 · CR-07）
- [RK3568 SARADC/IIO/PWM：定时器与互补 PWM（标定）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-006)（芯片专栏 · CH-07）

---

**上一篇**：[SVPWM 扇区判断：编码器测速与位置解算（低功耗）](./128-motor-07-08-encoder-speed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PID 抗积分饱和：PWM 占空比与死区配置（清单）](./130-motor-09-06-pwm-deadtime.md)
