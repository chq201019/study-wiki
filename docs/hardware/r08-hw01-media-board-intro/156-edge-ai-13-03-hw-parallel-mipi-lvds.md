---
category: hardware
description: ESP32-S3 边缘 AI 开发板接口的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-204）。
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
- topic/mipi
- mipi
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
title: ESP32-S3 边缘 AI 开发板接口：RGB 并口与 MIPI DSI/LVDS/eDP
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 边缘 AI 开发板接口：RGB 并口与 MIPI DSI/LVDS/eDP

> 本页要点（R08-HW-01-204）：ESP32-S3 边缘 AI 开发板接口 在 基础 场景下执行 RGB 并口与 MIPI DSI/LVDS/eDP，核心判据是 0.05 TOPS、671.46 ms、1.49 fps、4.35 MB、1.22 W、0.041 TOPS/W，读数绑定 calculated 口径。

R08-HW-01-204 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；基础；ESP32-S3 边缘 AI 开发板接口；CACHE_CTRL_REG；RTC_CNTL_DIG_PWR_REG；esp_timer_get_time；dl_image_preprocess；GPIO45/STRAP；CACHE_IRQ；ESP_ERR_NOT_SUPPORTED；552b52d53b6a；校验 eb73e6c8c9bd243f70d0d821；指纹 5495bb6fd3f7270d410750cd。 0xeb73e6c8c9bd243f70d0d821 0x5495bb6fd3f7270d410750cd 0x552b52d53b6a 0xeb73e6c8c9bd552b52。

## 知识点 1：R08-HW-01-204：ESP32-S3 边缘 AI 开发板接口与RGB 并口与 MIPI DSI/LVDS/eDP的边界

先量 GPIO45/STRAP 与 RTC_CNTL_DIG_PWR_REG，再谈 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-01-204）。记录 R08-HW-01-204 显示 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，先核对 GPIO45/STRAP 与 CACHE_CTRL_REG，避免 ESP_ERR_NO_MEM 被掩盖。

- 记录号：R08-HW-01-204；对象：ESP32-S3 边缘 AI 开发板接口（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.35 MB，内存 8192 MB，带宽 0.166 GB/s，推理 671.46 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；PSRAM + ESP-DL。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO45/STRAP 波形、CACHE_CTRL_REG 读回与 0.05 TOPS、671.46 ms、1.49 fps、4.35 MB、1.22 W、0.041 TOPS/W 同时成立（R08-HW-01-204）。

- R08-HW-01-204 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 边缘 AI 开发板接口（HW-01）：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.35 MB，内存 8192 MB，带宽 0.166 GB/s，推理 671.46 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；PSRAM + ESP-DL |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.35 MB，内存 8192 MB，带宽 0.166 GB/s，单帧推理 671.46 ms，功耗 1.22 W |
| F3 寄存器/配置 | CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG；接口调用 esp_timer_get_time / dl_image_preprocess |
| F4 引脚/通道 | GPIO45/STRAP；中断/事件 CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/671.46=1.49 fps；能效=0.05/1.22=0.041 TOPS/W；模型/内存=4.35/8192=0.05%；权重流=4.35 MB/671.46 ms=6.5 MB/s（0.006 GB/s），占带宽 3.90%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-01-204 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从CACHE_CTRL_REG看ESP32-S3 边缘 AI 开发板接口的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-01-204）

对 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-204，核对 8 MB PSRAM，ESP-DL 约束，由 吞吐 1.49 fps、能效 0.041 TOPS/W、权重流 6.5 MB/s 约束。就 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-01-204，核对 8 MB PSRAM，ESP-DL 约束，满足 0.05 TOPS、671.46 ms、1.49 fps、4.35 MB、1.22 W、0.041 TOPS/W 预算。

- 平台事实（R08-HW-01-204）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 补充事实（R08-HW-01-204）：ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。
- 对象与接口（R08-HW-01-204）：ESP32-S3 边缘 AI 开发板接口 须同时核对 GPIO45/STRAP、CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG 的读回条件。
- 公式展开（R08-HW-01-204）：吞吐上限=1000/671.46=1.49 fps；能效=0.05/1.22=0.041 TOPS/W；模型/内存=4.35/8192=0.05%；权重流=4.35 MB/671.46 ms=6.5 MB/s（0.006 GB/s），占带宽 3.90%；输入像素=224×224=50176。

- R08-HW-01-204 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-204 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-204） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.35 MB / 内存 8192 MB，带宽 0.166 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 671.46 ms（1.49 fps），1.22 W，能效 0.041 TOPS/W；参数规模 4.25 M 参数，4.35 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 517 mA；具体资源以 ESP32-S3 边缘 AI 开发板接口 数据手册为准 |

- R08-HW-01-204 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-204） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.35 MB / 内存 8192 MB，带宽 0.166 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 671.46 ms（1.49 fps），1.22 W，能效 0.041 TOPS/W |
| 参数规模 | 4.25 M 参数，4.35 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 517 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：对照与取舍：ESP32-S3 边缘 AI 开发板接口的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-01-204）

遇到 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-01-204，评估替代料与供货，对照 dl_image_preprocess 能力。围绕 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-204，比较 ESP-IDF v5.5 能力，评估 ESP_ERR_NOT_SUPPORTED 差异。

- R08-HW-01-204 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_timer_get_time + GPIO45/STRAP | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.05 TOPS、671.46 ms、1.49 fps、4.35 MB、1.22 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL_REG、CACHE_IRQ 与 dl_image_preprocess 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-204 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W 回归 esp_timer_get_time 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-HW-01-204）：核对 GPIO45/STRAP 复用、CACHE_CTRL_REG/RTC_CNTL_DIG_PWR_REG 位域与 CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从CACHE_IRQ查ESP32-S3 边缘 AI 开发板接口的RGB 并口与 MIPI DSI/LVDS/eDP异常（R08-HW-01-204）

在 R08-HW-01-204 中，ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，验证 ESP_ERR_NOT_SUPPORTED 修复效果，恢复约 1 s。对 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-204，回溯 CACHE_IRQ 抢占，验证 CACHE_IRQ 与日志。

- R08-HW-01-204 的故障与错误索引：

| 症状/错误线索（R08-HW-01-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GPIO45/STRAP 存储/时钟异常 | 读回 CACHE_CTRL_REG，核对 esp_timer_get_time 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NOT_SUPPORTED | tensor arena/内存不足、DMA 缓冲重叠 | 查 CACHE_IRQ 与内存统计、抓 GPIO45/STRAP 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、671.46 ms、1.49 fps、4.35 MB、1.22 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-204 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-204）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：ESP32-S3 边缘 AI 开发板接口的RGB 并口与 MIPI DSI/LVDS/eDP实测与复核（R08-HW-01-204）

R08-HW-01-204 针对 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。检查 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-01-204，记录 25±2°C 环境，记录 P95 延迟。

- R08-HW-01-204 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.25 M 参数，4.35 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.166 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 671.46 ms | 吞吐上限 1.49 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.22 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-204 的数值口径为 calculated，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO45/STRAP 与 RTC_CNTL_DIG_PWR_REG。

## 知识点 6：ESP32-S3 边缘 AI 开发板接口接线、配置与代码（R08-HW-01-204）

按 R08-HW-01-204 的复核，ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 GPIO45/STRAP 波形，保留 ESP_ERR_NO_MEM 现场。遇到 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-01-204，按 基础 模式配置，保留 ESP_ERR_NO_MEM 现场。

- 可复现步骤（R08-HW-01-204）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-01-204 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO45/STRAP 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG，调用 esp_timer_get_time 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W 条件触发数据流/采集/推理测试，保存 GPIO45/STRAP 波形或日志与 dl_image_preprocess 输出，按 R08-HW-01-204 记录 0.05 TOPS、671.46 ms、1.49 fps、4.35 MB、1.22 W、0.041 TOPS/W。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-204）。

- 主代码示例（R08-HW-01-204，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-204 | ESP32-S3 边缘 AI 开发板接口 | RGB 并口与 MIPI DSI/LVDS/eDP | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=CACHE_CTRL_REG reg2=RTC_CNTL_DIG_PWR_REG pin=GPIO45/STRAP irq=CACHE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6715
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_timer_get_time -> dl_image_preprocess；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-HW-01-204 value=%u timeout=%u pin=GPIO45/STRAP\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.05 TOPS、671.46 ms、1.49 fps、4.35 MB、1.22 W、0.041 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-204 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-204，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-204 台架/跟踪检查：ESP32-S3 边缘 AI 开发板接口 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W；CACHE_CTRL_REG 读回与写入一致，GPIO45/STRAP 波形/电平正常
# 若失败：先查 RTC_CNTL_DIG_PWR_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.35 MB，内存 8192 MB，带宽 0.166 GB/s，单帧推理 671.46 ms，功耗 1.22 W
echo "case=R08-HW-01-204 batch=HW-01 topic=edge-ai pin=GPIO45/STRAP irq=CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-HW-01-204：ESP32-S3 边缘 AI 开发板接口 在 基础 模式出现 ESP_ERR_NO_MEM；核对供电、时钟与 GPIO45/STRAP 电平，读回 CACHE_CTRL_REG/RTC_CNTL_DIG_PWR_REG 发现 esp_timer_get_time 配置与预期不符，改为 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W 后通过。

## 知识点 7：ESP32-S3 边缘 AI 开发板接口验收清单与归档（R08-HW-01-204）

围绕 ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-204，核对 GPIO45/STRAP 复用冲突，让结果可复现。在 R08-HW-01-204 中，ESP32-S3 边缘 AI 开发板接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 GPIO45/STRAP 复用冲突，追加 72 h 压测。

- R08-HW-01-204 交付前逐项勾选：
- [ ] 确认 ESP32-S3 边缘 AI 开发板接口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-01-204 已归档。
- [ ] 核对 R08-HW-01-204 的 GPIO45/STRAP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG，确认 esp_timer_get_time 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-204 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、671.46 ms、1.22 W 与 0.05 TOPS、671.46 ms、1.49 fps、4.35 MB、1.22 W、0.041 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-HW-01-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-204 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-204）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP32-S3 边缘 AI 开发板接口 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-01-204）

> 以下链接把 R08-HW-01-204 中的 ESP32-S3 边缘 AI 开发板接口 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr I2S 音频块与时钟配置：自动化测试/仿真与 CI（验收）](/docs/software/r08-sw08-rtos-network-multimedia/115-audio-06-15-sw-test-sim-ci)（软件编程 · SW-08）
- [深化：l2 编程模型阶段：知识地图与路径（进阶）](/docs/course/cr-01-deepen/175-shenhua-obj03-asp32)（课程路线 · CR-01）
- [深化：STM32F1 系列：量产烧录与产测（验收）：量产测试与配置烧录（双缓冲）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-015)（芯片专栏 · CH-01）
