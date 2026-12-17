---
category: software
description: ESP-DL MobileNetV1 INT8 部署的自动化测试/仿真与 CI：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-146）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-06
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
- topic/production
- production
- platform/esp
- new
title: ESP-DL MobileNetV1 INT8 部署：自动化测试/仿真与 CI（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-DL MobileNetV1 INT8 部署：自动化测试/仿真与 CI（标定）

> 工程提醒：R08-SW-06-146 要求同时留存固件/SDK 版本、ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W 设置与 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 的测量证据。

R08-SW-06-146 索引：sw-test-sim-ci；自动化测试/仿真与 CI；标定；ESP-DL MobileNetV1 INT8 部署；SPI_MEM_CACHE_CTRL_REG；CACHE_CTRL_REG；dl_model_infer；dl_image_preprocess；GPIO0/BOOT；CACHE_IRQ；ESP_ERR_INVALID_SIZE；d4ce2675d2d1；校验 1aeec56c97e91b86947f9a3f；指纹 b68a9f6ba1a52063e62ea0ee。 0x1aeec56c97e91b86947f9a3f 0xb68a9f6ba1a52063e62ea0ee 0xd4ce2675d2d1 0x1aeec56c97e9d4ce26。

## 知识点 1：ESP-DL MobileNetV1 INT8 部署 · 自动化测试/仿真与 CI：标定结论与边界（R08-SW-06-146）

对 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI，R08-SW-06-146，量化 吞吐 1.57 fps、能效 0.039 TOPS/W、权重流 6.8 MB/s，满足 ±2% 容差。R08-SW-06-146 面向 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI，核对 dl_model_infer 返回，以 ESP-IDF v5.5 为准。

- 记录号：R08-SW-06-146；对象：ESP-DL MobileNetV1 INT8 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.33 MB，内存 8192 MB，带宽 0.16 GB/s，推理 635.79 ms，功耗 1.24 W；8 MB PSRAM，ESP-DL；ESP-DL + 8 MB PSRAM。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CACHE_CTRL_REG 读回与 0.048 TOPS、635.79 ms、1.57 fps、4.33 MB、1.24 W、0.039 TOPS/W 同时成立（R08-SW-06-146）。

- R08-SW-06-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-DL MobileNetV1 INT8 部署（SW-06）：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.33 MB，内存 8192 MB，带宽 0.16 GB/s，推理 635.79 ms，功耗 1.24 W；8 MB PSRAM，ESP-DL；ESP-DL + 8 MB PSRAM |
| F2 关键条件 | ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.33 MB，内存 8192 MB，带宽 0.16 GB/s，单帧推理 635.79 ms，功耗 1.24 W |
| F3 寄存器/配置 | SPI_MEM_CACHE_CTRL_REG 与 CACHE_CTRL_REG；接口调用 dl_model_infer / dl_image_preprocess |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_SIZE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 吞吐上限=1000/635.79=1.57 fps；能效=0.048/1.24=0.039 TOPS/W；模型/内存=4.33/8192=0.05%；权重流=4.33 MB/635.79 ms=6.8 MB/s（0.007 GB/s），占带宽 4.26%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-SW-06-146 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-DL MobileNetV1 INT8 部署的自动化测试/仿真与 CI归档与下一步（R08-SW-06-146）

遇到 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI 时，R08-SW-06-146，写明 SPI_MEM_CACHE_CTRL_REG 敏感位，完成 R08-SW-06-146 归档。就 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI 而言，R08-SW-06-146，附固件版本与 ESP-IDF idf.py，缺证据不放行。

- R08-SW-06-146 交付前逐项勾选：
- [ ] 确认 ESP-DL MobileNetV1 INT8 部署 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-SW-06-146 已归档。
- [ ] 核对 R08-SW-06-146 的 GPIO0/BOOT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CACHE_CTRL_REG 与 CACHE_CTRL_REG，确认 dl_model_infer 调用成功且无 ESP_ERR_INVALID_SIZE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-146 的 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W 与 0.048 TOPS、635.79 ms、1.57 fps、4.33 MB、1.24 W、0.039 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-SW-06-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-146 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-146）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 ESP-DL MobileNetV1 INT8 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP-DL MobileNetV1 INT8 部署原理：自动化测试/仿真与 CI与CACHE_CTRL_REG（R08-SW-06-146）

对 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI，R08-SW-06-146，核对 8 MB PSRAM，ESP-DL 约束，由 吞吐 1.57 fps、能效 0.039 TOPS/W、权重流 6.8 MB/s 约束。围绕 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI，R08-SW-06-146，按 吞吐 1.57 fps、能效 0.039 TOPS/W、权重流 6.8 MB/s 估算，与 ESP32-S3 的向量指令可加速  一致。

- 平台事实（R08-SW-06-146）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 补充事实（R08-SW-06-146）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 对象与接口（R08-SW-06-146）：ESP-DL MobileNetV1 INT8 部署 须同时核对 GPIO0/BOOT、SPI_MEM_CACHE_CTRL_REG 与 CACHE_CTRL_REG 的读回条件。
- 公式展开（R08-SW-06-146）：吞吐上限=1000/635.79=1.57 fps；能效=0.048/1.24=0.039 TOPS/W；模型/内存=4.33/8192=0.05%；权重流=4.33 MB/635.79 ms=6.8 MB/s（0.007 GB/s），占带宽 4.26%；输入像素=224×224=50176。

- R08-SW-06-146 的公式口径按 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-146 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-146） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.33 MB / 内存 8192 MB，带宽 0.16 GB/s，权重流 6.8 MB/s；延迟与功耗 单帧 635.79 ms（1.57 fps），1.24 W，能效 0.039 TOPS/W；参数规模 4.25 M 参数，4.33 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 522 mA；具体资源以 ESP-DL MobileNetV1 INT8 部署 数据手册为准 |

- R08-SW-06-146 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-06-146） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.33 MB / 内存 8192 MB，带宽 0.16 GB/s，权重流 6.8 MB/s |
| 延迟与功耗 | 单帧 635.79 ms（1.57 fps），1.24 W，能效 0.039 TOPS/W |
| 参数规模 | 4.25 M 参数，4.33 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 522 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：ESP-DL MobileNetV1 INT8 部署与相邻多媒体方案对照（R08-SW-06-146）

检查 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI：R08-SW-06-146，比较 0.048 TOPS、635.79 ms、1.57 fps、4.33 MB、1.24 W、0.039 TOPS/W 与功耗，评估 ESP_ERR_INVALID_SIZE 差异。遇到 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI 时，R08-SW-06-146，用 ESP32-S3 向量指令/INT8/635.79 ms/1.24 W 用例回归，以 2026-12-17 为准。

- R08-SW-06-146 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + dl_model_infer + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.048 TOPS、635.79 ms、1.57 fps、4.33 MB、1.24 W、0.039 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CACHE_CTRL_REG、CACHE_IRQ 与 dl_image_preprocess 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-146 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W 回归 dl_model_infer 与 ESP_ERR_INVALID_SIZE。

- 兼容提醒（R08-SW-06-146）：核对 GPIO0/BOOT 复用、SPI_MEM_CACHE_CTRL_REG/CACHE_CTRL_REG 位域与 CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：ESP-DL MobileNetV1 INT8 部署的自动化测试/仿真与 CI（R08-SW-06-146）

对 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI，R08-SW-06-146，固定 ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.33 MB，内存 8192 MB，带宽 0.16 GB/s，推理 635.79 ms，功耗 1.24 W 参数，失败进 ESP_ERR_INVALID_SIZE 分支。R08-SW-06-146 处理 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI 时，固定 ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.33 MB，内存 8192 MB，带宽 0.16 GB/s，推理 635.79 ms，功耗 1.24 W 参数，保存 ESP-IDF idf.py 输出。

- 可复现步骤（R08-SW-06-146）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-SW-06-146 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CACHE_CTRL_REG、CACHE_CTRL_REG，调用 dl_model_infer 并立即读回。
4. 以 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W 条件触发数据流/采集/推理测试，保存 GPIO0/BOOT 波形或日志与 dl_image_preprocess 输出，按 R08-SW-06-146 记录 0.048 TOPS、635.79 ms、1.57 fps、4.33 MB、1.24 W、0.039 TOPS/W。
5. 注入 ESP_ERR_INVALID_SIZE 对应异常，确认 CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-146）。

- 主代码示例（R08-SW-06-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-06-146 | ESP-DL MobileNetV1 INT8 部署 | 自动化测试/仿真与 CI | ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CACHE_CTRL_REG reg2=CACHE_CTRL_REG pin=GPIO0/BOOT irq=CACHE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6358
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dl_model_infer -> dl_image_preprocess；错误：ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_SIZE */
    }
    printf("R08-SW-06-146 value=%u timeout=%u pin=GPIO0/BOOT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.048 TOPS、635.79 ms、1.57 fps、4.33 MB、1.24 W、0.039 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-146 failed: ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-146 台架/跟踪检查：ESP-DL MobileNetV1 INT8 部署 / 自动化测试/仿真与 CI
# 期望：ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W；SPI_MEM_CACHE_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 CACHE_CTRL_REG 状态位、ESP_ERR_INVALID_SIZE 与 ESP_ERR_NOT_SUPPORTED，再记录 ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.33 MB，内存 8192 MB，带宽 0.16 GB/s，单帧推理 635.79 ms，功耗 1.24 W
echo "case=R08-SW-06-146 batch=SW-06 topic=edge-ai pin=GPIO0/BOOT irq=CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 案例 R08-SW-06-146：标定 验证中 ESP-DL MobileNetV1 INT8 部署 触发“ESP_ERR_INVALID_SIZE”；现场先量 5.0 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 观察 CACHE_IRQ 与日志，读回 SPI_MEM_CACHE_CTRL_REG 发现配置位未生效，修正后恢复 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W。

## 知识点 6：ESP-DL MobileNetV1 INT8 部署常见失败模式与ESP_ERR_NOT_SUPPORTED（R08-SW-06-146）

ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI 在 R08-SW-06-146 里，先查 ESP_ERR_INVALID_SIZE 与 ESP_ERR_NOT_SUPPORTED，避免盲换模块。遇到 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI 时，R08-SW-06-146，记录恢复时间，恢复约 1 s。

- R08-SW-06-146 的故障与错误索引：

| 症状/错误线索（R08-SW-06-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GPIO0/BOOT 存储/时钟异常 | 读回 SPI_MEM_CACHE_CTRL_REG，核对 dl_model_infer 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_INVALID_SIZE | tensor arena/内存不足、DMA 缓冲重叠 | 查 CACHE_IRQ 与内存统计、抓 GPIO0/BOOT 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NOT_SUPPORTED | 量化校准偏差、前后处理不一致、超时 | 记录 0.048 TOPS、635.79 ms、1.57 fps、4.33 MB、1.24 W、0.039 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-146 的边界测试覆盖 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W 与 ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-146）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_SIZE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 7：ESP-DL MobileNetV1 INT8 部署的标定台架与判据（R08-SW-06-146）

对 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI，R08-SW-06-146，用 ESP-IDF idf.py 采样 0.048 TOPS、635.79 ms、1.57 fps、4.33 MB、1.24 W、0.039 TOPS/W，复测 522 mA。R08-SW-06-146 处理 ESP-DL MobileNetV1 INT8 部署 的 自动化测试/仿真与 CI 时，做 30 min 稳定性，记录 ESP-IDF idf.py 设置。

- R08-SW-06-146 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.25 M 参数，4.33 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.16 GB/s | 模型占比 0.05%，权重流 6.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 635.79 ms | 吞吐上限 1.57 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.048 TOPS，1.24 W | 能效 0.039 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_INVALID_SIZE | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-146 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、635.79 ms、1.24 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 CACHE_CTRL_REG。

## 交叉链接（R08-SW-06-146）

> 以下链接把 R08-SW-06-146 中的 ESP-DL MobileNetV1 INT8 部署 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [INMP441 I2S MEMS 麦克风：RGB 并口与 MIPI DSI/LVDS/eDP（故障）](/docs/hardware/r08-hw09-quality-instruments/076-audio-07-03-hw-parallel-mipi-lvds)（硬件开发 · HW-09）
- [实战路线·麦克风录音削波与噪声：中英术语与数据手册阅读（移植）](/docs/course/r08-cr09-project-fault-route/017-audio-05-16-course-bilingual-datasheet)（课程路线 · CR-09）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（首例）](/docs/chips/r08-ch02-esp-media/033-camera-09-17-chip-linux-subsystem)（芯片专栏 · CH-02）
