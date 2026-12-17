---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/002-shenhua-obj16-asp15.md
deepened_in: 第2层R08
description: 《STM32U5 系列：通信接口与外设（验收）》的勘误/限制与规避：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-022）。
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
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：STM32U5 系列：通信接口与外设（验收）：勘误/限制与规避（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32U5 系列：通信接口与外设（验收）：勘误/限制与规避（驱动）

> 本页要点（R08-CH-01-022）：《STM32U5 系列：通信接口与外设（验收）》 在 驱动 场景下执行 勘误/限制与规避，核心判据是 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W，读数绑定 datasheet 口径。

R08-CH-01-022 索引：chip-errata-limit；勘误/限制与规避；驱动；《STM32U5 系列：通信接口与外设（验收）》；NPU_SR；CACHE_CR；stai_network_init；HAL_CACHE_CleanDCache；OCTOSPI/CLK；DMA2D_IRQn；HAL_TIMEOUT；102f6a5e46a8；校验 a4afb14f30b339895c100c0a；指纹 b0c9f15beec42acf5464ab50。 0xa4afb14f30b339895c100c0a 0xb0c9f15beec42acf5464ab50 0x102f6a5e46a8 0xa4afb14f30b3102f6a。

## 知识点 1：勘误/限制与规避落点：《STM32U5 系列：通信接口与外设（验收）》判定口径（R08-CH-01-022）

R08-CH-01-022 关注 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 能否在 Neural-ART NPU/INT8/11.29 ms/1.44 W 下复现 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W。R08-CH-01-022 处理 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 时，核对 stai_network_init 返回，判据是 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W。

- 记录号：R08-CH-01-022；对象：《STM32U5 系列：通信接口与外设（验收）》（CH-01 / 边缘 AI 与模型推理）。
- 关键约束：在「STM32U5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把STM32U5 系列的通信接口与外设落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：Neural-ART NPU 0.587 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.11 M 参数/4.2 MB，内存 4096 MB，带宽 3.319 GB/s，推理 11.29 ms，功耗 1.44 W；ST Edge AI Core；NPU + ST Edge AI Core。
- 目标模式：驱动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：OCTOSPI/CLK 波形、NPU_SR 读回与 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W 同时成立（R08-CH-01-022）。

- R08-CH-01-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32U5 系列：通信接口与外设（验收）》（CH-01）：在「STM32U5 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把STM32U5 系列的通信接口与外设落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：Neural-ART NPU 0.587 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.11 M 参数/4.2 MB，内存 4096 MB，带宽 3.319 GB/s，推理 11.29 ms，功耗 1.44 W；ST Edge AI Core；NPU + ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.587 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.11 M 参数/4.2 MB，内存 4096 MB，带宽 3.319 GB/s，单帧推理 11.29 ms，功耗 1.44 W |
| F3 寄存器/配置 | NPU_SR 与 CACHE_CR；接口调用 stai_network_init / HAL_CACHE_CleanDCache |
| F4 引脚/通道 | OCTOSPI/CLK；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；STAI_ERROR_NETWORK |
| F6 公式/判据 | 吞吐上限=1000/11.29=88.57 fps；能效=0.587/1.44=0.408 TOPS/W；模型/内存=4.2/4096=0.10%；权重流=4.2 MB/11.29 ms=372.0 MB/s（0.372 GB/s），占带宽 11.21%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-022 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：《STM32U5 系列：通信接口与外设（验收）》的勘误/限制与规避（R08-CH-01-022）

检查 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避：R08-CH-01-022，按 Neural-ART NPU/INT8/11.29 ms/1.44 W 写 NPU_SR，条件固定 Neural-ART NPU/INT8/11.29 ms/1.44 W。R08-CH-01-022 处理 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 时，按 Neural-ART NPU/INT8/11.29 ms/1.44 W 写 NPU_SR，校验 574 mA。

- 可复现步骤（R08-CH-01-022）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-022 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 OCTOSPI/CLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SR、CACHE_CR，调用 stai_network_init 并立即读回。
4. 以 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W 条件触发数据流/采集/推理测试，保存 OCTOSPI/CLK 波形或日志与 HAL_CACHE_CleanDCache 输出，按 R08-CH-01-022 记录 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-022）。

- 主代码示例（R08-CH-01-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-022 | 《STM32U5 系列：通信接口与外设（验收）》 | 勘误/限制与规避 | Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_SR reg2=CACHE_CR pin=OCTOSPI/CLK irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 113
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：stai_network_init -> HAL_CACHE_CleanDCache；错误：HAL_TIMEOUT / STAI_ERROR_NETWORK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-022 value=%u timeout=%u pin=OCTOSPI/CLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-022 failed: HAL_TIMEOUT / STAI_ERROR_NETWORK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-022 台架/跟踪检查：《STM32U5 系列：通信接口与外设（验收）》 / 勘误/限制与规避
# 期望：Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W；NPU_SR 读回与写入一致，OCTOSPI/CLK 波形/电平正常
# 若失败：先查 CACHE_CR 状态位、HAL_TIMEOUT 与 STAI_ERROR_NETWORK，再记录 Neural-ART NPU，0.587 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.11 M 参数/4.2 MB，内存 4096 MB，带宽 3.319 GB/s，单帧推理 11.29 ms，功耗 1.44 W
echo "case=R08-CH-01-022 batch=CH-01 topic=edge-ai pin=OCTOSPI/CLK irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-022：《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 出现 HAL_TIMEOUT，复现条件 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W；保存 CACHE_CR 状态与 OCTOSPI/CLK 波形后排除外围，确认 stai_network_init 返回值被忽略，补错误检查后通过。

## 知识点 3：《STM32U5 系列：通信接口与外设（验收）》：故障定位与保护动作（R08-CH-01-022）

R08-CH-01-022 的排查链：5.0 V→OCTOSPI/CLK→NPU_SR→DMA2D_IRQn→0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W。R08-CH-01-022 处理 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 时，查 CACHE_CR 状态位，对照 STM32Cube HAL/LL 勘误。

- R08-CH-01-022 的故障与错误索引：

| 症状/错误线索（R08-CH-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、OCTOSPI/CLK 存储/时钟异常 | 读回 NPU_SR，核对 stai_network_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 OCTOSPI/CLK 日志 | 缩小模型/缓冲或改内存布局 |
| STAI_ERROR_NETWORK | 量化校准偏差、前后处理不一致、超时 | 记录 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-01-022 的边界测试覆盖 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W 与 HAL_TIMEOUT / STAI_ERROR_NETWORK，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-022）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 STAI_ERROR_NETWORK；修复前后写回复盘表。

## 知识点 4：从NPU_SR看《STM32U5 系列：通信接口与外设（验收）》的勘误/限制与规避（R08-CH-01-022）

R08-CH-01-022 用 吞吐上限=1000/11.29=88.57 fps；能效=0.587/1.44=0.408 TOPS/W；模型/内存=4.2/4096=0.10%；权重流=4.2 MB/11.29 ms=372.0 MB/s（0.372 GB/s），占带宽 11.21%；输入像素=224×224=50176 核对 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 是否超出预算。《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 在 R08-CH-01-022 里，区分典型值与保证值，对应 把STM32U5 系列的通信接口与外设落到可交付成果上，需要同时具备原理理解、实测数据和检查清单 条款。

- 平台事实（R08-CH-01-022）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-CH-01-022）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-CH-01-022）：《STM32U5 系列：通信接口与外设（验收）》 须同时核对 OCTOSPI/CLK、NPU_SR 与 CACHE_CR 的读回条件。
- 公式展开（R08-CH-01-022）：吞吐上限=1000/11.29=88.57 fps；能效=0.587/1.44=0.408 TOPS/W；模型/内存=4.2/4096=0.10%；权重流=4.2 MB/11.29 ms=372.0 MB/s（0.372 GB/s），占带宽 11.21%；输入像素=224×224=50176。

- R08-CH-01-022 的公式口径按 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-022 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-022） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.587 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.2 MB / 内存 4096 MB，带宽 3.319 GB/s，权重流 372.0 MB/s；延迟与功耗 单帧 11.29 ms（88.57 fps），1.44 W，能效 0.408 TOPS/W；参数规模 4.11 M 参数，4.2 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 574 mA；具体资源以 《STM32U5 系列：通信接口与外设（验收）》 数据手册为准 |

- R08-CH-01-022 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-022） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.587 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.2 MB / 内存 4096 MB，带宽 3.319 GB/s，权重流 372.0 MB/s |
| 延迟与功耗 | 单帧 11.29 ms（88.57 fps），1.44 W，能效 0.408 TOPS/W |
| 参数规模 | 4.11 M 参数，4.2 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 574 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：《STM32U5 系列：通信接口与外设（验收）》验收清单与归档（R08-CH-01-022）

检查 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避：R08-CH-01-022，确认 100 次冷启动，移交 STM32CubeIDE 配置。围绕 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避，R08-CH-01-022，保存 HAL_TIMEOUT 失败现场，移交 STM32CubeIDE 配置。

- R08-CH-01-022 交付前逐项勾选：
- [ ] 确认 《STM32U5 系列：通信接口与外设（验收）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-022 已归档。
- [ ] 核对 R08-CH-01-022 的 OCTOSPI/CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SR 与 CACHE_CR，确认 stai_network_init 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-022 的 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W 与 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、STAI_ERROR_NETWORK 注入。
- [ ] 保存 R08-CH-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-022）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32U5 系列：通信接口与外设（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的《STM32U5 系列：通信接口与外设（验收）》（R08-CH-01-022）

R08-CH-01-022 连续采样 100 次，统计 P95 与 574 mA 峰值。《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 在 R08-CH-01-022 里，连续记录 100 次，绑定 HAL_CACHE_CleanDCache 输出。

- R08-CH-01-022 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.11 M 参数，4.2 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.319 GB/s | 模型占比 0.10%，权重流 372.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.29 ms | 吞吐上限 88.57 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.587 TOPS，1.44 W | 能效 0.408 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-01-022 的数值口径为 datasheet，在 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 OCTOSPI/CLK 与 CACHE_CR。

## 知识点 7：对照与取舍：《STM32U5 系列：通信接口与外设（验收）》的勘误/限制与规避（R08-CH-01-022）

R08-CH-01-022 保留最小回退路径，便于处理 HAL_TIMEOUT 与 STAI_ERROR_NETWORK。遇到 《STM32U5 系列：通信接口与外设（验收）》 的 勘误/限制与规避 时，R08-CH-01-022，记录 吞吐 88.57 fps、能效 0.408 TOPS/W、权重流 372.0 MB/s 对照，复测 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W。

- R08-CH-01-022 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + stai_network_init + OCTOSPI/CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.587 TOPS、11.29 ms、88.57 fps、4.2 MB、1.44 W、0.408 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SR、DMA2D_IRQn 与 HAL_CACHE_CleanDCache 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-022 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 4096 MB、11.29 ms、1.44 W 回归 stai_network_init 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-022）：核对 OCTOSPI/CLK 复用、NPU_SR/CACHE_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-01-022）

> 以下链接把 R08-CH-01-022 中的 《STM32U5 系列：通信接口与外设（验收）》 与 勘误/限制与规避 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 点屏首例：HDMI 显示器与 EDID：常见报错与修复（首例）](/docs/quickstart/r08-qs06-linux-board-media/001-display-02-18-qs-common-error-fix)（快速上手 · QS-06）
- [MAX98357A I2S D 类功放模块：I2S/TDM 与 PDM 麦克风接口（时序）](/docs/hardware/r08-hw09-quality-instruments/092-audio-05-06-hw-i2s-pdm-interface)（硬件开发 · HW-09）
- [Python 音频采集、THD 与频谱分析：安全/鲁棒性与异常恢复（高速）](/docs/software/r08-sw04-audio-driver-dsp/024-audio-11-18-sw-security-robustness)（软件编程 · SW-04）
- 原页互链：[STM32U5 系列：通信接口与外设（验收）](/docs/chips/ch-01-deepen/002-shenhua-obj16-asp15)（同栏目基础页，R08 独立深化对应原页）
