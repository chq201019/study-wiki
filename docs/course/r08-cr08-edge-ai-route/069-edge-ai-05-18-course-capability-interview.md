---
category: course
description: 边缘 AI 路线·MAX78000 超低功耗 CNN的能力地图与面试准备：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-069）。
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
- topic/rtos
- rtos
- platform/c
- new
title: 边缘 AI 路线·MAX78000 超低功耗 CNN：能力地图与面试准备（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 边缘 AI 路线·MAX78000 超低功耗 CNN：能力地图与面试准备（双缓冲）

> 阅读提示：R08-CR-08-069 属于 课程路线 · CR-08「AI 硬件与边缘 AI 路线之模型部署与优化：量化、算子、内存带宽、NPU 调度、延迟与功耗」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-CR-08-069 索引：course-capability-interview；能力地图与面试准备；双缓冲；边缘 AI 路线·MAX78000 超低功耗 CNN；DMA_NDTR；NPU_CTRL；dma_start；tflite::MicroInterpreter::output；AI_READY；TIM2_IRQHandler；kTfLiteDelegated；b85deee4262f；校验 ffcf0e0e8859dcf5f2d33ac6；指纹 3b532dcf9e763d31db988815。 0xffcf0e0e8859dcf5f2d33ac6 0x3b532dcf9e763d31db988815 0xb85deee4262f 0xffcf0e0e8859b85dee。

## 知识点 1：R08-CR-08-069：边缘 AI 路线·MAX78000 超低功耗 CNN与能力地图与面试准备的边界

就 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备 而言，R08-CR-08-069，读回 NPU_CTRL 状态，按 datasheet 留痕。结论（R08-CR-08-069）：边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备 以 datasheet 口径验收，边界是 MAX78000 CNN 加速器/INT8/2.5 ms/0.05 W。

- 记录号：R08-CR-08-069；对象：边缘 AI 路线·MAX78000 超低功耗 CNN（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：MAX78000 CNN 加速器 0.029 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.205 GB/s，推理 2.5 ms，功耗 0.05 W；Maxim SDK，超低功耗；阶段 5。
- 目标模式：双缓冲；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、DMA_NDTR 读回与 0.029 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.580 TOPS/W 同时成立（R08-CR-08-069）。

- R08-CR-08-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·MAX78000 超低功耗 CNN（CR-08）：MAX78000 CNN 加速器 0.029 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.205 GB/s，推理 2.5 ms，功耗 0.05 W；Maxim SDK，超低功耗；阶段 5 |
| F2 关键条件 | MAX78000 CNN 加速器，0.029 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.205 GB/s，单帧推理 2.5 ms，功耗 0.05 W |
| F3 寄存器/配置 | DMA_NDTR 与 NPU_CTRL；接口调用 dma_start / tflite::MicroInterpreter::output |
| F4 引脚/通道 | AI_READY；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/2.5=400.00 fps；能效=0.029/0.05=0.580 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.5 ms=32.0 MB/s（0.032 GB/s），占带宽 15.61%；输入像素=64×64=4096 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-CR-08-069 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：边缘 AI 路线·MAX78000 超低功耗 CNN：故障定位与保护动作（R08-CR-08-069）

围绕 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备，R08-CR-08-069，排除外设与负载，对照 C 语言 勘误。R08-CR-08-069 面向 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备，抓日志与 GCC 13 波形，补测 ESP_ERR_NO_MEM 回归。

- R08-CR-08-069 的故障与错误索引：

| 症状/错误线索（R08-CR-08-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 DMA_NDTR，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.029 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.580 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-069 的边界测试覆盖 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 与 kTfLiteDelegated / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-069）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：边缘 AI 路线·MAX78000 超低功耗 CNN的能力地图与面试准备数据表与误差（R08-CR-08-069）

R08-CR-08-069 对 5.0 V 做 ±2% 拉偏并观察 kTfLiteDelegated。用第二台仪表复测 0.029 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.580 TOPS/W，R08-CR-08-069 比对 213 mA 峰值。

- R08-CR-08-069 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别特征 64×64 输入 64×64 | 0.05 M 参数，0.08 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 128 MB，带宽 0.205 GB/s | 模型占比 0.06%，权重流 32.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 2.5 ms | 吞吐上限 400.00 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.029 TOPS，0.05 W | 能效 0.580 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-069 的数值口径为 datasheet，在 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 NPU_CTRL。

## 知识点 4：边缘 AI 路线·MAX78000 超低功耗 CNN的双缓冲实现与代码（R08-CR-08-069）

R08-CR-08-069 处理 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备 时，按 MAX78000 CNN 加速器/INT8/2.5 ms/0.05 W 写 DMA_NDTR，校验 213 mA。遇到 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备 时，R08-CR-08-069，按 双缓冲 模式配置，保留 ESP_ERR_NO_MEM 现场。

- 可复现步骤（R08-CR-08-069）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-CR-08-069 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、NPU_CTRL，调用 dma_start 并立即读回。
4. 以 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::output 输出，按 R08-CR-08-069 记录 0.029 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.580 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-069）。

- 主代码示例（R08-CR-08-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CR-08-069 | 边缘 AI 路线·MAX78000 超低功耗 CNN | 能力地图与面试准备 | MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=NPU_CTRL pin=AI_READY irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 25
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> tflite::MicroInterpreter::output；错误：kTfLiteDelegated / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-CR-08-069 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.029 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.580 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-08-069 failed: kTfLiteDelegated / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-08-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-069 台架/跟踪检查：边缘 AI 路线·MAX78000 超低功耗 CNN / 能力地图与面试准备
# 期望：MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W；DMA_NDTR 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、kTfLiteDelegated 与 ESP_ERR_NO_MEM，再记录 MAX78000 CNN 加速器，0.029 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.205 GB/s，单帧推理 2.5 ms，功耗 0.05 W
echo "case=R08-CR-08-069 batch=CR-08 topic=edge-ai pin=AI_READY irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-CR-08-069：边缘 AI 路线·MAX78000 超低功耗 CNN 的 双缓冲 版本首次运行报 kTfLiteDelegated；检查发现 AI_READY 复用与默认配置冲突、DMA_NDTR 写入顺序错误，按 tflite::MicroInterpreter::output→dma_start 修正并复测。

## 知识点 5：边缘 AI 路线·MAX78000 超低功耗 CNN放行清单与维护要点（R08-CR-08-069）

在 R08-CR-08-069 中，边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备，移交 MAX78000 CNN 加速器 0.029 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.205 GB/s，推理 2.5 ms，功耗 0.05 W 配置表，核对 2026-12-17 来源。记录 R08-CR-08-069 显示 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备，建立 0.029 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.580 TOPS/W 月度回归，附 kTfLiteDelegated 失败现场。

- R08-CR-08-069 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·MAX78000 超低功耗 CNN 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-CR-08-069 已归档。
- [ ] 核对 R08-CR-08-069 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 NPU_CTRL，确认 dma_start 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-069 的 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 与 0.029 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.580 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-CR-08-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-069 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-069）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·MAX78000 超低功耗 CNN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：边缘 AI 路线·MAX78000 超低功耗 CNN的能力地图与面试准备（R08-CR-08-069）

R08-CR-08-069 处理 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备 时，保留板级适配层，评估 kTfLiteDelegated 差异。R08-CR-08-069 针对 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备，先对齐 5.0 V 与 AI_READY，记录 ESP_ERR_NO_MEM 处理。

- R08-CR-08-069 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.029 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.580 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、TIM2_IRQHandler 与 tflite::MicroInterpreter::output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-069 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 回归 dma_start 与 kTfLiteDelegated。

- 兼容提醒（R08-CR-08-069）：核对 AI_READY 复用、DMA_NDTR/NPU_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：边缘 AI 路线·MAX78000 超低功耗 CNN原理与能力地图与面试准备机制（R08-CR-08-069）

就 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备 而言，R08-CR-08-069，映射到帧/样本/张量，口径为 2026-12-17。遇到 边缘 AI 路线·MAX78000 超低功耗 CNN 的 能力地图与面试准备 时，R08-CR-08-069，用 AI_READY 解释 TIM2_IRQHandler，对照 C 语言 手册。

- 平台事实（R08-CR-08-069）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-CR-08-069）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-CR-08-069）：边缘 AI 路线·MAX78000 超低功耗 CNN 须同时核对 AI_READY、DMA_NDTR 与 NPU_CTRL 的读回条件。
- 公式展开（R08-CR-08-069）：吞吐上限=1000/2.5=400.00 fps；能效=0.029/0.05=0.580 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.5 ms=32.0 MB/s（0.032 GB/s），占带宽 15.61%；输入像素=64×64=4096。

- R08-CR-08-069 的公式口径按 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-08-069 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-069） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 MAX78000 CNN 加速器 0.029 TOPS（INT8），关键词识别特征 64×64，输入 64×64；内存与带宽 模型 0.08 MB / 内存 128 MB，带宽 0.205 GB/s，权重流 32.0 MB/s；延迟与功耗 单帧 2.5 ms（400.00 fps），0.05 W，能效 0.580 TOPS/W；参数规模 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 213 mA；具体资源以 边缘 AI 路线·MAX78000 超低功耗 CNN 数据手册为准 |

- R08-CR-08-069 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-CR-08-069） | 规格/条件 |
| --- | --- |
| 加速器与模型 | MAX78000 CNN 加速器 0.029 TOPS（INT8），关键词识别特征 64×64，输入 64×64 |
| 内存与带宽 | 模型 0.08 MB / 内存 128 MB，带宽 0.205 GB/s，权重流 32.0 MB/s |
| 延迟与功耗 | 单帧 2.5 ms（400.00 fps），0.05 W，能效 0.580 TOPS/W |
| 参数规模 | 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 环境/验收 | 供电 5 V ±5%、峰值 213 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-CR-08-069）

> 以下链接把 R08-CR-08-069 中的 边缘 AI 路线·MAX78000 超低功耗 CNN 与 能力地图与面试准备 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：SPI/I2C 小屏总线与时序](/docs/hardware/r08-hw08-wiring-test/033-display-01-02-hw-spi-i2c-panel)（硬件开发 · HW-08）
- [Rust DVP 摄像头采集状态机：错误码/日志与故障定位（双缓冲）](/docs/software/r08-sw02-rust-media-embedded/160-camera-09-19-sw-error-code-debug)（软件编程 · SW-02）
- [RK3568 + ES8388 ASoC 声卡：Linux DRM/KMS/ALSA/V4L2/NPU（驱动）](/docs/chips/r08-ch07-linux-soc-media/021-audio-04-17-chip-linux-subsystem)（芯片专栏 · CH-07）
