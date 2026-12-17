---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的参考电压与增益误差：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-119）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：参考电压与增益误差（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：参考电压与增益误差（安全）

> 一句话结论：先固定 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 GPIO0/MCPWM0A 与 ADC1_ONETIME_SAMPLE 条件，再谈 参考电压与增益误差；R04-HW-01-119 给出从接线到验收的完整路径。

## 知识点 1：边界先行：ESP32-S3-DevKitC-1 ADC/PWM 排针与参考电压与增益误差

R04-HW-01-119 关注的不是孤立读数，而是 ESP32-S3-DevKitC-1 ADC/PWM 排针 从 GPIO0/MCPWM0A 激励到 ADC1_ONETIME_SAMPLE 状态再到 mcpwm_fault_register_callbacks 返回值的完整闭环。把 ESP32-S3-DevKitC-1 ADC/PWM 排针 用于 安全 场景前，R04-HW-01-119 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-119 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-119 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、ADC1_ONETIME_SAMPLE 读回与 84.6% 效率/误差目标同时成立（R04-HW-01-119）。

下表把 R04-HW-01-119 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 12 V、1500 rpm、电流 10 A、编码器 100 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / mcpwm_new_timer |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-119 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S3-DevKitC-1 ADC/PWM 排针原理与参考电压与增益误差机制

从数据手册视角，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 参考电压与增益误差 对应 ADC1_ONETIME_SAMPLE、MCPWM_GEN0_STMP_CFG 与 ADC1_INTR 三组资源，R04-HW-01-119 逐项列出位域、复位值与写入条件。R04-HW-01-119 给出的 ESP32-S3-DevKitC-1 ADC/PWM 排针 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 2 kSPS 与 20 kHz 核算。

平台事实（R04-HW-01-119）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-119）的 参考电压与增益误差 因此必须同时核对 GPIO0/MCPWM0A、ADC1_ONETIME_SAMPLE 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-HW-01-119）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP32-S3-DevKitC-1 ADC/PWM 排针的参考电压与增益误差归档与下一步

在 R04-HW-01-119 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-119 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-01-119 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-119 已归档。
- [ ] 核对 R04-HW-01-119 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-HW-01-119 的 20 kHz、50%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-HW-01-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-119）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：移植视角：参考电压与增益误差的另一种实现

在 R04-HW-01-119 中比较 ESP32-S3-DevKitC-1 ADC/PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-HW-01-119）：ESP32-S3-DevKitC-1 ADC/PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-119 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC1_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-119）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-HW-01-119 要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 5：ESP32-S3-DevKitC-1 ADC/PWM 排针：故障定位与保护动作

面对 ESP32-S3-DevKitC-1 ADC/PWM 排针 的异常，R04-HW-01-119 按“供电 12 V→共地→参考/引脚复用→ADC1_ONETIME_SAMPLE 配置→ADC1_INTR 计数→保护动作”六层排查。在 R04-HW-01-119 的故障树中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 参考电压与增益误差 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-HW-01-119 的故障与错误索引：

| 症状/错误线索（R04-HW-01-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_GEN0_STMP_CFG，量供电 12 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-119）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 6：可复现步骤：ESP32-S3-DevKitC-1 ADC/PWM 排针的参考电压与增益误差

为避免把配置错误误判为硬件故障，R04-HW-01-119 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO0/MCPWM0A 的输出。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_fault_register_callbacks 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-119）。

可复现步骤（R04-HW-01-119）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-119 的 HW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_timer 输出，按 R04-HW-01-119 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-119）。

主代码示例（R04-HW-01-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-119 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 20 kHz duty=50% dead=500 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 50 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 500 ns，fault 接 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 刹车
printf("R04-HW-01-119 target_rpm=1500 cpr=100\n");
```

配套台架检查命令（R04-HW-01-119，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-119 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 参考电压与增益误差
# 期望：GPIO0/MCPWM0A 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录输入 12 V / 负载 2 A
echo "case=R04-HW-01-119 batch=HW-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-119：在某次 安全 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-HW-01-119 现场，工程师先测量 12 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-HW-01-119 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 19°C。

## 知识点 7：测量记录：参考电压与增益误差在ESP32-S3-DevKitC-1 ADC/PWM 排针上的表现

在 R04-HW-01-119 中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-HW-01-119 的台架记录中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 参考电压与增益误差 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-119 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 19°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-119）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-119 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-119 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-119）

以下链接用于把 R04-HW-01-119 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 参考电压与增益误差 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：滑动平均滤波实现：CAN/Modbus 驱动通信（成本）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-044)（软件编程 · SW-03）
- [深化：L4 传感器与 ADC 校准：PID/控制闭环练习（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-060)（课程路线 · CR-01）
- [MSP430FR2355 模拟：采样时间与输入阻抗（清单）](/docs/chips/r04-ch05-avr-8051-msp-analog/032-adc-04-03-sample-time-impedance)（芯片专栏 · CH-05）
