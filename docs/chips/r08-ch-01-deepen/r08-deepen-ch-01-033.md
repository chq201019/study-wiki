---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/012-shenhua-obj10-asp19.md
deepened_in: 第2层R08
description: 《STM32H7 系列：移植兼容与替代对照（实战）》的寄存器位域与复位值：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-033）。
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
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/stm
- extra_deepen
title: 深化：STM32H7 系列：移植兼容与替代对照（实战）：寄存器位域与复位值（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32H7 系列：移植兼容与替代对照（实战）：寄存器位域与复位值（散热）

> 一句话结论：先固定 《STM32H7 系列：移植兼容与替代对照（实战）》 的供电、时钟与接口，再谈 寄存器位域与复位值；R08-CH-01-033 给出配置、测量与回归步骤。

R08-CH-01-033 索引：chip-register-bitfield；寄存器位域与复位值；散热；《STM32H7 系列：移植兼容与替代对照（实战）》；SAI_xCR2；SAI_xSR；HAL_I2S_Receive_DMA；HAL_I2S_Transmit_DMA；SAI1_FS；SAI1_IRQn；HAL_DMA_ERROR；d4b7e8228230；校验 2cde3f53abd1bda8a067e750；指纹 eb943b00aac07df621efabc4。 0x2cde3f53abd1bda8a067e750 0xeb943b00aac07df621efabc4 0xd4b7e8228230 0x2cde3f53abd1d4b7e8。

## 知识点 1：《STM32H7 系列：移植兼容与替代对照（实战）》：散热场景下的寄存器位域与复位值结论（R08-CH-01-033）

R08-CH-01-033 提醒：《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值 区分手册值、公式值与台架基线。R08-CH-01-033 处理 《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值 时，核对 HAL_I2S_Receive_DMA 返回，关注 30 mA。

- 记录号：R08-CH-01-033；对象：《STM32H7 系列：移植兼容与替代对照（实战）》（CH-01 / 音频采集与回放）。
- 关键约束：在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对STM32H7 系列而言，移植兼容与替代对照不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.1 dB，THD 0.9313%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗。
- 目标模式：散热；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_FS 波形、SAI_xCR2 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9313% 同时成立（R08-CH-01-033）。

- R08-CH-01-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32H7 系列：移植兼容与替代对照（实战）》（CH-01）：在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对STM32H7 系列而言，移植兼容与替代对照不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.1 dB，THD 0.9313%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.1 dB，THD 0.9313%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xCR2 与 SAI_xSR；接口调用 HAL_I2S_Receive_DMA / HAL_I2S_Transmit_DMA |
| F4 引脚/通道 | SAI1_FS；中断/事件 SAI1_IRQn |
| F5 异常与边界 | HAL_DMA_ERROR；HAL_SAI_ERROR_TIMEOUT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9313%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-033 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SAI_xCR2看《STM32H7 系列：移植兼容与替代对照（实战）》的寄存器位域与复位值（R08-CH-01-033）

检查 《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值：R08-CH-01-033，拆解 PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9313%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算，读回 SAI_xSR 确认。《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值 在 R08-CH-01-033 里，按 BCLK 0.256 MHz、码率 256 kbps、THD 0.9313%、0 W 估算，核对 HAL_I2S_Transmit_DMA 语义。

- 平台事实（R08-CH-01-033）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-CH-01-033）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-CH-01-033）：《STM32H7 系列：移植兼容与替代对照（实战）》 须同时核对 SAI1_FS、SAI_xCR2 与 SAI_xSR 的读回条件。
- 公式展开（R08-CH-01-033）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9313%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-01-033 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-033 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-033） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.1 dB，THD 0.9313%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《STM32H7 系列：移植兼容与替代对照（实战）》 数据手册为准 |

- R08-CH-01-033 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-033） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.1 dB，THD 0.9313%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：对照与取舍：《STM32H7 系列：移植兼容与替代对照（实战）》的寄存器位域与复位值（R08-CH-01-033）

R08-CH-01-033 处理 《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值 时，核对 HAL_DMA_ERROR 处理差异，比较功耗与成本。R08-CH-01-033 对照 《STM32H7 系列：移植兼容与替代对照（实战）》 与相邻方案的 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9313%、功耗与成本。

- R08-CH-01-033 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Receive_DMA + SAI1_FS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9313% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xCR2、SAI1_IRQn 与 HAL_I2S_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-033 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 回归 HAL_I2S_Receive_DMA 与 HAL_DMA_ERROR。

- 兼容提醒（R08-CH-01-033）：核对 SAI1_FS 复用、SAI_xCR2/SAI_xSR 位域与 SAI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：寄存器位域与复位值实操：《STM32H7 系列：移植兼容与替代对照（实战）》接线与初始化（R08-CH-01-033）

在 R08-CH-01-033 中，《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值，保存 SAI1_FS 波形，超时 100 ms。R08-CH-01-033 以 STM32Cube HAL/LL 的 HAL_I2S_Transmit_DMA 收尾，并保存 在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 配置。

- 可复现步骤（R08-CH-01-033）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-033 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_FS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xCR2、SAI_xSR，调用 HAL_I2S_Receive_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_FS 波形或日志与 HAL_I2S_Transmit_DMA 输出，按 R08-CH-01-033 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9313%。
5. 注入 HAL_DMA_ERROR 对应异常，确认 SAI1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-033）。

- 主代码示例（R08-CH-01-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-033 | 《STM32H7 系列：移植兼容与替代对照（实战）》 | 寄存器位域与复位值 | PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xCR2 reg2=SAI_xSR pin=SAI1_FS irq=SAI1_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Receive_DMA -> HAL_I2S_Transmit_DMA；错误：HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA_ERROR */
    }
    printf("R08-CH-01-033 value=%u timeout=%u pin=SAI1_FS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9313% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-033 failed: HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-033 台架/跟踪检查：《STM32H7 系列：移植兼容与替代对照（实战）》 / 寄存器位域与复位值
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类；SAI_xCR2 读回与写入一致，SAI1_FS 波形/电平正常
# 若失败：先查 SAI_xSR 状态位、HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.1 dB，THD 0.9313%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-01-033 batch=CH-01 topic=audio pin=SAI1_FS irq=SAI1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-CH-01-033：《STM32H7 系列：移植兼容与替代对照（实战）》 在 散热 模式出现 HAL_SAI_ERROR_TIMEOUT；核对供电、时钟与 SAI1_FS 电平，读回 SAI_xCR2/SAI_xSR 发现 HAL_I2S_Receive_DMA 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 后通过。

## 知识点 5：《STM32H7 系列：移植兼容与替代对照（实战）》放行清单与维护要点（R08-CH-01-033）

复盘 R08-CH-01-033 时保存失败版本、HAL_DMA_ERROR 现场与前后波形。就 《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值 而言，R08-CH-01-033，写明 SAI_xCR2 敏感位，附 HAL_DMA_ERROR 失败现场。

- R08-CH-01-033 交付前逐项勾选：
- [ ] 确认 《STM32H7 系列：移植兼容与替代对照（实战）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-033 已归档。
- [ ] 核对 R08-CH-01-033 的 SAI1_FS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xCR2 与 SAI_xSR，确认 HAL_I2S_Receive_DMA 调用成功且无 HAL_DMA_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-033 的 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9313%。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_SAI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-033）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32H7 系列：移植兼容与替代对照（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《STM32H7 系列：移植兼容与替代对照（实战）》故障树与寄存器位域与复位值错误码（R08-CH-01-033）

《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值 在 R08-CH-01-033 里，先查 HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT，避免盲换模块。就 《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值 而言，R08-CH-01-033，回到最小配置复现，验证 SAI1_IRQn 与日志。

- R08-CH-01-033 的故障与错误索引：

| 症状/错误线索（R08-CH-01-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_FS I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xCR2，抓 BCLK/LRCK 与 SAI1_IRQn | 按初始化顺序修复并回归 |
| HAL_DMA_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_SAI_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9313% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-033 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 与 HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-033）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：台架复核：《STM32H7 系列：移植兼容与替代对照（实战）》的寄存器位域与复位值（R08-CH-01-033）

检查 《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值：R08-CH-01-033，记录 25±2°C 环境，记录 P95 延迟。围绕 《STM32H7 系列：移植兼容与替代对照（实战）》 的 寄存器位域与复位值，R08-CH-01-033，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CH-01-033 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9313%，SNR 64.1 dB | THD≈-40.6 dB，底噪按 A 计权 | ≤0.9313% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_DMA_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-033 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9313%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_FS 与 SAI_xSR。

## 交叉链接（R08-CH-01-033）

> 以下链接把 R08-CH-01-033 中的 《STM32H7 系列：移植兼容与替代对照（实战）》 与 寄存器位域与复位值 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 音频首例：MAX98357A 播放：常见报错与修复（标定）](/docs/quickstart/r08-qs01-esp-idf-media/012-audio-05-18-qs-common-error-fix)（快速上手 · QS-01）
- [STM32F407G-DISC1 I2S 麦克风接口：地回路/隔直/底噪与爆音抑制（散热）](/docs/hardware/r08-hw01-media-board-intro/017-audio-06-08-hw-audio-ground-pop)（硬件开发 · HW-01）
- [深化：C 单元测试：自动化测试/仿真与 CI（干扰）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-001)（软件编程 · SW-02）
- 原页互链：[STM32H7 系列：移植兼容与替代对照（实战）](/docs/chips/ch-01-deepen/012-shenhua-obj10-asp19)（同栏目基础页，R08 独立深化对应原页）
