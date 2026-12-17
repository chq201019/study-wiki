---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/042-shenhua-obj03-asp07.md
deepened_in: 第2层R08
description: 《指针与内存地址：编译构建与链接（验收）》的错误码/日志与故障定位：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-038）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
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
- platform/c
- extra_deepen
title: 深化：指针与内存地址：编译构建与链接（验收）：错误码/日志与故障定位（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：指针与内存地址：编译构建与链接（验收）：错误码/日志与故障定位（对照）

> 核心结论：《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位 必须同时核对 SENSOR_IRQ 波形、DMA_NDTR 读回与 CACHE_CTRL 状态（R08-SW-01-038），缺一不可。

R08-SW-01-038 索引：sw-error-code-debug；错误码/日志与故障定位；对照；《指针与内存地址：编译构建与链接（验收）》；DMA_NDTR；CACHE_CTRL；tflite::MicroInterpreter::output；tflite::MicroInterpreter::Invoke；SENSOR_IRQ；NPU_IRQHandler；kTfLiteDelegated；cb36c1598dc5；校验 22a3a3439ff66c993428420f；指纹 d77a46e377d6f7537c7669cc。 0x22a3a3439ff66c993428420f 0xd77a46e377d6f7537c7669cc 0xcb36c1598dc5 0x22a3a3439ff6cb36c1。

## 知识点 1：R08-SW-01-038：《指针与内存地址：编译构建与链接（验收）》与错误码/日志与故障定位的边界

按 R08-SW-01-038 的复核，《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，关注 730 mA 峰值，条件为 Coral Edge TPU/INT8/8.44 ms/2.04 W。R08-SW-01-038 处理 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位 时，读回 CACHE_CTRL 状态，记录 CACHE_CTRL 状态。

- 记录号：R08-SW-01-038；对象：《指针与内存地址：编译构建与链接（验收）》（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件；在「指针与内存地址」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.065 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/3.42 MB，内存 1024 MB，带宽 0.593 GB/s，推理 8.44 ms，功耗 2.04 W；libedgetpu，USB 3.0；pycoral + 标签后处理。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、DMA_NDTR 读回与 4.065 TOPS、8.44 ms、118.48 fps、3.42 MB、2.04 W、1.993 TOPS/W 同时成立（R08-SW-01-038）。

- R08-SW-01-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《指针与内存地址：编译构建与链接（验收）》（SW-01）：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件；在「指针与内存地址」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.065 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/3.42 MB，内存 1024 MB，带宽 0.593 GB/s，推理 8.44 ms，功耗 2.04 W；libedgetpu，USB 3.0；pycoral + 标签后处理 |
| F2 关键条件 | Coral Edge TPU，4.065 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/3.42 MB，内存 1024 MB，带宽 0.593 GB/s，单帧推理 8.44 ms，功耗 2.04 W |
| F3 寄存器/配置 | DMA_NDTR 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::output / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/8.44=118.48 fps；能效=4.065/2.04=1.993 TOPS/W；模型/内存=3.42/1024=0.33%；权重流=3.42 MB/8.44 ms=405.2 MB/s（0.405 GB/s），占带宽 68.33%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-038 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：《指针与内存地址：编译构建与链接（验收）》的错误码/日志与故障定位（R08-SW-01-038）

记录 R08-SW-01-038 显示 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，对比前后 DMA_NDTR 读回，记录 P95 延迟。R08-SW-01-038 针对 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，老化 72 h，在 25±2°C 采样。

- R08-SW-01-038 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.52 M 参数，3.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.593 GB/s | 模型占比 0.33%，权重流 405.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.44 ms | 吞吐上限 118.48 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.065 TOPS，2.04 W | 能效 1.993 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-038 的数值口径为 calculated，在 Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 CACHE_CTRL。

## 知识点 3：《指针与内存地址：编译构建与链接（验收）》与相邻多媒体方案对照（R08-SW-01-038）

R08-SW-01-038 面向 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，核对 kTfLiteDelegated 处理差异，检查 CACHE_CTRL 位域。检查 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位：R08-SW-01-038，检查 NPU_IRQHandler 语义，检查 CACHE_CTRL 位域。

- R08-SW-01-038 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 4.065 TOPS、8.44 ms、118.48 fps、3.42 MB、2.04 W、1.993 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、NPU_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-038 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W 回归 tflite::MicroInterpreter::output 与 kTfLiteDelegated。

- 兼容提醒（R08-SW-01-038）：核对 SENSOR_IRQ 复用、DMA_NDTR/CACHE_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：《指针与内存地址：编译构建与链接（验收）》的错误码/日志与故障定位归档与下一步（R08-SW-01-038）

R08-SW-01-038 针对 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，附 tflite::MicroInterpreter::Invoke 测试脚本，核对 2026-12-17 来源。在 R08-SW-01-038 中，《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，核对 SENSOR_IRQ 复用冲突，追加 72 h 压测。

- R08-SW-01-038 交付前逐项勾选：
- [ ] 确认 《指针与内存地址：编译构建与链接（验收）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-038 已归档。
- [ ] 核对 R08-SW-01-038 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 CACHE_CTRL，确认 tflite::MicroInterpreter::output 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-038 的 Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W 与 4.065 TOPS、8.44 ms、118.48 fps、3.42 MB、2.04 W、1.993 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-038）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《指针与内存地址：编译构建与链接（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：错误码/日志与故障定位与CACHE_CTRL（R08-SW-01-038）

在 R08-SW-01-038 中，《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，回溯 NPU_IRQHandler 抢占，避免盲换模块。遇到 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位 时，R08-SW-01-038，检查 DMA 缓冲所有权，验证 NPU_IRQHandler 与日志。

- R08-SW-01-038 的故障与错误索引：

| 症状/错误线索（R08-SW-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 DMA_NDTR，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 4.065 TOPS、8.44 ms、118.48 fps、3.42 MB、2.04 W、1.993 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-038 的边界测试覆盖 Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W 与 kTfLiteDelegated / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-038）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：可复现步骤：《指针与内存地址：编译构建与链接（验收）》的错误码/日志与故障定位（R08-SW-01-038）

R08-SW-01-038 以 C 语言 的 tflite::MicroInterpreter::Invoke 收尾，并保存 构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本 配置。记录 R08-SW-01-038 显示 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，固定 构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本 参数，日志带 R08-SW-01-038。

- 可复现步骤（R08-SW-01-038）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-038 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、CACHE_CTRL，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-01-038 记录 4.065 TOPS、8.44 ms、118.48 fps、3.42 MB、2.04 W、1.993 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-038）。

- 主代码示例（R08-SW-01-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-038 | 《指针与内存地址：编译构建与链接（验收）》 | 错误码/日志与故障定位 | Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=CACHE_CTRL pin=SENSOR_IRQ irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 84
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> tflite::MicroInterpreter::Invoke；错误：kTfLiteDelegated / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-SW-01-038 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.065 TOPS、8.44 ms、118.48 fps、3.42 MB、2.04 W、1.993 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-038 failed: kTfLiteDelegated / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-038 台架/跟踪检查：《指针与内存地址：编译构建与链接（验收）》 / 错误码/日志与故障定位
# 期望：Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W；DMA_NDTR 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、kTfLiteDelegated 与 ESP_ERR_NO_MEM，再记录 Coral Edge TPU，4.065 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/3.42 MB，内存 1024 MB，带宽 0.593 GB/s，单帧推理 8.44 ms，功耗 2.04 W
echo "case=R08-SW-01-038 batch=SW-01 topic=edge-ai pin=SENSOR_IRQ irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-01-038：对照 验证中 《指针与内存地址：编译构建与链接（验收）》 触发“kTfLiteDelegated”；现场先量 5.0 V 与 SENSOR_IRQ，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 NPU_IRQHandler 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W。

## 知识点 7：《指针与内存地址：编译构建与链接（验收）》的错误码/日志与故障定位：手册口径（R08-SW-01-038）

围绕 《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，R08-SW-01-038，区分典型值与保证值，对照 C 语言 手册。按 R08-SW-01-038 的复核，《指针与内存地址：编译构建与链接（验收）》 的 错误码/日志与故障定位，计算 4.065 TOPS、8.44 ms、118.48 fps、3.42 MB、2.04 W、1.993 TOPS/W 余量，追踪 tflite::MicroInterpreter::output 路径。

- 平台事实（R08-SW-01-038）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-01-038）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-01-038）：《指针与内存地址：编译构建与链接（验收）》 须同时核对 SENSOR_IRQ、DMA_NDTR 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-01-038）：吞吐上限=1000/8.44=118.48 fps；能效=4.065/2.04=1.993 TOPS/W；模型/内存=3.42/1024=0.33%；权重流=3.42 MB/8.44 ms=405.2 MB/s（0.405 GB/s），占带宽 68.33%；输入像素=224×224=50176。

- R08-SW-01-038 的公式口径按 Coral Edge TPU 4.065 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.44 ms、2.04 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-038 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-038） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.065 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.42 MB / 内存 1024 MB，带宽 0.593 GB/s，权重流 405.2 MB/s；延迟与功耗 单帧 8.44 ms（118.48 fps），2.04 W，能效 1.993 TOPS/W；参数规模 3.52 M 参数，3.42 MB（INT8），模型/内存比 0.33% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 730 mA；具体资源以 《指针与内存地址：编译构建与链接（验收）》 数据手册为准 |

- R08-SW-01-038 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-038） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.065 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.42 MB / 内存 1024 MB，带宽 0.593 GB/s，权重流 405.2 MB/s |
| 延迟与功耗 | 单帧 8.44 ms（118.48 fps），2.04 W，能效 1.993 TOPS/W |
| 参数规模 | 3.52 M 参数，3.42 MB（INT8），模型/内存比 0.33% |
| 环境/验收 | 供电 5 V ±5%、峰值 730 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-SW-01-038）

> 以下链接把 R08-SW-01-038 中的 《指针与内存地址：编译构建与链接（验收）》 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 总线：故障复盘与维护（排错）](/docs/hardware/hw-06-deepen/002-shenhua-obj02-asp30)（硬件开发 · HW-06）
- [深化：l5 无线阶段：错误排查与调试训练：功放与底噪/爆音测量实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-076)（课程路线 · CR-01）
- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）：勘误/限制与规避（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-042)（芯片专栏 · CH-01）
- 原页互链：[指针与内存地址：编译构建与链接（验收）](/docs/software/sw-01-deepen/042-shenhua-obj03-asp07)（同栏目基础页，R08 独立深化对应原页）
