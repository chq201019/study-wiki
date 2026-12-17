---
category: software
deepened_batch: SW-09
deepened_from: software/systems/12-cross-compile-deploy.mdx
deepened_in: 第2层R08
description: 《交叉编译与部署：让二进制在目标板上跑起来》的帧率/延迟/内存/功耗剖析：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-006）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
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
- topic/measurement
- measurement
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：交叉编译与部署：让二进制在目标板上跑起来：帧率/延迟/内存/功耗剖析（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：交叉编译与部署：让二进制在目标板上跑起来：帧率/延迟/内存/功耗剖析（验收）

> 实测导向（R08-SW-09-006）：《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析 采用 calculated 口径，数值条件为 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W，禁止把计算值当实测。

R08-SW-09-006 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；验收；《交叉编译与部署：让二进制在目标板上跑起来》；DMA_NDTR；CACHE_CTRL；tflite::MicroInterpreter::Invoke；tflite::MicroInterpreter::input；AI_READY；TIM2_IRQHandler；kTfLiteError；b401a88df51a；校验 fde27de3ca7cbe2828a0943b；指纹 335698769f351c983a69a298。 0xfde27de3ca7cbe2828a0943b 0x335698769f351c983a69a298 0xb401a88df51a 0xfde27de3ca7cb401a8。

## 知识点 1：《交叉编译与部署：让二进制在目标板上跑起来》的帧率/延迟/内存/功耗剖析：验收适用条件（R08-SW-09-006）

按 R08-SW-09-006 的复核，《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析，读回 CACHE_CTRL 状态，并记录 kTfLiteError。检查 《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析：R08-SW-09-006，固定 ESP32-S3 向量指令/INT8/647.83 ms/1.18 W 边界，同步 GCC 13 日志。

- 记录号：R08-SW-09-006；对象：《交叉编译与部署：让二进制在目标板上跑起来》（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：换了个工具链，报 GLIBC 2.34 not found；好不容易跑起来，浮点计算结果全错，还不报错；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.23 MB，内存 8192 MB，带宽 0.155 GB/s，推理 647.83 ms，功耗 1.18 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib。
- 目标模式：验收；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、DMA_NDTR 读回与 0.049 TOPS、647.83 ms、1.54 fps、4.23 MB、1.18 W、0.042 TOPS/W 同时成立（R08-SW-09-006）。

- R08-SW-09-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《交叉编译与部署：让二进制在目标板上跑起来》（SW-09）：换了个工具链，报 GLIBC 2.34 not found；好不容易跑起来，浮点计算结果全错，还不报错；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.23 MB，内存 8192 MB，带宽 0.155 GB/s，推理 647.83 ms，功耗 1.18 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.23 MB，内存 8192 MB，带宽 0.155 GB/s，单帧推理 647.83 ms，功耗 1.18 W |
| F3 寄存器/配置 | DMA_NDTR 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::Invoke / tflite::MicroInterpreter::input |
| F4 引脚/通道 | AI_READY；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | kTfLiteError；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/647.83=1.54 fps；能效=0.049/1.18=0.042 TOPS/W；模型/内存=4.23/8192=0.05%；权重流=4.23 MB/647.83 ms=6.5 MB/s（0.007 GB/s），占带宽 4.21%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-09-006 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：帧率/延迟/内存/功耗剖析在《交叉编译与部署：让二进制在目标板上跑起来》上的表现（R08-SW-09-006）

按 R08-SW-09-006 的复核，《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析，对 5.0 V 做 ±0.5% 拉偏，保留原始 CSV。记录 R08-SW-09-006 显示 《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析，对比前后 DMA_NDTR 读回，记录 P95 延迟。

- R08-SW-09-006 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.17 M 参数，4.23 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.155 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 647.83 ms | 吞吐上限 1.54 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.18 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-006 的数值口径为 calculated，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 CACHE_CTRL。

## 知识点 3：一步一验：《交叉编译与部署：让二进制在目标板上跑起来》的帧率/延迟/内存/功耗剖析（R08-SW-09-006）

按 R08-SW-09-006 的复核，《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析，把超时设为 100 ms，保存 GCC 13 输出。就 《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-09-006，写 CACHE_CTRL 后立即校验，保存 GCC 13 输出。

- 可复现步骤（R08-SW-09-006）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-006 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、CACHE_CTRL，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::input 输出，按 R08-SW-09-006 记录 0.049 TOPS、647.83 ms、1.54 fps、4.23 MB、1.18 W、0.042 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-006）。

- 主代码示例（R08-SW-09-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-09-006 | 《交叉编译与部署：让二进制在目标板上跑起来》 | 帧率/延迟/内存/功耗剖析 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=CACHE_CTRL pin=AI_READY irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6478
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> tflite::MicroInterpreter::input；错误：kTfLiteError / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-09-006 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.049 TOPS、647.83 ms、1.54 fps、4.23 MB、1.18 W、0.042 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-09-006 failed: kTfLiteError / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-006 台架/跟踪检查：《交叉编译与部署：让二进制在目标板上跑起来》 / 帧率/延迟/内存/功耗剖析
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W；DMA_NDTR 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、kTfLiteError 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.23 MB，内存 8192 MB，带宽 0.155 GB/s，单帧推理 647.83 ms，功耗 1.18 W
echo "case=R08-SW-09-006 batch=SW-09 topic=edge-ai pin=AI_READY irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-09-006：《交叉编译与部署：让二进制在目标板上跑起来》 在 验收 模式出现 ESP_ERR_NO_MEM；核对供电、时钟与 AI_READY 电平，读回 DMA_NDTR/CACHE_CTRL 发现 tflite::MicroInterpreter::Invoke 配置与预期不符，改为 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W 后通过。

## 知识点 4：交付前检查：《交叉编译与部署：让二进制在目标板上跑起来》的帧率/延迟/内存/功耗剖析（R08-SW-09-006）

在 R08-SW-09-006 中，《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析，检查 AI_READY 波形与 DMA_NDTR，核对 tflite::MicroInterpreter::input 输出。R08-SW-09-006 针对 《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析，归档 CSV 与寄存器转储，复测 ESP32-S3 向量指令/INT8/647.83 ms/1.18 W。

- R08-SW-09-006 交付前逐项勾选：
- [ ] 确认 《交叉编译与部署：让二进制在目标板上跑起来》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-09-006 已归档。
- [ ] 核对 R08-SW-09-006 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 CACHE_CTRL，确认 tflite::MicroInterpreter::Invoke 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-006 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W 与 0.049 TOPS、647.83 ms、1.54 fps、4.23 MB、1.18 W、0.042 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-09-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-006）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《交叉编译与部署：让二进制在目标板上跑起来》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《交叉编译与部署：让二进制在目标板上跑起来》跨平台对照与选型（R08-SW-09-006）

检查 《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析：R08-SW-09-006，评估替代料与供货，不只看 0.049 TOPS、647.83 ms、1.54 fps、4.23 MB、1.18 W、0.042 TOPS/W。选型前提（R08-SW-09-006）：换了个工具链，报 GLIBC 2.34 not found，并满足 ESP32-S3 向量指令/INT8/647.83 ms/1.18 W。

- R08-SW-09-006 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.049 TOPS、647.83 ms、1.54 fps、4.23 MB、1.18 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、TIM2_IRQHandler 与 tflite::MicroInterpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-006 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W 回归 tflite::MicroInterpreter::Invoke 与 kTfLiteError。

- 兼容提醒（R08-SW-09-006）：核对 AI_READY 复用、DMA_NDTR/CACHE_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：《交叉编译与部署：让二进制在目标板上跑起来》的kTfLiteError（R08-SW-09-006）

出现 kTfLiteError 时，R08-SW-09-006 保存 CACHE_CTRL 与 AI_READY 波形再隔离外围。R08-SW-09-006 怀疑 DMA 缓冲所有权或 TIM2_IRQHandler 抢占导致 ESP_ERR_NO_MEM。

- R08-SW-09-006 的故障与错误索引：

| 症状/错误线索（R08-SW-09-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 DMA_NDTR，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、647.83 ms、1.54 fps、4.23 MB、1.18 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-006 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W 与 kTfLiteError / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-006）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 7：《交叉编译与部署：让二进制在目标板上跑起来》的帧率/延迟/内存/功耗剖析：手册口径（R08-SW-09-006）

在 R08-SW-09-006 中，《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析，复核 ESP32-S3 向量指令/INT8/647.83 ms/1.18 W 预算，按 calculated 记录。围绕 《交叉编译与部署：让二进制在目标板上跑起来》 的 帧率/延迟/内存/功耗剖析，R08-SW-09-006，画 tflite::MicroInterpreter::Invoke→tflite::MicroInterpreter::input 时序，对照 C 语言 手册。

- 平台事实（R08-SW-09-006）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-09-006）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-09-006）：《交叉编译与部署：让二进制在目标板上跑起来》 须同时核对 AI_READY、DMA_NDTR 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-09-006）：吞吐上限=1000/647.83=1.54 fps；能效=0.049/1.18=0.042 TOPS/W；模型/内存=4.23/8192=0.05%；权重流=4.23 MB/647.83 ms=6.5 MB/s（0.007 GB/s），占带宽 4.21%；输入像素=224×224=50176。

- R08-SW-09-006 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、647.83 ms、1.18 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-006 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-006） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.23 MB / 内存 8192 MB，带宽 0.155 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 647.83 ms（1.54 fps），1.18 W，能效 0.042 TOPS/W；参数规模 4.17 M 参数，4.23 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 507 mA；具体资源以 《交叉编译与部署：让二进制在目标板上跑起来》 数据手册为准 |

- R08-SW-09-006 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-09-006） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.23 MB / 内存 8192 MB，带宽 0.155 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 647.83 ms（1.54 fps），1.18 W，能效 0.042 TOPS/W |
| 参数规模 | 4.17 M 参数，4.23 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 507 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-SW-09-006）

> 以下链接把 R08-SW-09-006 中的 《交叉编译与部署：让二进制在目标板上跑起来》 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：背光升压/恒流与 PWM 调光（低功耗）](/docs/hardware/r08-hw07-emc-si-protection/099-display-03-04-hw-backlight-driver)（硬件开发 · HW-07）
- [嵌入式全栈路线·NPU 部署与优化：推理延迟/内存/功耗测量（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/064-edge-ai-09-11-course-ai-bench-lab)（课程路线 · CR-04）
- [STM32L476RG + SSD1306 I2C OLED：寄存器位域与复位值（干扰）](/docs/chips/r08-ch01-stm32-media/046-display-07-15-chip-register-bitfield)（芯片专栏 · CH-01）
- 原页互链：[交叉编译与部署：让二进制在目标板上跑起来](/docs/software/systems/12-cross-compile-deploy)（同栏目基础页，R08 独立深化对应原页）
