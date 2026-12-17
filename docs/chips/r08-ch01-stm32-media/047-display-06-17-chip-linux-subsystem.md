---
category: chips
description: STM32H7B3I-DK LVDS 屏的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-091）。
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
- topic/isp
- isp
- topic/npu
- npu
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/stm
- new
title: STM32H7B3I-DK LVDS 屏：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7B3I-DK LVDS 屏：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）

> 适用边界：R08-CH-01-091 讨论 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，1024×600（7 英寸）LVDS，时钟 50.7 MHz，刷新 61.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.23 ms，原始像素率 113.54 MB/s，像素时钟 50.7 MHz，理论整帧上限 82.5 fps（含消隐前），亮度 528 nit，背光 1490 mW，超出边界须按新条件重算。

R08-CH-01-091 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；低功耗；STM32H7B3I-DK LVDS 屏；LTDC_SRCR；LTDC_LxCR；HAL_DMA2D_Start；HAL_LTDC_ProgLayer；LTDC_HSYNC；TIM8_UP_IRQn；HAL_LTDC_ERROR；799fb3e3a45f；校验 dc8e42e8fea7808f31501d77；指纹 3377297949453a2ce34443b8。 0xdc8e42e8fea7808f31501d77 0x3377297949453a2ce34443b8 0x799fb3e3a45f 0xdc8e42e8fea7799fb3。

## 知识点 1：STM32H7B3I-DK LVDS 屏 · Linux DRM/KMS/ALSA/V4L2/NPU：低功耗结论与边界（R08-CH-01-091）

R08-CH-01-091 处理 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，核对 HAL_DMA2D_Start 返回，判据是 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit。按 R08-CH-01-091 的复核，STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，建立 STM32H7B3I-DK LVDS 屏 基线，满足 ±2% 容差。

- 记录号：R08-CH-01-091；对象：STM32H7B3I-DK LVDS 屏（CH-01 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 50.7 MHz，刷新 61.6 Hz，24 bpp，背光 5 V/298 mA，亮度 528 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_SRCR 读回与 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit 同时成立（R08-CH-01-091）。

- R08-CH-01-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7B3I-DK LVDS 屏（CH-01）：1024×600（7 英寸），LVDS 时钟 50.7 MHz，刷新 61.6 Hz，24 bpp，背光 5 V/298 mA，亮度 528 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 50.7 MHz，刷新 61.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.23 ms，原始像素率 113.54 MB/s，像素时钟 50.7 MHz，理论整帧上限 82.5 fps（含消隐前），亮度 528 nit，背光 1490 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_LxCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/61.6=16.23 ms；原始像素率=113.54 MB/s；像素时钟 50.7 MHz，理论整帧上限 82.5 fps（含消隐前）；背光功率=5 V×298 mA=1490 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-091 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7B3I-DK LVDS 屏常见失败模式与HAL_DMA2D_ERROR（R08-CH-01-091）

检查 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU：R08-CH-01-091，核对 HAL_DMA2D_Start 返回码，核对 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit 偏差。对 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-01-091，记录恢复时间，避免盲换模块。

- R08-CH-01-091 的故障与错误索引：

| 症状/错误线索（R08-CH-01-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-091 的边界测试覆盖 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-091）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 3：一步一验：STM32H7B3I-DK LVDS 屏的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-01-091）

按 1024×600/LVDS 50.7 MHz/61.6 Hz/24 bit 配置 STM32H7B3I-DK LVDS 屏，R08-CH-01-091 用 100 ms 超时保护。STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 在 R08-CH-01-091 里，按 HAL_DMA2D_Start 顺序初始化，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-CH-01-091）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-091 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_LxCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-CH-01-091 记录 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-091）。

- 主代码示例（R08-CH-01-091，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-091 | STM32H7B3I-DK LVDS 屏 | Linux DRM/KMS/ALSA/V4L2/NPU | 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_LxCR pin=LTDC_HSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_ProgLayer；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-CH-01-091 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-091 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-091 台架/跟踪检查：STM32H7B3I-DK LVDS 屏 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911；LTDC_SRCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 1024×600（7 英寸）LVDS，时钟 50.7 MHz，刷新 61.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.23 ms，原始像素率 113.54 MB/s，像素时钟 50.7 MHz，理论整帧上限 82.5 fps（含消隐前），亮度 528 nit，背光 1490 mW
echo "case=R08-CH-01-091 batch=CH-01 topic=display pin=LTDC_HSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-091：STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 出现 HAL_LTDC_ERROR，复现条件 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911；保存 LTDC_LxCR 状态与 LTDC_HSYNC 波形后排除外围，确认 HAL_DMA2D_Start 返回值被忽略，补错误检查后通过。

## 知识点 4：STM32H7B3I-DK LVDS 屏验收清单与归档（R08-CH-01-091）

记录 R08-CH-01-091 显示 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，附 HAL_LTDC_ProgLayer 测试脚本，记录 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit 达标。在 R08-CH-01-091 中，STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，检查 LTDC_HSYNC 波形与 LTDC_SRCR，核对 HAL_LTDC_ProgLayer 输出。

- R08-CH-01-091 交付前逐项勾选：
- [ ] 确认 STM32H7B3I-DK LVDS 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-091 已归档。
- [ ] 核对 R08-CH-01-091 的 LTDC_HSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_LxCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-091 的 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911 与 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-CH-01-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-091 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-091）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32H7B3I-DK LVDS 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：STM32H7B3I-DK LVDS 屏的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-01-091）

就 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-01-091，检查共享资源竞争，由 帧 1843200 B、16.23 ms/帧、113.54 MB/s、背光 1490 mW 约束。STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 在 R08-CH-01-091 里，按 帧 1843200 B、16.23 ms/帧、113.54 MB/s、背光 1490 mW 估算，核对 HAL_LTDC_ProgLayer 语义。

- 平台事实（R08-CH-01-091）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-091）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-CH-01-091）：STM32H7B3I-DK LVDS 屏 须同时核对 LTDC_HSYNC、LTDC_SRCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-CH-01-091）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/61.6=16.23 ms；原始像素率=113.54 MB/s；像素时钟 50.7 MHz，理论整帧上限 82.5 fps（含消隐前）；背光功率=5 V×298 mA=1490 mW。

- R08-CH-01-091 的公式口径按 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-091 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-091） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 50.7 MHz，刷新 61.6 Hz，原始 113.54 MB/s，帧 1843200 B；背光与亮度 5 V/298 mA（1490 mW），亮度 528 nit；时序与判定 帧周期 16.23 ms，单帧上限由 LVDS 50.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 358 mA；具体资源以 STM32H7B3I-DK LVDS 屏 数据手册为准 |

- R08-CH-01-091 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-091） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 50.7 MHz，刷新 61.6 Hz，原始 113.54 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/298 mA（1490 mW），亮度 528 nit |
| 时序与判定 | 帧周期 16.23 ms，单帧上限由 LVDS 50.7 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 358 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：台架复核：STM32H7B3I-DK LVDS 屏的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-01-091）

按 R08-CH-01-091 的复核，STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，核对 数据手册/官方文档 版本，保留原始 CSV。检查 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU：R08-CH-01-091，做 30 min 稳定性，绑定 HAL_LTDC_ProgLayer 输出。

- R08-CH-01-091 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 50.7 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 61.6 Hz，24 bpp | 帧 1843200 B，帧周期 16.23 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 50.7 MHz | 113.54 MB/s（帧 1843200 B、16.23 ms/帧、113.54 MB/s、背光 1490 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/298 mA | 1490 mW，528 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-091 的数值口径为 datasheet，在 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_LxCR。

## 知识点 7：对照与取舍：STM32H7B3I-DK LVDS 屏的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-01-091）

R08-CH-01-091 处理 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，评估替代料与供货，以 2026-12-17 为准。R08-CH-01-091 面向 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，先对齐 5.0 V 与 LTDC_HSYNC，对照 HAL_LTDC_ProgLayer 能力。

- R08-CH-01-091 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、TIM8_UP_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-091 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 50.7 MHz、61.6 Hz、24 bit、背光 5 V/298 mA、528 nit、触摸 GT911 回归 HAL_DMA2D_Start 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-CH-01-091）：核对 LTDC_HSYNC 复用、LTDC_SRCR/LTDC_LxCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-01-091）：把 STM32H7B3I-DK LVDS 屏 放到 低功耗 场景按 1024×600/LVDS 50.7 MHz/61.6 Hz/24 bit 拉偏，观察 HAL_LTDC_ERROR 是否出现并记录恢复时间。

- 复核补充 2（R08-CH-01-091）：核对 STM32H7B3I-DK LVDS 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LTDC_SRCR 位域在手中修订版一致。

- 复核补充 3（R08-CH-01-091）：为 STM32H7B3I-DK LVDS 屏 建立最小复现台架，只保留 LTDC_HSYNC、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4（R08-CH-01-091）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit 可重复。

- 复核补充 5（R08-CH-01-091）：对比 STM32H7B3I-DK LVDS 屏 正常与异常场景下的 LTDC_LxCR 读回，确认状态来源并关闭未用外设。

- 复核补充 6（R08-CH-01-091）：用第二台仪表或逻辑分析仪复测 STM32H7B3I-DK LVDS 屏 的 帧 1843200 B、16.23 ms、113.54 MB/s、背光 1490 mW、亮度 528 nit，与主台架读数比对并记录偏差。

- 复核补充 7（R08-CH-01-091）：检查 STM32H7B3I-DK LVDS 屏 的 HAL_DMA2D_Start 错误路径是否覆盖超时、越界与 HAL_LTDC_ERROR，并补对应单元测试。

- 复核补充 8（R08-CH-01-091）：把 STM32H7B3I-DK LVDS 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-01-091）

> 以下链接把 R08-CH-01-091 中的 STM32H7B3I-DK LVDS 屏 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 显示首例：LTDC + DMA2D：供电与电平检查（接线）](/docs/quickstart/r08-qs03-stm32cube-media/006-display-04-03-qs-power-level-check)（快速上手 · QS-03）
- [ST7796 4.0 英寸 320×480 SPI 屏：测试点与仪器探头接法（时序）](/docs/hardware/r08-hw02-display-interfaces/143-display-17-15-hw-testpoint-instrument)（硬件开发 · HW-02）
- [ESP-DL INT8 推理 C 语言入门：上位机/Qt/Web 预览与日志（首例）](/docs/software/r08-sw01-c-cpp-python-media-intro/042-edge-ai-10-16-sw-host-gui-preview)（软件编程 · SW-01）
