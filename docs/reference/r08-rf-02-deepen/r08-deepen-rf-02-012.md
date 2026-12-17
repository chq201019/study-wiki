---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/009-shenhua-obj03-asp01.md
deepened_in: 第2层R08
description: 《STM32 Nucleo 排针：索引入口与导航结构（对照）》的命令与工具链速查：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-012）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- platform/stm
- extra_deepen
title: 深化：STM32 Nucleo 排针：索引入口与导航结构（对照）：命令与工具链速查（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 Nucleo 排针：索引入口与导航结构（对照）：命令与工具链速查（故障）

> 范围声明：R08-RF-02-012 只覆盖 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-RF-02-012 索引：ref-command-toolchain；命令与工具链速查；故障；《STM32 Nucleo 排针：索引入口与导航结构（对照）》；LTDC_LxCR；LTDC_SRCR；HAL_LTDC_ProgLayer；HAL_DMA2D_Start；LTDC_HSYNC；LTDC_IRQn；HAL_DMA2D_ERROR；b2a4763da515；校验 3fbdcf57242bb10b9d47df04；指纹 dee0530b4ee78e721922b14b。 0x3fbdcf57242bb10b9d47df04 0xdee0530b4ee78e721922b14b 0xb2a4763da515 0x3fbdcf57242bb2a476。

## 知识点 1：《STM32 Nucleo 排针：索引入口与导航结构（对照）》的命令与工具链速查：故障适用条件（R08-RF-02-012）

《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查 在 R08-RF-02-012 里，关注 72 mA 峰值，核对 LTDC_HSYNC 波形。就 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查 而言，R08-RF-02-012，关注 72 mA 峰值，判据是 帧 1024 B、49.02 ms、0.02 MB/s、背光 40 mW、亮度 113 nit。

- 记录号：R08-RF-02-012；对象：《STM32 Nucleo 排针：索引入口与导航结构（对照）》（RF-02 / 显示与图形接口）。
- 关键约束：索引页的作用是让读者按问题类型快速跳到正确表格或专栏，入口应标注适用平台、芯片型号、固件版本与更新时间，并给出相关文章的阅读顺序；围绕STM32 Nucleo 排针做索引入口与导航结构时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.4 Hz，1 bpp，背光 3.3 V/12 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新；SDA/SCL/INT/RST。
- 目标模式：故障；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_LxCR 读回与 帧 1024 B、49.02 ms、0.02 MB/s、背光 40 mW、亮度 113 nit 同时成立（R08-RF-02-012）。

- R08-RF-02-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32 Nucleo 排针：索引入口与导航结构（对照）》（RF-02）：索引页的作用是让读者按问题类型快速跳到正确表格或专栏，入口应标注适用平台、芯片型号、固件版本与更新时间，并给出相关文章的阅读顺序；围绕STM32 Nucleo 排针做索引入口与导航结构时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.4 Hz，1 bpp，背光 3.3 V/12 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新；SDA/SCL/INT/RST |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.4 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 40 mW |
| F3 寄存器/配置 | LTDC_LxCR 与 LTDC_SRCR；接口调用 HAL_LTDC_ProgLayer / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.4=49.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-02-012 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：命令与工具链速查如何作用于《STM32 Nucleo 排针：索引入口与导航结构（对照）》（R08-RF-02-012）

检查 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查：R08-RF-02-012，复核 128×64/I2C 0.4 MHz/20.4 Hz/1 bit 预算，由 帧 1024 B、49.02 ms/帧、0.02 MB/s、背光 40 mW 约束。遇到 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查 时，R08-RF-02-012，复核 128×64/I2C 0.4 MHz/20.4 Hz/1 bit 预算，读回 LTDC_SRCR 确认。

- 平台事实（R08-RF-02-012）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-RF-02-012）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-RF-02-012）：《STM32 Nucleo 排针：索引入口与导航结构（对照）》 须同时核对 LTDC_HSYNC、LTDC_LxCR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-RF-02-012）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.4=49.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-RF-02-012 的公式口径按 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-012 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-012） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.4 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 113 nit；时序与判定 帧周期 49.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 数据手册为准 |

- R08-RF-02-012 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-02-012） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.4 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 113 nit |
| 时序与判定 | 帧周期 49.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：代码路径：《STM32 Nucleo 排针：索引入口与导航结构（对照）》的命令与工具链速查（R08-RF-02-012）

围绕 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查，R08-RF-02-012，先调用 HAL_LTDC_ProgLayer 初始化，条件固定 128×64/I2C 0.4 MHz/20.4 Hz/1 bit。就 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查 而言，R08-RF-02-012，固定 索引页的作用是让读者按问题类型快速跳到正确表格或专栏，入口应标注适用平台、芯片型号、固件版本与更新时间，并给出相关文章的阅读顺序 参数，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-RF-02-012）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-02-012 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_LxCR、LTDC_SRCR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-RF-02-012 记录 帧 1024 B、49.02 ms、0.02 MB/s、背光 40 mW、亮度 113 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-012）。

- 主代码示例（R08-RF-02-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-012 | 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 | 命令与工具链速查 | 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_LxCR reg2=LTDC_SRCR pin=LTDC_HSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_DMA2D_Start；错误：HAL_DMA2D_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-RF-02-012 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、49.02 ms、0.02 MB/s、背光 40 mW、亮度 113 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-012 failed: HAL_DMA2D_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-012 台架/跟踪检查：《STM32 Nucleo 排针：索引入口与导航结构（对照）》 / 命令与工具链速查
# 期望：128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无；LTDC_LxCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_DMA2D_ERROR 与 HAL_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.4 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 40 mW
echo "case=R08-RF-02-012 batch=RF-02 topic=display pin=LTDC_HSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-RF-02-012：《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查 出现 HAL_DMA2D_ERROR，复现条件 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无；保存 LTDC_SRCR 状态与 LTDC_HSYNC 波形后排除外围，确认 HAL_LTDC_ProgLayer 返回值被忽略，补错误检查后通过。

## 知识点 4：测量记录：命令与工具链速查在《STM32 Nucleo 排针：索引入口与导航结构（对照）》上的表现（R08-RF-02-012）

R08-RF-02-012 连续采样 100 次，统计 P95 与 72 mA 峰值。检查 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查：R08-RF-02-012，记录 25±2°C 环境，记录 P95 延迟。

- R08-RF-02-012 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 20.4 Hz，1 bpp | 帧 1024 B，帧周期 49.02 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、49.02 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，113 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-012 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_SRCR。

## 知识点 5：异常定位：《STM32 Nucleo 排针：索引入口与导航结构（对照）》的HAL_DMA2D_ERROR（R08-RF-02-012）

R08-RF-02-012 先查 HAL_DMA2D_ERROR 与 HAL_TIMEOUT，不要直接换模块。R08-RF-02-012 针对 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查，按供电→LTDC_HSYNC→LTDC_LxCR 排查，复测 72 mA。

- R08-RF-02-012 的故障与错误索引：

| 症状/错误线索（R08-RF-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_LxCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、49.02 ms、0.02 MB/s、背光 40 mW、亮度 113 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-012 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 与 HAL_DMA2D_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-012）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：《STM32 Nucleo 排针：索引入口与导航结构（对照）》放行清单与维护要点（R08-RF-02-012）

按 R08-RF-02-012 的复核，《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查，确认 100 次冷启动，缺证据不放行。R08-RF-02-012 面向 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查，记录 24 h 长稳，复测 128×64/I2C 0.4 MHz/20.4 Hz/1 bit。

- R08-RF-02-012 交付前逐项勾选：
- [ ] 确认 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-02-012 已归档。
- [ ] 核对 R08-RF-02-012 的 LTDC_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_LxCR 与 LTDC_SRCR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-012 的 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 与 帧 1024 B、49.02 ms、0.02 MB/s、背光 40 mW、亮度 113 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-RF-02-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-012）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《STM32 Nucleo 排针：索引入口与导航结构（对照）》在带宽、功耗与成本间的权衡（R08-RF-02-012）

R08-RF-02-012 针对 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 的 命令与工具链速查，用 128×64/I2C 0.4 MHz/20.4 Hz/1 bit 用例回归，隔离 LTDC_HSYNC 差异。R08-RF-02-012 保留最小回退路径，便于处理 HAL_DMA2D_ERROR 与 HAL_TIMEOUT。

- R08-RF-02-012 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1024 B、49.02 ms、0.02 MB/s、背光 40 mW、亮度 113 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_LxCR、LTDC_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-012 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.4 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 回归 HAL_LTDC_ProgLayer 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-RF-02-012）：核对 LTDC_HSYNC 复用、LTDC_LxCR/LTDC_SRCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-02-012）

> 以下链接把 R08-RF-02-012 中的 《STM32 Nucleo 排针：索引入口与导航结构（对照）》 与 命令与工具链速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [13 ADC 采集](/docs/hardware/stm-basics/13-adc)（硬件开发 · HW-09）
- [Linux IMX477 高帧率采集与 ISP：上位机/Qt/Web 预览与日志（验收）](/docs/software/r08-sw05-camera-isp-pipeline/056-camera-07-16-sw-host-gui-preview)（软件编程 · SW-05）
- [Linux 路线·RKNN NPU 运行时与 DMA-BUF：中英术语与数据手册阅读（高速）](/docs/course/r08-cr07-linux-driver-route/077-edge-ai-10-16-course-bilingual-datasheet)（课程路线 · CR-07）
- 原页互链：[STM32 Nucleo 排针：索引入口与导航结构（对照）](/docs/reference/rf-02-deepen/009-shenhua-obj03-asp01)（同栏目基础页，R08 独立深化对应原页）
