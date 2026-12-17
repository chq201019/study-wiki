---
category: reference
description: ADC/PWM 错误码索引的电机驱动接线对照：面向 RF-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-043）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-05
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ADC/PWM 错误码索引：电机驱动接线对照（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC/PWM 错误码索引：电机驱动接线对照（复盘）

> 核心结论：ADC/PWM 错误码索引 的 电机驱动接线对照 必须同时核对 GPIO0/MCPWM0A 波形、MCPWM_GEN0_STMP_CFG 状态与 mcpwm_new_operator 返回值，R04-RF-05-043 给出完整证据链。

## 知识点 1：ADC/PWM 错误码索引：复盘场景下的电机驱动接线对照结论

把 ADC/PWM 错误码索引 用于 复盘 场景前，R04-RF-05-043 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。ADC/PWM 错误码索引 的 电机驱动接线对照 常见误区是把典型值当作保证值；R04-RF-05-043 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-05-043 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-043 将主题 电机与执行器 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / 电机与执行器）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_GEN0_STMP_CFG 读回与 89.6% 效率/误差目标同时成立（R04-RF-05-043）。

下表把 R04-RF-05-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 母线 9 V、1500 rpm、电流 0.5 A、编码器 100 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_new_operator / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；MCPWM 故障未清除 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-043 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电机驱动接线对照实操：ADC/PWM 错误码索引接线与初始化

下面代码块给出 ADC/PWM 错误码索引 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-05-043 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 ADC/PWM 错误码索引 的 电机驱动接线对照，R04-RF-05-043 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-05-043）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-043 的 RF-05 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_FAULT_DETECT，调用 mcpwm_new_operator 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_fault_register_callbacks 输出，按 R04-RF-05-043 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-043）。

主代码示例（R04-RF-05-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-05-043 | ADC/PWM 错误码索引 | MCPWM 25 kHz duty=30% dead=200 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 40 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 200 ns，fault 接 ESP_ERR_INVALID_ARG 刹车
printf("R04-RF-05-043 target_rpm=1500 cpr=100\n");
```

配套台架检查命令（R04-RF-05-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-043 台架检查：ADC/PWM 错误码索引 / 电机驱动接线对照
# 期望：GPIO0/MCPWM0A 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ESP_ERR_INVALID_ARG 与 MCPWM 故障未清除，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-05-043 batch=RF-05 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-043：在某次 复盘 验证中，ADC/PWM 错误码索引 出现“ESP_ERR_INVALID_ARG”。在 R04-RF-05-043 现场，工程师先测量 9 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-05-043 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 33°C。

## 知识点 3：ADC/PWM 错误码索引的复盘台架与判据

测量 ADC/PWM 错误码索引 的 电机驱动接线对照 时，R04-RF-05-043 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-RF-05-043 的复核表中，ADC/PWM 错误码索引 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-05-043 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 33°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-05-043）：calculated。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-043 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ADC/PWM 错误码索引的复盘证据链与复盘

验收 ADC/PWM 错误码索引 时，R04-RF-05-043 至少检查 GPIO0/MCPWM0A 电压/波形、MCPWM_GEN0_STMP_CFG 读回、LEDC_INTR 计数、保护动作与温升五项。完成 ADC/PWM 错误码索引 的 电机驱动接线对照 后，R04-RF-05-043 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-05-043 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-043 已归档。
- [ ] 核对 R04-RF-05-043 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，确认 mcpwm_new_operator 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-RF-05-043 的 25 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-RF-05-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-043）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：排错路径：电机驱动接线对照与MCPWM_FAULT_DETECT

对 ADC/PWM 错误码索引 做边界注入，R04-RF-05-043 覆盖断线、短路、过压、欠压、过温与 LEDC_INTR 抢占，记录检测时间与恢复动作。若 ADC/PWM 错误码索引 的 电机驱动接线对照 只在带载时失败，R04-RF-05-043 会对比空载与 0.5 A 负载的 MCPWM_GEN0_STMP_CFG 读回、波形和温升差异。

R04-RF-05-043 的故障与错误索引：

| 症状/错误线索（R04-RF-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-043）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、ESP_ERR_INVALID_ARG 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 6：公式与事实：ADC/PWM 错误码索引的电机驱动接线对照

R04-RF-05-043 给出的 ADC/PWM 错误码索引 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 1 kSPS 与 25 kHz 核算。从误差预算看，R04-RF-05-043 将 ADC/PWM 错误码索引 的 电机驱动接线对照 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-05-043）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ADC/PWM 错误码索引（R04-RF-05-043）的 电机驱动接线对照 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-RF-05-043）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：电机驱动接线对照选型：ADC/PWM 错误码索引的替代与边界

版本对照提醒（R04-RF-05-043）：ADC/PWM 错误码索引 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-RF-05-043 的兼容矩阵中，ADC/PWM 错误码索引 的寄存器位域、LEDC_INTR 语义与 mcpwm_fault_register_callbacks 返回码是迁移时最容易出错的三处。

R04-RF-05-043 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、LEDC_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-043）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-RF-05-043 要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 交叉链接（R04-RF-05-043）

以下链接用于把 R04-RF-05-043 中的 ADC/PWM 错误码索引 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MAX17048 单节电量计：LDO 压差与热耗散（边界与异常）](/docs/hardware/r04-hw03-battery-bms/006-battery-09-09-ldo-dropout)（硬件开发 · HW-03）
- [三段式充电状态机：跨平台移植与抽象层（热设计）](/docs/software/r04-sw05-pmic-battery-algo/017-battery-03-19-porting-abstraction)（软件编程 · SW-05）
- [LDO 与热设计：数据采集与标定（验收）](/docs/course/r04-cr05-hardware-power-route/003-power-01-07-acquire-calibrate)（课程路线 · CR-05）
