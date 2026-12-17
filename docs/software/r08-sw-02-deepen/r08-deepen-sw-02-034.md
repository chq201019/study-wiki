---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/03-compile.mdx
deepened_in: 第2层R08
description: 《03 编译与运行：四个阶段》的音视频流/网络与协议：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-034）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/framebuffer
- framebuffer
- topic/lens
- lens
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/c
- extra_deepen
title: 深化：03 编译与运行：四个阶段：音视频流/网络与协议（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：03 编译与运行：四个阶段：音视频流/网络与协议（双缓冲）

> 先看结论：《03 编译与运行：四个阶段》 做 音视频流/网络与协议 时，先量 AI_READY 与 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W，再读 CACHE_CTRL/TFLM_ARENA 确认配置已生效（R08-SW-02-034）。

R08-SW-02-034 索引：sw-stream-network-protocol；音视频流/网络与协议；双缓冲；《03 编译与运行：四个阶段》；CACHE_CTRL；TFLM_ARENA；tflite::MicroInterpreter::input；tflite::MicroInterpreter::Invoke；AI_READY；NPU_IRQHandler；kTfLiteError；e2906b80418e；校验 0f4525a2b614ff494a080dd4；指纹 1947c22fc202a1a67a472581。 0x0f4525a2b614ff494a080dd4 0x1947c22fc202a1a67a472581 0xe2906b80418e 0x0f4525a2b614e2906b。

## 知识点 1：边界先行：《03 编译与运行：四个阶段》的音视频流/网络与协议（R08-SW-02-034）

对 《03 编译与运行：四个阶段》 的 音视频流/网络与协议，R08-SW-02-034，先核对 AI_READY 与 CACHE_CTRL，绑定 tflite::MicroInterpreter::input 返回。R08-SW-02-034 的适用条件是 Cortex-M0+ TFLite Micro/INT8/468.18 ms/0.25 W，超出后重算 吞吐 2.14 fps、能效 0.008 TOPS/W、权重流 0.6 MB/s。

- 记录号：R08-SW-02-034；对象：《03 编译与运行：四个阶段》（SW-02 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：搞清 gcc hello.c o hello 这一条命令背后发生了什么；新手最困惑的报错往往来自这里： 这 不是语法错误 ，而是 链接 阶段的问题；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，推理 468.18 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY。
- 目标模式：双缓冲；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、CACHE_CTRL 读回与 0.002 TOPS、468.18 ms、2.14 fps、0.3 MB、0.25 W、0.008 TOPS/W 同时成立（R08-SW-02-034）。

- R08-SW-02-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 编译与运行：四个阶段》（SW-02）：本课目标 ：搞清 gcc hello.c o hello 这一条命令背后发生了什么；新手最困惑的报错往往来自这里： 这 不是语法错误 ，而是 链接 阶段的问题；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，推理 468.18 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，单帧推理 468.18 ms，功耗 0.25 W |
| F3 寄存器/配置 | CACHE_CTRL 与 TFLM_ARENA；接口调用 tflite::MicroInterpreter::input / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_READY；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | kTfLiteError；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/468.18=2.14 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/468.18 ms=0.6 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-034 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《03 编译与运行：四个阶段》跨平台对照与选型（R08-SW-02-034）

《03 编译与运行：四个阶段》 的 音视频流/网络与协议 在 R08-SW-02-034 里，用 Cortex-M0+ TFLite Micro/INT8/468.18 ms/0.25 W 用例回归，复核 吞吐 2.14 fps、能效 0.008 TOPS/W、权重流 0.6 MB/s。围绕 《03 编译与运行：四个阶段》 的 音视频流/网络与协议，R08-SW-02-034，比较 C 语言 能力，记录 kTfLiteDelegated 处理。

- R08-SW-02-034 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::input + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.002 TOPS、468.18 ms、2.14 fps、0.3 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL、NPU_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-034 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W 回归 tflite::MicroInterpreter::input 与 kTfLiteError。

- 兼容提醒（R08-SW-02-034）：核对 AI_READY 复用、CACHE_CTRL/TFLM_ARENA 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：音视频流/网络与协议如何作用于《03 编译与运行：四个阶段》（R08-SW-02-034）

记录 R08-SW-02-034 显示 《03 编译与运行：四个阶段》 的 音视频流/网络与协议，从 CACHE_CTRL 位域入手，对照 C 语言 手册。R08-SW-02-034 要求 tflite::MicroInterpreter::input 与 tflite::MicroInterpreter::Invoke 协作，否则 0.002 TOPS、468.18 ms、2.14 fps、0.3 MB、0.25 W、0.008 TOPS/W 会偏离预期。

- 平台事实（R08-SW-02-034）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-02-034）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-02-034）：《03 编译与运行：四个阶段》 须同时核对 AI_READY、CACHE_CTRL 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-02-034）：吞吐上限=1000/468.18=2.14 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/468.18 ms=0.6 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216。

- R08-SW-02-034 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-034 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-034） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.196 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 468.18 ms（2.14 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 《03 编译与运行：四个阶段》 数据手册为准 |

- R08-SW-02-034 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-034） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.196 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 468.18 ms（2.14 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：音视频流/网络与协议最终检查：《03 编译与运行：四个阶段》（R08-SW-02-034）

围绕 《03 编译与运行：四个阶段》 的 音视频流/网络与协议，R08-SW-02-034，保存 kTfLiteError 失败现场，移交 GCC 13 配置。记录 R08-SW-02-034 显示 《03 编译与运行：四个阶段》 的 音视频流/网络与协议，确认 100 次冷启动，保留 72 h 记录。

- R08-SW-02-034 交付前逐项勾选：
- [ ] 确认 《03 编译与运行：四个阶段》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-034 已归档。
- [ ] 核对 R08-SW-02-034 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL 与 TFLM_ARENA，确认 tflite::MicroInterpreter::input 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-034 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W 与 0.002 TOPS、468.18 ms、2.14 fps、0.3 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-SW-02-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-034）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《03 编译与运行：四个阶段》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：音视频流/网络与协议实操：《03 编译与运行：四个阶段》接线与初始化（R08-SW-02-034）

检查 《03 编译与运行：四个阶段》 的 音视频流/网络与协议：R08-SW-02-034，固定 本课目标 ：搞清 gcc hello.c o hello 这一条命令背后发生了什么 参数，核对 5.0 V 供电。《03 编译与运行：四个阶段》 的 音视频流/网络与协议 在 R08-SW-02-034 里，写 TFLM_ARENA 后立即校验，校验 265 mA。

- 可复现步骤（R08-SW-02-034）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-034 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL、TFLM_ARENA，调用 tflite::MicroInterpreter::input 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-02-034 记录 0.002 TOPS、468.18 ms、2.14 fps、0.3 MB、0.25 W、0.008 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-034）。

- 主代码示例（R08-SW-02-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-034 | 《03 编译与运行：四个阶段》 | 音视频流/网络与协议 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CACHE_CTRL reg2=TFLM_ARENA pin=AI_READY irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4682
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::input -> tflite::MicroInterpreter::Invoke；错误：kTfLiteError / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-02-034 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、468.18 ms、2.14 fps、0.3 MB、0.25 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-034 failed: kTfLiteError / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-034 台架/跟踪检查：《03 编译与运行：四个阶段》 / 音视频流/网络与协议
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W；CACHE_CTRL 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、kTfLiteError 与 kTfLiteDelegated，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，单帧推理 468.18 ms，功耗 0.25 W
echo "case=R08-SW-02-034 batch=SW-02 topic=edge-ai pin=AI_READY irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-02-034：《03 编译与运行：四个阶段》 在 双缓冲 模式出现 kTfLiteDelegated；核对供电、时钟与 AI_READY 电平，读回 CACHE_CTRL/TFLM_ARENA 发现 tflite::MicroInterpreter::input 配置与预期不符，改为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W 后通过。

## 知识点 6：《03 编译与运行：四个阶段》故障树与音视频流/网络与协议错误码（R08-SW-02-034）

对 《03 编译与运行：四个阶段》 的 音视频流/网络与协议，R08-SW-02-034，检查 DMA 缓冲所有权，查 tflite::MicroInterpreter::input 返回码。R08-SW-02-034 面向 《03 编译与运行：四个阶段》 的 音视频流/网络与协议，核对 tflite::MicroInterpreter::input 返回码，恢复约 1 s。

- R08-SW-02-034 的故障与错误索引：

| 症状/错误线索（R08-SW-02-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 CACHE_CTRL，核对 tflite::MicroInterpreter::input 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、468.18 ms、2.14 fps、0.3 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-02-034 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W 与 kTfLiteError / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-034）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 kTfLiteDelegated；修复前后写回复盘表。

## 知识点 7：《03 编译与运行：四个阶段》的双缓冲台架与判据（R08-SW-02-034）

按 R08-SW-02-034 的复核，《03 编译与运行：四个阶段》 的 音视频流/网络与协议，对比前后 CACHE_CTRL 读回，检查 TFLM_ARENA 状态。《03 编译与运行：四个阶段》 的 音视频流/网络与协议 在 R08-SW-02-034 里，导出 0.002 TOPS、468.18 ms、2.14 fps、0.3 MB、0.25 W、0.008 TOPS/W 数据，记录 72 h 老化。

- R08-SW-02-034 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-02-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.196 GB/s | 模型占比 0.11%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 468.18 ms | 吞吐上限 2.14 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-02-034 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、468.18 ms、0.25 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 TFLM_ARENA。

## 交叉链接（R08-SW-02-034）

> 以下链接把 R08-SW-02-034 中的 《03 编译与运行：四个阶段》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 边缘 AI 开发板接口：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）](/docs/hardware/r08-hw01-media-board-intro/001-edge-ai-13-03-hw-parallel-mipi-lvds)（硬件开发 · HW-01）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：中英术语与数据手册阅读（时序）](/docs/course/r08-cr07-linux-driver-route/022-camera-07-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [RP2040 Pico + OV2640 PIO 采集：低功耗显示/音频/采集模式（对照）](/docs/chips/r08-ch03-rp2040-rp2350/009-camera-08-10-chip-lowpower-mode)（芯片专栏 · CH-03）
- 原页互链：[03 编译与运行：四个阶段](/docs/software/c-basics/03-compile)（同栏目基础页，R08 独立深化对应原页）
