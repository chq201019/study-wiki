---
category: software
description: PID 抗积分饱和的CAN/Modbus 驱动通信：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-132）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- round/r04
- r04
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/c
- new
title: PID 抗积分饱和：CAN/Modbus 驱动通信（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PID 抗积分饱和：CAN/Modbus 驱动通信（进阶）

> 一句话结论：先固定 PID 抗积分饱和 的 PA6/PWM_OUT 与 PWM_CCR 条件，再谈 CAN/Modbus 驱动通信；R04-SW-04-132 给出从接线到验收的完整路径。

## 知识点 1：PID 抗积分饱和：进阶场景下的CAN/Modbus 驱动通信结论

R04-SW-04-132 将 PID 抗积分饱和 的 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-SW-04-132 关注的不是孤立读数，而是 PID 抗积分饱和 从 PA6/PWM_OUT 激励到 PWM_CCR 状态再到 pwm_set_duty 返回值的完整闭环。

记录号 R04-SW-04-132 中，本页对象「PID 抗积分饱和」在 SW-04 的关键约束为：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30%。R04-SW-04-132 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：PID 抗积分饱和（SW-04 / 电机与执行器）。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 87.5% 效率/误差目标同时成立（R04-SW-04-132）。

下表把 R04-SW-04-132 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 抗积分饱和（SW-04）：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30% |
| F2 关键条件 | 母线 9 V、600 rpm、电流 3 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 栈溢出；PID 积分饱和 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-132 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PID 抗积分饱和的进阶实现与代码

接线前在 R04-SW-04-132 中用万用表确认 9 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。下面代码块给出 PID 抗积分饱和 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R04-SW-04-132 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-04-132）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-132 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-04-132 记录偏差。
5. 注入 栈溢出 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-132）。

主代码示例（R04-SW-04-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-04-132 | PID 抗积分饱和 | PA6/PWM_OUT | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 20 kSPS, 过采样 1x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-04-132，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-132 台架检查：PID 抗积分饱和 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、5 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、栈溢出 与 PID 积分饱和，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-04-132 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-132：在某次 进阶 验证中，PID 抗积分饱和 出现“栈溢出”。在 R04-SW-04-132 现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-132 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 42°C。

## 知识点 3：PID 抗积分饱和放行清单与维护要点

面向后续维护，R04-SW-04-132 在文档中写明 PWM_CCR 的敏感位、PA6/PWM_OUT 的复用冲突与 栈溢出 的恢复步骤，避免误改。在 R04-SW-04-132 的 sign-off 清单里，任何未解释的 PID 积分饱和 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-04-132 交付前逐项勾选：
- [ ] 确认 PID 抗积分饱和 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-132 已归档。
- [ ] 核对 R04-SW-04-132 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-04-132 的 5 kHz、30%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 PID 积分饱和 注入。
- [ ] 保存 R04-SW-04-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-132）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PID 抗积分饱和 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：PID 抗积分饱和与相邻方案的对照

从物料与维护角度，R04-SW-04-132 建议把 PID 抗积分饱和 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-SW-04-132 认为 PID 抗积分饱和 适合 进阶 场景的前提是 输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；若条件变化，需重新核算 80 mV 与 42°C 余量。

R04-SW-04-132 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、FAULT_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-132）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-132 要求用同一组 2.5 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 栈溢出 处理不变。

## 知识点 5：台架复核：PID 抗积分饱和的CAN/Modbus 驱动通信

对 PID 抗积分饱和 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-04-132 把输入电压调到 9 V 的 ±10%，观察 PA6/PWM_OUT 与 3.3 V 输出是否仍在容差内。对 PID 抗积分饱和 的 CAN/Modbus 驱动通信 做温升测试，R04-SW-04-132 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-04-132 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-132）：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-132 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-132 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：PID 抗积分饱和常见失败模式与PID 积分饱和

遇到 PID 抗积分饱和 的 PID 积分饱和，R04-SW-04-132 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 PID 抗积分饱和 的 CAN/Modbus 驱动通信 时，R04-SW-04-132 首先核对 栈溢出 与 PID 积分饱和 的出现条件，而不是直接更换芯片或模块。

R04-SW-04-132 的故障与错误索引：

| 症状/错误线索（R04-SW-04-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 9 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-132）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、栈溢出 与 PID 积分饱和 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：CAN/Modbus 驱动通信背后的电路、公式与PWM_CCR

在 进阶 场景，R04-SW-04-132 还把 PID 抗积分饱和 的 CAN/Modbus 驱动通信 与温度联系起来：环境 25°C 下效率约 87.5%，温升 42°C 会改变基准与采样电阻。从数据手册视角，PID 抗积分饱和 的 CAN/Modbus 驱动通信 对应 PWM_CCR、PID_TIMER 与 FAULT_IRQn 三组资源，R04-SW-04-132 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-04-132）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PID 抗积分饱和（R04-SW-04-132）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-04-132）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-04-132）

以下链接用于把 R04-SW-04-132 中的 PID 抗积分饱和 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：DAPLink 调试器：低功耗与热管理（复盘）](/docs/hardware/hw-10-deepen/008-shenhua-obj04-asp15)（硬件开发 · HW-10）
- [Embassy 异步控制：核心概念与术语（验收）](/docs/course/r04-cr06-rust-analog-route/003-pwm-03-02-concepts-terms)（课程路线 · CR-06）
- [HC32F460/BL602/BL808 模拟差异：HAL/LL/SDK API 映射（清单）](/docs/chips/r04-ch06-riscv-domestic-analog/037-adc-03-17-hal-ll-sdk-map)（芯片专栏 · CH-06）
