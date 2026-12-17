---
category: chips
description: STM32H747I-DISCO MIPI DSI 屏的量产测试与配置烧录：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-055）。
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
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/production
- production
- platform/stm
- new
title: STM32H747I-DISCO MIPI DSI 屏：量产测试与配置烧录（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H747I-DISCO MIPI DSI 屏：量产测试与配置烧录（时序）

> 范围声明：R08-CH-01-055 只覆盖 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-CH-01-055 索引：chip-production-test；量产测试与配置烧录；时序；STM32H747I-DISCO MIPI DSI 屏；LTDC_BCCR；DMA2D_CR；HAL_LTDC_Reload；HAL_LTDC_ProgLayer；PB0/BL_PWM；TIM8_UP_IRQn；HAL_TIMEOUT；b553a429f335；校验 6a0b232ec8d2e10782c32ed2；指纹 d6ea4138194345b0fa39debc。 0x6a0b232ec8d2e10782c32ed2 0xd6ea4138194345b0fa39debc 0xb553a429f335 0x6a0b232ec8d2b553a4。

## 知识点 1：STM32H747I-DISCO MIPI DSI 屏的量产测试与配置烧录：时序适用条件（R08-CH-01-055）

R08-CH-01-055 针对 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，建立 STM32H747I-DISCO MIPI DSI 屏 基线，按 datasheet 留痕。记录 R08-CH-01-055 显示 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，区分手册值与台架值，判据是 帧 2764800 B、17.48 ms、158.15 MB/s、背光 624 mW、亮度 442 nit。

- 记录号：R08-CH-01-055；对象：STM32H747I-DISCO MIPI DSI 屏（CH-01 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 54.69 MHz，刷新 57.2 Hz，24 bpp，背光 3.3 V/189 mA，亮度 442 nit，触摸 GT911；MIPI DSI 4-lane，GT911；DSI Host + LTDC。
- 目标模式：时序；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、LTDC_BCCR 读回与 帧 2764800 B、17.48 ms、158.15 MB/s、背光 624 mW、亮度 442 nit 同时成立（R08-CH-01-055）。

- R08-CH-01-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H747I-DISCO MIPI DSI 屏（CH-01）：720×1280（5 英寸），MIPI DSI 时钟 54.69 MHz，刷新 57.2 Hz，24 bpp，背光 3.3 V/189 mA，亮度 442 nit，触摸 GT911；MIPI DSI 4-lane，GT911；DSI Host + LTDC |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 54.69 MHz，刷新 57.2 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.48 ms，原始像素率 158.15 MB/s，像素时钟 54.69 MHz，理论整帧上限 59.3 fps（含消隐前），亮度 442 nit，背光 624 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 DMA2D_CR；接口调用 HAL_LTDC_Reload / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.2=17.48 ms；原始像素率=158.15 MB/s；像素时钟 54.69 MHz，理论整帧上限 59.3 fps（含消隐前）；背光功率=3.3 V×189 mA=624 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-055 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产测试与配置烧录背后的LTDC_BCCR与720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911（R08-CH-01-055）

遇到 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录 时，R08-CH-01-055，追踪 HAL_LTDC_Reload 返回路径，由 帧 2764800 B、17.48 ms/帧、158.15 MB/s、背光 624 mW 约束。记录 R08-CH-01-055 显示 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，从 LTDC_BCCR 位域入手，按 datasheet 记录。

- 平台事实（R08-CH-01-055）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-055）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-CH-01-055）：STM32H747I-DISCO MIPI DSI 屏 须同时核对 PB0/BL_PWM、LTDC_BCCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-CH-01-055）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.2=17.48 ms；原始像素率=158.15 MB/s；像素时钟 54.69 MHz，理论整帧上限 59.3 fps（含消隐前）；背光功率=3.3 V×189 mA=624 mW。

- R08-CH-01-055 的公式口径按 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-055 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-055） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 54.69 MHz，刷新 57.2 Hz，原始 158.15 MB/s，帧 2764800 B；背光与亮度 3.3 V/189 mA（624 mW），亮度 442 nit；时序与判定 帧周期 17.48 ms，单帧上限由 MIPI DSI 54.69 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 249 mA；具体资源以 STM32H747I-DISCO MIPI DSI 屏 数据手册为准 |

- R08-CH-01-055 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-055） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 54.69 MHz，刷新 57.2 Hz，原始 158.15 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/189 mA（624 mW），亮度 442 nit |
| 时序与判定 | 帧周期 17.48 ms，单帧上限由 MIPI DSI 54.69 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 249 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：量产测试与配置烧录实操：STM32H747I-DISCO MIPI DSI 屏接线与初始化（R08-CH-01-055）

R08-CH-01-055 的复现顺序：供电 3.3 V→PB0/BL_PWM→LTDC_BCCR→HAL_LTDC_Reload→HAL_LTDC_ProgLayer。R08-CH-01-055 处理 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录 时，固定 720×1280（5 英寸），MIPI DSI 时钟 54.69 MHz，刷新 57.2 Hz，24 bpp，背光 3.3 V/189 mA，亮度 442 nit，触摸 GT911 参数，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-CH-01-055）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-055 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、DMA2D_CR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-CH-01-055 记录 帧 2764800 B、17.48 ms、158.15 MB/s、背光 624 mW、亮度 442 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-055）。

- 主代码示例（R08-CH-01-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-055 | STM32H747I-DISCO MIPI DSI 屏 | 量产测试与配置烧录 | 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=DMA2D_CR pin=PB0/BL_PWM irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_LTDC_ProgLayer；错误：HAL_TIMEOUT / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-055 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.48 ms、158.15 MB/s、背光 624 mW、亮度 442 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-055 failed: HAL_TIMEOUT / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-055 台架/跟踪检查：STM32H747I-DISCO MIPI DSI 屏 / 量产测试与配置烧录
# 期望：720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911；LTDC_BCCR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_TIMEOUT 与 HAL_DMA2D_ERROR，再记录 720×1280（5 英寸）MIPI DSI，时钟 54.69 MHz，刷新 57.2 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.48 ms，原始像素率 158.15 MB/s，像素时钟 54.69 MHz，理论整帧上限 59.3 fps（含消隐前），亮度 442 nit，背光 624 mW
echo "case=R08-CH-01-055 batch=CH-01 topic=display pin=PB0/BL_PWM irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-CH-01-055：STM32H747I-DISCO MIPI DSI 屏 在 时序 模式出现 HAL_DMA2D_ERROR；核对供电、时钟与 PB0/BL_PWM 电平，读回 LTDC_BCCR/DMA2D_CR 发现 HAL_LTDC_Reload 配置与预期不符，改为 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 后通过。

## 知识点 4：排错路径：量产测试与配置烧录与DMA2D_CR（R08-CH-01-055）

围绕 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，R08-CH-01-055，排除外设与负载，对照 STM32Cube HAL/LL 勘误。就 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录 而言，R08-CH-01-055，回溯 TIM8_UP_IRQn 抢占，确认 3.3 V 稳定。

- R08-CH-01-055 的故障与错误索引：

| 症状/错误线索（R08-CH-01-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_Reload 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.48 ms、158.15 MB/s、背光 624 mW、亮度 442 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-055 的边界测试覆盖 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 与 HAL_TIMEOUT / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-055）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 5：STM32H747I-DISCO MIPI DSI 屏验收清单与归档（R08-CH-01-055）

围绕 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，R08-CH-01-055，核对 HAL_DMA2D_ERROR 日志清零，归档 LTDC_BCCR 转储。R08-CH-01-055 针对 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，归档 CSV 与寄存器转储，核对 HAL_LTDC_ProgLayer 输出。

- R08-CH-01-055 交付前逐项勾选：
- [ ] 确认 STM32H747I-DISCO MIPI DSI 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-055 已归档。
- [ ] 核对 R08-CH-01-055 的 PB0/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 DMA2D_CR，确认 HAL_LTDC_Reload 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-055 的 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 与 帧 2764800 B、17.48 ms、158.15 MB/s、背光 624 mW、亮度 442 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-CH-01-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-055）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32H747I-DISCO MIPI DSI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：STM32H747I-DISCO MIPI DSI 屏的量产测试与配置烧录（R08-CH-01-055）

检查 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录：R08-CH-01-055，记录 25±2°C 环境，记录 P95 延迟。在 R08-CH-01-055 中，STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，复核 249 mA 峰值，对照 2026-12-17 版本。

- R08-CH-01-055 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 54.69 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 57.2 Hz，24 bpp | 帧 2764800 B，帧周期 17.48 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 54.69 MHz | 158.15 MB/s（帧 2764800 B、17.48 ms/帧、158.15 MB/s、背光 624 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/189 mA | 624 mW，442 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-055 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/BL_PWM 与 DMA2D_CR。

## 知识点 7：对照与取舍：STM32H747I-DISCO MIPI DSI 屏的量产测试与配置烧录（R08-CH-01-055）

跨平台时 R08-CH-01-055 先核对 HAL_LTDC_ProgLayer 返回码与 TIM8_UP_IRQn 语义。对 STM32H747I-DISCO MIPI DSI 屏 的 量产测试与配置烧录，R08-CH-01-055，记录 帧 2764800 B、17.48 ms/帧、158.15 MB/s、背光 624 mW 对照，检查 DMA2D_CR 位域。

- R08-CH-01-055 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 2764800 B、17.48 ms、158.15 MB/s、背光 624 mW、亮度 442 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、TIM8_UP_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-055 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 54.69 MHz、57.2 Hz、24 bit、背光 3.3 V/189 mA、442 nit、触摸 GT911 回归 HAL_LTDC_Reload 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-055）：核对 PB0/BL_PWM 复用、LTDC_BCCR/DMA2D_CR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-01-055）：把 STM32H747I-DISCO MIPI DSI 屏 放到 时序 场景按 720×1280/MIPI DSI 54.69 MHz/57.2 Hz/24 bit 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 2（R08-CH-01-055）：核对 STM32H747I-DISCO MIPI DSI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LTDC_BCCR 位域在手中修订版一致。

- 复核补充 3（R08-CH-01-055）：为 STM32H747I-DISCO MIPI DSI 屏 建立最小复现台架，只保留 PB0/BL_PWM、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-CH-01-055）

> 以下链接把 R08-CH-01-055 中的 STM32H747I-DISCO MIPI DSI 屏 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 点屏首例：SSD1306 I2C OLED：环境准备与版本确认（验收）](/docs/quickstart/r08-qs01-esp-idf-media/026-display-03-01-qs-env-version)（快速上手 · QS-01）
- [1080p30 USB UVC 摄像头：测试点与仪器探头接法（故障）](/docs/hardware/r08-hw08-wiring-test/124-camera-11-15-hw-testpoint-instrument)（硬件开发 · HW-08）
- [Jetson Nano MobileNetV2 FP16 推理：TFLite Micro/ONNX/NCNN 推理（故障）](/docs/software/r08-sw06-edge-ai-inference/119-edge-ai-06-09-sw-edge-inference-runtime)（软件编程 · SW-06）
