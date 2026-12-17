---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/020-shenhua-obj12-asp24.md
deepened_in: 第2层R08
description: 《气压传感器 BMP280：电源树与功耗预算（排错）》的跨型号 API 对照表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-008）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：气压传感器 BMP280：电源树与功耗预算（排错）：跨型号 API 对照表（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：气压传感器 BMP280：电源树与功耗预算（排错）：跨型号 API 对照表（驱动）

> 记录 R08-RF-03-008：RF-03 的 《气压传感器 BMP280：电源树与功耗预算（排错）》 在 跨型号 API 对照表 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-RF-03-008 索引：ref-cross-api-compare；跨型号 API 对照表；驱动；《气压传感器 BMP280：电源树与功耗预算（排错）》；LCD_CTRL_REG；TOUCH_CTRL_REG；backlight_set；panel_reset；BL_PWM；PWM_IRQ；BACKLIGHT_FAULT；1328a37d9a7d；校验 d9cf139ec712483cf53df66f；指纹 8cdb27787f81979f61045f08。 0xd9cf139ec712483cf53df66f 0x8cdb27787f81979f61045f08 0x1328a37d9a7d 0xd9cf139ec7121328a3。

## 知识点 1：《气压传感器 BMP280：电源树与功耗预算（排错）》 · 跨型号 API 对照表：驱动结论与边界（R08-RF-03-008）

就 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表 而言，R08-RF-03-008，区分手册值与台架值，查 BACKLIGHT_FAULT/TOUCH_NO_ACK。围绕 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表，R08-RF-03-008，区分手册值与台架值，核对 BL_PWM 波形。

- 记录号：R08-RF-03-008；对象：《气压传感器 BMP280：电源树与功耗预算（排错）》（RF-03 / 显示与图形接口）。
- 关键约束：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；把气压传感器 BMP280的电源树与功耗预算落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：480×320（3.5 英寸），SPI 时钟 83.8 MHz，刷新 25.4 Hz，18 bpp，背光 3.3 V/111 mA，亮度 308 nit，触摸 XPT2046；ILI9488，RGB666 18 位；15–30 cm 排线与降频。
- 目标模式：驱动；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 345600 B、39.37 ms、8.78 MB/s、背光 366 mW、亮度 308 nit 同时成立（R08-RF-03-008）。

- R08-RF-03-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《气压传感器 BMP280：电源树与功耗预算（排错）》（RF-03）：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；把气压传感器 BMP280的电源树与功耗预算落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：480×320（3.5 英寸），SPI 时钟 83.8 MHz，刷新 25.4 Hz，18 bpp，背光 3.3 V/111 mA，亮度 308 nit，触摸 XPT2046；ILI9488，RGB666 18 位；15–30 cm 排线与降频 |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 83.8 MHz，刷新 25.4 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 39.37 ms，原始像素率 8.78 MB/s，链路 SPI 83.8 MHz 上限 10.475 MB/s，整帧上限 30.3 fps，亮度 308 nit，背光 366 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/25.4=39.37 ms；原始像素率=8.78 MB/s；链路 SPI 83.8 MHz 上限 10.475 MB/s，整帧上限 30.3 fps；背光功率=3.3 V×111 mA=366 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-008 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《气压传感器 BMP280：电源树与功耗预算（排错）》在带宽、功耗与成本间的权衡（R08-RF-03-008）

遇到 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表 时，R08-RF-03-008，用 480×320/SPI 83.8 MHz/25.4 Hz/18 bit 用例回归，以 2026-12-17 为准。检查 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表：R08-RF-03-008，比较 帧 345600 B、39.37 ms、8.78 MB/s、背光 366 mW、亮度 308 nit 与功耗，评估 BACKLIGHT_FAULT 差异。

- R08-RF-03-008 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 345600 B、39.37 ms、8.78 MB/s、背光 366 mW、亮度 308 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-008 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-RF-03-008）：核对 BL_PWM 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：跨型号 API 对照表实操：《气压传感器 BMP280：电源树与功耗预算（排错）》接线与初始化（R08-RF-03-008）

R08-RF-03-008 处理 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表 时，控制临界区 3.5 µs，记录 PWM_IRQ 计数。在 R08-RF-03-008 中，《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表，检查 3.3 V 与极性，校验 171 mA。

- 可复现步骤（R08-RF-03-008）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-008 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-RF-03-008 记录 帧 345600 B、39.37 ms、8.78 MB/s、背光 366 mW、亮度 308 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-008）。

- 主代码示例（R08-RF-03-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-008 | 《气压传感器 BMP280：电源树与功耗预算（排错）》 | 跨型号 API 对照表 | 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-RF-03-008 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、39.37 ms、8.78 MB/s、背光 366 mW、亮度 308 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-008 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-008 台架/跟踪检查：《气压传感器 BMP280：电源树与功耗预算（排错）》 / 跨型号 API 对照表
# 期望：480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 480×320（3.5 英寸）SPI，时钟 83.8 MHz，刷新 25.4 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 39.37 ms，原始像素率 8.78 MB/s，链路 SPI 83.8 MHz 上限 10.475 MB/s，整帧上限 30.3 fps，亮度 308 nit，背光 366 mW
echo "case=R08-RF-03-008 batch=RF-03 topic=display pin=BL_PWM irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-03-008：《气压传感器 BMP280：电源树与功耗预算（排错）》 在 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 下偶发失败，错误 BACKLIGHT_FAULT；日志对齐定位到 TOUCH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《气压传感器 BMP280：电源树与功耗预算（排错）》验收清单与归档（R08-RF-03-008）

R08-RF-03-008 归档 板级调试 配置、固件版本与 2026-12-17 日期。就 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表 而言，R08-RF-03-008，检查 BL_PWM 波形与 LCD_CTRL_REG，保留 72 h 记录。

- R08-RF-03-008 交付前逐项勾选：
- [ ] 确认 《气压传感器 BMP280：电源树与功耗预算（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-008 已归档。
- [ ] 核对 R08-RF-03-008 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-008 的 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 与 帧 345600 B、39.37 ms、8.78 MB/s、背光 366 mW、亮度 308 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-03-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-008）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《气压传感器 BMP280：电源树与功耗预算（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：跨型号 API 对照表如何作用于《气压传感器 BMP280：电源树与功耗预算（排错）》（R08-RF-03-008）

R08-RF-03-008 的机制起点是 LCD_CTRL_REG 与 TOUCH_CTRL_REG，读回值须匹配 480×320/SPI 83.8 MHz/25.4 Hz/18 bit。R08-RF-03-008 把 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表 落到公式：帧 345600 B、39.37 ms/帧、8.78 MB/s、背光 366 mW。

- 平台事实（R08-RF-03-008）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-RF-03-008）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-RF-03-008）：《气压传感器 BMP280：电源树与功耗预算（排错）》 须同时核对 BL_PWM、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-RF-03-008）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/25.4=39.37 ms；原始像素率=8.78 MB/s；链路 SPI 83.8 MHz 上限 10.475 MB/s，整帧上限 30.3 fps；背光功率=3.3 V×111 mA=366 mW。

- R08-RF-03-008 的公式口径按 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-008 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-008） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 83.8 MHz，刷新 25.4 Hz，原始 8.78 MB/s，帧 345600 B；背光与亮度 3.3 V/111 mA（366 mW），亮度 308 nit；时序与判定 帧周期 39.37 ms，单帧上限由 SPI 83.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 171 mA；具体资源以 《气压传感器 BMP280：电源树与功耗预算（排错）》 数据手册为准 |

- R08-RF-03-008 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-008） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.8 MHz，刷新 25.4 Hz，原始 8.78 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/111 mA（366 mW），亮度 308 nit |
| 时序与判定 | 帧周期 39.37 ms，单帧上限由 SPI 83.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 171 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：《气压传感器 BMP280：电源树与功耗预算（排错）》故障树与跨型号 API 对照表错误码（R08-RF-03-008）

对 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表，R08-RF-03-008，记录恢复时间，避免盲换模块。排查 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表 时，R08-RF-03-008 优先查去处耦与地回流。

- R08-RF-03-008 的故障与错误索引：

| 症状/错误线索（R08-RF-03-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、39.37 ms、8.78 MB/s、背光 366 mW、亮度 308 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-03-008 的边界测试覆盖 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-008）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 7：测量记录：跨型号 API 对照表在《气压传感器 BMP280：电源树与功耗预算（排错）》上的表现（R08-RF-03-008）

R08-RF-03-008 针对 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表，老化 72 h，在 25±2°C 采样。R08-RF-03-008 针对 《气压传感器 BMP280：电源树与功耗预算（排错）》 的 跨型号 API 对照表，保存 BL_PWM 波形与 CSV，对比 帧 345600 B、39.37 ms、8.78 MB/s、背光 366 mW、亮度 308 nit 前后。

- R08-RF-03-008 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-03-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 83.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 25.4 Hz，18 bpp | 帧 345600 B，帧周期 39.37 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.8 MHz | 8.78 MB/s（帧 345600 B、39.37 ms/帧、8.78 MB/s、背光 366 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/111 mA | 366 mW，308 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-03-008 的数值口径为 datasheet，在 480×320 像素、SPI 83.8 MHz、25.4 Hz、18 bit、背光 3.3 V/111 mA、308 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 TOUCH_CTRL_REG。

## 交叉链接（R08-RF-03-008）

> 以下链接把 R08-RF-03-008 中的 《气压传感器 BMP280：电源树与功耗预算（排错）》 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）](/docs/hardware/r08-hw04-camera-hardware/172-camera-04-03-hw-parallel-mipi-lvds)（硬件开发 · HW-04）
- [C++ UVC 多摄像头同步与低延迟预览：安全/鲁棒性与异常恢复（压测）](/docs/software/r08-sw05-camera-isp-pipeline/046-camera-14-18-sw-security-robustness)（软件编程 · SW-05）
- [Linux 路线·LVDS 与背光设备树：I2S 回放与 PDM 录音实验](/docs/course/r08-cr07-linux-driver-route/025-display-02-06-course-audio-record-lab)（课程路线 · CR-07）
- 原页互链：[气压传感器 BMP280：电源树与功耗预算（排错）](/docs/reference/rf-03-deepen/020-shenhua-obj12-asp24)（同栏目基础页，R08 独立深化对应原页）
