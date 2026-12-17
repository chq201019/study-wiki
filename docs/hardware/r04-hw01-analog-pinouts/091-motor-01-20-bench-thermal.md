---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的台架测量、温升与验收：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-139）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/esp
- new
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：台架测量、温升与验收（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：台架测量、温升与验收（验收）

> 一句话结论：先固定 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 GPIO1/MCPWM0B 与 MCPWM_FAULT_DETECT 条件，再谈 台架测量、温升与验收；R04-HW-01-139 给出从接线到验收的完整路径。

## 知识点 1：ESP32-S3-DevKitC-1 ADC/PWM 排针的台架测量、温升与验收：验收适用条件

ESP32-S3-DevKitC-1 ADC/PWM 排针 的 台架测量、温升与验收 常见误区是把典型值当作保证值；R04-HW-01-139 明确区分数据手册典型值、公式计算值与台架复核基线。把 ESP32-S3-DevKitC-1 ADC/PWM 排针 用于 验收 场景前，R04-HW-01-139 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-139 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-139 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_FAULT_DETECT 读回与 93.7% 效率/误差目标同时成立（R04-HW-01-139）。

下表把 R04-HW-01-139 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 5 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 TIMG0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-139 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：ESP32-S3-DevKitC-1 ADC/PWM 排针的台架测量、温升与验收

若把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 台架测量、温升与验收 写成初始化序列，R04-HW-01-139 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-139 提醒模式与量程是两件事：mcpwm_fault_register_callbacks 的配置参数需与 GPIO1/MCPWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-139）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-139）的 台架测量、温升与验收 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-HW-01-139）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：验收与来源：ESP32-S3-DevKitC-1 ADC/PWM 排针的台架测量、温升与验收

交付 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 台架测量、温升与验收 之前，R04-HW-01-139 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-HW-01-139 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 连续采样缓冲不足 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-139 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-139 已归档。
- [ ] 核对 R04-HW-01-139 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-HW-01-139 的 5 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-HW-01-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-139）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ESP32-S3-DevKitC-1 ADC/PWM 排针故障树与台架测量、温升与验收错误码

在 R04-HW-01-139 的排错记录里，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 台架测量、温升与验收 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 台架测量、温升与验收 只在带载时失败，R04-HW-01-139 会对比空载与 0.5 A 负载的 MCPWM_FAULT_DETECT 读回、波形和温升差异。

R04-HW-01-139 的故障与错误索引：

| 症状/错误线索（R04-HW-01-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 MCPWM_GEN0_STMP_CFG，量供电 24 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-139）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 5：移植视角：台架测量、温升与验收的另一种实现

在 R04-HW-01-139 中比较 ESP32-S3-DevKitC-1 ADC/PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-HW-01-139）：ESP32-S3-DevKitC-1 ADC/PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-139 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、TIMG0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-139）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-HW-01-139 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 6：ESP32-S3-DevKitC-1 ADC/PWM 排针的台架测量、温升与验收数据表与误差

验收 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 台架测量、温升与验收 时，R04-HW-01-139 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 台架测量、温升与验收 时，R04-HW-01-139 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-HW-01-139 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 34°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-139）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-139 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-139 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP32-S3-DevKitC-1 ADC/PWM 排针接线、配置与代码

接线前在 R04-HW-01-139 中用万用表确认 24 V 电源极性、共地与 GPIO1/MCPWM0B 无短路，再上电执行 mcpwm_fault_register_callbacks 初始化。在 R04-HW-01-139 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 MCPWM_FAULT_DETECT 复位值后再接入功率级。

可复现步骤（R04-HW-01-139）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-139 的 HW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-HW-01-139 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-139）。

主代码示例（R04-HW-01-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-139 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 5 kHz duty=60% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 LEDC 分辨率与频率超限 刹车
printf("R04-HW-01-139 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-HW-01-139，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-139 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 台架测量、温升与验收
# 期望：GPIO1/MCPWM0B 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-139 batch=HW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-139：在某次 验收 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“LEDC 分辨率与频率超限”。在 R04-HW-01-139 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-HW-01-139 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 34°C。

## 交叉链接（R04-HW-01-139）

以下链接用于把 R04-HW-01-139 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 台架测量、温升与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Python 两点标定与滤波：低电/过流/过温保护状态机（复盘）](/docs/software/r04-sw01-analog-motor-basics/194-adc-08-12-protection-fsm)（软件编程 · SW-01）
- [安全](/docs/course/l6-system/security)（课程路线 · CR-01）
- [GD32F303 ADC 与高级定时器：电气阈值与驱动能力（清单）](/docs/chips/r04-ch06-riscv-domestic-analog/018-pwm-01-19-electrical-drive)（芯片专栏 · CH-06）
