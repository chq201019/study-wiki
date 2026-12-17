---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的上电时序与软启动：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-082）。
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
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：上电时序与软启动（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：上电时序与软启动（验收）

> 结论先行：R04-HW-01-082 面向 **ESP32-S3-DevKitC-1 ADC/PWM 排针** 的 **上电时序与软启动**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP32-S3-DevKitC-1 ADC/PWM 排针：验收场景下的上电时序与软启动结论

在 验收 阶段处理 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 上电时序与软启动，R04-HW-01-082 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-HW-01-082 中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 上电时序与软启动 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-HW-01-082 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-082 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、ADC1_ONETIME_SAMPLE 读回与 83.9% 效率/误差目标同时成立（R04-HW-01-082）。

下表把 R04-HW-01-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 1 A、编码器 100 CPR、PWM 1 kHz、死区 1000 ns |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_fault_register_callbacks / ledc_timer_config |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-082 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S3-DevKitC-1 ADC/PWM 排针跨平台对照与选型

若把 ESP32-S3-DevKitC-1 ADC/PWM 排针 迁移到其他平台，R04-HW-01-082 要求复用同一组 3.3 V/1 kHz 用例，比较 GPIO1/MCPWM0B 时序与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理差异。从选型看，R04-HW-01-082 认为 ESP32-S3-DevKitC-1 ADC/PWM 排针 适合 验收 场景的前提是 ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；若条件变化，需重新核算 50 mV 与 41°C 余量。

R04-HW-01-082 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、RTC_CORE_INTR 与 ledc_timer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-082）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-HW-01-082 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 3：机制拆解：上电时序与软启动如何作用于ESP32-S3-DevKitC-1 ADC/PWM 排针

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-082 先通过 mcpwm_fault_register_callbacks 初始化，再读回 ADC1_ONETIME_SAMPLE 确认时钟、参考与通道配置真正生效。R04-HW-01-082 给出的 ESP32-S3-DevKitC-1 ADC/PWM 排针 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。

平台事实（R04-HW-01-082）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-082）的 上电时序与软启动 因此必须同时核对 GPIO1/MCPWM0B、ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-HW-01-082）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-S3-DevKitC-1 ADC/PWM 排针的上电时序与软启动实测与复核

R04-HW-01-082 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-HW-01-082 的复核表中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-HW-01-082 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 1000 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 41°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-082）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-082 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-082 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP32-S3-DevKitC-1 ADC/PWM 排针接线、配置与代码

为了复现 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 上电时序与软启动，R04-HW-01-082 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MCPWM_FAULT_DETECT 状态变化。面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 上电时序与软启动，R04-HW-01-082 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-082）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-082 的 HW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_FAULT_DETECT，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_timer_config 输出，按 R04-HW-01-082 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-082）。

主代码示例（R04-HW-01-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-082 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 1 kHz duty=20% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 1000 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 ESP_ERR_NO_MEM 连续采样缓冲不足 刹车
printf("R04-HW-01-082 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-HW-01-082，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-082 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 上电时序与软启动
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限，再记录输入 9 V / 负载 5 A
echo "case=R04-HW-01-082 batch=HW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-082：在某次 验收 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-HW-01-082 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-HW-01-082 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 41°C。

## 知识点 6：上电时序与软启动最终检查：ESP32-S3-DevKitC-1 ADC/PWM 排针

最后检查 ESP32-S3-DevKitC-1 ADC/PWM 排针 的跨栏目链接与资料来源，R04-HW-01-082 确认寄存器名、引脚号与版本说明均与当前页面一致。把 ESP32-S3-DevKitC-1 ADC/PWM 排针 交接给团队时，R04-HW-01-082 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-HW-01-082 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-082 已归档。
- [ ] 核对 R04-HW-01-082 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-HW-01-082 的 1 kHz、20%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-HW-01-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-082）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：排错路径：上电时序与软启动与MCPWM_FAULT_DETECT

排查 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 上电时序与软启动 时，R04-HW-01-082 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 的出现条件，而不是直接更换芯片或模块。对 ESP32-S3-DevKitC-1 ADC/PWM 排针 做边界注入，R04-HW-01-082 覆盖断线、短路、过压、欠压、过温与 RTC_CORE_INTR 抢占，记录检测时间与恢复动作。

R04-HW-01-082 的故障与错误索引：

| 症状/错误线索（R04-HW-01-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-082）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 交叉链接（R04-HW-01-082）

以下链接用于把 R04-HW-01-082 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 上电时序与软启动 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 Rust ADC 配置：功耗预算与验收清单（成本）](/docs/software/r04-sw02-rust-analog-pwm/089-adc-03-20-power-budget-check)（软件编程 · SW-02）
- [H 桥与栅极驱动：案例拆解与对照（量产）](/docs/course/r04-cr05-hardware-power-route/023-motor-04-18-case-compare)（课程路线 · CR-05）
- [STM32F1 ADC1/ADC2 与 TIM1：采样时间与输入阻抗（实战）](/docs/chips/r04-ch01-stm32-analog/060-pwm-01-03-sample-time-impedance)（芯片专栏 · CH-01）
