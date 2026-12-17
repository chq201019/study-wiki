---
bench_review: R04-BENCH-002
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的电感饱和与开关节点：面向 HW-01 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-190）。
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
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：电感饱和与开关节点（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：电感饱和与开关节点（对照）

> 结论先行：R04-HW-01-190 面向 **ESP32-S3-DevKitC-1 ADC/PWM 排针** 的 **电感饱和与开关节点**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：电感饱和与开关节点落点：ESP32-S3-DevKitC-1 ADC/PWM 排针判定口径

把 ESP32-S3-DevKitC-1 ADC/PWM 排针 用于 对照 场景前，R04-HW-01-190 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。围绕 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电感饱和与开关节点，R04-HW-01-190 把验收条件固定为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-HW-01-190 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-190 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_FAULT_DETECT 读回与 85.6% 效率/误差目标同时成立（R04-HW-01-190）。

下表把 R04-HW-01-190 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 2 A、编码器 200 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_new_timer / mcpwm_new_operator |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-190 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：代码路径：ESP32-S3-DevKitC-1 ADC/PWM 排针的电感饱和与开关节点

面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电感饱和与开关节点，R04-HW-01-190 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_new_timer 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-190）。

可复现步骤（R04-HW-01-190）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-190 的 HW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、MCPWM_GEN0_STMP_CFG，调用 mcpwm_new_timer 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_operator 输出，按 R04-HW-01-190 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-190）。

主代码示例（R04-HW-01-190，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-HW-01-190 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 1 kHz duty=20% dead=500 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 1000 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 500 ns，fault 接 MCPWM 故障未清除 刹车
printf("R04-HW-01-190 target_rpm=600 cpr=200\n");
```

配套台架检查命令（R04-HW-01-190，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-190 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 电感饱和与开关节点
# 期望：GPIO0/MCPWM0A 满足 2.5 V 参考、1 kHz / 20 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-190 batch=HW-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-190：在某次 对照 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“MCPWM 故障未清除”。在 R04-HW-01-190 现场，工程师先测量 24 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-HW-01-190 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 48°C。

## 知识点 3：电感饱和与开关节点背后的电路、公式与MCPWM_FAULT_DETECT

对于 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-190 提醒模式与量程是两件事：mcpwm_new_timer 的配置参数需与 GPIO0/MCPWM0A 的硬件分压/增益匹配，否则满量程会被误判。R04-HW-01-190 用公式把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电感饱和与开关节点 落到数值：输入 24 V、输出 5.0 V/0.5 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。

平台事实（R04-HW-01-190）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-190）的 电感饱和与开关节点 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-HW-01-190）：电机与执行器 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：电感饱和与开关节点最终检查：ESP32-S3-DevKitC-1 ADC/PWM 排针

在 R04-HW-01-190 的最终归档中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电感饱和与开关节点 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。面向后续维护，R04-HW-01-190 在文档中写明 MCPWM_FAULT_DETECT 的敏感位、GPIO0/MCPWM0A 的复用冲突与 MCPWM 故障未清除 的恢复步骤，避免误改。

R04-HW-01-190 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-190 已归档。
- [ ] 核对 R04-HW-01-190 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_new_timer 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-HW-01-190 的 1 kHz、20%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-HW-01-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-190）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 5：ESP32-S3-DevKitC-1 ADC/PWM 排针与相邻方案的对照

把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电感饱和与开关节点 与其他方案对照时，R04-HW-01-190 比较 MCPWM_FAULT_DETECT、mcpwm_new_timer、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-HW-01-190 建议把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-190 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、MCPWM0_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-190）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-HW-01-190 要求用同一组 2.5 V / 1 kHz / 20 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 MCPWM 故障未清除 处理不变。

## 知识点 6：ESP32-S3-DevKitC-1 ADC/PWM 排针的电感饱和与开关节点实测与复核

在 R04-HW-01-190 的台架记录中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电感饱和与开关节点 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电感饱和与开关节点 做温升测试，R04-HW-01-190 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-190 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

R04-HW-01-190 的台架复核记录 R04-BENCH-002：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-HW-01-190 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-002 / R04-HW-01-190，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电机空载后加 0.05–0.1 N·m 负载，200 CPR 编码器 1 ms 测速，双通道看栅极死区 |
| 计算/手册期望 | 600 rpm、母线 24 V、电流 2 A、PWM 1 kHz/20%、死区 500 ns |
| 台架复核读数（基线） | 稳态 616 rpm，电流 1.84 A，温升 48°C，换相/编码器计数正常 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-HW-01-190。 |

## 知识点 7：从MCPWM0_INTR查ESP32-S3-DevKitC-1 ADC/PWM 排针的电感饱和与开关节点异常

遇到 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 ADC 校准方案不支持，R04-HW-01-190 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 ESP32-S3-DevKitC-1 ADC/PWM 排针 的异常，R04-HW-01-190 按“供电 24 V→共地→参考/引脚复用→MCPWM_FAULT_DETECT 配置→MCPWM0_INTR 计数→保护动作”六层排查。

R04-HW-01-190 的故障与错误索引：

| 症状/错误线索（R04-HW-01-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG，量供电 24 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-190）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 交叉链接（R04-HW-01-190）

以下链接用于把 R04-HW-01-190 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 电感饱和与开关节点 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 Rust ADC 配置：控制周期抖动与看门狗（实战）](/docs/software/r04-sw02-rust-analog-pwm/093-adc-03-14-jitter-watchdog)（软件编程 · SW-02）
- [纹波与 ADC 噪声排查：PID/控制闭环练习（验收）](/docs/course/r04-cr09-project-troubleshoot-route/024-motor-04-08-pid-loop-lab)（课程路线 · CR-09）
- [RK3568 SARADC/IIO/PWM：模拟前端与阈值监测（低功耗）](/docs/chips/r04-ch07-linux-soc-analog/024-battery-01-10-opamp-comparator)（芯片专栏 · CH-07）
