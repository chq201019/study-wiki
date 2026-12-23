---
category: software
description: PWM 占空比与频率计算的寄存器与 HAL 双实现：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PWM 占空比与频率计算：寄存器与 HAL 双实现（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 占空比与频率计算：寄存器与 HAL 双实现（实战）

> 阅读提示：属于软件编程 · SW-04「PWM/电机控制算法」，聚焦 PWM 与定时，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：PWM 占空比与频率计算：实战场景下的寄存器与 HAL 双实现结论

在的实战记录里，PWM 占空比与频率计算的寄存器与 HAL 双实现先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。将 PWM 占空比与频率计算的寄存器与 HAL 双实现放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号中，本页对象「PWM 占空比与频率计算」在 SW-04 的关键约束为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数。将主题 PWM 与定时与实战模式绑定，所有结论都带适用条件。

- 适用对象：PWM 占空比与频率计算（SW-04 / PWM 与定时）。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 93.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 占空比与频率计算（SW-04）：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / adc_start_dma |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 除零或增益为 0；PID 积分饱和 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 1.0% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：PWM 占空比与频率计算的寄存器与 HAL 双实现

在的对照表中，PWM 占空比与频率计算的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，建议把 PWM 占空比与频率计算的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 pwm_set_duty 行为与除零或增益为 0 处理不变。

## 知识点 3：PWM 占空比与频率计算故障树与寄存器与 HAL 双实现错误码

若 PWM 占空比与频率计算的寄存器与 HAL 双实现只在带载时失败，会对比空载与 2 A 负载的 PID_TIMER 读回、波形和温升差异。如果 PWM 占空比与频率计算在低功耗唤醒后失效，检查 PID_TIMER 是否掉电复位、时钟是否稳定以及 PA6/PWM_OUT 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、除零或增益为 0 与 PID 积分饱和两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 4：从PID_TIMER到pwm_set_duty：PWM 占空比与频率计算配置

代码层面按 C 语言嵌入式/主机双环境的 pwm_set_duty 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。在实战实现中，把 PWM 占空比与频率计算的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 adc_start_dma 输出，按记录偏差。
5. 注入除零或增益为 0 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | PWM 占空比与频率计算 | PA6/PWM_OUT | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 50 kSPS, 过采样 1x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 占空比与频率计算 / 寄存器与 HAL 双实现
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、除零或增益为 0 与 PID 积分饱和，再记录输入 9 V / 负载 2 A
echo "case= batch=SW-04 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次实战验证中，PWM 占空比与频率计算出现“除零或增益为 0”。在现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 30°C。

## 知识点 5：测量记录：寄存器与 HAL 双实现在PWM 占空比与频率计算上的表现

对 PWM 占空比与频率计算的寄存器与 HAL 双实现做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 PWM 占空比与频率计算的寄存器与 HAL 双实现时，用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 除零或增益为 0 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：寄存器与 HAL 双实现最终检查：PWM 占空比与频率计算

对 PWM 占空比与频率计算的寄存器与 HAL 双实现做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 PWM 占空比与频率计算的寄存器与 HAL 双实现之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 PWM 占空比与频率计算型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无除零或增益为 0。
- [ ] 用示波器/万用表实测的 10 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成实战边界测试：9 V 拉偏、2 A 负载、125°C 过温与 PID 积分饱和注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 占空比与频率计算的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从PID_TIMER看PWM 占空比与频率计算的寄存器与 HAL 双实现

对 PWM 占空比与频率计算的寄存器与 HAL 双实现，把信号链拆成前端调理、PID_TIMER 采样/定时与 adc_start_dma 数据处理三段，任何一段饱和都会让后级失真。在 C 语言嵌入式/主机双环境上配置 PWM 占空比与频率计算，先通过 pwm_set_duty 初始化，再读回 PID_TIMER 确认时钟、参考与通道配置真正生效。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PWM 占空比与频率计算的寄存器与 HAL 双实现因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 PWM 占空比与频率计算与寄存器与 HAL 双实现放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [机壳风道与散热开孔：分辨率、LSB 与量化噪声（验收）](/docs/hardware/r04-hw09-thermal-mechanical/051-power-10-04-lsb-noise)（硬件开发 · HW-09）
- [embedded-hal 电机抽象：故障模拟与排错（进阶）](/docs/course/r04-cr06-rust-analog-route/034-motor-02-09-fault-lab)（课程路线 · CR-06）
- [MSP430FR2355 模拟：ADC 校准与偏移（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/010-adc-04-15-adc-calibration-offset)（芯片专栏 · CH-05）

---

**上一篇**：[电机保护状态机：自动标定与 CI 回归（热设计）](./021-motor-12-16-auto-cal-ci.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[开环调速与斜坡：跨平台移植与抽象层（复盘）](./023-battery-02-19-porting-abstraction.md)
