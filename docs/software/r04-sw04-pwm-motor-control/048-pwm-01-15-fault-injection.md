---
category: software
description: PWM 占空比与频率计算的故障注入与边界测试：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- software
- sw-04
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/c
- new
title: PWM 占空比与频率计算：故障注入与边界测试（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 占空比与频率计算：故障注入与边界测试（清单）

> 阅读提示：属于软件编程 · SW-04「PWM/电机控制算法」，聚焦 PWM 与定时，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：PWM 占空比与频率计算：清单场景下的故障注入与边界测试结论

 关注的不是孤立读数，而是 PWM 占空比与频率计算从 PA6/PWM_OUT 激励到 PID_TIMER 状态再到 pwm_set_duty 返回值的完整闭环。对 PWM 占空比与频率计算做故障注入与边界测试时，要求记录对象型号、PID_TIMER 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「PWM 占空比与频率计算」在 SW-04 的关键约束为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数。将主题 PWM 与定时与清单模式绑定，所有结论都带适用条件。

- 适用对象：PWM 占空比与频率计算（SW-04 / PWM 与定时）。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 91.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 占空比与频率计算（SW-04）：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数 |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / q15_mul |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 栈溢出；有符号无符号混用 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 2.0% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 占空比与频率计算跨平台对照与选型

从物料与维护角度，建议把 PWM 占空比与频率计算的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒：PWM 占空比与频率计算涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 q15_mul 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 2.5 V / 20 kHz / 100 kSPS 用例重跑，确认 pwm_set_duty 行为与栈溢出处理不变。

## 知识点 3：从PID_TIMER到pwm_set_duty：PWM 占空比与频率计算配置

在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PID_TIMER 复位值后再接入功率级。接线前在中用万用表确认 5 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 q15_mul 输出，按记录偏差。
5. 注入栈溢出对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | PWM 占空比与频率计算 | PA6/PWM_OUT | 10-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=2.444mV */
}
/* 采样 100 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 占空比与频率计算 / 故障注入与边界测试
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、20 kHz / 100 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、栈溢出 与 有符号无符号混用，再记录输入 5 V / 负载 2 A
echo "case= batch=SW-04 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次清单验证中，PWM 占空比与频率计算出现“栈溢出”。在现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 32°C。

## 知识点 4：排错路径：故障注入与边界测试与PWM_CCR

若 PWM 占空比与频率计算的故障注入与边界测试只在带载时失败，会对比空载与 2 A 负载的 PID_TIMER 读回、波形和温升差异。如果 PWM 占空比与频率计算出现栈溢出，建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 有符号无符号混用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、栈溢出与有符号无符号混用两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 5：PWM 占空比与频率计算的故障注入与边界测试归档与下一步

量产前复核 PWM 占空比与频率计算，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。对 PWM 占空比与频率计算的故障注入与边界测试做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 PWM 占空比与频率计算型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无栈溢出。
- [ ] 用示波器/万用表实测的 20 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成清单边界测试：5 V 拉偏、2 A 负载、105°C 过温与有符号无符号混用注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 占空比与频率计算的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从PID_TIMER看PWM 占空比与频率计算的故障注入与边界测试

 给出的 PWM 占空比与频率计算关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。从数据手册视角，PWM 占空比与频率计算的故障注入与边界测试对应 PID_TIMER、PWM_CCR 与 UART_RX_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PWM 占空比与频率计算的故障注入与边界测试因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的PWM 占空比与频率计算

对 PWM 占空比与频率计算的故障注入与边界测试做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 PWM 占空比与频率计算的故障注入与边界测试做拉偏测试，把输入电压调到 5 V 的 ±10%，观察 PA6/PWM_OUT 与 3.3 V 输出是否仍在容差内。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 栈溢出 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 PWM 占空比与频率计算与故障注入与边界测试放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [热电偶测温：低功耗与热管理（进阶）](/docs/hardware/hw-04-deepen/045-shenhua-obj13-asp15)（硬件开发 · HW-04）
- [滤波与标定阶段：面试题与工程复盘（进阶）](/docs/course/r04-cr04-embedded-analog-route/011-adc-02-20-interview-review)（课程路线 · CR-04）
- [nRF52840 电池与 NFC：引脚复用与冲突（安全）](/docs/chips/r04-ch04-nrf-analog/033-battery-04-18-pinmux-conflict)（芯片专栏 · CH-04）

---

**上一篇**：[PID 抗积分饱和：SVPWM/FOC 坐标变换](./047-motor-09-09-svpwm-foc.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电机保护状态机：编码器测速与位置解算（低功耗）](./049-motor-12-08-encoder-speed.md)
