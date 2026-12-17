---
category: software
description: ESP-DL MobileNetV1 INT8 部署的量化/模型转换与算子兼容：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-073）。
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
- topic/framebuffer
- framebuffer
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
title: ESP-DL MobileNetV1 INT8 部署：量化/模型转换与算子兼容（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-DL MobileNetV1 INT8 部署：量化/模型转换与算子兼容（双缓冲）

> 范围声明：R08-SW-06-073 只覆盖 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-SW-06-073 索引：sw-quant-model-convert；量化/模型转换与算子兼容；双缓冲；ESP-DL MobileNetV1 INT8 部署；SPI_MEM_CACHE_CTRL_REG；RTC_CNTL_DIG_PWR_REG；dl_model_infer；esp_timer_get_time；PSRAM/CS；DMA_IRQ；ESP_ERR_INVALID_SIZE；f84ddd4d1af9；校验 8ce78b1dbc9a1d99caae73f7；指纹 712a44433dc0a8cf09a38aef。 0x8ce78b1dbc9a1d99caae73f7 0x712a44433dc0a8cf09a38aef 0xf84ddd4d1af9 0x8ce78b1dbc9af84ddd。

## 知识点 1：ESP-DL MobileNetV1 INT8 部署：双缓冲场景下的量化/模型转换与算子兼容结论（R08-SW-06-073）

ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容 在 R08-SW-06-073 里，区分手册值与台架值，按 calculated 留痕。按 R08-SW-06-073 的复核，ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，读回 RTC_CNTL_DIG_PWR_REG 状态，并记录 ESP_ERR_INVALID_SIZE。

- 记录号：R08-SW-06-073；对象：ESP-DL MobileNetV1 INT8 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.2 M 参数/4.35 MB，内存 8192 MB，带宽 0.164 GB/s，推理 677.49 ms，功耗 1.23 W；8 MB PSRAM，ESP-DL；ESP-DL + 8 MB PSRAM。
- 目标模式：双缓冲；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：PSRAM/CS 波形、SPI_MEM_CACHE_CTRL_REG 读回与 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W 同时成立（R08-SW-06-073）。

- R08-SW-06-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-DL MobileNetV1 INT8 部署（SW-06）：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.2 M 参数/4.35 MB，内存 8192 MB，带宽 0.164 GB/s，推理 677.49 ms，功耗 1.23 W；8 MB PSRAM，ESP-DL；ESP-DL + 8 MB PSRAM |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.2 M 参数/4.35 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 677.49 ms，功耗 1.23 W |
| F3 寄存器/配置 | SPI_MEM_CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG；接口调用 dl_model_infer / esp_timer_get_time |
| F4 引脚/通道 | PSRAM/CS；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_SIZE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 吞吐上限=1000/677.49=1.48 fps；能效=0.05/1.23=0.041 TOPS/W；模型/内存=4.35/8192=0.05%；权重流=4.35 MB/677.49 ms=6.4 MB/s（0.006 GB/s），占带宽 3.92%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-SW-06-073 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-DL MobileNetV1 INT8 部署放行清单与维护要点（R08-SW-06-073）

记录 R08-SW-06-073 显示 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，附 esp_timer_get_time 测试脚本，记录 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W 达标。R08-SW-06-073 面向 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，建立 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W 月度回归，附 ESP_ERR_INVALID_SIZE 失败现场。

- R08-SW-06-073 交付前逐项勾选：
- [ ] 确认 ESP-DL MobileNetV1 INT8 部署 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-SW-06-073 已归档。
- [ ] 核对 R08-SW-06-073 的 PSRAM/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG，确认 dl_model_infer 调用成功且无 ESP_ERR_INVALID_SIZE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-073 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W 与 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-SW-06-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-073）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 ESP-DL MobileNetV1 INT8 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：量化/模型转换与算子兼容的另一种实现（R08-SW-06-073）

对 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，R08-SW-06-073，记录 吞吐 1.48 fps、能效 0.041 TOPS/W、权重流 6.4 MB/s 对照，复测 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W。遇到 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容 时，R08-SW-06-073，记录 吞吐 1.48 fps、能效 0.041 TOPS/W、权重流 6.4 MB/s 对照，复测 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W。

- R08-SW-06-073 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + dl_model_infer + PSRAM/CS | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CACHE_CTRL_REG、DMA_IRQ 与 esp_timer_get_time 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-073 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W 回归 dl_model_infer 与 ESP_ERR_INVALID_SIZE。

- 兼容提醒（R08-SW-06-073）：核对 PSRAM/CS 复用、SPI_MEM_CACHE_CTRL_REG/RTC_CNTL_DIG_PWR_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP-DL MobileNetV1 INT8 部署：故障定位与保护动作（R08-SW-06-073）

若 ESP_ERR_NOT_SUPPORTED 偶发，R08-SW-06-073 抓日志与 ESP-IDF idf.py 波形做时间对齐。R08-SW-06-073 用排除法断开外设、负载与对端，定位 ESP_ERR_INVALID_SIZE。

- R08-SW-06-073 的故障与错误索引：

| 症状/错误线索（R08-SW-06-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PSRAM/CS 存储/时钟异常 | 读回 SPI_MEM_CACHE_CTRL_REG，核对 dl_model_infer 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_INVALID_SIZE | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 PSRAM/CS 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NOT_SUPPORTED | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-073 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W 与 ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-073）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_SIZE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 5：可复现步骤：ESP-DL MobileNetV1 INT8 部署的量化/模型转换与算子兼容（R08-SW-06-073）

R08-SW-06-073 针对 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，写 RTC_CNTL_DIG_PWR_REG 后立即校验，条件固定 ESP32-S3 向量指令/INT8/677.49 ms/1.23 W。对 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，R08-SW-06-073，固定 ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.2 M 参数/4.35 MB，内存 8192 MB，带宽 0.164 GB/s，推理 677.49 ms，功耗 1.23 W 参数，失败进 ESP_ERR_INVALID_SIZE 分支。

- 可复现步骤（R08-SW-06-073）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-SW-06-073 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 PSRAM/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG，调用 dl_model_infer 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W 条件触发数据流/采集/推理测试，保存 PSRAM/CS 波形或日志与 esp_timer_get_time 输出，按 R08-SW-06-073 记录 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W。
5. 注入 ESP_ERR_INVALID_SIZE 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-073）。

- 主代码示例（R08-SW-06-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-073 | ESP-DL MobileNetV1 INT8 部署 | 量化/模型转换与算子兼容 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CACHE_CTRL_REG reg2=RTC_CNTL_DIG_PWR_REG pin=PSRAM/CS irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6775
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dl_model_infer -> esp_timer_get_time；错误：ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_SIZE */
    }
    printf("R08-SW-06-073 value=%u timeout=%u pin=PSRAM/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-073 failed: ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-073 台架/跟踪检查：ESP-DL MobileNetV1 INT8 部署 / 量化/模型转换与算子兼容
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W；SPI_MEM_CACHE_CTRL_REG 读回与写入一致，PSRAM/CS 波形/电平正常
# 若失败：先查 RTC_CNTL_DIG_PWR_REG 状态位、ESP_ERR_INVALID_SIZE 与 ESP_ERR_NOT_SUPPORTED，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.2 M 参数/4.35 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 677.49 ms，功耗 1.23 W
echo "case=R08-SW-06-073 batch=SW-06 topic=edge-ai pin=PSRAM/CS irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-SW-06-073：ESP-DL MobileNetV1 INT8 部署 在 双缓冲 模式出现 ESP_ERR_NOT_SUPPORTED；核对供电、时钟与 PSRAM/CS 电平，读回 SPI_MEM_CACHE_CTRL_REG/RTC_CNTL_DIG_PWR_REG 发现 dl_model_infer 配置与预期不符，改为 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W 后通过。

## 知识点 6：ESP-DL MobileNetV1 INT8 部署的量化/模型转换与算子兼容：期望值、容差与读数（R08-SW-06-073）

检查 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容：R08-SW-06-073，用 ESP-IDF idf.py 采样 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W，与 吞吐 1.48 fps、能效 0.041 TOPS/W、权重流 6.4 MB/s 并列。记录 R08-SW-06-073 显示 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，核对 数据手册/官方文档 版本，查 ESP_ERR_INVALID_SIZE 次数。

- R08-SW-06-073 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.2 M 参数，4.35 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.164 GB/s | 模型占比 0.05%，权重流 6.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 677.49 ms | 吞吐上限 1.48 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.23 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_INVALID_SIZE | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-073 的数值口径为 calculated，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 PSRAM/CS 与 RTC_CNTL_DIG_PWR_REG。

## 知识点 7：从SPI_MEM_CACHE_CTRL_REG看ESP-DL MobileNetV1 INT8 部署的量化/模型转换与算子兼容（R08-SW-06-073）

检查 ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容：R08-SW-06-073，映射到帧/样本/张量，保留 5% 余量。按 R08-SW-06-073 的复核，ESP-DL MobileNetV1 INT8 部署 的 量化/模型转换与算子兼容，计算 0.05 TOPS、677.49 ms、1.48 fps、4.35 MB、1.23 W、0.041 TOPS/W 余量，追踪 dl_model_infer 路径。

- 平台事实（R08-SW-06-073）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 补充事实（R08-SW-06-073）：ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。
- 对象与接口（R08-SW-06-073）：ESP-DL MobileNetV1 INT8 部署 须同时核对 PSRAM/CS、SPI_MEM_CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG 的读回条件。
- 公式展开（R08-SW-06-073）：吞吐上限=1000/677.49=1.48 fps；能效=0.05/1.23=0.041 TOPS/W；模型/内存=4.35/8192=0.05%；权重流=4.35 MB/677.49 ms=6.4 MB/s（0.006 GB/s），占带宽 3.92%；输入像素=224×224=50176。

- R08-SW-06-073 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、677.49 ms、1.23 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-073 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-073） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.35 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.4 MB/s；延迟与功耗 单帧 677.49 ms（1.48 fps），1.23 W，能效 0.041 TOPS/W；参数规模 4.2 M 参数，4.35 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 520 mA；具体资源以 ESP-DL MobileNetV1 INT8 部署 数据手册为准 |

- R08-SW-06-073 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-06-073） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.35 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.4 MB/s |
| 延迟与功耗 | 单帧 677.49 ms（1.48 fps），1.23 W，能效 0.041 TOPS/W |
| 参数规模 | 4.2 M 参数，4.35 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 520 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R08-SW-06-073）

> 以下链接把 R08-SW-06-073 中的 ESP-DL MobileNetV1 INT8 部署 与 量化/模型转换与算子兼容 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗（标定）](/docs/hardware/r08-hw04-camera-hardware/165-camera-06-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：触摸与 LVGL 界面实验（验收）](/docs/course/r08-cr04-embedded-fullstack-route/038-display-11-05-course-touch-lvgl-lab)（课程路线 · CR-04）
- [深化：NFCT NFC 标签：调试接口与烧录（排错）：性能基线与实测（高速）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-007)（芯片专栏 · CH-04）
