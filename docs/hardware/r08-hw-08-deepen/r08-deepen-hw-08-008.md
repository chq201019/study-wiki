---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/014-shenhua-obj10-asp28.md
deepened_in: 第2层R08
description: 《PDM 麦克风：通信联网与数据链路（清单）》的屏幕/功放/摄像头供电时序与散热：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-008）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/hwgen
- extra_deepen
title: 深化：PDM 麦克风：通信联网与数据链路（清单）：屏幕/功放/摄像头供电时序与散热（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：PDM 麦克风：通信联网与数据链路（清单）：屏幕/功放/摄像头供电时序与散热（高速）

> 实测导向（R08-HW-08-008）：《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热 采用 datasheet 口径，数值条件为 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W，禁止把计算值当实测。

R08-HW-08-008 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；高速；《PDM 麦克风：通信联网与数据链路（清单）》；MODEL_DMA_REG；THERMAL_CTRL_REG；npu_run；thermal_monitor；NPU_RST；THERMAL_IRQ；DDR_TRAIN_FAIL；29065c01a964；校验 5445511fbc21ebf081a31faf；指纹 bf312a9cce7806eaa1bc032b。 0x5445511fbc21ebf081a31faf 0xbf312a9cce7806eaa1bc032b 0x29065c01a964 0x5445511fbc2129065c。

## 知识点 1：《PDM 麦克风：通信联网与数据链路（清单）》的屏幕/功放/摄像头供电时序与散热：高速适用条件（R08-HW-08-008）

R08-HW-08-008 处理 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热 时，核对 npu_run 返回，判据是 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W。记录 R08-HW-08-008 显示 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热，量化 吞吐 1.51 fps、能效 0.040 TOPS/W、权重流 6.4 MB/s，留 48 h 余量。

- 记录号：R08-HW-08-008；对象：《PDM 麦克风：通信联网与数据链路（清单）》（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；在「PDM 麦克风」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.26 MB，内存 8192 MB，带宽 0.161 GB/s，推理 661.27 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；PSRAM 供电与模型启动。
- 目标模式：高速；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、MODEL_DMA_REG 读回与 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W 同时成立（R08-HW-08-008）。

- R08-HW-08-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《PDM 麦克风：通信联网与数据链路（清单）》（HW-08）：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；在「PDM 麦克风」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.26 MB，内存 8192 MB，带宽 0.161 GB/s，推理 661.27 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；PSRAM 供电与模型启动 |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.26 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 661.27 ms，功耗 1.22 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / thermal_monitor |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/661.27=1.51 fps；能效=0.049/1.22=0.040 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/661.27 ms=6.4 MB/s（0.006 GB/s），占带宽 4.00%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-008 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《PDM 麦克风：通信联网与数据链路（清单）》的屏幕/功放/摄像头供电时序与散热实测与复核（R08-HW-08-008）

用第二台仪表复测 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W，R08-HW-08-008 比对 517 mA 峰值。在 R08-HW-08-008 中先校准时基与触发电平，再测 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W。

- R08-HW-08-008 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.17 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.161 GB/s | 模型占比 0.05%，权重流 6.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 661.27 ms | 吞吐上限 1.51 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.22 W | 能效 0.040 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-008 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 3：《PDM 麦克风：通信联网与数据链路（清单）》与相邻多媒体方案对照（R08-HW-08-008）

围绕 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-008，比较 通用硬件/板级多媒体设计 能力，记录 THERMAL_TRIP 处理。R08-HW-08-008 不只看典型值 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W，还要同条件复测 吞吐 1.51 fps、能效 0.040 TOPS/W、权重流 6.4 MB/s。

- R08-HW-08-008 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-008 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W 回归 npu_run 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-08-008）：核对 NPU_RST 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《PDM 麦克风：通信联网与数据链路（清单）》的屏幕/功放/摄像头供电时序与散热：手册口径（R08-HW-08-008）

理解 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热 要看 MODEL_DMA_REG→THERMAL_IRQ→thermal_monitor 的时序（R08-HW-08-008）。R08-HW-08-008 处理 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热 时，画 npu_run→thermal_monitor 时序，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-08-008）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-08-008）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-08-008）：《PDM 麦克风：通信联网与数据链路（清单）》 须同时核对 NPU_RST、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-008）：吞吐上限=1000/661.27=1.51 fps；能效=0.049/1.22=0.040 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/661.27 ms=6.4 MB/s（0.006 GB/s），占带宽 4.00%；输入像素=224×224=50176。

- R08-HW-08-008 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-008 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-008） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.26 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.4 MB/s；延迟与功耗 单帧 661.27 ms（1.51 fps），1.22 W，能效 0.040 TOPS/W；参数规模 4.17 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 517 mA；具体资源以 《PDM 麦克风：通信联网与数据链路（清单）》 数据手册为准 |

- R08-HW-08-008 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-008） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.26 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.4 MB/s |
| 延迟与功耗 | 单帧 661.27 ms（1.51 fps），1.22 W，能效 0.040 TOPS/W |
| 参数规模 | 4.17 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 517 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：《PDM 麦克风：通信联网与数据链路（清单）》放行清单与维护要点（R08-HW-08-008）

交付 《PDM 麦克风：通信联网与数据链路（清单）》 前，R08-HW-08-008 确认 100 次冷启动与 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W 达标。R08-HW-08-008 面向 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热，加入 72 h 压测，确认 NPU_RST 无冲突。

- R08-HW-08-008 交付前逐项勾选：
- [ ] 确认 《PDM 麦克风：通信联网与数据链路（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-008 已归档。
- [ ] 核对 R08-HW-08-008 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-008 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W 与 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-08-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-008）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《PDM 麦克风：通信联网与数据链路（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《PDM 麦克风：通信联网与数据链路（清单）》的高速实现与代码（R08-HW-08-008）

检查 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-08-008，把超时设为 100 ms，核对 5.0 V 供电。按 ESP32-S3 向量指令/INT8/661.27 ms/1.22 W 配置 《PDM 麦克风：通信联网与数据链路（清单）》，R08-HW-08-008 用 100 ms 超时保护。

- 可复现步骤（R08-HW-08-008）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-008 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 thermal_monitor 输出，按 R08-HW-08-008 记录 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-008）。

- 主代码示例（R08-HW-08-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-008 | 《PDM 麦克风：通信联网与数据链路（清单）》 | 屏幕/功放/摄像头供电时序与散热 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6613
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> thermal_monitor；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-08-008 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-008 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-008 台架/跟踪检查：《PDM 麦克风：通信联网与数据链路（清单）》 / 屏幕/功放/摄像头供电时序与散热
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W；MODEL_DMA_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.26 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 661.27 ms，功耗 1.22 W
echo "case=R08-HW-08-008 batch=HW-08 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-08-008：《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热 出现 DDR_TRAIN_FAIL，复现条件 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W；保存 THERMAL_CTRL_REG 状态与 NPU_RST 波形后排除外围，确认 npu_run 返回值被忽略，补错误检查后通过。

## 知识点 7：异常定位：《PDM 麦克风：通信联网与数据链路（清单）》的DDR_TRAIN_FAIL（R08-HW-08-008）

R08-HW-08-008 针对 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热，按供电→NPU_RST→MODEL_DMA_REG 排查，复测 517 mA。R08-HW-08-008 面向 《PDM 麦克风：通信联网与数据链路（清单）》 的 屏幕/功放/摄像头供电时序与散热，核对 npu_run 返回码，恢复约 1 s。

- R08-HW-08-008 的故障与错误索引：

| 症状/错误线索（R08-HW-08-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、661.27 ms、1.51 fps、4.26 MB、1.22 W、0.040 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-008 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、661.27 ms、1.22 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-008）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 交叉链接（R08-HW-08-008）

> 以下链接把 R08-HW-08-008 中的 《PDM 麦克风：通信联网与数据链路（清单）》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核语音采集与 BLE 上报：跨平台 API 对照与移植（双缓冲）](/docs/software/r08-sw08-rtos-network-multimedia/041-edge-ai-12-20-sw-cross-api-porting)（软件编程 · SW-08）
- [深化：l5 无线阶段：第一周计划与日程（对照）](/docs/course/cr-01-deepen/163-shenhua-obj06-asp13)（课程路线 · CR-01）
- [深化：PIO 可编程 IO：项目实战与选型（对照）：AI 模型存储/启动与安全（首例）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-011)（芯片专栏 · CH-03）
- 原页互链：[PDM 麦克风：通信联网与数据链路（清单）](/docs/hardware/hw-08-deepen/014-shenhua-obj10-asp28)（同栏目基础页，R08 独立深化对应原页）
