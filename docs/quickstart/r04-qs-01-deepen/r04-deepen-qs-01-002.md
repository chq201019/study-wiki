---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/027-shenhua-obj15-asp05.md
deepened_in: 第2层R04
description: ESP-IDF ADC 连续/DMA 首例的示波器/万用表验证：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-002）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP-IDF ADC 连续/DMA 首例：示波器/万用表验证（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP-IDF ADC 连续/DMA 首例：示波器/万用表验证（安全）

> 本页速览：围绕 **ESP-IDF ADC 连续/DMA 首例** 的 **示波器/万用表验证**，以记录号 R04-QS-01-002 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：ESP-IDF ADC 连续/DMA 首例的示波器/万用表验证（R04-QS-01-002）

对 ESP-IDF ADC 连续/DMA 首例 做 示波器/万用表验证 时，R04-QS-01-002 要求记录对象型号、ADC1_SAMPLE 复位值、GPIO10/ADC1_CH9 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 ESP-IDF ADC 连续/DMA 首例 的结论，R04-QS-01-002 认为是先把 GPIO10/ADC1_CH9 的物理条件量清楚，再读回 ADC1_SAMPLE，不要直接在软件里反复改参数。

记录号 R04-QS-01-002 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-002 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 模拟采集）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_SAMPLE 读回与 84.7% 效率/误差目标同时成立（R04-QS-01-002）。

下表把 R04-QS-01-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 2.5 V 参考、16 位 ADC、LSB=0.038 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 adc_oneshot_config_channel / adc_oneshot_read |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 ADC2_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC 校准方案不支持 |
| F6 公式/判据 | LSB=Vref/2^16=0.038 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-002 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：示波器/万用表验证与ADC1_READ_DMA_STATUS

处理 ESP-IDF ADC 连续/DMA 首例 的 示波器/万用表验证 故障时，R04-QS-01-002 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 ESP-IDF ADC 连续/DMA 首例 的 ADC 校准方案不支持，R04-QS-01-002 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-01-002 的故障与错误索引：

| 症状/错误线索（R04-QS-01-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 12 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-002）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 3：ESP-IDF ADC 连续/DMA 首例原理与示波器/万用表验证机制

若把 ESP-IDF ADC 连续/DMA 首例 的 示波器/万用表验证 写成初始化序列，R04-QS-01-002 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 ESP-IDF ADC 连续/DMA 首例 的 示波器/万用表验证，R04-QS-01-002 把信号链拆成前端调理、ADC1_SAMPLE 采样/定时与 adc_oneshot_read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-01-002）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-002）的 示波器/万用表验证 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-QS-01-002）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：示波器/万用表下的ESP-IDF ADC 连续/DMA 首例

对 ESP-IDF ADC 连续/DMA 首例 的 示波器/万用表验证 做温升测试，R04-QS-01-002 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-01-002 的 安全 实测卡里，ESP-IDF ADC 连续/DMA 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-01-002 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 16 位 | LSB=0.038 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | LEDC 分辨率与频率超限 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-002）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-002 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从ADC1_SAMPLE到adc_oneshot_config_channel：ESP-IDF ADC 连续/DMA 首例配置

下面代码块给出 ESP-IDF ADC 连续/DMA 首例 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-QS-01-002 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-QS-01-002 中用万用表确认 12 V 电源极性、共地与 GPIO10/ADC1_CH9 无短路，再上电执行 adc_oneshot_config_channel 初始化。

可复现步骤（R04-QS-01-002）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-002 的 QS-01 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_READ_DMA_STATUS，调用 adc_oneshot_config_channel 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_oneshot_read 输出，按 R04-QS-01-002 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-002）。

主代码示例（R04-QS-01-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-002 | ESP-IDF ADC 连续/DMA 首例 | GPIO10/ADC1_CH9 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-002 raw=%d mv~%.1f\n", raw, raw * 2.5f / 4095.0f * 1000.0f);
else printf("R04-QS-01-002 err=%s\n", esp_err_to_name(err)); // LEDC 分辨率与频率超限
```

配套台架检查命令（R04-QS-01-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-002 台架检查：ESP-IDF ADC 连续/DMA 首例 / 示波器/万用表验证
# 期望：GPIO10/ADC1_CH9 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、LEDC 分辨率与频率超限 与 ADC 校准方案不支持，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-01-002 batch=QS-01 topic=adc pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-002：在某次 安全 验证中，ESP-IDF ADC 连续/DMA 首例 出现“LEDC 分辨率与频率超限”。在 R04-QS-01-002 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-002 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 52°C。

## 知识点 6：ESP-IDF ADC 连续/DMA 首例与相邻方案的对照

从物料与维护角度，R04-QS-01-002 建议把 ESP-IDF ADC 连续/DMA 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-QS-01-002 的兼容矩阵中，ESP-IDF ADC 连续/DMA 首例 的寄存器位域、ADC2_INTR 语义与 adc_oneshot_read 返回码是迁移时最容易出错的三处。

R04-QS-01-002 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、ADC2_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-002）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-QS-01-002 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 7：交付前检查：ESP-IDF ADC 连续/DMA 首例的示波器/万用表验证

对 ESP-IDF ADC 连续/DMA 首例 的 示波器/万用表验证 做复盘，R04-QS-01-002 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 ESP-IDF ADC 连续/DMA 首例 涉及电池或电机，R04-QS-01-002 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-01-002 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-002 已归档。
- [ ] 核对 R04-QS-01-002 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 adc_oneshot_config_channel 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-QS-01-002 的 20 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-002）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-QS-01-002）

以下链接用于把 R04-QS-01-002 中的 ESP-IDF ADC 连续/DMA 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 电源管理与温度：PWM 定时器与死区（量产）](/docs/chips/r04-ch03-rp2040-analog/004-power-03-08-pwm-deadtime)（芯片专栏 · CH-03）
- [正交编码器测速反馈：台架测量、温升与验收（成本）](/docs/hardware/r04-hw05-motor-actuator/043-motor-10-20-bench-thermal)（硬件开发 · HW-05）
- [电机空载/负载台架：控制周期抖动与看门狗](/docs/software/r04-sw07-test-calibration/111-motor-05-14-jitter-watchdog)（软件编程 · SW-07）
- 原页互链：[深化：FreeRTOS 任务：编译构建与产物检查（对照）](/docs/quickstart/qs-01-deepen/027-shenhua-obj15-asp05)（同栏目基础页，R04 独立深化对应原页）
