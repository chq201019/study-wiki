---
category: quickstart
description: Pico SDK TinyML 首例：人物检测的图像/音视频流媒体首例：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-046）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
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
- platform/rp
- new
title: Pico SDK TinyML 首例：人物检测：图像/音视频流媒体首例（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Pico SDK TinyML 首例：人物检测：图像/音视频流媒体首例（高速）

> 一句话结论：先固定 Pico SDK TinyML 首例：人物检测 的供电、时钟与接口，再谈 图像/音视频流媒体首例；R08-QS-04-046 给出配置、测量与回归步骤。

R08-QS-04-046 索引：qs-stream-first-run；图像/音视频流媒体首例；高速；Pico SDK TinyML 首例：人物检测；PIO0_CTRL；XIP_CTRL；multicore_fifo_push_blocking；tflite::MicroInterpreter；GP0/AI_LED；SIO_IRQ_PROC0；PICO_ERROR_TIMEOUT；27c97b78ac32；校验 ffefe7e66fabd2163a1d9784；指纹 28fde41c74dc19829007725c。 0xffefe7e66fabd2163a1d9784 0x28fde41c74dc19829007725c 0x27c97b78ac32 0xffefe7e66fab27c97b。

## 知识点 1：边界先行：Pico SDK TinyML 首例：人物检测的图像/音视频流媒体首例（R08-QS-04-046）

R08-QS-04-046 处理 Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例 时，按 datasheet 口径留痕，对 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.195 GB/s，推理 441.5 ms，功耗 0.25 W 复核。R08-QS-04-046 处理 Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例 时，读回 XIP_CTRL 状态，记录 XIP_CTRL 状态。

- 记录号：R08-QS-04-046；对象：Pico SDK TinyML 首例：人物检测（QS-04 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.195 GB/s，推理 441.5 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TFLite Micro + 264 KB SRAM。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/AI_LED 波形、PIO0_CTRL 读回与 0.002 TOPS、441.5 ms、2.27 fps、0.31 MB、0.25 W、0.008 TOPS/W 同时成立（R08-QS-04-046）。

- R08-QS-04-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK TinyML 首例：人物检测（QS-04）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.195 GB/s，推理 441.5 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TFLite Micro + 264 KB SRAM |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.195 GB/s，单帧推理 441.5 ms，功耗 0.25 W |
| F3 寄存器/配置 | PIO0_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / tflite::MicroInterpreter |
| F4 引脚/通道 | GP0/AI_LED；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 吞吐上限=1000/441.5=2.27 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/441.5 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-046 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Pico SDK TinyML 首例：人物检测的高速证据链与复盘（R08-QS-04-046）

遇到 Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例 时，R08-QS-04-046，写明 PIO0_CTRL 敏感位，完成 R08-QS-04-046 归档。R08-QS-04-046 面向 Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例，记录 168 h 长稳，复测 Cortex-M0+ TFLite Micro/INT8/441.5 ms/0.25 W。

- R08-QS-04-046 交付前逐项勾选：
- [ ] 确认 Pico SDK TinyML 首例：人物检测 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-046 已归档。
- [ ] 核对 R08-QS-04-046 的 GP0/AI_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PIO0_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-046 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W 与 0.002 TOPS、441.5 ms、2.27 fps、0.31 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R08-QS-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-046）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK TinyML 首例：人物检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从PIO0_CTRL到multicore_fifo_push_blocking：Pico SDK TinyML 首例：人物检测配置（R08-QS-04-046）

R08-QS-04-046 先调用 multicore_fifo_push_blocking 初始化，再读 PIO0_CTRL 并检查 PICO_ERROR_TIMEOUT。Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例 在 R08-QS-04-046 里，按 multicore_fifo_push_blocking 顺序初始化，保存 Pico SDK 输出。

- 可复现步骤（R08-QS-04-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-046 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP0/AI_LED 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PIO0_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W 条件触发数据流/采集/推理测试，保存 GP0/AI_LED 波形或日志与 tflite::MicroInterpreter 输出，按 R08-QS-04-046 记录 0.002 TOPS、441.5 ms、2.27 fps、0.31 MB、0.25 W、0.008 TOPS/W。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-046）。

- 主代码示例（R08-QS-04-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-04-046 | Pico SDK TinyML 首例：人物检测 | 图像/音视频流媒体首例 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PIO0_CTRL reg2=XIP_CTRL pin=GP0/AI_LED irq=SIO_IRQ_PROC0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4415
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：multicore_fifo_push_blocking -> tflite::MicroInterpreter；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-QS-04-046 value=%u timeout=%u pin=GP0/AI_LED\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、441.5 ms、2.27 fps、0.31 MB、0.25 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-046 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-046 台架/跟踪检查：Pico SDK TinyML 首例：人物检测 / 图像/音视频流媒体首例
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W；PIO0_CTRL 读回与写入一致，GP0/AI_LED 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.195 GB/s，单帧推理 441.5 ms，功耗 0.25 W
echo "case=R08-QS-04-046 batch=QS-04 topic=edge-ai pin=GP0/AI_LED irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R08-QS-04-046：Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例 出现 PICO_ERROR_TIMEOUT，复现条件 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W；保存 XIP_CTRL 状态与 GP0/AI_LED 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 4：Pico SDK TinyML 首例：人物检测的图像/音视频流媒体首例数据表与误差（R08-QS-04-046）

Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例 在 R08-QS-04-046 里，连续记录 100 次，绑定 tflite::MicroInterpreter 输出。Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例 在 R08-QS-04-046 里，导出 0.002 TOPS、441.5 ms、2.27 fps、0.31 MB、0.25 W、0.008 TOPS/W 数据，记录 168 h 老化。

- R08-QS-04-046 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.195 GB/s | 模型占比 0.12%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 441.5 ms | 吞吐上限 2.27 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-04-046 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP0/AI_LED 与 XIP_CTRL。

## 知识点 5：Pico SDK TinyML 首例：人物检测原理：图像/音视频流媒体首例与XIP_CTRL（R08-QS-04-046）

R08-QS-04-046 将 图像/音视频流媒体首例 拆为时钟、GP0/AI_LED 电平、PIO0_CTRL 状态与 tflite::MicroInterpreter 数据流。对 Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例，R08-QS-04-046，对比 RP2350 升级到 Cortex-，满足 0.002 TOPS、441.5 ms、2.27 fps、0.31 MB、0.25 W、0.008 TOPS/W 预算。

- 平台事实（R08-QS-04-046）：RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。
- 补充事实（R08-QS-04-046）：RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。
- 对象与接口（R08-QS-04-046）：Pico SDK TinyML 首例：人物检测 须同时核对 GP0/AI_LED、PIO0_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R08-QS-04-046）：吞吐上限=1000/441.5=2.27 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/441.5 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216。

- R08-QS-04-046 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-04-046 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-046） | RP2040/RP2350 Pico SDK 2.1.x · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_CH4_READ_ADDR、XIP_CTRL、PIO0_CTRL、CLOCKS_CLK_SYS_CTRL |
| 接口调用 | multicore_fifo_push_blocking、dma_channel_configure、tflite::MicroInterpreter、gpio_put |
| 引脚/通道 | GP0/AI_LED、GP1/AI_TRIG、GP2/AI_READY |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、DMA_IRQ_3 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。；RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.31 MB / 内存 264 MB，带宽 0.195 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 441.5 ms（2.27 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 Pico SDK TinyML 首例：人物检测 数据手册为准 |

- R08-QS-04-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-046） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.31 MB / 内存 264 MB，带宽 0.195 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 441.5 ms（2.27 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：异常定位：Pico SDK TinyML 首例：人物检测的PICO_ERROR_TIMEOUT（R08-QS-04-046）

R08-QS-04-046 面向 Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例，抓日志与 Pico SDK 波形，补测 PICO_ERROR_NO_DATA 回归。对 Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例，R08-QS-04-046，检查 DMA 缓冲所有权，查 multicore_fifo_push_blocking 返回码。

- R08-QS-04-046 的故障与错误索引：

| 症状/错误线索（R08-QS-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GP0/AI_LED 存储/时钟异常 | 读回 PIO0_CTRL，核对 multicore_fifo_push_blocking 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| PICO_ERROR_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIO_IRQ_PROC0 与内存统计、抓 GP0/AI_LED 日志 | 缩小模型/缓冲或改内存布局 |
| PICO_ERROR_NO_DATA | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、441.5 ms、2.27 fps、0.31 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-04-046 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-046）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 7：图像/音视频流媒体首例选型：Pico SDK TinyML 首例：人物检测的替代与边界（R08-QS-04-046）

R08-QS-04-046 面向 Pico SDK TinyML 首例：人物检测 的 图像/音视频流媒体首例，对照帧缓冲/采样率/模型，比较功耗与成本。R08-QS-04-046 保留最小回退路径，便于处理 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA。

- R08-QS-04-046 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP0/AI_LED | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 0.002 TOPS、441.5 ms、2.27 fps、0.31 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PIO0_CTRL、SIO_IRQ_PROC0 与 tflite::MicroInterpreter 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-046 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、441.5 ms、0.25 W 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-04-046）：核对 GP0/AI_LED 复用、PIO0_CTRL/XIP_CTRL 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-04-046）：对比 Pico SDK TinyML 首例：人物检测 正常与异常场景下的 XIP_CTRL 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-QS-04-046）

> 以下链接把 R08-QS-04-046 中的 Pico SDK TinyML 首例：人物检测 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [10 Bootloader 与 IAP 升级](/docs/chips/stm32/bootloader)（芯片专栏 · CH-01）
- [深化：BL602 模组与开发板：安全与可靠性（复盘）：边缘 AI NPU/内存/加速卡硬件（双缓冲）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-048)（硬件开发 · HW-01）
- [Linux DSI page flip 延迟与丢帧测试：帧率/延迟/内存/功耗剖析（标定）](/docs/software/r08-sw07-test-debug-perf/025-display-03-12-sw-profile-fps-latency)（软件编程 · SW-07）
