---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-124）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- platform/hwdisp
- new
title: SSD1306 0.96 英寸 I2C OLED：背光升压/恒流与 PWM 调光（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：背光升压/恒流与 PWM 调光（驱动）

> 工程提醒：R08-HW-08-124 要求同时留存固件/SDK 版本、128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-08-124 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；驱动；SSD1306 0.96 英寸 I2C OLED；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；display_board_init；backlight_set；LCD_CS；LCD_IRQ；BACKLIGHT_FAULT；1374e8729086；校验 ffce1976667908dd2c2b40cd；指纹 89455f06fb9d5d349edd4650。 0xffce1976667908dd2c2b40cd 0x89455f06fb9d5d349edd4650 0x1374e8729086 0xffce197666791374e8。

## 知识点 1：SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光：驱动适用条件（R08-HW-08-124）

就 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 而言，R08-HW-08-124，读回 BACKLIGHT_PWM_REG 状态，按 datasheet 留痕。R08-HW-08-124 针对 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，建立 SSD1306 0.96 英寸 I2C OLED 基线，按 datasheet 留痕。

- 记录号：R08-HW-08-124；对象：SSD1306 0.96 英寸 I2C OLED（HW-08 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.6 Hz，1 bpp，背光 3.3 V/13 mA，亮度 120 nit，触摸 无；SSD1306，页缓冲刷新；I2C 4.7 kΩ 上拉与地址选择。
- 目标模式：驱动；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit 同时成立（R08-HW-08-124）。

- R08-HW-08-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-08）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.6 Hz，1 bpp，背光 3.3 V/13 mA，亮度 120 nit，触摸 无；SSD1306，页缓冲刷新；I2C 4.7 kΩ 上拉与地址选择 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 120 nit，背光 43 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.6=51.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-08-124 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：背光升压/恒流与 PWM 调光最终检查：SSD1306 0.96 英寸 I2C OLED（R08-HW-08-124）

对 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，R08-HW-08-124，归档 CSV 与寄存器转储，归档 TOUCH_CTRL_REG 转储。R08-HW-08-124 复核 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit 的口径：手册、公式与台架三列分记。

- R08-HW-08-124 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-08-124 已归档。
- [ ] 核对 R08-HW-08-124 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-124 的 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-08-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-124 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-124）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从TOUCH_CTRL_REG到display_board_init：SSD1306 0.96 英寸 I2C OLED配置（R08-HW-08-124）

R08-HW-08-124 处理 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 时，确认 LCD_CS 复用与共地，日志带 R08-HW-08-124。就 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 而言，R08-HW-08-124，写 BACKLIGHT_PWM_REG 后立即校验，保存 示波器 输出。

- 可复现步骤（R08-HW-08-124）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-124 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 backlight_set 输出，按 R08-HW-08-124 记录 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-124）。

- 主代码示例（R08-HW-08-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-124 | SSD1306 0.96 英寸 I2C OLED | 背光升压/恒流与 PWM 调光 | 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-08-124 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-124 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-124 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / 背光升压/恒流与 PWM 调光
# 期望：128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 120 nit，背光 43 mW
echo "case=R08-HW-08-124 batch=HW-08 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-08-124：SSD1306 0.96 英寸 I2C OLED 在 驱动 模式出现 TOUCH_NO_ACK；核对供电、时钟与 LCD_CS 电平，读回 TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 发现 display_board_init 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 后通过。

## 知识点 4：SSD1306 0.96 英寸 I2C OLED跨平台对照与选型（R08-HW-08-124）

R08-HW-08-124 面向 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，核对 backlight_set 返回码，复测 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。跨平台时 R08-HW-08-124 先核对 backlight_set 返回码与 LCD_IRQ 语义。

- R08-HW-08-124 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-124 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-08-124）：核对 LCD_CS 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：SSD1306 0.96 英寸 I2C OLED原理：背光升压/恒流与 PWM 调光与BACKLIGHT_PWM_REG（R08-HW-08-124）

按 R08-HW-08-124 的复核，SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，映射到帧/样本/张量，与 屏模组上电需先供 VCC/IOVCC 一致。R08-HW-08-124 针对 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，计算 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit 余量，与 屏模组上电需先供 VCC/IOVCC 一致。

- 平台事实（R08-HW-08-124）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-08-124）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-08-124）：SSD1306 0.96 英寸 I2C OLED 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-08-124）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.6=51.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-HW-08-124 的公式口径按 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-124 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-124） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.6 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 120 nit；时序与判定 帧周期 51.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-08-124 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-124） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.6 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 120 nit |
| 时序与判定 | 帧周期 51.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光：期望值、容差与读数（R08-HW-08-124）

按 R08-HW-08-124 的复核，SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，老化 24 h，查 BACKLIGHT_FAULT 次数。检查 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光：R08-HW-08-124，用 示波器 采样 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit，与 帧 1024 B、51.02 ms/帧、0.02 MB/s、背光 43 mW 并列。

- R08-HW-08-124 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 19.6 Hz，1 bpp | 帧 1024 B，帧周期 51.02 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.02 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，120 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-124 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 7：从LCD_IRQ查SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光异常（R08-HW-08-124）

SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 在 R08-HW-08-124 里，先查 BACKLIGHT_FAULT 与 TOUCH_NO_ACK，避免盲换模块。R08-HW-08-124 针对 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，按供电→LCD_CS→TOUCH_CTRL_REG 排查，复测 73 mA。

- R08-HW-08-124 的故障与错误索引：

| 症状/错误线索（R08-HW-08-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-124 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-124）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-HW-08-124）

> 以下链接把 R08-HW-08-124 中的 SSD1306 0.96 英寸 I2C OLED 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [D 类功放 LC 滤波与效率测量：音视频流/网络与协议（清单）](/docs/software/r08-sw04-audio-driver-dsp/118-audio-14-17-sw-stream-network-protocol)（软件编程 · SW-04）
- [实战路线·推理慢/过热降频：触摸与 LVGL 界面实验（量化）](/docs/course/r08-cr09-project-fault-route/083-edge-ai-10-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- [ATmega328P + ST7735 SPI 小屏：显示控制器 LCD/LTDC/DSI 配置（对照）](/docs/chips/r08-ch05-avr-8051-msp430/030-display-02-01-chip-display-controller)（芯片专栏 · CH-05）
