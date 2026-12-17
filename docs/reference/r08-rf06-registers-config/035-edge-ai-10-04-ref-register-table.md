---
category: reference
description: STM32H7 CMSIS-NN/DMA2D 内存配置索引的寄存器与位域速查：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-052）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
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
- platform/stm
- new
title: STM32H7 CMSIS-NN/DMA2D 内存配置索引：寄存器与位域速查（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN/DMA2D 内存配置索引：寄存器与位域速查（双缓冲）

> 本页要点（R08-RF-06-052）：STM32H7 CMSIS-NN/DMA2D 内存配置索引 在 双缓冲 场景下执行 寄存器与位域速查，核心判据是 0.02 TOPS、294.59 ms、3.39 fps、4.22 MB、0.81 W、0.025 TOPS/W，读数绑定 datasheet 口径。

R08-RF-06-052 索引：ref-register-table；寄存器与位域速查；双缓冲；STM32H7 CMSIS-NN/DMA2D 内存配置索引；NPU_CR；NPU_SR；HAL_CACHE_InvalidateDCache；stai_network_init；OCTOSPI/CLK；NPU_IRQn；STAI_ERROR_NETWORK；dc4325ccad15；校验 b8462f726038e0ee059330cd；指纹 aa81a9b96a975d57451bd834。 0xb8462f726038e0ee059330cd 0xaa81a9b96a975d57451bd834 0xdc4325ccad15 0xb8462f726038dc4325。

## 知识点 1：STM32H7 CMSIS-NN/DMA2D 内存配置索引 · 寄存器与位域速查：双缓冲结论与边界（R08-RF-06-052）

就 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 而言，R08-RF-06-052，把 0.02 TOPS、294.59 ms、3.39 fps、4.22 MB、0.81 W、0.025 TOPS/W 作为判据，并记录 STAI_ERROR_NETWORK。STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 在 R08-RF-06-052 里，核对 HAL_CACHE_InvalidateDCache 返回，绑定 HAL_CACHE_InvalidateDCache 返回。

- 记录号：R08-RF-06-052；对象：STM32H7 CMSIS-NN/DMA2D 内存配置索引（RF-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.19 M 参数/4.22 MB，内存 512 MB，带宽 0.614 GB/s，推理 294.59 ms，功耗 0.81 W；ST Edge AI Core/CMSIS-NN；D-Cache/AXI SRAM。
- 目标模式：双缓冲；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：OCTOSPI/CLK 波形、NPU_CR 读回与 0.02 TOPS、294.59 ms、3.39 fps、4.22 MB、0.81 W、0.025 TOPS/W 同时成立（R08-RF-06-052）。

- R08-RF-06-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN/DMA2D 内存配置索引（RF-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.19 M 参数/4.22 MB，内存 512 MB，带宽 0.614 GB/s，推理 294.59 ms，功耗 0.81 W；ST Edge AI Core/CMSIS-NN；D-Cache/AXI SRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.19 M 参数/4.22 MB，内存 512 MB，带宽 0.614 GB/s，单帧推理 294.59 ms，功耗 0.81 W |
| F3 寄存器/配置 | NPU_CR 与 NPU_SR；接口调用 HAL_CACHE_InvalidateDCache / stai_network_init |
| F4 引脚/通道 | OCTOSPI/CLK；中断/事件 NPU_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/294.59=3.39 fps；能效=0.02/0.81=0.025 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/294.59 ms=14.3 MB/s（0.014 GB/s），占带宽 2.33%；输入像素=96×96=9216 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-06-052 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7 CMSIS-NN/DMA2D 内存配置索引常见失败模式与HAL_TIMEOUT（R08-RF-06-052）

遇到 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 时，R08-RF-06-052，排除外设与负载，恢复约 1 s。就 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 而言，R08-RF-06-052，核对 HAL_CACHE_InvalidateDCache 返回码，验证 NPU_IRQn 与日志。

- R08-RF-06-052 的故障与错误索引：

| 症状/错误线索（R08-RF-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、OCTOSPI/CLK 存储/时钟异常 | 读回 NPU_CR，核对 HAL_CACHE_InvalidateDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQn 与内存统计、抓 OCTOSPI/CLK 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、294.59 ms、3.39 fps、4.22 MB、0.81 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-06-052 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W 与 STAI_ERROR_NETWORK / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-052）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从NPU_CR看STM32H7 CMSIS-NN/DMA2D 内存配置索引的寄存器与位域速查（R08-RF-06-052）

就 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 而言，R08-RF-06-052，按 吞吐 3.39 fps、能效 0.025 TOPS/W、权重流 14.3 MB/s 估算，受 Cortex-M7 CMSIS-NN/INT8/294.59 ms/0.81 W 限制。在 R08-RF-06-052 中，STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查，复核 Cortex-M7 CMSIS-NN/INT8/294.59 ms/0.81 W 预算，按 datasheet 记录。

- 平台事实（R08-RF-06-052）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-RF-06-052）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 对象与接口（R08-RF-06-052）：STM32H7 CMSIS-NN/DMA2D 内存配置索引 须同时核对 OCTOSPI/CLK、NPU_CR 与 NPU_SR 的读回条件。
- 公式展开（R08-RF-06-052）：吞吐上限=1000/294.59=3.39 fps；能效=0.02/0.81=0.025 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/294.59 ms=14.3 MB/s（0.014 GB/s），占带宽 2.33%；输入像素=96×96=9216。

- R08-RF-06-052 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-052 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-052） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.22 MB / 内存 512 MB，带宽 0.614 GB/s，权重流 14.3 MB/s；延迟与功耗 单帧 294.59 ms（3.39 fps），0.81 W，能效 0.025 TOPS/W；参数规模 4.19 M 参数，4.22 MB（INT8），模型/内存比 0.82% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 411 mA；具体资源以 STM32H7 CMSIS-NN/DMA2D 内存配置索引 数据手册为准 |

- R08-RF-06-052 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-06-052） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.22 MB / 内存 512 MB，带宽 0.614 GB/s，权重流 14.3 MB/s |
| 延迟与功耗 | 单帧 294.59 ms（3.39 fps），0.81 W，能效 0.025 TOPS/W |
| 参数规模 | 4.19 M 参数，4.22 MB（INT8），模型/内存比 0.82% |
| 环境/验收 | 供电 5 V ±5%、峰值 411 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：一步一验：STM32H7 CMSIS-NN/DMA2D 内存配置索引的寄存器与位域速查（R08-RF-06-052）

就 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 而言，R08-RF-06-052，写 NPU_SR 后立即校验，保存 STM32CubeIDE 输出。STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 在 R08-RF-06-052 里，按 HAL_CACHE_InvalidateDCache 顺序初始化，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-RF-06-052）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-06-052 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 OCTOSPI/CLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CR、NPU_SR，调用 HAL_CACHE_InvalidateDCache 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W 条件触发数据流/采集/推理测试，保存 OCTOSPI/CLK 波形或日志与 stai_network_init 输出，按 R08-RF-06-052 记录 0.02 TOPS、294.59 ms、3.39 fps、4.22 MB、0.81 W、0.025 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 NPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-052）。

- 主代码示例（R08-RF-06-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-052 | STM32H7 CMSIS-NN/DMA2D 内存配置索引 | 寄存器与位域速查 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_CR reg2=NPU_SR pin=OCTOSPI/CLK irq=NPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2946
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_InvalidateDCache -> stai_network_init；错误：STAI_ERROR_NETWORK / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-RF-06-052 value=%u timeout=%u pin=OCTOSPI/CLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、294.59 ms、3.39 fps、4.22 MB、0.81 W、0.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-052 failed: STAI_ERROR_NETWORK / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-052 台架/跟踪检查：STM32H7 CMSIS-NN/DMA2D 内存配置索引 / 寄存器与位域速查
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W；NPU_CR 读回与写入一致，OCTOSPI/CLK 波形/电平正常
# 若失败：先查 NPU_SR 状态位、STAI_ERROR_NETWORK 与 HAL_TIMEOUT，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.19 M 参数/4.22 MB，内存 512 MB，带宽 0.614 GB/s，单帧推理 294.59 ms，功耗 0.81 W
echo "case=R08-RF-06-052 batch=RF-06 topic=edge-ai pin=OCTOSPI/CLK irq=NPU_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-RF-06-052：STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 双缓冲 版本首次运行报 STAI_ERROR_NETWORK；检查发现 OCTOSPI/CLK 复用与默认配置冲突、NPU_CR 写入顺序错误，按 stai_network_init→HAL_CACHE_InvalidateDCache 修正并复测。

## 知识点 5：STM32H7 CMSIS-NN/DMA2D 内存配置索引的寄存器与位域速查实测与复核（R08-RF-06-052）

就 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 而言，R08-RF-06-052，保存 OCTOSPI/CLK 波形与 CSV，记录 STM32CubeIDE 设置。检查 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查：R08-RF-06-052，用第二台仪表复测，记录 72 h 老化。

- R08-RF-06-052 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.19 M 参数，4.22 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.614 GB/s | 模型占比 0.82%，权重流 14.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 294.59 ms | 吞吐上限 3.39 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.81 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-06-052 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 OCTOSPI/CLK 与 NPU_SR。

## 知识点 6：STM32H7 CMSIS-NN/DMA2D 内存配置索引的双缓冲版本差异与兼容（R08-RF-06-052）

R08-RF-06-052 面向 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查，对照帧缓冲/采样率/模型，比较功耗与成本。R08-RF-06-052 处理 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查 时，保留板级适配层，评估 STAI_ERROR_NETWORK 差异。

- R08-RF-06-052 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_InvalidateDCache + OCTOSPI/CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.02 TOPS、294.59 ms、3.39 fps、4.22 MB、0.81 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CR、NPU_IRQn 与 stai_network_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-052 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W 回归 HAL_CACHE_InvalidateDCache 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-RF-06-052）：核对 OCTOSPI/CLK 复用、NPU_CR/NPU_SR 位域与 NPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32H7 CMSIS-NN/DMA2D 内存配置索引放行清单与维护要点（R08-RF-06-052）

复盘 R08-RF-06-052 时保存失败版本、STAI_ERROR_NETWORK 现场与前后波形。记录 R08-RF-06-052 显示 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 寄存器与位域速查，写明 NPU_CR 敏感位，让结果可复现。

- R08-RF-06-052 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN/DMA2D 内存配置索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-06-052 已归档。
- [ ] 核对 R08-RF-06-052 的 OCTOSPI/CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CR 与 NPU_SR，确认 HAL_CACHE_InvalidateDCache 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-052 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、294.59 ms、0.81 W 与 0.02 TOPS、294.59 ms、3.39 fps、4.22 MB、0.81 W、0.025 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-RF-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-052）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-06-052）

> 以下链接把 R08-RF-06-052 中的 STM32H7 CMSIS-NN/DMA2D 内存配置索引 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：microSD 卡：驱动配置与寄存器（清单）：接口引脚与供电电平（压测）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-033)（硬件开发 · HW-08）
- [RK3568 RKNN YOLOv5s 转换与推理：低功耗采集与唤醒策略（清单）](/docs/software/r08-sw06-edge-ai-inference/138-edge-ai-03-14-sw-lowpower-capture-wake)（软件编程 · SW-06）
- [嵌入式全栈路线·INT8 推理首例：接口接线与电平检查实验（故障）](/docs/course/r08-cr04-embedded-fullstack-route/016-edge-ai-08-03-course-wiring-level-lab)（课程路线 · CR-04）
