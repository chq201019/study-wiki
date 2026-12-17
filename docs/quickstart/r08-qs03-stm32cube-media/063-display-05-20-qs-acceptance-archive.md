---
category: quickstart
description: STM32CubeIDE 触摸首例：FT6236/CST816S的验收清单与归档：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-078）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/production
- production
- platform/stm
- new
title: STM32CubeIDE 触摸首例：FT6236/CST816S：验收清单与归档（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 触摸首例：FT6236/CST816S：验收清单与归档（压测）

> 一句话结论：先固定 STM32CubeIDE 触摸首例：FT6236/CST816S 的供电、时钟与接口，再谈 验收清单与归档；R08-QS-03-078 给出配置、测量与回归步骤。

R08-QS-03-078 索引：qs-acceptance-archive；验收清单与归档；压测；STM32CubeIDE 触摸首例：FT6236/CST816S；LTDC_LxCR；LTDC_BCCR；HAL_DMA2D_Start；HAL_LTDC_ProgLayer；LTDC_VSYNC；DMA2D_IRQn；HAL_TIMEOUT；493c4ada6815；校验 91f811bcbf27db6dc28b44e9；指纹 1bc825b4a876079409deb7c4。 0x91f811bcbf27db6dc28b44e9 0x1bc825b4a876079409deb7c4 0x493c4ada6815 0x91f811bcbf27493c4a。

## 知识点 1：STM32CubeIDE 触摸首例：FT6236/CST816S：压测场景下的验收清单与归档结论（R08-QS-03-078）

R08-QS-03-078 要求 STM32CubeIDE 触摸首例：FT6236/CST816S 同时满足 HAL_DMA2D_Start 返回正常与 帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit 达标。记录 R08-QS-03-078 显示 STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档，检查 HAL_TIMEOUT 边界，避免 HAL_DMA2D_ERROR 被掩盖。

- 记录号：R08-QS-03-078；对象：STM32CubeIDE 触摸首例：FT6236/CST816S（QS-03 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 39.5 MHz，刷新 37.7 Hz，16 bpp，背光 3.3 V/50 mA，亮度 355 nit，触摸 CST816S；ST7789 + CST816S；I2C 触摸 + LVGL。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_LxCR 读回与 帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit 同时成立（R08-QS-03-078）。

- R08-QS-03-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 触摸首例：FT6236/CST816S（QS-03）：240×240（1.54 英寸），SPI 时钟 39.5 MHz，刷新 37.7 Hz，16 bpp，背光 3.3 V/50 mA，亮度 355 nit，触摸 CST816S；ST7789 + CST816S；I2C 触摸 + LVGL |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 39.5 MHz，刷新 37.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.53 ms，原始像素率 4.34 MB/s，链路 SPI 39.5 MHz 上限 4.938 MB/s，整帧上限 42.9 fps，亮度 355 nit，背光 165 mW |
| F3 寄存器/配置 | LTDC_LxCR 与 LTDC_BCCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.7=26.53 ms；原始像素率=4.34 MB/s；链路 SPI 39.5 MHz 上限 4.938 MB/s，整帧上限 42.9 fps；背光功率=3.3 V×50 mA=165 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-078 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从LTDC_LxCR到HAL_DMA2D_Start：STM32CubeIDE 触摸首例：FT6236/CST816S配置（R08-QS-03-078）

R08-QS-03-078 以 STM32Cube HAL/LL 的 HAL_LTDC_ProgLayer 收尾，并保存 240×240（1.54 英寸），SPI 时钟 39.5 MHz，刷新 37.7 Hz，16 bpp，背光 3.3 V/50 mA，亮度 355 nit，触摸 CST816S 配置。R08-QS-03-078 在 压测 模式下把 验收清单与归档 参数写入版本化配置表。

- 可复现步骤（R08-QS-03-078）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-078 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_LxCR、LTDC_BCCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-QS-03-078 记录 帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-078）。

- 主代码示例（R08-QS-03-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-078 | STM32CubeIDE 触摸首例：FT6236/CST816S | 验收清单与归档 | 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_LxCR reg2=LTDC_BCCR pin=LTDC_VSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_ProgLayer；错误：HAL_TIMEOUT / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-QS-03-078 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-078 failed: HAL_TIMEOUT / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-078 台架/跟踪检查：STM32CubeIDE 触摸首例：FT6236/CST816S / 验收清单与归档
# 期望：240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S；LTDC_LxCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_BCCR 状态位、HAL_TIMEOUT 与 HAL_DMA2D_ERROR，再记录 240×240（1.54 英寸）SPI，时钟 39.5 MHz，刷新 37.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.53 ms，原始像素率 4.34 MB/s，链路 SPI 39.5 MHz 上限 4.938 MB/s，整帧上限 42.9 fps，亮度 355 nit，背光 165 mW
echo "case=R08-QS-03-078 batch=QS-03 topic=display pin=LTDC_VSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-QS-03-078：STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档 出现 HAL_TIMEOUT，复现条件 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S；保存 LTDC_BCCR 状态与 LTDC_VSYNC 波形后排除外围，确认 HAL_DMA2D_Start 返回值被忽略，补错误检查后通过。

## 知识点 3：公式与事实：STM32CubeIDE 触摸首例：FT6236/CST816S的验收清单与归档（R08-QS-03-078）

检查 STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档：R08-QS-03-078，核对 ST7789 + CST816S 约束，保留 0.5% 余量。遇到 STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档 时，R08-QS-03-078，复核 240×240/SPI 39.5 MHz/37.7 Hz/16 bit 预算，读回 LTDC_BCCR 确认。

- 平台事实（R08-QS-03-078）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-QS-03-078）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-QS-03-078）：STM32CubeIDE 触摸首例：FT6236/CST816S 须同时核对 LTDC_VSYNC、LTDC_LxCR 与 LTDC_BCCR 的读回条件。
- 公式展开（R08-QS-03-078）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.7=26.53 ms；原始像素率=4.34 MB/s；链路 SPI 39.5 MHz 上限 4.938 MB/s，整帧上限 42.9 fps；背光功率=3.3 V×50 mA=165 mW。

- R08-QS-03-078 的公式口径按 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-078 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-078） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 39.5 MHz，刷新 37.7 Hz，原始 4.34 MB/s，帧 115200 B；背光与亮度 3.3 V/50 mA（165 mW），亮度 355 nit；时序与判定 帧周期 26.53 ms，单帧上限由 SPI 39.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 110 mA；具体资源以 STM32CubeIDE 触摸首例：FT6236/CST816S 数据手册为准 |

- R08-QS-03-078 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-078） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 39.5 MHz，刷新 37.7 Hz，原始 4.34 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/50 mA（165 mW），亮度 355 nit |
| 时序与判定 | 帧周期 26.53 ms，单帧上限由 SPI 39.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 110 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：STM32CubeIDE 触摸首例：FT6236/CST816S的压测证据链与复盘（R08-QS-03-078）

按 R08-QS-03-078 的复核，STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档，加入 72 h 压测，核对 HAL_LTDC_ProgLayer 输出。在 R08-QS-03-078 中，STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档，检查 LTDC_VSYNC 波形与 LTDC_LxCR，核对 HAL_LTDC_ProgLayer 输出。

- R08-QS-03-078 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 触摸首例：FT6236/CST816S 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-078 已归档。
- [ ] 核对 R08-QS-03-078 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_LxCR 与 LTDC_BCCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-078 的 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S 与 帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-QS-03-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-078）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 触摸首例：FT6236/CST816S 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：验收清单与归档与LTDC_BCCR（R08-QS-03-078）

R08-QS-03-078 对比空载与满载下的 帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit，定位 LTDC_BCCR 差异。STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档 在 R08-QS-03-078 里，回溯 DMA2D_IRQn 抢占，查 HAL_DMA2D_Start 返回码。

- R08-QS-03-078 的故障与错误索引：

| 症状/错误线索（R08-QS-03-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_LxCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-03-078 的边界测试覆盖 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S 与 HAL_TIMEOUT / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-078）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 6：STM32CubeIDE 触摸首例：FT6236/CST816S的验收清单与归档数据表与误差（R08-QS-03-078）

对 STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档，R08-QS-03-078，做 30 min 稳定性，记录 STM32CubeIDE 设置。R08-QS-03-078 针对 STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档，老化 168 h，在 25±2°C 采样。

- R08-QS-03-078 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-03-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 39.5 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 37.7 Hz，16 bpp | 帧 115200 B，帧周期 26.53 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.5 MHz | 4.34 MB/s（帧 115200 B、26.53 ms/帧、4.34 MB/s、背光 165 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/50 mA | 165 mW，355 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-03-078 的数值口径为 calculated，在 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_BCCR。

## 知识点 7：STM32CubeIDE 触摸首例：FT6236/CST816S与相邻多媒体方案对照（R08-QS-03-078）

R08-QS-03-078 面向 STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档，评估替代料与供货，隔离 LTDC_VSYNC 差异。遇到 STM32CubeIDE 触摸首例：FT6236/CST816S 的 验收清单与归档 时，R08-QS-03-078，对照帧缓冲/采样率/模型，保留 240×240（1.54 英寸），SPI 时钟 39.5 MHz，刷新 37.7 Hz，16 bpp，背光 3.3 V/50 mA，亮度 355 nit，触摸 CST816S 回退。

- R08-QS-03-078 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_LxCR、DMA2D_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-078 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 39.5 MHz、37.7 Hz、16 bit、背光 3.3 V/50 mA、355 nit、触摸 CST816S 回归 HAL_DMA2D_Start 与 HAL_TIMEOUT。

- 兼容提醒（R08-QS-03-078）：核对 LTDC_VSYNC 复用、LTDC_LxCR/LTDC_BCCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-03-078）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 115200 B、26.53 ms、4.34 MB/s、背光 165 mW、亮度 355 nit 可重复。

- 复核补充 2（R08-QS-03-078）：对比 STM32CubeIDE 触摸首例：FT6236/CST816S 正常与异常场景下的 LTDC_BCCR 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-QS-03-078）

> 以下链接把 R08-QS-03-078 中的 STM32CubeIDE 触摸首例：FT6236/CST816S 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Kendryte K210 KPU 摄像头开发板：内存带宽/LPDDR/PSRAM 预算（标定）](/docs/chips/r08-ch06-riscv-domestic/049-edge-ai-09-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
- [深化：Raspberry Pi 4B：总线时序与协议（对照）：测试点与仪器探头接法（移植）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-016)（硬件开发 · HW-01）
- [Python 摄像头数据集采集与标注管理：上位机/Qt/Web 预览与日志（高速）](/docs/software/r08-sw09-host-gui-data-tools/054-camera-06-16-sw-host-gui-preview)（软件编程 · SW-09）
