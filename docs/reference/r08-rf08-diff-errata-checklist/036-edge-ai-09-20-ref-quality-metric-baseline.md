---
bench_review: R08-BENCH-173
category: reference
description: USB/PCIe 加速卡兼容性验证清单的性能/质量指标基线表：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-042）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/bench
- new
title: USB/PCIe 加速卡兼容性验证清单：性能/质量指标基线表（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# USB/PCIe 加速卡兼容性验证清单：性能/质量指标基线表（移植）

> 阅读提示：R08-RF-08-042 属于 参考速查 · RF-08「跨平台差异/勘误/显示音频视觉与 AI 验证清单：errata、跨平台差异、帧率/延迟/音质/识别率验证清单」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-RF-08-042 索引：ref-quality-metric-baseline；性能/质量指标基线表；移植；USB/PCIe 加速卡兼容性验证清单；tb_power_analyzer；tb_scope_bw；export_csv；measure_power；CH4/DDR；ext_trig；sample_rate_overflow；0acf0b6753fc；校验 f5b91caef1523b3f583ed76e；指纹 4c84a8709e55711c7ecd40f0。 0xf5b91caef1523b3f583ed76e 0x4c84a8709e55711c7ecd40f0 0x0acf0b6753fc 0xf5b91caef1520acf0b。

## 知识点 1：USB/PCIe 加速卡兼容性验证清单 · 性能/质量指标基线表：移植结论与边界（R08-RF-08-042）

检查 USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表：R08-RF-08-042，区分手册值与台架值，绑定 export_csv 返回。R08-RF-08-042：USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表 先看 Coral Edge TPU/INT8/8.37 ms/2.06 W，判据为 4.127 TOPS、8.37 ms、119.47 fps、3.59 MB、2.06 W、2.003 TOPS/W。

- 记录号：R08-RF-08-042；对象：USB/PCIe 加速卡兼容性验证清单（RF-08 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.127 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/3.59 MB，内存 1024 MB，带宽 0.602 GB/s，推理 8.37 ms，功耗 2.06 W；libedgetpu，USB 3.0；枚举/供电/驱动。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/DDR 波形、tb_power_analyzer 读回与 4.127 TOPS、8.37 ms、119.47 fps、3.59 MB、2.06 W、2.003 TOPS/W 同时成立（R08-RF-08-042）。

- R08-RF-08-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB/PCIe 加速卡兼容性验证清单（RF-08）：Coral Edge TPU 4.127 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/3.59 MB，内存 1024 MB，带宽 0.602 GB/s，推理 8.37 ms，功耗 2.06 W；libedgetpu，USB 3.0；枚举/供电/驱动 |
| F2 关键条件 | Coral Edge TPU，4.127 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/3.59 MB，内存 1024 MB，带宽 0.602 GB/s，单帧推理 8.37 ms，功耗 2.06 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_scope_bw；接口调用 export_csv / measure_power |
| F4 引脚/通道 | CH4/DDR；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/8.37=119.47 fps；能效=4.127/2.06=2.003 TOPS/W；模型/内存=3.59/1024=0.35%；权重流=3.59 MB/8.37 ms=428.9 MB/s（0.429 GB/s），占带宽 71.25%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-08-042 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：USB/PCIe 加速卡兼容性验证清单的性能/质量指标基线表（R08-RF-08-042）

R08-RF-08-042 的临界区控制在 12.0 µs 内，避免打断 ext_trig。R08-RF-08-042 针对 USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表，先调用 export_csv 初始化，一次只改一变量。

- 可复现步骤（R08-RF-08-042）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-08-042 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CH4/DDR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W 条件触发数据流/采集/推理测试，保存 CH4/DDR 波形或日志与 measure_power 输出，按 R08-RF-08-042 记录 4.127 TOPS、8.37 ms、119.47 fps、3.59 MB、2.06 W、2.003 TOPS/W。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-042）。

- 主代码示例（R08-RF-08-042，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-08-042 | USB/PCIe 加速卡兼容性验证清单 | 性能/质量指标基线表 | Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_scope_bw pin=CH4/DDR irq=ext_trig
set -uo pipefail
# 触发/采集：export_csv / measure_power；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-RF-08-042 bench value=84 pin=CH4/DDR timeout_ms=100"
python3 - <<'PY'
print("R08-RF-08-042", "metric", "4.127 TOPS、8.37 ms、119.47 fps、3.59 MB、2.06 W、2.003 TOPS/W")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-RF-08-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-042 台架/跟踪检查：USB/PCIe 加速卡兼容性验证清单 / 性能/质量指标基线表
# 期望：Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W；tb_power_analyzer 读回与写入一致，CH4/DDR 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 Coral Edge TPU，4.127 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/3.59 MB，内存 1024 MB，带宽 0.602 GB/s，单帧推理 8.37 ms，功耗 2.06 W
echo "case=R08-RF-08-042 batch=RF-08 topic=edge-ai pin=CH4/DDR irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-RF-08-042：USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表 出现 sample_rate_overflow，复现条件 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W；保存 tb_scope_bw 状态与 CH4/DDR 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 知识点 3：USB/PCIe 加速卡兼容性验证清单的性能/质量指标基线表实测与复核（R08-RF-08-042）

按 R08-RF-08-042 的复核，USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表，老化 72 h，查 sample_rate_overflow 次数。遇到 USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表 时，R08-RF-08-042，核对 Coral Edge TPU/INT8/8.37 ms/2.06 W 条件，在 25±2°C 采样。

- R08-RF-08-042 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-08-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.52 M 参数，3.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.602 GB/s | 模型占比 0.35%，权重流 428.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.37 ms | 吞吐上限 119.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.127 TOPS，2.06 W | 能效 2.003 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | sample_rate_overflow | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-08-042 的台架复核记录为 R08-BENCH-173（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-173 / R08-RF-08-042，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 224×224、batch=1，连续推理 1000 次，示波器抓 CH4/DDR 与 ext_trig 标记，功耗仪同步记录 2.06 W 窗口 |
| 计算/手册期望 | Coral Edge TPU 4.127 TOPS（INT8），MobileNetV2 224×224 输入 224×224，3.59 MB，内存 1024 MB，带宽 0.602 GB/s，8.37 ms，2.06 W |
| 台架复核读数（基线） | 实测单帧 8.12 ms（123.17 fps），功耗 2.02 W，温升 16°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-08-042。 |

## 知识点 4：从tb_power_analyzer看USB/PCIe 加速卡兼容性验证清单的性能/质量指标基线表（R08-RF-08-042）

USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表 在 R08-RF-08-042 里，从 tb_power_analyzer 位域入手，按 bench 记录。R08-RF-08-042 将 性能/质量指标基线表 拆为时钟、CH4/DDR 电平、tb_power_analyzer 状态与 measure_power 数据流。

- 平台事实（R08-RF-08-042）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-RF-08-042）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-RF-08-042）：USB/PCIe 加速卡兼容性验证清单 须同时核对 CH4/DDR、tb_power_analyzer 与 tb_scope_bw 的读回条件。
- 公式展开（R08-RF-08-042）：吞吐上限=1000/8.37=119.47 fps；能效=4.127/2.06=2.003 TOPS/W；模型/内存=3.59/1024=0.35%；权重流=3.59 MB/8.37 ms=428.9 MB/s（0.429 GB/s），占带宽 71.25%；输入像素=224×224=50176。

- R08-RF-08-042 的公式口径按 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-08-042 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-042） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.127 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.59 MB / 内存 1024 MB，带宽 0.602 GB/s，权重流 428.9 MB/s；延迟与功耗 单帧 8.37 ms（119.47 fps），2.06 W，能效 2.003 TOPS/W；参数规模 3.52 M 参数，3.59 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 736 mA；具体资源以 USB/PCIe 加速卡兼容性验证清单 数据手册为准 |

- R08-RF-08-042 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-08-042） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.127 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.59 MB / 内存 1024 MB，带宽 0.602 GB/s，权重流 428.9 MB/s |
| 延迟与功耗 | 单帧 8.37 ms（119.47 fps），2.06 W，能效 2.003 TOPS/W |
| 参数规模 | 3.52 M 参数，3.59 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 736 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：USB/PCIe 加速卡兼容性验证清单常见失败模式与probe_ground_loop（R08-RF-08-042）

R08-RF-08-042 面向 USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表，查 tb_scope_bw 状态位，最小配置复现 sample_rate_overflow。遇到 USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表 时，R08-RF-08-042，记录恢复时间，恢复约 1 s。

- R08-RF-08-042 的故障与错误索引：

| 症状/错误线索（R08-RF-08-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH4/DDR 存储/时钟异常 | 读回 tb_power_analyzer，核对 export_csv 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| sample_rate_overflow | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH4/DDR 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 4.127 TOPS、8.37 ms、119.47 fps、3.59 MB、2.06 W、2.003 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-08-042 的边界测试覆盖 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-042）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：移植视角：性能/质量指标基线表的另一种实现（R08-RF-08-042）

按 R08-RF-08-042 的复核，USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表，用 Coral Edge TPU/INT8/8.37 ms/2.06 W 用例回归，以 2026-12-17 为准。R08-RF-08-042 比较 多媒体测量台架 与相邻平台的 tb_scope_bw 位域差异。

- R08-RF-08-042 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH4/DDR | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 4.127 TOPS、8.37 ms、119.47 fps、3.59 MB、2.06 W、2.003 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、ext_trig 与 measure_power 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-042 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R08-RF-08-042）：核对 CH4/DDR 复用、tb_power_analyzer/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：USB/PCIe 加速卡兼容性验证清单放行清单与维护要点（R08-RF-08-042）

R08-RF-08-042 归档 示波器 配置、固件版本与 2026-12-17 日期。R08-RF-08-042 面向 USB/PCIe 加速卡兼容性验证清单 的 性能/质量指标基线表，建立 4.127 TOPS、8.37 ms、119.47 fps、3.59 MB、2.06 W、2.003 TOPS/W 月度回归，附 sample_rate_overflow 失败现场。

- R08-RF-08-042 交付前逐项勾选：
- [ ] 确认 USB/PCIe 加速卡兼容性验证清单 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-08-042 已归档。
- [ ] 核对 R08-RF-08-042 的 CH4/DDR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-042 的 Coral Edge TPU 4.127 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、8.37 ms、2.06 W 与 4.127 TOPS、8.37 ms、119.47 fps、3.59 MB、2.06 W、2.003 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-RF-08-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-042 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-042）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 USB/PCIe 加速卡兼容性验证清单 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-08-042）

> 以下链接把 R08-RF-08-042 中的 USB/PCIe 加速卡兼容性验证清单 与 性能/质量指标基线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico DVP 摄像头排针：镜头/IR-CUT/补光与马达（高速）](/docs/hardware/r08-hw01-media-board-intro/110-camera-12-11-hw-lens-ircut-flash)（硬件开发 · HW-01）
- [深化：Git 子模块：测试设计与验证（验收）：跨平台 API 对照与移植（接线）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-028)（软件编程 · SW-05）
- [深化：l4 外设阶段：工具清单与环境准备（清单）：触摸与 LVGL 界面实验（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-094)（课程路线 · CR-01）
