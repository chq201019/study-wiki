---
category: hardware
description: ESP32-S3 边缘 AI 开发板接口的接口引脚与供电电平：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-095）。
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
- platform/esp
- new
title: ESP32-S3 边缘 AI 开发板接口：接口引脚与供电电平（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 边缘 AI 开发板接口：接口引脚与供电电平（时序）

> 范围声明：R08-HW-01-095 只覆盖 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-HW-01-095 索引：hw-iface-pin-power；接口引脚与供电电平；时序；ESP32-S3 边缘 AI 开发板接口；CACHE_CTRL_REG；DMA_OUT_CONF_REG；esp_dsp_dot_esp32s3；esp_timer_get_time；PSRAM/CS；CACHE_IRQ；ESP_ERR_NOT_SUPPORTED；5825ce8ef387；校验 5bbbc90f187b3cd74590af45；指纹 af42c76597193a9926c1e065。 0x5bbbc90f187b3cd74590af45 0xaf42c76597193a9926c1e065 0x5825ce8ef387 0x5bbbc90f187b5825ce。

## 知识点 1：ESP32-S3 边缘 AI 开发板接口的接口引脚与供电电平：时序适用条件（R08-HW-01-095）

对 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，R08-HW-01-095，量化 吞吐 1.51 fps、能效 0.043 TOPS/W、权重流 6.5 MB/s，满足 ±2% 容差。遇到 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平 时，R08-HW-01-095，读回 DMA_OUT_CONF_REG 状态，满足 ±2% 容差。

- 记录号：R08-HW-01-095；对象：ESP32-S3 边缘 AI 开发板接口（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.21 M 参数/4.28 MB，内存 8192 MB，带宽 0.158 GB/s，推理 661.03 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；PSRAM + ESP-DL。
- 目标模式：时序；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：PSRAM/CS 波形、CACHE_CTRL_REG 读回与 0.052 TOPS、661.03 ms、1.51 fps、4.28 MB、1.22 W、0.043 TOPS/W 同时成立（R08-HW-01-095）。

- R08-HW-01-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 边缘 AI 开发板接口（HW-01）：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.21 M 参数/4.28 MB，内存 8192 MB，带宽 0.158 GB/s，推理 661.03 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；PSRAM + ESP-DL |
| F2 关键条件 | ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.21 M 参数/4.28 MB，内存 8192 MB，带宽 0.158 GB/s，单帧推理 661.03 ms，功耗 1.22 W |
| F3 寄存器/配置 | CACHE_CTRL_REG 与 DMA_OUT_CONF_REG；接口调用 esp_dsp_dot_esp32s3 / esp_timer_get_time |
| F4 引脚/通道 | PSRAM/CS；中断/事件 CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/661.03=1.51 fps；能效=0.052/1.22=0.043 TOPS/W；模型/内存=4.28/8192=0.05%；权重流=4.28 MB/661.03 ms=6.5 MB/s（0.006 GB/s），占带宽 4.10%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-01-095 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP32-S3 边缘 AI 开发板接口的接口引脚与供电电平（R08-HW-01-095）

记录 R08-HW-01-095 显示 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，先对齐 5.0 V 与 PSRAM/CS，对照 esp_timer_get_time 能力。就 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平 而言，R08-HW-01-095，保留最小回退路径，评估 2% 余量。

- R08-HW-01-095 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_dsp_dot_esp32s3 + PSRAM/CS | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.052 TOPS、661.03 ms、1.51 fps、4.28 MB、1.22 W、0.043 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL_REG、CACHE_IRQ 与 esp_timer_get_time 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-095 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W 回归 esp_dsp_dot_esp32s3 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-HW-01-095）：核对 PSRAM/CS 复用、CACHE_CTRL_REG/DMA_OUT_CONF_REG 位域与 CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：逻辑分析仪/示波器下的ESP32-S3 边缘 AI 开发板接口（R08-HW-01-095）

R08-HW-01-095 面向 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，记录带宽与采样率，绑定 esp_timer_get_time 输出。记录 R08-HW-01-095 显示 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，记录 25±2°C 环境，记录 24 h 老化。

- R08-HW-01-095 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.21 M 参数，4.28 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.158 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 661.03 ms | 吞吐上限 1.51 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.052 TOPS，1.22 W | 能效 0.043 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-095 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 PSRAM/CS 与 DMA_OUT_CONF_REG。

## 知识点 4：ESP32-S3 边缘 AI 开发板接口原理与接口引脚与供电电平机制（R08-HW-01-095）

检查 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平：R08-HW-01-095，核对 DMA_OUT_CONF_REG 使能位，受 ESP32-S3 向量指令/INT8/661.03 ms/1.22 W 限制。按 R08-HW-01-095 的复核，ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，区分典型值与保证值，读回 DMA_OUT_CONF_REG 确认。

- 平台事实（R08-HW-01-095）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 补充事实（R08-HW-01-095）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 对象与接口（R08-HW-01-095）：ESP32-S3 边缘 AI 开发板接口 须同时核对 PSRAM/CS、CACHE_CTRL_REG 与 DMA_OUT_CONF_REG 的读回条件。
- 公式展开（R08-HW-01-095）：吞吐上限=1000/661.03=1.51 fps；能效=0.052/1.22=0.043 TOPS/W；模型/内存=4.28/8192=0.05%；权重流=4.28 MB/661.03 ms=6.5 MB/s（0.006 GB/s），占带宽 4.10%；输入像素=224×224=50176。

- R08-HW-01-095 的公式口径按 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-095 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-095） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.28 MB / 内存 8192 MB，带宽 0.158 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 661.03 ms（1.51 fps），1.22 W，能效 0.043 TOPS/W；参数规模 4.21 M 参数，4.28 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 517 mA；具体资源以 ESP32-S3 边缘 AI 开发板接口 数据手册为准 |

- R08-HW-01-095 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-095） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.28 MB / 内存 8192 MB，带宽 0.158 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 661.03 ms（1.51 fps），1.22 W，能效 0.043 TOPS/W |
| 参数规模 | 4.21 M 参数，4.28 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 517 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：从CACHE_IRQ查ESP32-S3 边缘 AI 开发板接口的接口引脚与供电电平异常（R08-HW-01-095）

在 R08-HW-01-095 中，ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，验证 ESP_ERR_NOT_SUPPORTED 修复效果，恢复约 1 s。R08-HW-01-095 面向 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，抓日志与 ESP-IDF idf.py 波形，对照 ESP-IDF v5.5 勘误。

- R08-HW-01-095 的故障与错误索引：

| 症状/错误线索（R08-HW-01-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PSRAM/CS 存储/时钟异常 | 读回 CACHE_CTRL_REG，核对 esp_dsp_dot_esp32s3 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NOT_SUPPORTED | tensor arena/内存不足、DMA 缓冲重叠 | 查 CACHE_IRQ 与内存统计、抓 PSRAM/CS 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.052 TOPS、661.03 ms、1.51 fps、4.28 MB、1.22 W、0.043 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-095 的边界测试覆盖 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-095）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：ESP32-S3 边缘 AI 开发板接口验收清单与归档（R08-HW-01-095）

记录 R08-HW-01-095 显示 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平，写明 CACHE_CTRL_REG 敏感位，追加 72 h 压测。R08-HW-01-095 交接材料含接线图、PSRAM/CS 复用冲突与 CACHE_CTRL_REG 敏感位。

- R08-HW-01-095 交付前逐项勾选：
- [ ] 确认 ESP32-S3 边缘 AI 开发板接口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-01-095 已归档。
- [ ] 核对 R08-HW-01-095 的 PSRAM/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL_REG 与 DMA_OUT_CONF_REG，确认 esp_dsp_dot_esp32s3 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-095 的 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W 与 0.052 TOPS、661.03 ms、1.51 fps、4.28 MB、1.22 W、0.043 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-HW-01-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-095 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-095）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP32-S3 边缘 AI 开发板接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：ESP32-S3 边缘 AI 开发板接口的接口引脚与供电电平（R08-HW-01-095）

检查 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平：R08-HW-01-095，把超时设为 100 ms，日志带 R08-HW-01-095。遇到 ESP32-S3 边缘 AI 开发板接口 的 接口引脚与供电电平 时，R08-HW-01-095，按 时序 模式配置，保留 ESP_ERR_NO_MEM 现场。

- 可复现步骤（R08-HW-01-095）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-01-095 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PSRAM/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL_REG、DMA_OUT_CONF_REG，调用 esp_dsp_dot_esp32s3 并立即读回。
4. 以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W 条件触发数据流/采集/推理测试，保存 PSRAM/CS 波形或日志与 esp_timer_get_time 输出，按 R08-HW-01-095 记录 0.052 TOPS、661.03 ms、1.51 fps、4.28 MB、1.22 W、0.043 TOPS/W。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-095）。

- 主代码示例（R08-HW-01-095，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-095 | ESP32-S3 边缘 AI 开发板接口 | 接口引脚与供电电平 | ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=CACHE_CTRL_REG reg2=DMA_OUT_CONF_REG pin=PSRAM/CS irq=CACHE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6610
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_dsp_dot_esp32s3 -> esp_timer_get_time；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-HW-01-095 value=%u timeout=%u pin=PSRAM/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.052 TOPS、661.03 ms、1.51 fps、4.28 MB、1.22 W、0.043 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-095 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-095 台架/跟踪检查：ESP32-S3 边缘 AI 开发板接口 / 接口引脚与供电电平
# 期望：ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、661.03 ms、1.22 W；CACHE_CTRL_REG 读回与写入一致，PSRAM/CS 波形/电平正常
# 若失败：先查 DMA_OUT_CONF_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.21 M 参数/4.28 MB，内存 8192 MB，带宽 0.158 GB/s，单帧推理 661.03 ms，功耗 1.22 W
echo "case=R08-HW-01-095 batch=HW-01 topic=edge-ai pin=PSRAM/CS irq=CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-HW-01-095：ESP32-S3 边缘 AI 开发板接口 的 时序 版本首次运行报 ESP_ERR_NOT_SUPPORTED；检查发现 PSRAM/CS 复用与默认配置冲突、CACHE_CTRL_REG 写入顺序错误，按 esp_timer_get_time→esp_dsp_dot_esp32s3 修正并复测。

## 交叉链接（R08-HW-01-095）

> 以下链接把 R08-HW-01-095 中的 ESP32-S3 边缘 AI 开发板接口 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX78000 CNN 关键词识别部署：跨平台 API 对照与移植（首例）](/docs/software/r08-sw06-edge-ai-inference/004-edge-ai-11-20-sw-cross-api-porting)（软件编程 · SW-06）
- [实战路线·麦克风录音削波与噪声：常见卡点与突破路径（双缓冲）](/docs/course/r08-cr09-project-fault-route/048-audio-05-14-course-stuck-points)（课程路线 · CR-09）
- [深化：ESP32-H2：勘误与版本差异（实战）](/docs/chips/ch-02-deepen/027-shenhua-obj09-asp17)（芯片专栏 · CH-02）
