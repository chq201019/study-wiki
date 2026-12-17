---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/030-shenhua-obj10-asp09.md
deepened_in: 第2层R04
description: PWM 占空比与频率计算的电量计与 OCV 查表：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-016）。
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
- topic/battery
- battery
- topic/pwm
- pwm
- platform/c
- extra_deepen
title: 深化：PWM 占空比与频率计算：电量计与 OCV 查表（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：PWM 占空比与频率计算：电量计与 OCV 查表（清单）

> 适用边界：R04-SW-04-016 讨论 PWM 占空比与频率计算 的 电量计与 OCV 查表，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：PWM 占空比与频率计算的电量计与 OCV 查表：清单适用条件

如果只保留一条关于 PWM 占空比与频率计算 的结论，R04-SW-04-016 认为是先把 PA0/ADC_IN 的物理条件量清楚，再读回 ADC_DATA，不要直接在软件里反复改参数。围绕 PWM 占空比与频率计算 的 电量计与 OCV 查表，R04-SW-04-016 把验收条件固定为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。

记录号 R04-SW-04-016 中，本页对象「PWM 占空比与频率计算」在 SW-04 的关键约束为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数。R04-SW-04-016 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 占空比与频率计算（SW-04 / 电池与充电）。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 84.4% 效率/误差目标同时成立（R04-SW-04-016）。

下表把 R04-SW-04-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 占空比与频率计算（SW-04）：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | PID 积分饱和；整数溢出/回绕 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-016 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：电量计与 OCV 查表如何作用于PWM 占空比与频率计算

从误差预算看，R04-SW-04-016 将 PWM 占空比与频率计算 的 电量计与 OCV 查表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；因此在 R04-SW-04-016 中检查 PWM 占空比与频率计算 时，PA0/ADC_IN 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-SW-04-016）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PWM 占空比与频率计算（R04-SW-04-016）的 电量计与 OCV 查表 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径（R04-SW-04-016）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：可复现步骤：PWM 占空比与频率计算的电量计与 OCV 查表

为避免把配置错误误判为硬件故障，R04-SW-04-016 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA0/ADC_IN 的输出。在 清单 实现中，R04-SW-04-016 把 PWM 占空比与频率计算 的参数写成可配置常量，禁止把 20 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-04-016）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-016 的 SW-04 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按 R04-SW-04-016 记录偏差。
5. 注入 PID 积分饱和 对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-016）。

主代码示例（R04-SW-04-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-016 | PWM 占空比与频率计算 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 1 kSPS, 过采样 4x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（R04-SW-04-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-016 台架检查：PWM 占空比与频率计算 / 电量计与 OCV 查表
# 期望：PA0/ADC_IN 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、PID 积分饱和 与 整数溢出/回绕，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-04-016 batch=SW-04 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-016：在某次 清单 验证中，PWM 占空比与频率计算 出现“PID 积分饱和”。在 R04-SW-04-016 现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该 R04-SW-04-016 案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 54°C。

## 知识点 4：测量记录：电量计与 OCV 查表在PWM 占空比与频率计算上的表现

对 PWM 占空比与频率计算 的 电量计与 OCV 查表 做温升测试，R04-SW-04-016 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 PWM 占空比与频率计算 的效率测试，R04-SW-04-016 以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/0.5 A 时，目标效率不低于 84.4%。

R04-SW-04-016 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-04-016）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-016 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：PWM 占空比与频率计算与相邻方案的对照

从选型看，R04-SW-04-016 认为 PWM 占空比与频率计算 适合 清单 场景的前提是 72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；若条件变化，需重新核算 10 mV 与 54°C 余量。在 R04-SW-04-016 的 清单 取舍中，优先保证 PA0/ADC_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-04-016 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、TIMER_PID_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-016）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-04-016 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 adc_read_raw 行为与 PID 积分饱和 处理不变。

## 知识点 6：PWM 占空比与频率计算的电量计与 OCV 查表边界与恢复

对 PWM 占空比与频率计算 做边界注入，R04-SW-04-016 覆盖断线、短路、过压、欠压、过温与 TIMER_PID_IRQn 抢占，记录检测时间与恢复动作。遇到 PWM 占空比与频率计算 的 整数溢出/回绕，R04-SW-04-016 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-04-016 的故障与错误索引：

| 症状/错误线索（R04-SW-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-016）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 125°C、PID 积分饱和 与 整数溢出/回绕 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 7：验收与来源：PWM 占空比与频率计算的电量计与 OCV 查表

在 R04-SW-04-016 的 sign-off 清单里，任何未解释的 整数溢出/回绕 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 PWM 占空比与频率计算 涉及电池或电机，R04-SW-04-016 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-04-016 交付前逐项勾选：
- [ ] 确认 PWM 占空比与频率计算 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-016 已归档。
- [ ] 核对 R04-SW-04-016 的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测 R04-SW-04-016 的 20 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 整数溢出/回绕 注入。
- [ ] 保存 R04-SW-04-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-016）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 占空比与频率计算 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-04-016）

以下链接用于把 R04-SW-04-016 中的 PWM 占空比与频率计算 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 走线与辐射：栅极驱动与续流回路（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/072-motor-08-17-gate-freewheel)（硬件开发 · HW-07）
- [PID 闭环阶段：分步实验与接线（热设计）](/docs/course/r04-cr04-embedded-analog-route/026-motor-04-05-lab-wiring)（课程路线 · CR-04）
- [ESP32-C6 ADC 与 Wi-Fi 6：PWM 定时器与死区（复盘）](/docs/chips/r04-ch02-esp-analog/008-battery-04-08-pwm-deadtime)（芯片专栏 · CH-02）
- 原页互链：[深化：串口 termios：标准库与生态选型（进阶）](/docs/software/sw-04-deepen/030-shenhua-obj10-asp09)（同栏目基础页，R04 独立深化对应原页）
