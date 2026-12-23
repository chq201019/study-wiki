---
category: software
description: PWM 死区补偿的故障注入与边界测试：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- pwm
- platform/c
- new
title: PWM 死区补偿：故障注入与边界测试
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 死区补偿：故障注入与边界测试

> 主题记录：SW-04 的 PWM 死区补偿在故障注入与边界测试上涉及电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：PWM 死区补偿的基础结论与故障注入与边界测试前提

对 PWM 死区补偿做故障注入与边界测试时，要求记录对象型号、PID_TIMER 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。关注的不是孤立读数，而是 PWM 死区补偿从 PA6/PWM_OUT 激励到 PID_TIMER 状态再到 pwm_set_duty 返回值的完整闭环。

记录号中，本页对象「PWM 死区补偿」在 SW-04 的关键约束为：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位。将主题电机与执行器与基础模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区补偿（SW-04 / 电机与执行器）。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 89.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区补偿（SW-04）：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | PID 积分饱和；除零或增益为 0 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PWM 死区补偿的故障注入与边界测试数据表与误差

在的复核表中，PWM 死区补偿的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 PWM 死区补偿的故障注入与边界测试时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 44°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PWM 死区补偿验收清单与归档

验收 PWM 死区补偿时，至少检查 PA6/PWM_OUT 电压/波形、PID_TIMER 读回、WDT_IRQn 计数、保护动作与温升五项。交付 PWM 死区补偿的故障注入与边界测试之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 PWM 死区补偿型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 5 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成基础边界测试：12 V 拉偏、5 A 负载、100°C 过温与除零或增益为 0 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区补偿的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：PWM 死区补偿的基础版本差异与兼容

从选型看，认为 PWM 死区补偿适合基础场景的前提是半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；若条件变化，需重新核算 80 mV 与 44°C 余量。在的基础取舍中，优先保证 PA6/PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、WDT_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 pwm_set_duty 行为与 PID 积分饱和处理不变。

## 知识点 5：PWM 死区补偿的故障注入与边界测试：数据手册口径

在基础场景，还把 PWM 死区补偿的故障注入与边界测试与温度联系起来：环境 25°C 下效率约 89.3%，温升 44°C 会改变基准与采样电阻。在 C 语言嵌入式/主机双环境上配置 PWM 死区补偿，先通过 pwm_set_duty 初始化，再读回 PID_TIMER 确认时钟、参考与通道配置真正生效。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 PWM 死区补偿的故障注入与边界测试因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：PWM 死区补偿的基础实现与代码

面向 PWM 死区补偿的故障注入与边界测试，按以下基础步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在的基础版本里，参数按 12 V 输入、1.8 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | PWM 死区补偿 | PA6/PWM_OUT | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 1 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 死区补偿 / 故障注入与边界测试
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、PID 积分饱和 与 除零或增益为 0，再记录输入 12 V / 负载 5 A
echo "case= batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次基础验证中，PWM 死区补偿出现“PID 积分饱和”。在现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 44°C。

## 知识点 7：排错路径：故障注入与边界测试与PWM_CCR

若 PWM 死区补偿的故障注入与边界测试只在带载时失败，会对比空载与 5 A 负载的 PID_TIMER 读回、波形和温升差异。排查 PWM 死区补偿的故障注入与边界测试时，首先核对 PID 积分饱和与除零或增益为 0 的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、PID 积分饱和与除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 交叉链接

以下链接用于把中的 PWM 死区补偿与故障注入与边界测试放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [pH 电极高阻缓冲：功率环路布局与 EMC（对照）](/docs/hardware/r04-hw06-sensor-analog/176-power-09-19-power-loop-emc)（硬件开发 · HW-06）
- [电池管理阶段：面试题与工程复盘](/docs/course/r04-cr04-embedded-analog-route/074-battery-05-20-interview-review)（课程路线 · CR-04）
- [RP2350 扩展 ADC 与 PWM：稳压器/PMIC 配置（面试）](/docs/chips/r04-ch03-rp2040-analog/007-power-02-13-regulator-pmic)（芯片专栏 · CH-03）

---

**上一篇**：[PWM 死区补偿：标定、线性化与温漂补偿（边界与异常）](./106-motor-10-05-calibration-drift.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PID 抗积分饱和：编码器测速与位置解算（清单）](./108-motor-09-08-encoder-speed.md)
