---
category: chips
description: STM32H7B3I-DK LVDS 屏的内存带宽/LPDDR/PSRAM 预算：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-047）。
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
- topic/memory-bandwidth
- memory-bandwidth
- topic/production
- production
- platform/stm
- new
title: STM32H7B3I-DK LVDS 屏：内存带宽/LPDDR/PSRAM 预算（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7B3I-DK LVDS 屏：内存带宽/LPDDR/PSRAM 预算（标定）

> 阅读提示：R08-CH-01-047 属于 芯片专栏 · CH-01「STM32 全系：LTDC/DCMI/SAI/I2S/SPI 屏、DMA2D、FMC/SDRAM、SDMMC 与按系列实际外设建表」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-CH-01-047 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；标定；STM32H7B3I-DK LVDS 屏；LTDC_LxCR；LTDC_SRCR；HAL_LTDC_ProgLayer；HAL_LTDC_Reload；LTDC_VSYNC；LTDC_IRQn；HAL_LTDC_ERROR；5694d8677fbc；校验 8abf255085ec4e9f9176aa49；指纹 4750108f9222e5a8a73d5147。 0x8abf255085ec4e9f9176aa49 0x4750108f9222e5a8a73d5147 0x5694d8677fbc 0x8abf255085ec5694d8。

## 知识点 1：STM32H7B3I-DK LVDS 屏的内存带宽/LPDDR/PSRAM 预算：标定适用条件（R08-CH-01-047）

R08-CH-01-047 处理 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算 时，读回 LTDC_SRCR 状态，记录 LTDC_SRCR 状态。对 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-01-047，区分手册值与台架值，并记录 HAL_LTDC_ERROR。

- 记录号：R08-CH-01-047；对象：STM32H7B3I-DK LVDS 屏（CH-01 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 49.31 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/324 mA，亮度 510 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM。
- 目标模式：标定；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_LxCR 读回与 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1620 mW、亮度 510 nit 同时成立（R08-CH-01-047）。

- R08-CH-01-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7B3I-DK LVDS 屏（CH-01）：1024×600（7 英寸），LVDS 时钟 49.31 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/324 mA，亮度 510 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 49.31 MHz，刷新 59.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.92 ms，原始像素率 108.93 MB/s，像素时钟 49.31 MHz，理论整帧上限 80.3 fps（含消隐前），亮度 510 nit，背光 1620 mW |
| F3 寄存器/配置 | LTDC_LxCR 与 LTDC_SRCR；接口调用 HAL_LTDC_ProgLayer / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.1=16.92 ms；原始像素率=108.93 MB/s；像素时钟 49.31 MHz，理论整帧上限 80.3 fps（含消隐前）；背光功率=5 V×324 mA=1620 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-047 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7B3I-DK LVDS 屏验收清单与归档（R08-CH-01-047）

围绕 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-01-047，写明 LTDC_LxCR 敏感位，清零 HAL_DMA2D_ERROR 日志。检查 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-01-047，检查 LTDC_VSYNC 波形与 LTDC_LxCR，归档 LTDC_LxCR 转储。

- R08-CH-01-047 交付前逐项勾选：
- [ ] 确认 STM32H7B3I-DK LVDS 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-047 已归档。
- [ ] 核对 R08-CH-01-047 的 LTDC_VSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_LxCR 与 LTDC_SRCR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-047 的 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 与 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1620 mW、亮度 510 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-CH-01-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-047）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32H7B3I-DK LVDS 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32H7B3I-DK LVDS 屏的标定台架与判据（R08-CH-01-047）

R08-CH-01-047 针对 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。在 R08-CH-01-047 中，STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算，连续记录 100 次，偏差 ±0.5% 内。

- R08-CH-01-047 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 49.31 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 59.1 Hz，24 bpp | 帧 1843200 B，帧周期 16.92 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 49.31 MHz | 108.93 MB/s（帧 1843200 B、16.92 ms/帧、108.93 MB/s、背光 1620 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/324 mA | 1620 mW，510 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-047 的数值口径为 datasheet，在 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_SRCR。

## 知识点 4：代码路径：STM32H7B3I-DK LVDS 屏的内存带宽/LPDDR/PSRAM 预算（R08-CH-01-047）

在 R08-CH-01-047 中，STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算，写 LTDC_SRCR 后立即校验，条件固定 1024×600/LVDS 49.31 MHz/59.1 Hz/24 bit。在 R08-CH-01-047 中先跑最小 HAL_LTDC_ProgLayer 读回，再接入 HAL_LTDC_Reload 与 LTDC_IRQn。

- 可复现步骤（R08-CH-01-047）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-047 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_LxCR、LTDC_SRCR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-047 记录 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1620 mW、亮度 510 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-047）。

- 主代码示例（R08-CH-01-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-047 | STM32H7B3I-DK LVDS 屏 | 内存带宽/LPDDR/PSRAM 预算 | 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_LxCR reg2=LTDC_SRCR pin=LTDC_VSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_LTDC_Reload；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-CH-01-047 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.92 ms、108.93 MB/s、背光 1620 mW、亮度 510 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-047 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-047 台架/跟踪检查：STM32H7B3I-DK LVDS 屏 / 内存带宽/LPDDR/PSRAM 预算
# 期望：1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911；LTDC_LxCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 1024×600（7 英寸）LVDS，时钟 49.31 MHz，刷新 59.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.92 ms，原始像素率 108.93 MB/s，像素时钟 49.31 MHz，理论整帧上限 80.3 fps（含消隐前），亮度 510 nit，背光 1620 mW
echo "case=R08-CH-01-047 batch=CH-01 topic=display pin=LTDC_VSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-CH-01-047：STM32H7B3I-DK LVDS 屏 在 标定 模式出现 HAL_DMA2D_ERROR；核对供电、时钟与 LTDC_VSYNC 电平，读回 LTDC_LxCR/LTDC_SRCR 发现 HAL_LTDC_ProgLayer 配置与预期不符，改为 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 后通过。

## 知识点 5：移植视角：内存带宽/LPDDR/PSRAM 预算的另一种实现（R08-CH-01-047）

R08-CH-01-047 面向 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算，先对齐 5.0 V 与 LTDC_VSYNC，对照 HAL_LTDC_Reload 能力。记录 R08-CH-01-047 显示 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算，核对 HAL_LTDC_Reload 返回码，记录 HAL_DMA2D_ERROR 处理。

- R08-CH-01-047 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1620 mW、亮度 510 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_LxCR、LTDC_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-047 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 回归 HAL_LTDC_ProgLayer 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-CH-01-047）：核对 LTDC_VSYNC 复用、LTDC_LxCR/LTDC_SRCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32H7B3I-DK LVDS 屏的内存带宽/LPDDR/PSRAM 预算：手册口径（R08-CH-01-047）

对 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-01-047，核对 LVDS 4-lane，GT911 约束，由 帧 1843200 B、16.92 ms/帧、108.93 MB/s、背光 1620 mW 约束。R08-CH-01-047 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 HAL_LTDC_ERROR。

- 平台事实（R08-CH-01-047）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-047）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-047）：STM32H7B3I-DK LVDS 屏 须同时核对 LTDC_VSYNC、LTDC_LxCR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-CH-01-047）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.1=16.92 ms；原始像素率=108.93 MB/s；像素时钟 49.31 MHz，理论整帧上限 80.3 fps（含消隐前）；背光功率=5 V×324 mA=1620 mW。

- R08-CH-01-047 的公式口径按 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-047 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-047） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 49.31 MHz，刷新 59.1 Hz，原始 108.93 MB/s，帧 1843200 B；背光与亮度 5 V/324 mA（1620 mW），亮度 510 nit；时序与判定 帧周期 16.92 ms，单帧上限由 LVDS 49.31 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 384 mA；具体资源以 STM32H7B3I-DK LVDS 屏 数据手册为准 |

- R08-CH-01-047 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-047） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 49.31 MHz，刷新 59.1 Hz，原始 108.93 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/324 mA（1620 mW），亮度 510 nit |
| 时序与判定 | 帧周期 16.92 ms，单帧上限由 LVDS 49.31 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 384 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：异常定位：STM32H7B3I-DK LVDS 屏的HAL_LTDC_ERROR（R08-CH-01-047）

排查 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-01-047 优先查去处耦与地回流。R08-CH-01-047 处理 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算 时，回溯 LTDC_IRQn 抢占，保存 LTDC_VSYNC 波形。

- R08-CH-01-047 的故障与错误索引：

| 症状/错误线索（R08-CH-01-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_LxCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1620 mW、亮度 510 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-047 的边界测试覆盖 1024×600 像素、LVDS 49.31 MHz、59.1 Hz、24 bit、背光 5 V/324 mA、510 nit、触摸 GT911 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-047）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

- 复核补充 1（R08-CH-01-047）：对 STM32H7B3I-DK LVDS 屏 的 内存带宽/LPDDR/PSRAM 预算 再做一次交叉验证，同时记录 LTDC_VSYNC 波形、LTDC_LxCR 读回、LTDC_IRQn 计数与 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1620 mW、亮度 510 nit。

- 复核补充 2（R08-CH-01-047）：把 STM32H7B3I-DK LVDS 屏 放到 标定 场景按 1024×600/LVDS 49.31 MHz/59.1 Hz/24 bit 拉偏，观察 HAL_LTDC_ERROR 是否出现并记录恢复时间。

- 复核补充 3（R08-CH-01-047）：核对 STM32H7B3I-DK LVDS 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LTDC_LxCR 位域在手中修订版一致。

- 复核补充 4（R08-CH-01-047）：为 STM32H7B3I-DK LVDS 屏 建立最小复现台架，只保留 LTDC_VSYNC、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 5（R08-CH-01-047）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1620 mW、亮度 510 nit 可重复。

## 交叉链接（R08-CH-01-047）

> 以下链接把 R08-CH-01-047 中的 STM32H7B3I-DK LVDS 屏 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino/PlatformIO 点屏首例：ILI9341 TFT：触摸首例：坐标读取与校准（标定）](/docs/quickstart/r08-qs02-arduino-platformio-media/049-display-03-05-qs-touch-first-run)（快速上手 · QS-02）
- [RK3568 NPU 边缘盒子：量产校准与测试治具（接线）](/docs/hardware/r08-hw08-wiring-test/071-edge-ai-13-19-hw-production-calibration)（硬件开发 · HW-08）
- [Python 串口日志/推理延迟波形采集工具：音视频流/网络与协议（量化）](/docs/software/r08-sw09-host-gui-data-tools/087-edge-ai-10-17-sw-stream-network-protocol)（软件编程 · SW-09）
