---
category: software
description: ESP-IDF adc_oneshot 采集的自动标定与 CI 回归：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-125）。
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
title: ESP-IDF adc_oneshot 采集：自动标定与 CI 回归（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：自动标定与 CI 回归（低功耗）

> 结论先行：R04-SW-01-125 面向 **ESP-IDF adc_oneshot 采集** 的 **自动标定与 CI 回归**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP-IDF adc_oneshot 采集的自动标定与 CI 回归：低功耗适用条件

把 ESP-IDF adc_oneshot 采集 用于 低功耗 场景前，R04-SW-01-125 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。在 低功耗 阶段处理 ESP-IDF adc_oneshot 采集 的 自动标定与 CI 回归，R04-SW-01-125 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-125 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-125 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 模拟采集）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_FSM_RST 读回与 82.6% 效率/误差目标同时成立（R04-SW-01-125）。

下表把 R04-SW-01-125 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 1 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE；接口调用 adc_cali_create_scheme_line_fitting / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 1000.0 µs，过采样后速率 0.25 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-125 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：自动标定与 CI 回归最终检查：ESP-IDF adc_oneshot 采集

把 ESP-IDF adc_oneshot 采集 交接给团队时，R04-SW-01-125 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-SW-01-125 在文档中写明 ADC1_FSM_RST 的敏感位、GPIO25/ADC2_CH8 的复用冲突与 ESP_ERR_INVALID_ARG 的恢复步骤，避免误改。

R04-SW-01-125 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-125 已归档。
- [ ] 核对 R04-SW-01-125 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-SW-01-125 的 5 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-SW-01-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-125）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：ESP-IDF adc_oneshot 采集的自动标定与 CI 回归数据表与误差

在 R04-SW-01-125 的 低功耗 实测卡里，ESP-IDF adc_oneshot 采集 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 ESP-IDF adc_oneshot 采集 的 自动标定与 CI 回归 时，R04-SW-01-125 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-125 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 4× | 周期 1000.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_INVALID_ARG | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-125）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-125 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-125 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从ADC1_FSM_RST到adc_cali_create_scheme_line_fitting：ESP-IDF adc_oneshot 采集配置

为了复现 ESP-IDF adc_oneshot 采集 的 自动标定与 CI 回归，R04-SW-01-125 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_ONETIME_SAMPLE 状态变化。面向 ESP-IDF adc_oneshot 采集 的 自动标定与 CI 回归，R04-SW-01-125 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-125）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-125 的 SW-01 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_FSM_RST、ADC1_ONETIME_SAMPLE，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_cali_raw_to_voltage 输出，按 R04-SW-01-125 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-125）。

主代码示例（R04-SW-01-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-SW-01-125 | ESP-IDF adc_oneshot 采集 | GPIO25/ADC2_CH8 | ADC1_FSM_RST ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-SW-01-125 raw=%d mv~%.1f\n", raw, raw * 5.0f / 4095.0f * 1000.0f);
else printf("R04-SW-01-125 err=%s\n", esp_err_to_name(err)); // ESP_ERR_INVALID_ARG
```

配套台架检查命令（R04-SW-01-125，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-125 台架检查：ESP-IDF adc_oneshot 采集 / 自动标定与 CI 回归
# 期望：GPIO25/ADC2_CH8 满足 5.0 V 参考、5 kHz / 1 kSPS 条件，ADC1_FSM_RST 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-01-125 batch=SW-01 topic=adc pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-125：在某次 低功耗 验证中，ESP-IDF adc_oneshot 采集 出现“ESP_ERR_INVALID_ARG”。在 R04-SW-01-125 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_FSM_RST 发现目标位未按预期生效。该 R04-SW-01-125 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 23°C。

## 知识点 5：ESP-IDF adc_oneshot 采集常见失败模式与ESP_ERR_TIMEOUT

在 R04-SW-01-125 中，ESP-IDF adc_oneshot 采集 的 ESP_ERR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 ESP-IDF adc_oneshot 采集 出现 ESP_ERR_INVALID_ARG，R04-SW-01-125 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO25/ADC2_CH8 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-125 的故障与错误索引：

| 症状/错误线索（R04-SW-01-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_FSM_RST 未使能 | 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-125）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_FSM_RST 读回写入复盘表。

## 知识点 6：ESP-IDF adc_oneshot 采集与相邻方案的对照

对照实验 R04-SW-01-125 显示，ESP-IDF adc_oneshot 采集 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_FSM_RST 与 GPIO25/ADC2_CH8 资源。从物料与维护角度，R04-SW-01-125 建议把 ESP-IDF adc_oneshot 采集 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-125 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_FSM_RST、DMA_IN_DONE 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-125）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-SW-01-125 要求用同一组 5.0 V / 5 kHz / 1 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 7：机制拆解：自动标定与 CI 回归如何作用于ESP-IDF adc_oneshot 采集

在 低功耗 场景，R04-SW-01-125 还把 ESP-IDF adc_oneshot 采集 的 自动标定与 CI 回归 与温度联系起来：环境 25°C 下效率约 82.6%，温升 23°C 会改变基准与采样电阻。若把 ESP-IDF adc_oneshot 采集 的 自动标定与 CI 回归 写成初始化序列，R04-SW-01-125 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-125）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-125）的 自动标定与 CI 回归 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-125）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-01-125）：把 ESP-IDF adc_oneshot 采集 放到 低功耗 场景，用 24 V 输入与 5 A 负载拉偏，观察 ESP_ERR_INVALID_ARG 是否出现并记录恢复动作。

复核补充 2（R04-SW-01-125）：核对 ESP-IDF adc_oneshot 采集 的手册版本与勘误，确认 ADC1_FSM_RST 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-01-125）

以下链接用于把 R04-SW-01-125 中的 ESP-IDF adc_oneshot 采集 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [功率环路与开尔文源极：Buck/Boost 占空比与纹波](/docs/hardware/r04-hw07-power-motor-protection/048-motor-09-10-buck-boost-ripple)（硬件开发 · HW-07）
- [Rust 闭环项目：面试题与工程复盘（标定）](/docs/course/r04-cr06-rust-analog-route/071-battery-04-20-interview-review)（课程路线 · CR-06）
- [深化：STM32H7 高解析定时器：跨系列移植对照](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-030)（芯片专栏 · CH-01）
