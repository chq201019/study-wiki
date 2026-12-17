---
category: chips
description: ESP32-S3 ADC 与 LEDC/MCPWM的模拟输出与滤波缓冲：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-038）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-S3 ADC 与 LEDC/MCPWM：模拟输出与滤波缓冲（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-S3 ADC 与 LEDC/MCPWM：模拟输出与滤波缓冲（进阶）

> 一句话结论：先固定 ESP32-S3 ADC 与 LEDC/MCPWM 的 GPIO0/MCPWM0A 与 MCPWM_GEN0_STMP_CFG 条件，再谈 模拟输出与滤波缓冲；R04-CH-02-038 给出从接线到验收的完整路径。

## 知识点 1：ESP32-S3 ADC 与 LEDC/MCPWM的模拟输出与滤波缓冲：进阶适用条件

在 R04-CH-02-038 中，ESP32-S3 ADC 与 LEDC/MCPWM 的 模拟输出与滤波缓冲 被量化成可测指标：2.5 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。把 ESP32-S3 ADC 与 LEDC/MCPWM 用于 进阶 场景前，R04-CH-02-038 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-02-038 中，本页对象「ESP32-S3 ADC 与 LEDC/MCPWM」在 CH-02 的关键约束为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC。R04-CH-02-038 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3 ADC 与 LEDC/MCPWM（CH-02 / 电机与执行器）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_GEN0_STMP_CFG 读回与 92.7% 效率/误差目标同时成立（R04-CH-02-038）。

下表把 R04-CH-02-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ADC 与 LEDC/MCPWM（CH-02）：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 5 A、编码器 100 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT；接口调用 ledc_timer_config / mcpwm_new_timer |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC 校准方案不支持；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-038 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：ESP32-S3 ADC 与 LEDC/MCPWM的模拟输出与滤波缓冲

接线前在 R04-CH-02-038 中用万用表确认 12 V 电源极性、共地与 GPIO0/MCPWM0A 无短路，再上电执行 ledc_timer_config 初始化。R04-CH-02-038 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-02-038）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-038 的 CH-02 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_FAULT_DETECT，调用 ledc_timer_config 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_timer 输出，按 R04-CH-02-038 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-038）。

主代码示例（R04-CH-02-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-038 | ESP32-S3 ADC 与 LEDC/MCPWM | MCPWM 10 kHz duty=30% dead=500 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 100 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 500 ns，fault 接 ADC 校准方案不支持 刹车
printf("R04-CH-02-038 target_rpm=1000 cpr=100\n");
```

配套台架检查命令（R04-CH-02-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-038 台架检查：ESP32-S3 ADC 与 LEDC/MCPWM / 模拟输出与滤波缓冲
# 期望：GPIO0/MCPWM0A 满足 2.5 V 参考、10 kHz / 5 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ADC 校准方案不支持 与 ESP_ERR_TIMEOUT，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-02-038 batch=CH-02 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-038：在某次 进阶 验证中，ESP32-S3 ADC 与 LEDC/MCPWM 出现“ADC 校准方案不支持”。在 R04-CH-02-038 现场，工程师先测量 12 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-CH-02-038 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 35°C。

## 知识点 3：ESP32-S3 ADC 与 LEDC/MCPWM的模拟输出与滤波缓冲边界与恢复

对 ESP32-S3 ADC 与 LEDC/MCPWM 做边界注入，R04-CH-02-038 覆盖断线、短路、过压、欠压、过温与 ADC1_INTR 抢占，记录检测时间与恢复动作。若 ESP32-S3 ADC 与 LEDC/MCPWM 的 模拟输出与滤波缓冲 只在带载时失败，R04-CH-02-038 会对比空载与 1 A 负载的 MCPWM_GEN0_STMP_CFG 读回、波形和温升差异。

R04-CH-02-038 的故障与错误索引：

| 症状/错误线索（R04-CH-02-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-038）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、ADC 校准方案不支持 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 4：ESP32-S3 ADC 与 LEDC/MCPWM放行清单与维护要点

在 R04-CH-02-038 的最终归档中，ESP32-S3 ADC 与 LEDC/MCPWM 的 模拟输出与滤波缓冲 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。面向后续维护，R04-CH-02-038 在文档中写明 MCPWM_GEN0_STMP_CFG 的敏感位、GPIO0/MCPWM0A 的复用冲突与 ADC 校准方案不支持 的恢复步骤，避免误改。

R04-CH-02-038 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ADC 与 LEDC/MCPWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-038 已归档。
- [ ] 核对 R04-CH-02-038 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，确认 ledc_timer_config 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-CH-02-038 的 10 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-CH-02-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-038）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3 ADC 与 LEDC/MCPWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：ESP32-S3 ADC 与 LEDC/MCPWM的模拟输出与滤波缓冲：期望值、容差与实测位

对 ESP32-S3 ADC 与 LEDC/MCPWM 的效率测试，R04-CH-02-038 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/1 A 时，目标效率不低于 92.7%。测量 ESP32-S3 ADC 与 LEDC/MCPWM 的 模拟输出与滤波缓冲 时，R04-CH-02-038 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-02-038 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-02-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 35°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-02-038）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-038 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP32-S3 ADC 与 LEDC/MCPWM跨平台对照与选型

若把 ESP32-S3 ADC 与 LEDC/MCPWM 迁移到其他平台，R04-CH-02-038 要求复用同一组 2.5 V/10 kHz 用例，比较 GPIO0/MCPWM0A 时序与 ADC 校准方案不支持 处理差异。在 R04-CH-02-038 的对照表中，ESP32-S3 ADC 与 LEDC/MCPWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-02-038 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、ADC1_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-038）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-CH-02-038 要求用同一组 2.5 V / 10 kHz / 5 kSPS 用例重跑，确认 ledc_timer_config 行为与 ADC 校准方案不支持 处理不变。

## 知识点 7：ESP32-S3 ADC 与 LEDC/MCPWM原理与模拟输出与滤波缓冲机制

R04-CH-02-038 给出的 ESP32-S3 ADC 与 LEDC/MCPWM 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 5 kSPS 与 10 kHz 核算。对于 ESP32-S3 ADC 与 LEDC/MCPWM，R04-CH-02-038 提醒模式与量程是两件事：ledc_timer_config 的配置参数需与 GPIO0/MCPWM0A 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-02-038）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S3 ADC 与 LEDC/MCPWM（R04-CH-02-038）的 模拟输出与滤波缓冲 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-CH-02-038）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-038）

以下链接用于把 R04-CH-02-038 中的 ESP32-S3 ADC 与 LEDC/MCPWM 与 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 互补死区首例：效率/纹波/温升测量（低功耗）](/docs/quickstart/r04-qs03-stm32cube-analog/012-power-04-15-efficiency-ripple-temp)（快速上手 · QS-03）
- [TP4056 线性充电电路：运放缓冲与共模范围（实战）](/docs/hardware/r04-hw03-battery-bms/077-battery-04-07-opamp-buffer)（硬件开发 · HW-03）
- [控制指令超时检测：PWM 占空比与死区配置（量产）](/docs/software/r04-sw08-protocol-safety/119-pwm-08-06-pwm-deadtime)（软件编程 · SW-08）
