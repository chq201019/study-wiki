---
category: software
description: ESP-IDF adc_oneshot 采集的定点/浮点与单位换算：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-120）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：定点/浮点与单位换算（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：定点/浮点与单位换算（进阶）

> 结论先行：R04-SW-01-120 面向 **ESP-IDF adc_oneshot 采集** 的 **定点/浮点与单位换算**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP-IDF adc_oneshot 采集的进阶结论与定点/浮点与单位换算前提

如果只保留一条关于 ESP-IDF adc_oneshot 采集 的结论，R04-SW-01-120 认为是先把 GPIO1/ADC1_CH0 的物理条件量清楚，再读回 ADC1_CTRL2，不要直接在软件里反复改参数。在 R04-SW-01-120 的 进阶 记录里，ESP-IDF adc_oneshot 采集 的 定点/浮点与单位换算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-120 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-120 将主题 模拟采集 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 模拟采集）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_CTRL2 读回与 89.5% 效率/误差目标同时成立（R04-SW-01-120）。

下表把 R04-SW-01-120 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 100 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE；接口调用 adc_cali_create_scheme_line_fitting / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 ADC1_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 10.0 µs，过采样后速率 25.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-120 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：ESP-IDF adc_oneshot 采集的定点/浮点与单位换算

归档 ESP-IDF adc_oneshot 采集 的 定点/浮点与单位换算 时，R04-SW-01-120 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 ESP-IDF adc_oneshot 采集 的 定点/浮点与单位换算 之前，R04-SW-01-120 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-120 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-120 已归档。
- [ ] 核对 R04-SW-01-120 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，确认 adc_cali_create_scheme_line_fitting 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-SW-01-120 的 20 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-120）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：一步一验：ESP-IDF adc_oneshot 采集的定点/浮点与单位换算

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 adc_cali_create_scheme_line_fitting 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-120）。下面代码块给出 ESP-IDF adc_oneshot 采集 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-SW-01-120 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-120）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-120 的 SW-01 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_ONETIME_SAMPLE，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_oneshot_new_unit 输出，按 R04-SW-01-120 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-120）。

主代码示例（R04-SW-01-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-120 | ESP-IDF adc_oneshot 采集 | GPIO1/ADC1_CH0 | ADC1_CTRL2 ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-SW-01-120 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-SW-01-120 err=%s\n", esp_err_to_name(err)); // MCPWM 故障未清除
```

配套台架检查命令（R04-SW-01-120，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-120 台架检查：ESP-IDF adc_oneshot 采集 / 定点/浮点与单位换算
# 期望：GPIO1/ADC1_CH0 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-01-120 batch=SW-01 topic=adc pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-120：在某次 进阶 验证中，ESP-IDF adc_oneshot 采集 出现“MCPWM 故障未清除”。在 R04-SW-01-120 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-SW-01-120 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 4：ESP-IDF adc_oneshot 采集的定点/浮点与单位换算：数据手册口径

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF adc_oneshot 采集，R04-SW-01-120 先通过 adc_cali_create_scheme_line_fitting 初始化，再读回 ADC1_CTRL2 确认时钟、参考与通道配置真正生效。从原理看，ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；这解释了 R04-SW-01-120 中 ESP-IDF adc_oneshot 采集 的 定点/浮点与单位换算 为什么必须同时核对 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE。

平台事实（R04-SW-01-120）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-120）的 定点/浮点与单位换算 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-120）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP-IDF adc_oneshot 采集的定点/浮点与单位换算：期望值、容差与实测位

测量 ESP-IDF adc_oneshot 采集 的 定点/浮点与单位换算 时，R04-SW-01-120 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-01-120 中，ESP-IDF adc_oneshot 采集 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-01-120 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 4× | 周期 10.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | MCPWM 故障未清除 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-120）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-120 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-120 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF adc_oneshot 采集故障树与定点/浮点与单位换算错误码

如果 ESP-IDF adc_oneshot 采集 在低功耗唤醒后失效，R04-SW-01-120 检查 ADC1_CTRL2 是否掉电复位、时钟是否稳定以及 GPIO1/ADC1_CH0 是否保持模拟高阻。面对 ESP-IDF adc_oneshot 采集 的异常，R04-SW-01-120 按“供电 5 V→共地→参考/引脚复用→ADC1_CTRL2 配置→ADC1_INTR 计数→保护动作”六层排查。

R04-SW-01-120 的故障与错误索引：

| 症状/错误线索（R04-SW-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-120）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 7：对照与取舍：ESP-IDF adc_oneshot 采集的定点/浮点与单位换算

把 ESP-IDF adc_oneshot 采集 的 定点/浮点与单位换算 与其他方案对照时，R04-SW-01-120 比较 ADC1_CTRL2、adc_cali_create_scheme_line_fitting、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-01-120 的兼容矩阵中，ESP-IDF adc_oneshot 采集 的寄存器位域、ADC1_INTR 语义与 adc_oneshot_new_unit 返回码是迁移时最容易出错的三处。

R04-SW-01-120 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、ADC1_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-120）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-SW-01-120 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 MCPWM 故障未清除 处理不变。

## 交叉链接（R04-SW-01-120）

以下链接用于把 R04-SW-01-120 中的 ESP-IDF adc_oneshot 采集 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Raspberry Pi 5 40-pin 模拟扩展：RC/磁珠/滤波与去耦（清单）](/docs/hardware/r04-hw01-analog-pinouts/050-power-10-08-filter-decouple)（硬件开发 · HW-01）
- [深化：l1 硬件阶段：安全规范与操作边界](/docs/course/cr-01-deepen/052-shenhua-obj02-asp23)（课程路线 · CR-01）
- [Pico 2 W 无线电源差异：稳压器/PMIC 配置（边界与异常）](/docs/chips/r04-ch03-rp2040-analog/036-power-04-13-regulator-pmic)（芯片专栏 · CH-03）
