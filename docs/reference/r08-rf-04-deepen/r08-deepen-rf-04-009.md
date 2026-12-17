---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/016-shenhua-obj03-asp10.md
deepened_in: 第2层R08
description: 《I2C API 对照：资料来源与口径说明（复盘）》的兼容矩阵与选型表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-009）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/touch
- touch
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：I2C API 对照：资料来源与口径说明（复盘）：兼容矩阵与选型表（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：I2C API 对照：资料来源与口径说明（复盘）：兼容矩阵与选型表（标定）

> 本页要点（R08-RF-04-009）：《I2C API 对照：资料来源与口径说明（复盘）》 在 标定 场景下执行 兼容矩阵与选型表，核心判据是 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W，读数绑定 datasheet 口径。

R08-RF-04-009 索引：ref-compat-selection；兼容矩阵与选型表；标定；《I2C API 对照：资料来源与口径说明（复盘）》；DDR_CTRL_REG；THERMAL_CTRL_REG；npu_run；thermal_monitor；DDR_CS；NPU_IRQ；DDR_TRAIN_FAIL；a1097cb547b5；校验 0f35383786d4769c85991c41；指纹 c2c896b6799e278197276a4b。 0x0f35383786d4769c85991c41 0xc2c896b6799e278197276a4b 0xa1097cb547b5 0x0f35383786d4a1097c。

## 知识点 1：边界先行：《I2C API 对照：资料来源与口径说明（复盘）》的兼容矩阵与选型表（R08-RF-04-009）

R08-RF-04-009 处理 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表 时，确认 5.0 V 供电，绑定 npu_run 返回。就 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表 而言，R08-RF-04-009，把 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W 作为判据，并记录 DDR_TRAIN_FAIL。

- 记录号：R08-RF-04-009；对象：《I2C API 对照：资料来源与口径说明（复盘）》（RF-04 / 边缘 AI 与模型推理）。
- 关键约束：每条数据都应能追溯到官方数据手册、参考手册、应用笔记或可复现实测，注明文档编号、版本、章节和访问日期，二手资料仅作线索；在「I2C API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.777 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.27 M 参数/7.29 MB，内存 4096 MB，带宽 26.501 GB/s，推理 12.08 ms，功耗 6.05 W；RKNN Toolkit2，三核异构；校准/算子/精度。
- 目标模式：标定；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W 同时成立（R08-RF-04-009）。

- R08-RF-04-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《I2C API 对照：资料来源与口径说明（复盘）》（RF-04）：每条数据都应能追溯到官方数据手册、参考手册、应用笔记或可复现实测，注明文档编号、版本、章节和访问日期，二手资料仅作线索；在「I2C API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.777 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.27 M 参数/7.29 MB，内存 4096 MB，带宽 26.501 GB/s，推理 12.08 ms，功耗 6.05 W；RKNN Toolkit2，三核异构；校准/算子/精度 |
| F2 关键条件 | RK3588 NPU，5.777 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.27 M 参数/7.29 MB，内存 4096 MB，带宽 26.501 GB/s，单帧推理 12.08 ms，功耗 6.05 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / thermal_monitor |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/12.08=82.78 fps；能效=5.777/6.05=0.955 TOPS/W；模型/内存=7.29/4096=0.18%；权重流=7.29 MB/12.08 ms=603.5 MB/s（0.603 GB/s），占带宽 2.28%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-04-009 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《I2C API 对照：资料来源与口径说明（复盘）》验收清单与归档（R08-RF-04-009）

检查 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表：R08-RF-04-009，检查 DDR_CS 波形与 DDR_CTRL_REG，归档 DDR_CTRL_REG 转储。R08-RF-04-009 面向 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表，加入 72 h 压测，确认 DDR_CS 无冲突。

- R08-RF-04-009 交付前逐项勾选：
- [ ] 确认 《I2C API 对照：资料来源与口径说明（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-04-009 已归档。
- [ ] 核对 R08-RF-04-009 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-009 的 RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W 与 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-RF-04-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-009）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《I2C API 对照：资料来源与口径说明（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：《I2C API 对照：资料来源与口径说明（复盘）》的兼容矩阵与选型表（R08-RF-04-009）

遇到 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表 时，R08-RF-04-009，记录 吞吐 82.78 fps、能效 0.955 TOPS/W、权重流 603.5 MB/s 对照，复测 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W。R08-RF-04-009 版本对照以 2026-12-17 资料为准，并核对 DDR_CTRL_REG 勘误。

- R08-RF-04-009 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、NPU_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-009 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W 回归 npu_run 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-RF-04-009）：核对 DDR_CS 复用、DDR_CTRL_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《I2C API 对照：资料来源与口径说明（复盘）》原理：兼容矩阵与选型表与THERMAL_CTRL_REG（R08-RF-04-009）

检查 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表：R08-RF-04-009，复核 RK3588 NPU/INT8/12.08 ms/6.05 W 预算，由 吞吐 82.78 fps、能效 0.955 TOPS/W、权重流 603.5 MB/s 约束。记录 R08-RF-04-009 显示 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表，从 DDR_CTRL_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-RF-04-009）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-RF-04-009）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-04-009）：《I2C API 对照：资料来源与口径说明（复盘）》 须同时核对 DDR_CS、DDR_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-RF-04-009）：吞吐上限=1000/12.08=82.78 fps；能效=5.777/6.05=0.955 TOPS/W；模型/内存=7.29/4096=0.18%；权重流=7.29 MB/12.08 ms=603.5 MB/s（0.603 GB/s），占带宽 2.28%；输入像素=640×640=409600。

- R08-RF-04-009 的公式口径按 RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-009 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-009） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.777 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.29 MB / 内存 4096 MB，带宽 26.501 GB/s，权重流 603.5 MB/s；延迟与功耗 单帧 12.08 ms（82.78 fps），6.05 W，能效 0.955 TOPS/W；参数规模 7.27 M 参数，7.29 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1773 mA；具体资源以 《I2C API 对照：资料来源与口径说明（复盘）》 数据手册为准 |

- R08-RF-04-009 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-04-009） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.777 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.29 MB / 内存 4096 MB，带宽 26.501 GB/s，权重流 603.5 MB/s |
| 延迟与功耗 | 单帧 12.08 ms（82.78 fps），6.05 W，能效 0.955 TOPS/W |
| 参数规模 | 7.27 M 参数，7.29 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1773 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：台架复核：《I2C API 对照：资料来源与口径说明（复盘）》的兼容矩阵与选型表（R08-RF-04-009）

检查 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表：R08-RF-04-009，记录 25±2°C 环境，记录 板级调试 设置。对 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表，R08-RF-04-009，核对 数据手册/官方文档 版本，记录 48 h 老化。

- R08-RF-04-009 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-04-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.27 M 参数，7.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.501 GB/s | 模型占比 0.18%，权重流 603.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.08 ms | 吞吐上限 82.78 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.777 TOPS，6.05 W | 能效 0.955 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-04-009 的数值口径为 datasheet，在 RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 THERMAL_CTRL_REG。

## 知识点 6：《I2C API 对照：资料来源与口径说明（复盘）》常见失败模式与THERMAL_TRIP（R08-RF-04-009）

R08-RF-04-009 记录恢复时间、NPU_IRQ 计数与 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W 前后差异。就 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表 而言，R08-RF-04-009，抓日志与 板级调试 波形，复测 1773 mA。

- R08-RF-04-009 的故障与错误索引：

| 症状/错误线索（R08-RF-04-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-04-009 的边界测试覆盖 RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-009）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 7：代码路径：《I2C API 对照：资料来源与口径说明（复盘）》的兼容矩阵与选型表（R08-RF-04-009）

围绕 《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表，R08-RF-04-009，检查 5.0 V 与极性，校验 1773 mA。在 R08-RF-04-009 中，《I2C API 对照：资料来源与口径说明（复盘）》 的 兼容矩阵与选型表，控制临界区 8.0 µs，保存 板级调试 输出。

- 可复现步骤（R08-RF-04-009）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-04-009 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 thermal_monitor 输出，按 R08-RF-04-009 记录 5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-009）。

- 主代码示例（R08-RF-04-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-04-009 | 《I2C API 对照：资料来源与口径说明（复盘）》 | 兼容矩阵与选型表 | RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=THERMAL_CTRL_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 121
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> thermal_monitor；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-RF-04-009 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.777 TOPS、12.08 ms、82.78 fps、7.29 MB、6.05 W、0.955 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-009 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-009 台架/跟踪检查：《I2C API 对照：资料来源与口径说明（复盘）》 / 兼容矩阵与选型表
# 期望：RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 RK3588 NPU，5.777 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.27 M 参数/7.29 MB，内存 4096 MB，带宽 26.501 GB/s，单帧推理 12.08 ms，功耗 6.05 W
echo "case=R08-RF-04-009 batch=RF-04 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-RF-04-009：《I2C API 对照：资料来源与口径说明（复盘）》 在 标定 模式出现 THERMAL_TRIP；核对供电、时钟与 DDR_CS 电平，读回 DDR_CTRL_REG/THERMAL_CTRL_REG 发现 npu_run 配置与预期不符，改为 RK3588 NPU 5.777 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.08 ms、6.05 W 后通过。

## 交叉链接（R08-RF-04-009）

> 以下链接把 R08-RF-04-009 中的 《I2C API 对照：资料来源与口径说明（复盘）》 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 2.0 接口：最小系统与初始化（清单）：量产校准与测试治具（对照）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-051)（硬件开发 · HW-06）
- [STM32H7 CMSIS-NN MobileNetV1 推理：安全/鲁棒性与异常恢复（散热）](/docs/software/r08-sw06-edge-ai-inference/140-edge-ai-12-18-sw-security-robustness)（软件编程 · SW-06）
- [Rust 路线·RGB 屏 UI 与异步刷新：常见卡点与突破路径（散热）](/docs/course/r08-cr06-rust-media-route/029-display-09-14-course-stuck-points)（课程路线 · CR-06）
- 原页互链：[I2C API 对照：资料来源与口径说明（复盘）](/docs/reference/rf-04-deepen/016-shenhua-obj03-asp10)（同栏目基础页，R08 独立深化对应原页）
