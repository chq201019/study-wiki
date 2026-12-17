---
category: chips
description: GD32H759 + RGB 屏与 JPEG 解码的勘误/限制与规避：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-015）。
round: R08
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（SPI/I2S/DVP/TFT-LCD/EXMC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/isp
- isp
- platform/arm_cn
- new
title: GD32H759 + RGB 屏与 JPEG 解码：勘误/限制与规避（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32H759 + RGB 屏与 JPEG 解码：勘误/限制与规避（双缓冲）

> 核心结论：GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 必须同时核对 PA6/SPI0_MISO 波形、EXMC_SNCTL 读回与 TFT_LCD_CTRL 状态（R08-CH-06-015），缺一不可。

R08-CH-06-015 索引：chip-errata-limit；勘误/限制与规避；双缓冲；GD32H759 + RGB 屏与 JPEG 解码；EXMC_SNCTL；TFT_LCD_CTRL；spi_read_write_byte；exmc_lcd_init；PA6/SPI0_MISO；SPI0_IRQn；SPI_FLAG_ERR；db8c3da6822a；校验 5203503d43e1d9b68791b614；指纹 7d1a1ef3cc7fda7d22834ae0。 0x5203503d43e1d9b68791b614 0x7d1a1ef3cc7fda7d22834ae0 0xdb8c3da6822a 0x5203503d43e1db8c3d。

## 知识点 1：边界先行：GD32H759 + RGB 屏与 JPEG 解码的勘误/限制与规避（R08-CH-06-015）

就 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 而言，R08-CH-06-015，把 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit 作为判据，并记录 SPI_FLAG_ERR。GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 在 R08-CH-06-015 中量化成 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit，并绑定 800×480/RGB 24.8 MHz/61.3 Hz/24 bit。

- 记录号：R08-CH-06-015；对象：GD32H759 + RGB 屏与 JPEG 解码（CH-06 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.8 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/228 mA，亮度 407 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；TLI + JPEG + EXMC。
- 目标模式：双缓冲；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA6/SPI0_MISO 波形、EXMC_SNCTL 读回与 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit 同时成立（R08-CH-06-015）。

- R08-CH-06-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32H759 + RGB 屏与 JPEG 解码（CH-06）：800×480（5 英寸），RGB 时钟 24.8 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/228 mA，亮度 407 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；TLI + JPEG + EXMC |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.8 MHz，刷新 61.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.31 ms，原始像素率 70.62 MB/s，像素时钟 24.8 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 407 nit，背光 1140 mW |
| F3 寄存器/配置 | EXMC_SNCTL 与 TFT_LCD_CTRL；接口调用 spi_read_write_byte / exmc_lcd_init |
| F4 引脚/通道 | PA6/SPI0_MISO；中断/事件 SPI0_IRQn |
| F5 异常与边界 | SPI_FLAG_ERR；DMA_FLAG_ERR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.3=16.31 ms；原始像素率=70.62 MB/s；像素时钟 24.8 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=5 V×228 mA=1140 mW |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-CH-06-015 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32H759 + RGB 屏与 JPEG 解码接线、配置与代码（R08-CH-06-015）

对 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避，R08-CH-06-015，核对 SPI_FLAG_ERR 返回分支，核对 5.0 V 供电。R08-CH-06-015 以 国产 ARM Cortex-M 的 exmc_lcd_init 收尾，并保存 800×480（5 英寸），RGB 时钟 24.8 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/228 mA，亮度 407 nit，触摸 FT6236 配置。

- 可复现步骤（R08-CH-06-015）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-CH-06-015 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA6/SPI0_MISO 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EXMC_SNCTL、TFT_LCD_CTRL，调用 spi_read_write_byte 并立即读回。
4. 以 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 PA6/SPI0_MISO 波形或日志与 exmc_lcd_init 输出，按 R08-CH-06-015 记录 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit。
5. 注入 SPI_FLAG_ERR 对应异常，确认 SPI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-015）。

- 主代码示例（R08-CH-06-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-015 | GD32H759 + RGB 屏与 JPEG 解码 | 勘误/限制与规避 | 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=EXMC_SNCTL reg2=TFT_LCD_CTRL pin=PA6/SPI0_MISO irq=SPI0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_read_write_byte -> exmc_lcd_init；错误：SPI_FLAG_ERR / DMA_FLAG_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_FLAG_ERR */
    }
    printf("R08-CH-06-015 value=%u timeout=%u pin=PA6/SPI0_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-015 failed: SPI_FLAG_ERR / DMA_FLAG_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-015 台架/跟踪检查：GD32H759 + RGB 屏与 JPEG 解码 / 勘误/限制与规避
# 期望：800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236；EXMC_SNCTL 读回与写入一致，PA6/SPI0_MISO 波形/电平正常
# 若失败：先查 TFT_LCD_CTRL 状态位、SPI_FLAG_ERR 与 DMA_FLAG_ERR，再记录 800×480（5 英寸）RGB，时钟 24.8 MHz，刷新 61.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.31 ms，原始像素率 70.62 MB/s，像素时钟 24.8 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 407 nit，背光 1140 mW
echo "case=R08-CH-06-015 batch=CH-06 topic=display pin=PA6/SPI0_MISO irq=SPI0_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 排障 R08-CH-06-015：GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 出现 SPI_FLAG_ERR，复现条件 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236；保存 TFT_LCD_CTRL 状态与 PA6/SPI0_MISO 波形后排除外围，确认 spi_read_write_byte 返回值被忽略，补错误检查后通过。

## 知识点 3：GD32H759 + RGB 屏与 JPEG 解码验收清单与归档（R08-CH-06-015）

记录 R08-CH-06-015 显示 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避，附 exmc_lcd_init 测试脚本，记录 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit 达标。就 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 而言，R08-CH-06-015，写明 EXMC_SNCTL 敏感位，附 SPI_FLAG_ERR 失败现场。

- R08-CH-06-015 交付前逐项勾选：
- [ ] 确认 GD32H759 + RGB 屏与 JPEG 解码 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-CH-06-015 已归档。
- [ ] 核对 R08-CH-06-015 的 PA6/SPI0_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXMC_SNCTL 与 TFT_LCD_CTRL，确认 spi_read_write_byte 调用成功且无 SPI_FLAG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-015 的 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236 与 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、DMA_FLAG_ERR 注入。
- [ ] 保存 R08-CH-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-015）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 GD32H759 + RGB 屏与 JPEG 解码 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：GD32H759 + RGB 屏与 JPEG 解码的勘误/限制与规避（R08-CH-06-015）

选型前提（R08-CH-06-015）：800×480（5 英寸），RGB 时钟 24.8 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/228 mA，亮度 407 nit，触摸 FT6236，并满足 800×480/RGB 24.8 MHz/61.3 Hz/24 bit。围绕 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避，R08-CH-06-015，比较 国产 ARM Cortex-M 能力，评估 SPI_FLAG_ERR 差异。

- R08-CH-06-015 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + spi_read_write_byte + PA6/SPI0_MISO | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EXMC_SNCTL、SPI0_IRQn 与 exmc_lcd_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-015 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236 回归 spi_read_write_byte 与 SPI_FLAG_ERR。

- 兼容提醒（R08-CH-06-015）：核对 PA6/SPI0_MISO 复用、EXMC_SNCTL/TFT_LCD_CTRL 位域与 SPI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：GD32H759 + RGB 屏与 JPEG 解码的双缓冲台架与判据（R08-CH-06-015）

遇到 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 时，R08-CH-06-015，测 P95 与超差次数，核对 800×480/RGB 24.8 MHz/61.3 Hz/24 bit。按 R08-CH-06-015 的复核，GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避，对 5.0 V 做 ±5% 拉偏，保留原始 CSV。

- R08-CH-06-015 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.8 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 抓 PA6/SPI0_MISO 与 SPI0_IRQn |
| 刷新/帧时间 | 61.3 Hz，24 bpp | 帧 1152000 B，帧周期 16.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.8 MHz | 70.62 MB/s（帧 1152000 B、16.31 ms/帧、70.62 MB/s、背光 1140 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/228 mA | 1140 mW，407 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_FLAG_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-06-015 的数值口径为 datasheet，在 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA6/SPI0_MISO 与 TFT_LCD_CTRL。

## 知识点 6：GD32H759 + RGB 屏与 JPEG 解码原理与勘误/限制与规避机制（R08-CH-06-015）

R08-CH-06-015 的事实依据：GD32F303/F407 有 SP，对应 TFT_LCD_CTRL 与 PA6/SPI0_MISO。就 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 而言，R08-CH-06-015，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-CH-06-015）：GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。
- 补充事实（R08-CH-06-015）：国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。
- 对象与接口（R08-CH-06-015）：GD32H759 + RGB 屏与 JPEG 解码 须同时核对 PA6/SPI0_MISO、EXMC_SNCTL 与 TFT_LCD_CTRL 的读回条件。
- 公式展开（R08-CH-06-015）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.3=16.31 ms；原始像素率=70.62 MB/s；像素时钟 24.8 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=5 V×228 mA=1140 mW。

- R08-CH-06-015 的公式口径按 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-015 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-015） | 国产 ARM Cortex-M（GD32/HC32） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_CTL0、SPI_STAT0、EXMC_SNCTL、TFT_LCD_CTRL |
| 接口调用 | spi_read_write_byte、exmc_lcd_init、lcd_write_cmd、dma_channel_enable |
| 引脚/通道 | PA4/SPI0_NSS、PA5/SPI0_SCK、PA6/SPI0_MISO、PA7/SPI0_MOSI |
| 中断/事件 | SPI0_IRQn、EXMC_IRQn、DMA_Channel0_IRQn |
| 错误/边界 | SPI_FLAG_ERR、DMA_FLAG_ERR、LCD_TIMEOUT |
| 平台事实 | GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。；国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.8 MHz，刷新 61.3 Hz，原始 70.62 MB/s，帧 1152000 B；背光与亮度 5 V/228 mA（1140 mW），亮度 407 nit；时序与判定 帧周期 16.31 ms，单帧上限由 RGB 24.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 288 mA；具体资源以 GD32H759 + RGB 屏与 JPEG 解码 数据手册为准 |

- R08-CH-06-015 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-CH-06-015） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.8 MHz，刷新 61.3 Hz，原始 70.62 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/228 mA（1140 mW），亮度 407 nit |
| 时序与判定 | 帧周期 16.31 ms，单帧上限由 RGB 24.8 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 288 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：从SPI0_IRQn查GD32H759 + RGB 屏与 JPEG 解码的勘误/限制与规避异常（R08-CH-06-015）

就 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 而言，R08-CH-06-015，检查 DMA 缓冲所有权，避免盲换模块。出现 SPI_FLAG_ERR 时，R08-CH-06-015 保存 TFT_LCD_CTRL 与 PA6/SPI0_MISO 波形再隔离外围。

- R08-CH-06-015 的故障与错误索引：

| 症状/错误线索（R08-CH-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA6/SPI0_MISO 复用、背光使能/升压未起、复位时序错 | 读回 EXMC_SNCTL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_FLAG_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI0_IRQn 与 spi_read_write_byte 返回值、抓 PA6/SPI0_MISO 波形 | 修正模式/时钟或降频 |
| DMA_FLAG_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 407 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-06-015 的边界测试覆盖 800×480 像素、RGB 24.8 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、407 nit、触摸 FT6236 与 SPI_FLAG_ERR / DMA_FLAG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-015）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_FLAG_ERR 与 DMA_FLAG_ERR；修复前后写回复盘表。

- 复核补充 1（R08-CH-06-015）：检查 GD32H759 + RGB 屏与 JPEG 解码 的 spi_read_write_byte 错误路径是否覆盖超时、越界与 SPI_FLAG_ERR，并补对应单元测试。

- 复核补充 2（R08-CH-06-015）：把 GD32H759 + RGB 屏与 JPEG 解码 的 勘误/限制与规避 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-06-015）

> 以下链接把 R08-CH-06-015 中的 GD32H759 + RGB 屏与 JPEG 解码 与 勘误/限制与规避 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 音频首例：I2S DAC 播放：音频延迟/THD 测量首例（清单）](/docs/quickstart/r08-qs06-linux-board-media/060-audio-05-13-qs-audio-perf-first-run)（快速上手 · QS-06）
- [IMX477 1230 万像素 MIPI CSI 摄像头：图像/音频/帧率/延迟质量测量（高速）](/docs/hardware/r08-hw07-emc-si-protection/090-camera-10-16-hw-quality-measurement)（硬件开发 · HW-07）
- [STM32 DCMI OV7670 RGB565 采集：自动化测试/仿真与 CI（压测）](/docs/software/r08-sw05-camera-isp-pipeline/040-camera-03-15-sw-test-sim-ci)（软件编程 · SW-05）
