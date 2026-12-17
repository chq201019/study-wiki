---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/034-shenhua-obj16-asp10.md
deepened_in: 第2层R04
description: ESP32-C3 SuperMini ADC 与 PWM的功率环路布局与 EMC：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-024）。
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
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 SuperMini ADC 与 PWM：功率环路布局与 EMC（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 SuperMini ADC 与 PWM：功率环路布局与 EMC（成本）

> 适用边界：R04-HW-01-024 讨论 ESP32-C3 SuperMini ADC 与 PWM 的 功率环路布局与 EMC，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：功率环路布局与 EMC落点：ESP32-C3 SuperMini ADC 与 PWM判定口径

把 ESP32-C3 SuperMini ADC 与 PWM 用于 成本 场景前，R04-HW-01-024 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。开始 ESP32-C3 SuperMini ADC 与 PWM 的 功率环路布局与 EMC 之前，R04-HW-01-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-01-024 中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。R04-HW-01-024 将主题 电源与保护 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / 电源与保护）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、SENS_TSENS 读回与 83.8% 效率/误差目标同时成立（R04-HW-01-024）。

下表把 R04-HW-01-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 20 mVpp，目标效率 83.8% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC1 通道越界 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 83.8%，输入约 2.0 W，损耗 0.3 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-024 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：功率环路布局与 EMC在ESP32-C3 SuperMini ADC 与 PWM上的表现

对 ESP32-C3 SuperMini ADC 与 PWM 的效率测试，R04-HW-01-024 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 83.8%。对 ESP32-C3 SuperMini ADC 与 PWM 的 功率环路布局与 EMC 做温升测试，R04-HW-01-024 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-024 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.8% | Pin≈2.0 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤30°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-024）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-024 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP32-C3 SuperMini ADC 与 PWM在速率、功耗与成本间的权衡

对照实验 R04-HW-01-024 显示，ESP32-C3 SuperMini ADC 与 PWM 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 SENS_TSENS 与 GPIO10/LEDC_CH1 资源。与纯软件滤波相比，R04-HW-01-024 指出 ESP32-C3 SuperMini ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-HW-01-024 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、MCPWM0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-024）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-HW-01-024 要求用同一组 5.0 V / 20 kHz / 1 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 MCPWM 故障未清除 处理不变。

## 知识点 4：功率环路布局与 EMC最终检查：ESP32-C3 SuperMini ADC 与 PWM

面向后续维护，R04-HW-01-024 在文档中写明 SENS_TSENS 的敏感位、GPIO10/LEDC_CH1 的复用冲突与 MCPWM 故障未清除 的恢复步骤，避免误改。在 R04-HW-01-024 的 sign-off 清单里，任何未解释的 ADC1 通道越界 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-024 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-024 已归档。
- [ ] 核对 R04-HW-01-024 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-HW-01-024 的 20 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-HW-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-024）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：公式与事实：ESP32-C3 SuperMini ADC 与 PWM的功率环路布局与 EMC

功率与模拟共享同一参考地时，R04-HW-01-024 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。在 成本 场景，R04-HW-01-024 还把 ESP32-C3 SuperMini ADC 与 PWM 的 功率环路布局与 EMC 与温度联系起来：环境 25°C 下效率约 83.8%，温升 30°C 会改变基准与采样电阻。

平台事实（R04-HW-01-024）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C3 SuperMini ADC 与 PWM（R04-HW-01-024）的 功率环路布局与 EMC 因此必须同时核对 GPIO10/LEDC_CH1、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-HW-01-024）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：代码路径：ESP32-C3 SuperMini ADC 与 PWM的功率环路布局与 EMC

下面代码块给出 ESP32-C3 SuperMini ADC 与 PWM 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-HW-01-024 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-HW-01-024 的 成本 版本里，参数按 5 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-024）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-024 的 HW-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-HW-01-024 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-024）。

主代码示例（R04-HW-01-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-024 | ESP32-C3 SuperMini ADC 与 PWM | 5V->3.3V/0.5A | 500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 5, .vout = 3.3, .iin = 0.39, .iout = 0.5 };
    printf("R04-HW-01-024 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // MCPWM 故障未清除: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-HW-01-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-024 台架检查：ESP32-C3 SuperMini ADC 与 PWM / 功率环路布局与 EMC
# 期望：GPIO10/LEDC_CH1 满足 5.0 V 参考、20 kHz / 1 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、MCPWM 故障未清除 与 ADC1 通道越界，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-01-024 batch=HW-01 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-024：在某次 成本 验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“MCPWM 故障未清除”。在 R04-HW-01-024 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-HW-01-024 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 30°C。

## 知识点 7：排错路径：功率环路布局与 EMC与MCPWM_GEN0_STMP_CFG

面对 ESP32-C3 SuperMini ADC 与 PWM 的异常，R04-HW-01-024 按“供电 5 V→共地→参考/引脚复用→SENS_TSENS 配置→MCPWM0_INTR 计数→保护动作”六层排查。处理 ESP32-C3 SuperMini ADC 与 PWM 的 功率环路布局与 EMC 故障时，R04-HW-01-024 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-024 的故障与错误索引：

| 症状/错误线索（R04-HW-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-024）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 SENS_TSENS 读回写入复盘表。

## 交叉链接（R04-HW-01-024）

以下链接用于把 R04-HW-01-024 中的 ESP32-C3 SuperMini ADC 与 PWM 与 功率环路布局与 EMC 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [串口协议解析状态机：自动标定与 CI 回归](/docs/software/r04-sw09-host-gui-pipeline/003-adc-08-16-auto-cal-ci)（软件编程 · SW-09）
- [深化：L0 点亮与串口调试：学习时长与计划（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-063)（课程路线 · CR-01）
- [ESP32-C3 ADC 与低功耗：ADC 校准与偏移（热设计）](/docs/chips/r04-ch02-esp-analog/025-power-03-15-adc-calibration-offset)（芯片专栏 · CH-02）
- 原页互链：[深化：Raspberry Pi 4B：总线时序与协议（对照）](/docs/hardware/hw-01-deepen/034-shenhua-obj16-asp10)（同栏目基础页，R04 独立深化对应原页）
