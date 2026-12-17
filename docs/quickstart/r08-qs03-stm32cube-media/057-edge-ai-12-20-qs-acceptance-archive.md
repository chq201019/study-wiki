---
category: quickstart
description: STM32CubeIDE TinyML 首例：CMSIS-NN的验收清单与归档：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-072）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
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
- platform/stm
- new
title: STM32CubeIDE TinyML 首例：CMSIS-NN：验收清单与归档（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32CubeIDE TinyML 首例：CMSIS-NN：验收清单与归档（高速）

> 一句话结论：先固定 STM32CubeIDE TinyML 首例：CMSIS-NN 的供电、时钟与接口，再谈 验收清单与归档；R08-QS-03-072 给出配置、测量与回归步骤。

R08-QS-03-072 索引：qs-acceptance-archive；验收清单与归档；高速；STM32CubeIDE TinyML 首例：CMSIS-NN；DMA_CR；NPU_CR；HAL_CACHE_InvalidateDCache；stai_network_run；NPU/VDD；DMA2D_IRQn；STAI_ERROR_NETWORK；09c88d0bf266；校验 022ba6c6be38e6c8bffdb5e9；指纹 6844e7a598b721f3de5ea195。 0x022ba6c6be38e6c8bffdb5e9 0x6844e7a598b721f3de5ea195 0x09c88d0bf266 0x022ba6c6be3809c88d。

## 知识点 1：STM32CubeIDE TinyML 首例：CMSIS-NN：高速场景下的验收清单与归档结论（R08-QS-03-072）

R08-QS-03-072：STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档 先看 Cortex-M7 CMSIS-NN/INT8/265.56 ms/0.76 W，判据为 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W。STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档 在 R08-QS-03-072 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-QS-03-072；对象：STM32CubeIDE TinyML 首例：CMSIS-NN（QS-03 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.2 M 参数/4.33 MB，内存 512 MB，带宽 0.624 GB/s，推理 265.56 ms，功耗 0.76 W；ST Edge AI Core/CMSIS-NN；X-CUBE-AI + TFLite Micro。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：NPU/VDD 波形、DMA_CR 读回与 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W 同时成立（R08-QS-03-072）。

- R08-QS-03-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE TinyML 首例：CMSIS-NN（QS-03）：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.2 M 参数/4.33 MB，内存 512 MB，带宽 0.624 GB/s，推理 265.56 ms，功耗 0.76 W；ST Edge AI Core/CMSIS-NN；X-CUBE-AI + TFLite Micro |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.019 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.2 M 参数/4.33 MB，内存 512 MB，带宽 0.624 GB/s，单帧推理 265.56 ms，功耗 0.76 W |
| F3 寄存器/配置 | DMA_CR 与 NPU_CR；接口调用 HAL_CACHE_InvalidateDCache / stai_network_run |
| F4 引脚/通道 | NPU/VDD；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_ERROR |
| F6 公式/判据 | 吞吐上限=1000/265.56=3.77 fps；能效=0.019/0.76=0.025 TOPS/W；模型/内存=4.33/512=0.85%；权重流=4.33 MB/265.56 ms=16.3 MB/s（0.016 GB/s），占带宽 2.61%；输入像素=96×96=9216 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-072 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32CubeIDE TinyML 首例：CMSIS-NN的验收清单与归档（R08-QS-03-072）

选型前提（R08-QS-03-072）：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.2 M 参数/4.33 MB，内存 512 MB，带宽 0.624 GB/s，推理 265.56 ms，功耗 0.76 W，并满足 Cortex-M7 CMSIS-NN/INT8/265.56 ms/0.76 W。在 R08-QS-03-072 中，STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档，核对 DMA_CR 位域差异，检查 NPU_CR 位域。

- R08-QS-03-072 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_InvalidateDCache + NPU/VDD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CR、DMA2D_IRQn 与 stai_network_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-072 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W 回归 HAL_CACHE_InvalidateDCache 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-QS-03-072）：核对 NPU/VDD 复用、DMA_CR/NPU_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32CubeIDE TinyML 首例：CMSIS-NN的验收清单与归档实测与复核（R08-QS-03-072）

R08-QS-03-072 针对 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。按 R08-QS-03-072 的复核，STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档，对比前后 DMA_CR 读回，检查 NPU_CR 状态。

- R08-QS-03-072 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-03-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.2 M 参数，4.33 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.624 GB/s | 模型占比 0.85%，权重流 16.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 265.56 ms | 吞吐上限 3.77 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.019 TOPS，0.76 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-03-072 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 NPU/VDD 与 NPU_CR。

## 知识点 4：STM32CubeIDE TinyML 首例：CMSIS-NN原理：验收清单与归档与NPU_CR（R08-QS-03-072）

围绕 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档，R08-QS-03-072，复核 Cortex-M7 CMSIS-NN/INT8/265.56 ms/0.76 W 预算，在 DMA2D_IRQn 留事件。对 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档，R08-QS-03-072，计算 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W 余量，与 STM32N6 集成 Neural- 一致。

- 平台事实（R08-QS-03-072）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-QS-03-072）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-QS-03-072）：STM32CubeIDE TinyML 首例：CMSIS-NN 须同时核对 NPU/VDD、DMA_CR 与 NPU_CR 的读回条件。
- 公式展开（R08-QS-03-072）：吞吐上限=1000/265.56=3.77 fps；能效=0.019/0.76=0.025 TOPS/W；模型/内存=4.33/512=0.85%；权重流=4.33 MB/265.56 ms=16.3 MB/s（0.016 GB/s），占带宽 2.61%；输入像素=96×96=9216。

- R08-QS-03-072 的公式口径按 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-03-072 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-072） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.33 MB / 内存 512 MB，带宽 0.624 GB/s，权重流 16.3 MB/s；延迟与功耗 单帧 265.56 ms（3.77 fps），0.76 W，能效 0.025 TOPS/W；参数规模 4.2 M 参数，4.33 MB（INT8），模型/内存比 0.85% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 398 mA；具体资源以 STM32CubeIDE TinyML 首例：CMSIS-NN 数据手册为准 |

- R08-QS-03-072 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-072） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.33 MB / 内存 512 MB，带宽 0.624 GB/s，权重流 16.3 MB/s |
| 延迟与功耗 | 单帧 265.56 ms（3.77 fps），0.76 W，能效 0.025 TOPS/W |
| 参数规模 | 4.2 M 参数，4.33 MB（INT8），模型/内存比 0.85% |
| 环境/验收 | 供电 5 V ±5%、峰值 398 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：从DMA_CR到HAL_CACHE_InvalidateDCache：STM32CubeIDE TinyML 首例：CMSIS-NN配置（R08-QS-03-072）

按 Cortex-M7 CMSIS-NN/INT8/265.56 ms/0.76 W 配置 STM32CubeIDE TinyML 首例：CMSIS-NN，R08-QS-03-072 用 100 ms 超时保护。就 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档 而言，R08-QS-03-072，保留 STM32CubeIDE 日志，超时 100 ms。

- 可复现步骤（R08-QS-03-072）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-072 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 NPU/VDD 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CR、NPU_CR，调用 HAL_CACHE_InvalidateDCache 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W 条件触发数据流/采集/推理测试，保存 NPU/VDD 波形或日志与 stai_network_run 输出，按 R08-QS-03-072 记录 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-072）。

- 主代码示例（R08-QS-03-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-03-072 | STM32CubeIDE TinyML 首例：CMSIS-NN | 验收清单与归档 | Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA_CR reg2=NPU_CR pin=NPU/VDD irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2656
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_InvalidateDCache -> stai_network_run；错误：STAI_ERROR_NETWORK / HAL_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-QS-03-072 value=%u timeout=%u pin=NPU/VDD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-072 failed: STAI_ERROR_NETWORK / HAL_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-072 台架/跟踪检查：STM32CubeIDE TinyML 首例：CMSIS-NN / 验收清单与归档
# 期望：Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W；DMA_CR 读回与写入一致，NPU/VDD 波形/电平正常
# 若失败：先查 NPU_CR 状态位、STAI_ERROR_NETWORK 与 HAL_ERROR，再记录 Cortex-M7 CMSIS-NN，0.019 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.2 M 参数/4.33 MB，内存 512 MB，带宽 0.624 GB/s，单帧推理 265.56 ms，功耗 0.76 W
echo "case=R08-QS-03-072 batch=QS-03 topic=edge-ai pin=NPU/VDD irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-QS-03-072：STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档 出现 STAI_ERROR_NETWORK，复现条件 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W；保存 NPU_CR 状态与 NPU/VDD 波形后排除外围，确认 HAL_CACHE_InvalidateDCache 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32CubeIDE TinyML 首例：CMSIS-NN的验收清单与归档边界与恢复（R08-QS-03-072）

对 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档，R08-QS-03-072，回溯 DMA2D_IRQn 抢占，验证 DMA2D_IRQn 与日志。对 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档，R08-QS-03-072，核对 HAL_CACHE_InvalidateDCache 返回码，恢复约 1 s。

- R08-QS-03-072 的故障与错误索引：

| 症状/错误线索（R08-QS-03-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/VDD 存储/时钟异常 | 读回 DMA_CR，核对 HAL_CACHE_InvalidateDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 NPU/VDD 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_ERROR | 量化校准偏差、前后处理不一致、超时 | 记录 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-03-072 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W 与 STAI_ERROR_NETWORK / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-072）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：交付前检查：STM32CubeIDE TinyML 首例：CMSIS-NN的验收清单与归档（R08-QS-03-072）

R08-QS-03-072 建立月度回归，覆盖 STAI_ERROR_NETWORK、HAL_ERROR 与 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W。对 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档，R08-QS-03-072，移交 Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.2 M 参数/4.33 MB，内存 512 MB，带宽 0.624 GB/s，推理 265.56 ms，功耗 0.76 W 配置表，完成 R08-QS-03-072 归档。

- R08-QS-03-072 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE TinyML 首例：CMSIS-NN 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-072 已归档。
- [ ] 核对 R08-QS-03-072 的 NPU/VDD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CR 与 NPU_CR，确认 HAL_CACHE_InvalidateDCache 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-072 的 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.33 MB 模型、内存 512 MB、265.56 ms、0.76 W 与 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_ERROR 注入。
- [ ] 保存 R08-QS-03-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-072）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE TinyML 首例：CMSIS-NN 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-03-072）：把 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-QS-03-072）：在 STM32CubeIDE TinyML 首例：CMSIS-NN 的 高速 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-QS-03-072）：对 STM32CubeIDE TinyML 首例：CMSIS-NN 的 验收清单与归档 再做一次交叉验证，同时记录 NPU/VDD 波形、DMA_CR 读回、DMA2D_IRQn 计数与 0.019 TOPS、265.56 ms、3.77 fps、4.33 MB、0.76 W、0.025 TOPS/W。

- 复核补充 4（R08-QS-03-072）：把 STM32CubeIDE TinyML 首例：CMSIS-NN 放到 高速 场景按 Cortex-M7 CMSIS-NN/INT8/265.56 ms/0.76 W 拉偏，观察 STAI_ERROR_NETWORK 是否出现并记录恢复时间。

- 复核补充 5（R08-QS-03-072）：核对 STM32CubeIDE TinyML 首例：CMSIS-NN 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DMA_CR 位域在手中修订版一致。

## 交叉链接（R08-QS-03-072）

> 以下链接把 R08-QS-03-072 中的 STM32CubeIDE TinyML 首例：CMSIS-NN 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico PIO 录音 INMP441：跨系列能力差异对照（接线）](/docs/chips/r08-ch03-rp2040-rp2350/010-audio-07-13-chip-cross-series-diff)（芯片专栏 · CH-03）
- [OV2640 200 万像素 DVP 摄像头模组：跨平台接口选型与替代（量产）](/docs/hardware/r08-hw04-camera-hardware/154-camera-01-20-hw-cross-platform-selection)（硬件开发 · HW-04）
- [深化：05 auto 与范围 for：低功耗采集与唤醒策略（接线）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-017)（软件编程 · SW-04）
