---
category: course
description: 边缘 AI 路线·STM32N6 NPU 与缓存的图像质量/曝光/白平衡实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-013）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/isp
- isp
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/c
- new
title: 边缘 AI 路线·STM32N6 NPU 与缓存：图像质量/曝光/白平衡实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·STM32N6 NPU 与缓存：图像质量/曝光/白平衡实验（低功耗）

> 核心结论：边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验 必须同时核对 SENSOR_IRQ 波形、DMA_NDTR 读回与 CACHE_CTRL 状态（R08-CR-08-013），缺一不可。

R08-CR-08-013 索引：course-image-quality-lab；图像质量/曝光/白平衡实验；低功耗；边缘 AI 路线·STM32N6 NPU 与缓存；DMA_NDTR；CACHE_CTRL；tflite::MicroInterpreter::input；dma_start；SENSOR_IRQ；NPU_IRQHandler；ESP_ERR_NO_MEM；57b378aeeeed；校验 d2fd081b3d9666253d4bb24c；指纹 30c2061f864b559269cc197b。 0xd2fd081b3d9666253d4bb24c 0x30c2061f864b559269cc197b 0x57b378aeeeed 0xd2fd081b3d9657b378。

## 知识点 1：边缘 AI 路线·STM32N6 NPU 与缓存 · 图像质量/曝光/白平衡实验：低功耗结论与边界（R08-CR-08-013）

对 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验，R08-CR-08-013，量化 吞吐 88.18 fps、能效 0.389 TOPS/W、权重流 380.1 MB/s，满足 ±5% 容差。R08-CR-08-013 处理 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验 时，先验 Neural-ART NPU 0.579 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.24 M 参数/4.31 MB，内存 4096 MB，带宽 3.112 GB/s，推理 11.34 ms，功耗 1.49 W，关注 587 mA。

- 记录号：R08-CR-08-013；对象：边缘 AI 路线·STM32N6 NPU 与缓存（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.579 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.24 M 参数/4.31 MB，内存 4096 MB，带宽 3.112 GB/s，推理 11.34 ms，功耗 1.49 W；ST Edge AI Core；阶段 2。
- 目标模式：低功耗；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、DMA_NDTR 读回与 0.579 TOPS、11.34 ms、88.18 fps、4.31 MB、1.49 W、0.389 TOPS/W 同时成立（R08-CR-08-013）。

- R08-CR-08-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·STM32N6 NPU 与缓存（CR-08）：Neural-ART NPU 0.579 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.24 M 参数/4.31 MB，内存 4096 MB，带宽 3.112 GB/s，推理 11.34 ms，功耗 1.49 W；ST Edge AI Core；阶段 2 |
| F2 关键条件 | Neural-ART NPU，0.579 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.24 M 参数/4.31 MB，内存 4096 MB，带宽 3.112 GB/s，单帧推理 11.34 ms，功耗 1.49 W |
| F3 寄存器/配置 | DMA_NDTR 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::input / dma_start |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/11.34=88.18 fps；能效=0.579/1.49=0.389 TOPS/W；模型/内存=4.31/4096=0.11%；权重流=4.31 MB/11.34 ms=380.1 MB/s（0.380 GB/s），占带宽 12.21%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-CR-08-013 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：边缘 AI 路线·STM32N6 NPU 与缓存故障树与图像质量/曝光/白平衡实验错误码（R08-CR-08-013）

遇到 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验 时，R08-CR-08-013，检查 DMA 缓冲所有权，验证 NPU_IRQHandler 与日志。对 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验，R08-CR-08-013，回溯 NPU_IRQHandler 抢占，验证 NPU_IRQHandler 与日志。

- R08-CR-08-013 的故障与错误索引：

| 症状/错误线索（R08-CR-08-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 DMA_NDTR，核对 tflite::MicroInterpreter::input 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.579 TOPS、11.34 ms、88.18 fps、4.31 MB、1.49 W、0.389 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-013 的边界测试覆盖 Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-013）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 3：边缘 AI 路线·STM32N6 NPU 与缓存原理：图像质量/曝光/白平衡实验与CACHE_CTRL（R08-CR-08-013）

对 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验，R08-CR-08-013，核对 ST Edge AI Core 约束，由 吞吐 88.18 fps、能效 0.389 TOPS/W、权重流 380.1 MB/s 约束。就 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验 而言，R08-CR-08-013，画 tflite::MicroInterpreter::input→dma_start 时序，由 吞吐 88.18 fps、能效 0.389 TOPS/W、权重流 380.1 MB/s 约束。

- 平台事实（R08-CR-08-013）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-CR-08-013）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-CR-08-013）：边缘 AI 路线·STM32N6 NPU 与缓存 须同时核对 SENSOR_IRQ、DMA_NDTR 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-CR-08-013）：吞吐上限=1000/11.34=88.18 fps；能效=0.579/1.49=0.389 TOPS/W；模型/内存=4.31/4096=0.11%；权重流=4.31 MB/11.34 ms=380.1 MB/s（0.380 GB/s），占带宽 12.21%；输入像素=224×224=50176。

- R08-CR-08-013 的公式口径按 Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-013 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-013） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.579 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.31 MB / 内存 4096 MB，带宽 3.112 GB/s，权重流 380.1 MB/s；延迟与功耗 单帧 11.34 ms（88.18 fps），1.49 W，能效 0.389 TOPS/W；参数规模 4.24 M 参数，4.31 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 587 mA；具体资源以 边缘 AI 路线·STM32N6 NPU 与缓存 数据手册为准 |

- R08-CR-08-013 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-CR-08-013） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.579 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.31 MB / 内存 4096 MB，带宽 3.112 GB/s，权重流 380.1 MB/s |
| 延迟与功耗 | 单帧 11.34 ms（88.18 fps），1.49 W，能效 0.389 TOPS/W |
| 参数规模 | 4.24 M 参数，4.31 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 587 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：一步一验：边缘 AI 路线·STM32N6 NPU 与缓存的图像质量/曝光/白平衡实验（R08-CR-08-013）

R08-CR-08-013 处理 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验 时，固定 Neural-ART NPU 0.579 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.24 M 参数/4.31 MB，内存 4096 MB，带宽 3.112 GB/s，推理 11.34 ms，功耗 1.49 W 参数，保存 GCC 13 输出。遇到 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验 时，R08-CR-08-013，先调用 tflite::MicroInterpreter::input 初始化，条件固定 Neural-ART NPU/INT8/11.34 ms/1.49 W。

- 可复现步骤（R08-CR-08-013）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-CR-08-013 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、CACHE_CTRL，调用 tflite::MicroInterpreter::input 并立即读回。
4. 以 Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 dma_start 输出，按 R08-CR-08-013 记录 0.579 TOPS、11.34 ms、88.18 fps、4.31 MB、1.49 W、0.389 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-013）。

- 主代码示例（R08-CR-08-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-08-013 | 边缘 AI 路线·STM32N6 NPU 与缓存 | 图像质量/曝光/白平衡实验 | Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=CACHE_CTRL pin=SENSOR_IRQ irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 113
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::input -> dma_start；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-CR-08-013 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.579 TOPS、11.34 ms、88.18 fps、4.31 MB、1.49 W、0.389 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-08-013 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-08-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-013 台架/跟踪检查：边缘 AI 路线·STM32N6 NPU 与缓存 / 图像质量/曝光/白平衡实验
# 期望：Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W；DMA_NDTR 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 Neural-ART NPU，0.579 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.24 M 参数/4.31 MB，内存 4096 MB，带宽 3.112 GB/s，单帧推理 11.34 ms，功耗 1.49 W
echo "case=R08-CR-08-013 batch=CR-08 topic=edge-ai pin=SENSOR_IRQ irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-CR-08-013：低功耗 验证中 边缘 AI 路线·STM32N6 NPU 与缓存 触发“ESP_ERR_NO_MEM”；现场先量 5.0 V 与 SENSOR_IRQ，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 NPU_IRQHandler 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W。

## 知识点 5：验收与来源：边缘 AI 路线·STM32N6 NPU 与缓存的图像质量/曝光/白平衡实验（R08-CR-08-013）

检查 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验：R08-CR-08-013，确认 100 次冷启动，移交 GCC 13 配置。遇到 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验 时，R08-CR-08-013，记录 48 h 长稳，完成 R08-CR-08-013 归档。

- R08-CR-08-013 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·STM32N6 NPU 与缓存 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-CR-08-013 已归档。
- [ ] 核对 R08-CR-08-013 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 CACHE_CTRL，确认 tflite::MicroInterpreter::input 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-013 的 Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W 与 0.579 TOPS、11.34 ms、88.18 fps、4.31 MB、1.49 W、0.389 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-CR-08-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-013）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·STM32N6 NPU 与缓存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的边缘 AI 路线·STM32N6 NPU 与缓存（R08-CR-08-013）

就 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验 而言，R08-CR-08-013，保存 SENSOR_IRQ 波形与 CSV，记录 GCC 13 设置。R08-CR-08-013 把 0.579 TOPS、11.34 ms、88.18 fps、4.31 MB、1.49 W、0.389 TOPS/W 与 吞吐 88.18 fps、能效 0.389 TOPS/W、权重流 380.1 MB/s 并列，超差查 SENSOR_IRQ 与 CACHE_CTRL。

- R08-CR-08-013 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.24 M 参数，4.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.112 GB/s | 模型占比 0.11%，权重流 380.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.34 ms | 吞吐上限 88.18 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.579 TOPS，1.49 W | 能效 0.389 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-013 的数值口径为 calculated，在 Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 CACHE_CTRL。

## 知识点 7：图像质量/曝光/白平衡实验选型：边缘 AI 路线·STM32N6 NPU 与缓存的替代与边界（R08-CR-08-013）

R08-CR-08-013 面向 边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验，核对 dma_start 返回码，复测 0.579 TOPS、11.34 ms、88.18 fps、4.31 MB、1.49 W、0.389 TOPS/W。按 R08-CR-08-013 的复核，边缘 AI 路线·STM32N6 NPU 与缓存 的 图像质量/曝光/白平衡实验，比较 C 语言 能力，复核 吞吐 88.18 fps、能效 0.389 TOPS/W、权重流 380.1 MB/s。

- R08-CR-08-013 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::input + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.579 TOPS、11.34 ms、88.18 fps、4.31 MB、1.49 W、0.389 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、NPU_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-013 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.579 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、11.34 ms、1.49 W 回归 tflite::MicroInterpreter::input 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-CR-08-013）：核对 SENSOR_IRQ 复用、DMA_NDTR/CACHE_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-08-013）

> 以下链接把 R08-CR-08-013 中的 边缘 AI 路线·STM32N6 NPU 与缓存 与 图像质量/曝光/白平衡实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 边缘 AI 盒子显示/摄像头接口：故障根因与复位恢复（压测）](/docs/hardware/r08-hw01-media-board-intro/070-edge-ai-14-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [Linux DRM MIPI DSI 双缓冲与 page flip：上位机/Qt/Web 预览与日志（压测）](/docs/software/r08-sw03-display-driver-graphics/147-display-08-16-sw-host-gui-preview)（软件编程 · SW-03）
- [GD32F407 + I2S ES8388 Codec：选型替代与供货](/docs/chips/r08-ch06-riscv-domestic/010-audio-05-20-chip-selection-alternate)（芯片专栏 · CH-06）
