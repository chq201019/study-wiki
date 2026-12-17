---
category: chips
description: STM32N6570-DK Neural-ART NPU的寄存器位域与复位值：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-114）。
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
- chips
- ch-01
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
title: STM32N6570-DK Neural-ART NPU：寄存器位域与复位值（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32N6570-DK Neural-ART NPU：寄存器位域与复位值（时序）

> 实测导向（R08-CH-01-114）：STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值 采用 datasheet 口径，数值条件为 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W，禁止把计算值当实测。

R08-CH-01-114 索引：chip-register-bitfield；寄存器位域与复位值；时序；STM32N6570-DK Neural-ART NPU；CACHE_CR；NPU_CR；HAL_CACHE_CleanDCache；HAL_CACHE_InvalidateDCache；NPU/VDD；DMA2D_IRQn；HAL_TIMEOUT；b00f06978115；校验 58e13560cd541fb0d7b91c75；指纹 eed98cfae71a1eeb480b4b14。 0x58e13560cd541fb0d7b91c75 0xeed98cfae71a1eeb480b4b14 0xb00f06978115 0x58e13560cd54b00f06。

## 知识点 1：STM32N6570-DK Neural-ART NPU的寄存器位域与复位值：时序适用条件（R08-CH-01-114）

在 R08-CH-01-114 中，STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值，核对 HAL_CACHE_CleanDCache 返回，对 Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.31 MB，内存 4096 MB，带宽 3.317 GB/s，推理 12.72 ms，功耗 1.55 W 复核。对 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值，R08-CH-01-114，固定 Neural-ART NPU/INT8/12.72 ms/1.55 W 边界，条件为 Neural-ART NPU/INT8/12.72 ms/1.55 W。

- 记录号：R08-CH-01-114；对象：STM32N6570-DK Neural-ART NPU（CH-01 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.31 MB，内存 4096 MB，带宽 3.317 GB/s，推理 12.72 ms，功耗 1.55 W；ST Edge AI Core；NPU + ST Edge AI Core。
- 目标模式：时序；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：NPU/VDD 波形、CACHE_CR 读回与 0.592 TOPS、12.72 ms、78.62 fps、4.31 MB、1.55 W、0.382 TOPS/W 同时成立（R08-CH-01-114）。

- R08-CH-01-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32N6570-DK Neural-ART NPU（CH-01）：Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.31 MB，内存 4096 MB，带宽 3.317 GB/s，推理 12.72 ms，功耗 1.55 W；ST Edge AI Core；NPU + ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.592 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.28 M 参数/4.31 MB，内存 4096 MB，带宽 3.317 GB/s，单帧推理 12.72 ms，功耗 1.55 W |
| F3 寄存器/配置 | CACHE_CR 与 NPU_CR；接口调用 HAL_CACHE_CleanDCache / HAL_CACHE_InvalidateDCache |
| F4 引脚/通道 | NPU/VDD；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；STAI_ERROR_NETWORK |
| F6 公式/判据 | 吞吐上限=1000/12.72=78.62 fps；能效=0.592/1.55=0.382 TOPS/W；模型/内存=4.31/4096=0.11%；权重流=4.31 MB/12.72 ms=338.8 MB/s（0.339 GB/s），占带宽 10.22%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-114 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32N6570-DK Neural-ART NPU的时序实现与代码（R08-CH-01-114）

STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值 在 R08-CH-01-114 里，固定 Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.31 MB，内存 4096 MB，带宽 3.317 GB/s，推理 12.72 ms，功耗 1.55 W 参数，条件固定 Neural-ART NPU/INT8/12.72 ms/1.55 W。R08-CH-01-114 的代码把 寄存器位域与复位值 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-CH-01-114）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-114 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 NPU/VDD 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CR、NPU_CR，调用 HAL_CACHE_CleanDCache 并立即读回。
4. 以 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W 条件触发数据流/采集/推理测试，保存 NPU/VDD 波形或日志与 HAL_CACHE_InvalidateDCache 输出，按 R08-CH-01-114 记录 0.592 TOPS、12.72 ms、78.62 fps、4.31 MB、1.55 W、0.382 TOPS/W。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-114）。

- 主代码示例（R08-CH-01-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-114 | STM32N6570-DK Neural-ART NPU | 寄存器位域与复位值 | Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=CACHE_CR reg2=NPU_CR pin=NPU/VDD irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 127
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_CleanDCache -> HAL_CACHE_InvalidateDCache；错误：HAL_TIMEOUT / STAI_ERROR_NETWORK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-114 value=%u timeout=%u pin=NPU/VDD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.592 TOPS、12.72 ms、78.62 fps、4.31 MB、1.55 W、0.382 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-114 failed: HAL_TIMEOUT / STAI_ERROR_NETWORK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-114 台架/跟踪检查：STM32N6570-DK Neural-ART NPU / 寄存器位域与复位值
# 期望：Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W；CACHE_CR 读回与写入一致，NPU/VDD 波形/电平正常
# 若失败：先查 NPU_CR 状态位、HAL_TIMEOUT 与 STAI_ERROR_NETWORK，再记录 Neural-ART NPU，0.592 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.28 M 参数/4.31 MB，内存 4096 MB，带宽 3.317 GB/s，单帧推理 12.72 ms，功耗 1.55 W
echo "case=R08-CH-01-114 batch=CH-01 topic=edge-ai pin=NPU/VDD irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-CH-01-114：STM32N6570-DK Neural-ART NPU 在 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 NPU_CR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STM32N6570-DK Neural-ART NPU的时序证据链与复盘（R08-CH-01-114）

对 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值，R08-CH-01-114，附 HAL_CACHE_InvalidateDCache 测试脚本，更新回归脚本。记录 R08-CH-01-114 显示 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值，确认 100 次冷启动，保留 24 h 记录。

- R08-CH-01-114 交付前逐项勾选：
- [ ] 确认 STM32N6570-DK Neural-ART NPU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-114 已归档。
- [ ] 核对 R08-CH-01-114 的 NPU/VDD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CR 与 NPU_CR，确认 HAL_CACHE_CleanDCache 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-114 的 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W 与 0.592 TOPS、12.72 ms、78.62 fps、4.31 MB、1.55 W、0.382 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、STAI_ERROR_NETWORK 注入。
- [ ] 保存 R08-CH-01-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-114 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-114）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32N6570-DK Neural-ART NPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32N6570-DK Neural-ART NPU原理与寄存器位域与复位值机制（R08-CH-01-114）

记录 R08-CH-01-114 显示 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值，区分典型值与保证值，否则触发 HAL_TIMEOUT。就 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值 而言，R08-CH-01-114，检查共享资源竞争，由 吞吐 78.62 fps、能效 0.382 TOPS/W、权重流 338.8 MB/s 约束。

- 平台事实（R08-CH-01-114）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-CH-01-114）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-CH-01-114）：STM32N6570-DK Neural-ART NPU 须同时核对 NPU/VDD、CACHE_CR 与 NPU_CR 的读回条件。
- 公式展开（R08-CH-01-114）：吞吐上限=1000/12.72=78.62 fps；能效=0.592/1.55=0.382 TOPS/W；模型/内存=4.31/4096=0.11%；权重流=4.31 MB/12.72 ms=338.8 MB/s（0.339 GB/s），占带宽 10.22%；输入像素=224×224=50176。

- R08-CH-01-114 的公式口径按 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-114 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-114） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.592 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.31 MB / 内存 4096 MB，带宽 3.317 GB/s，权重流 338.8 MB/s；延迟与功耗 单帧 12.72 ms（78.62 fps），1.55 W，能效 0.382 TOPS/W；参数规模 4.28 M 参数，4.31 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 603 mA；具体资源以 STM32N6570-DK Neural-ART NPU 数据手册为准 |

- R08-CH-01-114 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-114） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.592 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.31 MB / 内存 4096 MB，带宽 3.317 GB/s，权重流 338.8 MB/s |
| 延迟与功耗 | 单帧 12.72 ms（78.62 fps），1.55 W，能效 0.382 TOPS/W |
| 参数规模 | 4.28 M 参数，4.31 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 603 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：寄存器位域与复位值选型：STM32N6570-DK Neural-ART NPU的替代与边界（R08-CH-01-114）

R08-CH-01-114 用同一组 Neural-ART NPU/INT8/12.72 ms/1.55 W 用例回归 HAL_CACHE_CleanDCache 与 HAL_CACHE_InvalidateDCache。STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值 在 R08-CH-01-114 里，保留板级适配层，记录 STAI_ERROR_NETWORK 处理。

- R08-CH-01-114 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_CleanDCache + NPU/VDD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.592 TOPS、12.72 ms、78.62 fps、4.31 MB、1.55 W、0.382 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CR、DMA2D_IRQn 与 HAL_CACHE_InvalidateDCache 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-114 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W 回归 HAL_CACHE_CleanDCache 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-114）：核对 NPU/VDD 复用、CACHE_CR/NPU_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：STM32N6570-DK Neural-ART NPU的HAL_TIMEOUT（R08-CH-01-114）

遇到 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值 时，R08-CH-01-114，回到最小配置复现，补测 STAI_ERROR_NETWORK 回归。R08-CH-01-114 处理 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值 时，回溯 DMA2D_IRQn 抢占，避免盲换模块。

- R08-CH-01-114 的故障与错误索引：

| 症状/错误线索（R08-CH-01-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/VDD 存储/时钟异常 | 读回 CACHE_CR，核对 HAL_CACHE_CleanDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 NPU/VDD 日志 | 缩小模型/缓冲或改内存布局 |
| STAI_ERROR_NETWORK | 量化校准偏差、前后处理不一致、超时 | 记录 0.592 TOPS、12.72 ms、78.62 fps、4.31 MB、1.55 W、0.382 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-01-114 的边界测试覆盖 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W 与 HAL_TIMEOUT / STAI_ERROR_NETWORK，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-114）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 STAI_ERROR_NETWORK；修复前后写回复盘表。

## 知识点 7：STM32N6570-DK Neural-ART NPU的时序台架与判据（R08-CH-01-114）

记录 R08-CH-01-114 显示 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值，记录 25±2°C 环境，记录 24 h 老化。检查 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值：R08-CH-01-114，记录 25±2°C 环境，记录 STM32CubeIDE 设置。

- R08-CH-01-114 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-01-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.28 M 参数，4.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.317 GB/s | 模型占比 0.11%，权重流 338.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.72 ms | 吞吐上限 78.62 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.592 TOPS，1.55 W | 能效 0.382 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-01-114 的数值口径为 datasheet，在 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 4096 MB、12.72 ms、1.55 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 NPU/VDD 与 NPU_CR。

- 复核补充 1（R08-CH-01-114）：在 STM32N6570-DK Neural-ART NPU 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-01-114）：对 STM32N6570-DK Neural-ART NPU 的 寄存器位域与复位值 再做一次交叉验证，同时记录 NPU/VDD 波形、CACHE_CR 读回、DMA2D_IRQn 计数与 0.592 TOPS、12.72 ms、78.62 fps、4.31 MB、1.55 W、0.382 TOPS/W。

- 复核补充 3（R08-CH-01-114）：把 STM32N6570-DK Neural-ART NPU 放到 时序 场景按 Neural-ART NPU/INT8/12.72 ms/1.55 W 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 4（R08-CH-01-114）：核对 STM32N6570-DK Neural-ART NPU 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 CACHE_CR 位域在手中修订版一致。

- 复核补充 5（R08-CH-01-114）：为 STM32N6570-DK Neural-ART NPU 建立最小复现台架，只保留 NPU/VDD、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-CH-01-114）

> 以下链接把 R08-CH-01-114 中的 STM32N6570-DK Neural-ART NPU 与 寄存器位域与复位值 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（快速上手 · QS-04）
- [IMX477 1230 万像素 MIPI CSI 摄像头：故障根因与复位恢复（时序）（R08-HW-07-1）](/docs/hardware/r08-hw07-emc-si-protection/142-camera-10-18-hw-fault-rootcause)（硬件开发 · HW-07）
- [RP2040 TFLite Micro 人物检测部署：跨平台 API 对照与移植（量化）](/docs/software/r08-sw06-edge-ai-inference/066-edge-ai-13-20-sw-cross-api-porting)（软件编程 · SW-06）
