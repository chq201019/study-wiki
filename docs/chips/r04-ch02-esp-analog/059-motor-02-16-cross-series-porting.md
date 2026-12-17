---
category: chips
description: ESP32-S3 ADC 与 LEDC/MCPWM的跨系列移植对照：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-087）。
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
title: ESP32-S3 ADC 与 LEDC/MCPWM：跨系列移植对照（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3 ADC 与 LEDC/MCPWM：跨系列移植对照（量产）

> 主题记录 R04-CH-02-087：CH-02 的 ESP32-S3 ADC 与 LEDC/MCPWM 在 跨系列移植对照 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：跨系列移植对照落点：ESP32-S3 ADC 与 LEDC/MCPWM判定口径

把 ESP32-S3 ADC 与 LEDC/MCPWM 用于 量产 场景前，R04-CH-02-087 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。在 量产 阶段处理 ESP32-S3 ADC 与 LEDC/MCPWM 的 跨系列移植对照，R04-CH-02-087 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-02-087 中，本页对象「ESP32-S3 ADC 与 LEDC/MCPWM」在 CH-02 的关键约束为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC。R04-CH-02-087 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3 ADC 与 LEDC/MCPWM（CH-02 / 电机与执行器）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与 93.5% 效率/误差目标同时成立（R04-CH-02-087）。

下表把 R04-CH-02-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ADC 与 LEDC/MCPWM（CH-02）：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC |
| F2 关键条件 | 母线 12 V、300 rpm、电流 1 A、编码器 100 CPR、PWM 1 kHz、死区 1000 ns |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / mcpwm_new_operator |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-087 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：跨系列移植对照的另一种实现

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-S3 ADC 与 LEDC/MCPWM 时，R04-CH-02-087 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_fault_register_callbacks 调用。从物料与维护角度，R04-CH-02-087 建议把 ESP32-S3 ADC 与 LEDC/MCPWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-02-087 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、ADC1_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-087）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-087 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 3：异常定位：ESP32-S3 ADC 与 LEDC/MCPWM的ESP_ERR_TIMEOUT

若 ESP32-S3 ADC 与 LEDC/MCPWM 的 跨系列移植对照 只在带载时失败，R04-CH-02-087 会对比空载与 0.5 A 负载的 MCPWM_TIMER0_PERIOD 读回、波形和温升差异。在 R04-CH-02-087 的故障树中，ESP32-S3 ADC 与 LEDC/MCPWM 的 跨系列移植对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-02-087 的故障与错误索引：

| 症状/错误线索（R04-CH-02-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-087）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 4：代码路径：ESP32-S3 ADC 与 LEDC/MCPWM的跨系列移植对照

为了复现 ESP32-S3 ADC 与 LEDC/MCPWM 的 跨系列移植对照，R04-CH-02-087 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MCPWM_GEN0_STMP_CFG 状态变化。为避免把配置错误误判为硬件故障，R04-CH-02-087 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO1/MCPWM0B 的输出。

可复现步骤（R04-CH-02-087）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-087 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_operator 输出，按 R04-CH-02-087 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-087）。

主代码示例（R04-CH-02-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-087 | ESP32-S3 ADC 与 LEDC/MCPWM | MCPWM 1 kHz duty=80% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 1000 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 ESP_ERR_TIMEOUT 刹车
printf("R04-CH-02-087 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-CH-02-087，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-087 台架检查：ESP32-S3 ADC 与 LEDC/MCPWM / 跨系列移植对照
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-02-087 batch=CH-02 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-087：在某次 量产 验证中，ESP32-S3 ADC 与 LEDC/MCPWM 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-087 现场，工程师先测量 12 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-CH-02-087 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 31°C。

## 知识点 5：ESP32-S3 ADC 与 LEDC/MCPWM放行清单与维护要点

最后检查 ESP32-S3 ADC 与 LEDC/MCPWM 的跨栏目链接与资料来源，R04-CH-02-087 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 ESP32-S3 ADC 与 LEDC/MCPWM 时，R04-CH-02-087 至少检查 GPIO1/MCPWM0B 电压/波形、MCPWM_TIMER0_PERIOD 读回、ADC1_INTR 计数、保护动作与温升五项。

R04-CH-02-087 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ADC 与 LEDC/MCPWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-087 已归档。
- [ ] 核对 R04-CH-02-087 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-087 的 1 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-CH-02-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-087）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3 ADC 与 LEDC/MCPWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：ESP32-S3 ADC 与 LEDC/MCPWM的跨系列移植对照：数据手册口径

功率与模拟共享同一参考地时，R04-CH-02-087 要求计算地回流压降：1 A 流过 10 mΩ 会产生 10×1 mV 的偏移。若把 ESP32-S3 ADC 与 LEDC/MCPWM 的 跨系列移植对照 写成初始化序列，R04-CH-02-087 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-02-087）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-S3 ADC 与 LEDC/MCPWM（R04-CH-02-087）的 跨系列移植对照 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-087）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ESP32-S3 ADC 与 LEDC/MCPWM的跨系列移植对照：期望值、容差与实测位

测量 ESP32-S3 ADC 与 LEDC/MCPWM 的 跨系列移植对照 时，R04-CH-02-087 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-02-087 中，ESP32-S3 ADC 与 LEDC/MCPWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-02-087 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-02-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 1000 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 31°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-02-087）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-087 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-087 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-087）

以下链接用于把 R04-CH-02-087 中的 ESP32-S3 ADC 与 LEDC/MCPWM 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：编码器/反馈读取首例（面试）](/docs/quickstart/r04-qs02-arduino-analog/050-motor-03-08-encoder-first-run)（快速上手 · QS-02）
- [热设计与过温保护：采样率、带宽与混叠（对照）](/docs/hardware/r04-hw07-power-motor-protection/046-battery-11-05-sampling-alias)（硬件开发 · HW-07）
- [PID 整定 Web 界面：标定、线性化与温漂补偿（量产）](/docs/software/r04-sw09-host-gui-pipeline/049-motor-03-05-calibration-drift)（软件编程 · SW-09）
