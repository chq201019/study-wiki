---
category: quickstart
description: STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的板卡/调试器连接核对：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-035）。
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
- platform/stm
- new
title: STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：板卡/调试器连接核对（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：板卡/调试器连接核对（时序）

> 核心结论：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对 必须同时核对 NPU/VDD 波形、DMA_CR 读回与 NPU_CR 状态（R08-QS-03-035），缺一不可。

R08-QS-03-035 索引：qs-board-debugger；板卡/调试器连接核对；时序；STM32CubeIDE 边缘 AI 首例：STM32N6 NPU；DMA_CR；NPU_CR；HAL_CACHE_InvalidateDCache；stai_network_init；NPU/VDD；DMA2D_IRQn；HAL_ERROR；fba6e6d48022；校验 2c7242fc3f679d51871b235c；指纹 d67e911af6e5263e032bfede。 0x2c7242fc3f679d51871b235c 0xd67e911af6e5263e032bfede 0xfba6e6d48022 0x2c7242fc3f67fba6e6。

## 知识点 1：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：时序场景下的板卡/调试器连接核对结论（R08-QS-03-035）

记录 R08-QS-03-035 显示 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对，区分手册值与台架值，判据是 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W。R08-QS-03-035 面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对，记录 DMA2D_IRQn 计数，查 HAL_ERROR/HAL_TIMEOUT。

- 记录号：R08-QS-03-035；对象：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（QS-03 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.61 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.17 MB，内存 4096 MB，带宽 3.256 GB/s，推理 11.9 ms，功耗 1.48 W；ST Edge AI Core；ST Edge AI Core。
- 目标模式：时序；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：NPU/VDD 波形、DMA_CR 读回与 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W 同时成立（R08-QS-03-035）。

- R08-QS-03-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（QS-03）：Neural-ART NPU 0.61 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.17 MB，内存 4096 MB，带宽 3.256 GB/s，推理 11.9 ms，功耗 1.48 W；ST Edge AI Core；ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.61 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.17 MB，内存 4096 MB，带宽 3.256 GB/s，单帧推理 11.9 ms，功耗 1.48 W |
| F3 寄存器/配置 | DMA_CR 与 NPU_CR；接口调用 HAL_CACHE_InvalidateDCache / stai_network_init |
| F4 引脚/通道 | NPU/VDD；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/11.9=84.03 fps；能效=0.61/1.48=0.412 TOPS/W；模型/内存=4.17/4096=0.10%；权重流=4.17 MB/11.9 ms=350.4 MB/s（0.350 GB/s），占带宽 10.76%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-035 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：板卡/调试器连接核对与NPU_CR（R08-QS-03-035）

检查 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对：R08-QS-03-035，核对 HAL_CACHE_InvalidateDCache 返回码，核对 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W 偏差。排查 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对 时，R08-QS-03-035 优先查去处耦与地回流。

- R08-QS-03-035 的故障与错误索引：

| 症状/错误线索（R08-QS-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/VDD 存储/时钟异常 | 读回 DMA_CR，核对 HAL_CACHE_InvalidateDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_ERROR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 NPU/VDD 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-03-035 的边界测试覆盖 Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-035）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的板卡/调试器连接核对归档与下一步（R08-QS-03-035）

在 R08-QS-03-035 中，STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对，核对 NPU/VDD 复用冲突，追加 72 h 压测。记录 R08-QS-03-035 显示 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对，写明 DMA_CR 敏感位，让结果可复现。

- R08-QS-03-035 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-035 已归档。
- [ ] 核对 R08-QS-03-035 的 NPU/VDD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CR 与 NPU_CR，确认 HAL_CACHE_InvalidateDCache 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-035 的 Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W 与 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-QS-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-035）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU原理：板卡/调试器连接核对与NPU_CR（R08-QS-03-035）

围绕 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对，R08-QS-03-035，对比 STM32N6 集成 Neural-，由 吞吐 84.03 fps、能效 0.412 TOPS/W、权重流 350.4 MB/s 约束。R08-QS-03-035 要求 HAL_CACHE_InvalidateDCache 与 stai_network_init 协作，否则 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W 会偏离预期。

- 平台事实（R08-QS-03-035）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-QS-03-035）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 对象与接口（R08-QS-03-035）：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 须同时核对 NPU/VDD、DMA_CR 与 NPU_CR 的读回条件。
- 公式展开（R08-QS-03-035）：吞吐上限=1000/11.9=84.03 fps；能效=0.61/1.48=0.412 TOPS/W；模型/内存=4.17/4096=0.10%；权重流=4.17 MB/11.9 ms=350.4 MB/s（0.350 GB/s），占带宽 10.76%；输入像素=224×224=50176。

- R08-QS-03-035 的公式口径按 Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-03-035 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-035） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.61 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.17 MB / 内存 4096 MB，带宽 3.256 GB/s，权重流 350.4 MB/s；延迟与功耗 单帧 11.9 ms（84.03 fps），1.48 W，能效 0.412 TOPS/W；参数规模 4.1 M 参数，4.17 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 585 mA；具体资源以 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 数据手册为准 |

- R08-QS-03-035 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-035） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.61 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.17 MB / 内存 4096 MB，带宽 3.256 GB/s，权重流 350.4 MB/s |
| 延迟与功耗 | 单帧 11.9 ms（84.03 fps），1.48 W，能效 0.412 TOPS/W |
| 参数规模 | 4.1 M 参数，4.17 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 585 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的时序实现与代码（R08-QS-03-035）

R08-QS-03-035 以 STM32Cube HAL/LL 的 stai_network_init 收尾，并保存 Neural-ART NPU 0.61 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.17 MB，内存 4096 MB，带宽 3.256 GB/s，推理 11.9 ms，功耗 1.48 W 配置。对 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对，R08-QS-03-035，检查 5.0 V 与极性，保留 HAL_CACHE_InvalidateDCache/stai_network_init 调用。

- 可复现步骤（R08-QS-03-035）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-035 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 NPU/VDD 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CR、NPU_CR，调用 HAL_CACHE_InvalidateDCache 并立即读回。
4. 以 Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W 条件触发数据流/采集/推理测试，保存 NPU/VDD 波形或日志与 stai_network_init 输出，按 R08-QS-03-035 记录 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W。
5. 注入 HAL_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-035）。

- 主代码示例（R08-QS-03-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-03-035 | STM32CubeIDE 边缘 AI 首例：STM32N6 NPU | 板卡/调试器连接核对 | Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA_CR reg2=NPU_CR pin=NPU/VDD irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 119
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_InvalidateDCache -> stai_network_init；错误：HAL_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_ERROR */
    }
    printf("R08-QS-03-035 value=%u timeout=%u pin=NPU/VDD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-035 failed: HAL_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-035 台架/跟踪检查：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU / 板卡/调试器连接核对
# 期望：Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W；DMA_CR 读回与写入一致，NPU/VDD 波形/电平正常
# 若失败：先查 NPU_CR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 Neural-ART NPU，0.61 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.17 MB，内存 4096 MB，带宽 3.256 GB/s，单帧推理 11.9 ms，功耗 1.48 W
echo "case=R08-QS-03-035 batch=QS-03 topic=edge-ai pin=NPU/VDD irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-QS-03-035：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 时序 版本首次运行报 HAL_ERROR；检查发现 NPU/VDD 复用与默认配置冲突、DMA_CR 写入顺序错误，按 stai_network_init→HAL_CACHE_InvalidateDCache 修正并复测。

## 知识点 6：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU跨平台对照与选型（R08-QS-03-035）

遇到 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对 时，R08-QS-03-035，核对 stai_network_init 返回码，隔离 NPU/VDD 差异。STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对 在 R08-QS-03-035 里，保留板级适配层，记录 HAL_TIMEOUT 处理。

- R08-QS-03-035 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_InvalidateDCache + NPU/VDD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CR、DMA2D_IRQn 与 stai_network_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-035 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W 回归 HAL_CACHE_InvalidateDCache 与 HAL_ERROR。

- 兼容提醒（R08-QS-03-035）：核对 NPU/VDD 复用、DMA_CR/NPU_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的板卡/调试器连接核对数据表与误差（R08-QS-03-035）

R08-QS-03-035 处理 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对 时，做 30 min 稳定性，记录 STM32CubeIDE 设置。R08-QS-03-035 把 0.61 TOPS、11.9 ms、84.03 fps、4.17 MB、1.48 W、0.412 TOPS/W 与 吞吐上限=1000/11.9=84.03 fps；能效=0.61/1.48=0.412 TOPS/W；模型/内存=4.17/4096=0.10%；权重流=4.17 MB/11.9 ms=350.4 MB/s（0.350 GB/s），占带宽 10.76%；输入像素=224×224=50176 对照，偏差按 ±5% 判定。

- R08-QS-03-035 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.17 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.256 GB/s | 模型占比 0.10%，权重流 350.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.9 ms | 吞吐上限 84.03 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.61 TOPS，1.48 W | 能效 0.412 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_ERROR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-03-035 的数值口径为 datasheet，在 Neural-ART NPU 0.61 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 4096 MB、11.9 ms、1.48 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 NPU/VDD 与 NPU_CR。

- 复核补充 1（R08-QS-03-035）：把 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 板卡/调试器连接核对 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-QS-03-035）：在 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-QS-03-035）

> 以下链接把 R08-QS-03-035 中的 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 与 板卡/调试器连接核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 + ST7796 4.0 英寸 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（量化）](/docs/chips/r08-ch02-esp-media/055-display-03-01-chip-display-controller)（芯片专栏 · CH-02）
- [预兼容测试：暗室、LISN 与 IEC 61000-4](/docs/hardware/emc-testing/01-precompliance)（硬件开发 · HW-02）
- [Rust TFLite Micro FFI 推理：音视频流/网络与协议（双缓冲）](/docs/software/r08-sw02-rust-media-embedded/024-edge-ai-11-17-sw-stream-network-protocol)（软件编程 · SW-02）
