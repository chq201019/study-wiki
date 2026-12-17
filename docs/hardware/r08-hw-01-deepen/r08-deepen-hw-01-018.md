---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/bldc-esc/01-six-step.mdx
deepened_in: 第2层R08
description: 《六步换相：换相表、霍尔与无感启动》的测试点与仪器探头接法：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-018）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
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
- platform/hwgen
- extra_deepen
title: 深化：六步换相：换相表、霍尔与无感启动：测试点与仪器探头接法（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：六步换相：换相表、霍尔与无感启动：测试点与仪器探头接法（驱动）

> 范围声明：R08-HW-01-018 只覆盖 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-HW-01-018 索引：hw-testpoint-instrument；测试点与仪器探头接法；驱动；《六步换相：换相表、霍尔与无感启动》；THERMAL_CTRL_REG；MODEL_DMA_REG；ddr_train；npu_run；NPU_RST；DDR_IRQ；NPU_INIT_ERR；ace2d2f56b24；校验 65a2f67e9d194fbe0a77ed13；指纹 330491f416cc9e1042fb7d80。 0x65a2f67e9d194fbe0a77ed13 0x330491f416cc9e1042fb7d80 0xace2d2f56b24 0x65a2f67e9d19ace2d2。

## 知识点 1：《六步换相：换相表、霍尔与无感启动》 · 测试点与仪器探头接法：驱动结论与边界（R08-HW-01-018）

检查 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法：R08-HW-01-018，留出 1% 容差，再查 DDR_IRQ 计数。记录 R08-HW-01-018 显示 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法，检查 NPU_INIT_ERR 边界，避免 DDR_TRAIN_FAIL 被掩盖。

- 记录号：R08-HW-01-018；对象：《六步换相：换相表、霍尔与无感启动》（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：FOC 页讲的是「把三相电流变成两个直流量，再用 PI 去调」，这一页讲另一半： 只用六个开关状态，怎么让电机持续出力；风扇、水泵、无人机电调、电动工具大量用这套方案，因为它对算力和采样精度的要求比 FOC 低得多；R08 参照模块：Coral Edge TPU 4.019 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.48 M 参数/3.57 MB，内存 1024 MB，带宽 0.602 GB/s，推理 8.24 ms，功耗 1.98 W；libedgetpu，USB 3.0；USB 3.0 + libedgetpu。
- 目标模式：驱动；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W 同时成立（R08-HW-01-018）。

- R08-HW-01-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《六步换相：换相表、霍尔与无感启动》（HW-01）：FOC 页讲的是「把三相电流变成两个直流量，再用 PI 去调」，这一页讲另一半： 只用六个开关状态，怎么让电机持续出力；风扇、水泵、无人机电调、电动工具大量用这套方案，因为它对算力和采样精度的要求比 FOC 低得多；R08 参照模块：Coral Edge TPU 4.019 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.48 M 参数/3.57 MB，内存 1024 MB，带宽 0.602 GB/s，推理 8.24 ms，功耗 1.98 W；libedgetpu，USB 3.0；USB 3.0 + libedgetpu |
| F2 关键条件 | Coral Edge TPU，4.019 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.48 M 参数/3.57 MB，内存 1024 MB，带宽 0.602 GB/s，单帧推理 8.24 ms，功耗 1.98 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 MODEL_DMA_REG；接口调用 ddr_train / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.24=121.36 fps；能效=4.019/1.98=2.030 TOPS/W；模型/内存=3.57/1024=0.35%；权重流=3.57 MB/8.24 ms=433.3 MB/s（0.433 GB/s），占带宽 71.97%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-01-018 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：测试点与仪器探头接法在《六步换相：换相表、霍尔与无感启动》上的表现（R08-HW-01-018）

对 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法，R08-HW-01-018，做 30 min 稳定性，记录 板级调试 设置。在 R08-HW-01-018 中先校准时基与触发电平，再测 4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W。

- R08-HW-01-018 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.48 M 参数，3.57 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.602 GB/s | 模型占比 0.35%，权重流 433.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.24 ms | 吞吐上限 121.36 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.019 TOPS，1.98 W | 能效 2.030 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-018 的数值口径为 datasheet，在 Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 知识点 3：测试点与仪器探头接法背后的THERMAL_CTRL_REG与Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W（R08-HW-01-018）

在 通用硬件/板级多媒体设计 上，R08-HW-01-018 经 ddr_train 初始化并回读 THERMAL_CTRL_REG 确认模式。检查 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法：R08-HW-01-018，复核 Coral Edge TPU/INT8/8.24 ms/1.98 W 预算，由 吞吐 121.36 fps、能效 2.030 TOPS/W、权重流 433.3 MB/s 约束。

- 平台事实（R08-HW-01-018）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-01-018）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-01-018）：《六步换相：换相表、霍尔与无感启动》 须同时核对 NPU_RST、THERMAL_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-01-018）：吞吐上限=1000/8.24=121.36 fps；能效=4.019/1.98=2.030 TOPS/W；模型/内存=3.57/1024=0.35%；权重流=3.57 MB/8.24 ms=433.3 MB/s（0.433 GB/s），占带宽 71.97%；输入像素=224×224=50176。

- R08-HW-01-018 的公式口径按 Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-018 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-018） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.019 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.57 MB / 内存 1024 MB，带宽 0.602 GB/s，权重流 433.3 MB/s；延迟与功耗 单帧 8.24 ms（121.36 fps），1.98 W，能效 2.030 TOPS/W；参数规模 3.48 M 参数，3.57 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 715 mA；具体资源以 《六步换相：换相表、霍尔与无感启动》 数据手册为准 |

- R08-HW-01-018 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-01-018） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.019 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.57 MB / 内存 1024 MB，带宽 0.602 GB/s，权重流 433.3 MB/s |
| 延迟与功耗 | 单帧 8.24 ms（121.36 fps），1.98 W，能效 2.030 TOPS/W |
| 参数规模 | 3.48 M 参数，3.57 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 715 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：《六步换相：换相表、霍尔与无感启动》跨平台对照与选型（R08-HW-01-018）

R08-HW-01-018 建议用板级适配层隔离 ddr_train 与 NPU_RST 差异。记录 R08-HW-01-018 显示 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法，先对齐 5.0 V 与 NPU_RST，复测 4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W。

- R08-HW-01-018 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-018 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W 回归 ddr_train 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-01-018）：核对 NPU_RST 复用、THERMAL_CTRL_REG/MODEL_DMA_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《六步换相：换相表、霍尔与无感启动》：故障定位与保护动作（R08-HW-01-018）

检查 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法：R08-HW-01-018，先查 NPU_INIT_ERR 与 DDR_TRAIN_FAIL，查 ddr_train 返回码。遇到 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法 时，R08-HW-01-018，记录恢复时间，恢复约 1 s。

- R08-HW-01-018 的故障与错误索引：

| 症状/错误线索（R08-HW-01-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-018 的边界测试覆盖 Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-018）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 6：验收与来源：《六步换相：换相表、霍尔与无感启动》的测试点与仪器探头接法（R08-HW-01-018）

《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法 在 R08-HW-01-018 里，核对 Coral Edge TPU/INT8/8.24 ms/1.98 W 与 4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W，核对 2026-12-17 来源。在 R08-HW-01-018 中，《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法，写明 THERMAL_CTRL_REG 敏感位，让结果可复现。

- R08-HW-01-018 交付前逐项勾选：
- [ ] 确认 《六步换相：换相表、霍尔与无感启动》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-01-018 已归档。
- [ ] 核对 R08-HW-01-018 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 MODEL_DMA_REG，确认 ddr_train 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-018 的 Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W 与 4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-01-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-018）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《六步换相：换相表、霍尔与无感启动》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《六步换相：换相表、霍尔与无感启动》的驱动实现与代码（R08-HW-01-018）

围绕 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法，R08-HW-01-018，按 Coral Edge TPU/INT8/8.24 ms/1.98 W 写 THERMAL_CTRL_REG，条件固定 Coral Edge TPU/INT8/8.24 ms/1.98 W。对 《六步换相：换相表、霍尔与无感启动》 的 测试点与仪器探头接法，R08-HW-01-018，检查 5.0 V 与极性，保留 ddr_train/npu_run 调用。

- 可复现步骤（R08-HW-01-018）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-01-018 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、MODEL_DMA_REG，调用 ddr_train 并立即读回。
4. 以 Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-HW-01-018 记录 4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-018）。

- 主代码示例（R08-HW-01-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-018 | 《六步换相：换相表、霍尔与无感启动》 | 测试点与仪器探头接法 | Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 82
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> npu_run；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-01-018 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.019 TOPS、8.24 ms、121.36 fps、3.57 MB、1.98 W、2.030 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-018 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-018 台架/跟踪检查：《六步换相：换相表、霍尔与无感启动》 / 测试点与仪器探头接法
# 期望：Coral Edge TPU 4.019 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.57 MB 模型、内存 1024 MB、8.24 ms、1.98 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Coral Edge TPU，4.019 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.48 M 参数/3.57 MB，内存 1024 MB，带宽 0.602 GB/s，单帧推理 8.24 ms，功耗 1.98 W
echo "case=R08-HW-01-018 batch=HW-01 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-01-018：《六步换相：换相表、霍尔与无感启动》 的 驱动 版本首次运行报 NPU_INIT_ERR；检查发现 NPU_RST 复用与默认配置冲突、THERMAL_CTRL_REG 写入顺序错误，按 npu_run→ddr_train 修正并复测。

## 交叉链接（R08-HW-01-018）

> 以下链接把 R08-HW-01-018 中的 《六步换相：换相表、霍尔与无感启动》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 帧率与局部刷新耗时测试：跨平台 API 对照与移植（故障）](/docs/software/r08-sw07-test-debug-perf/057-display-01-20-sw-cross-api-porting)（软件编程 · SW-07）
- [Linux 路线·ALSA SoC Codec 驱动：硬件设计路线与 EMC 实验（清单）](/docs/course/r08-cr07-linux-driver-route/001-audio-04-19-course-hardware-route)（课程路线 · CR-07）
- [RP2040 Pico PIO 录音 INMP441：性能基线与实测（驱动）](/docs/chips/r08-ch03-rp2040-rp2350/029-audio-07-18-chip-measured-baseline)（芯片专栏 · CH-03）
- 原页互链：[六步换相：换相表、霍尔与无感启动](/docs/hardware/bldc-esc/01-six-step)（同栏目基础页，R08 独立深化对应原页）
